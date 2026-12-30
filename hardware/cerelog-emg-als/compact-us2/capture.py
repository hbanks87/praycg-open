"""Explicit, local, off-body Cerelog V1 US2 reader. No flash, LSL, network, or Workbench session."""
from pathlib import Path
import argparse,ctypes,hashlib,json,os,re,secrets,struct,time,shutil
from us2 import configuration,command,crc,CONFIG_BYTES,IDENT,END,BAUD,evaluate,write_new,require

def digest(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def battery():
    require(os.name=='nt','This local recorder requires Windows')
    class Power(ctypes.Structure):
        _fields_=[('ac',ctypes.c_ubyte),('flags',ctypes.c_ubyte),('pct',ctypes.c_ubyte),
                  ('unused',ctypes.c_ubyte),('left',ctypes.c_uint32),('full',ctypes.c_uint32)]
    state=Power()
    require(ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(state)) and state.ac==0 and
        not (state.flags&128) and 20<=state.pct<=100,'Battery-only, 20% minimum, known charge required')
    return int(state.pct)
def verify_port(name,location,ports):
    require(re.fullmatch(r'COM[1-9]\d*',name) and location.strip(),'exact Windows port and USB location required')
    matches=[p for p in ports if p.device==name]
    require(len(matches)==1 and (matches[0].vid,matches[0].pid,matches[0].location)==(0x1a86,0x7523,location),
            'selected location or bridge identity differs')
def reset(ser,sleep):
    ser.dtr=False;ser.rts=True;sleep(.12);ser.rts=False
def send(ser,b):
    require(ser.write(b)==len(b),'short control command')
    ser.flush()
def collect(ser,path,seconds,token,guard,clock=time.monotonic,sleep=time.sleep,simulated=True):
    """Pass mocked serial and clock for dry runs. Evidence files are exclusive."""
    require(seconds in (30,360) and ser.baudrate==BAUD,'bench duration or baud mismatch')
    command('P',seconds,token)
    path=Path(path)
    path.mkdir(parents=True,exist_ok=False)
    def power():return guard()
    run=dict(schema='PRAYCG_Cerelog_US2_OffBody_1',source='synthetic' if simulated else 'local_usb',
        off_body_only=True,participant_data_eligible=False,expected_firmware=IDENT,baud=BAUD,
        seconds=seconds,token=token,port=ser.port,network_streaming=False,firmware_changed=False,
        raw_bytes=0,complete=False)
    write_new(path/'request.json',run)
    n=0;begun=False;failed=None
    try:
        run['battery_start']=power()
        ser.open()
        ser.set_diagnostic_phase('configuring',0)
        reset(ser,sleep)
        sleep(4.5)
        power()
        ser.reset_input_buffer()
        send(ser,command('P',seconds,token))
        deadline=clock()+4;line=bytearray()
        while clock()<deadline and len(line)<CONFIG_BYTES:
            line.extend(ser.read(CONFIG_BYTES-len(line)))
        with (path/'configuration.cfg').open('xb') as h:h.write(line)
        require(len(line)==CONFIG_BYTES,'missing or truncated US2 reply')
        configuration(bytes(line),(seconds,token))
        power()
        require(not (path/'STOP').exists(),'stopped before start')
        with (path/'frames.raw').open('xb',buffering=256*1024) as raw, (path/'receipts.bin').open('xb') as times:
            base=clock()
            begun=True
            send(ser,command('G',seconds,token))
            ser.set_diagnostic_phase('streaming',0)
            last=next_check=next_flush=base
            tail=b'';prefix=b''
            while True:
                now=clock()
                if now>=next_check:
                    power()
                    require(not (path/'STOP').exists(),'stopped by operator')
                    next_check=now+.25
                require(now-base<seconds+6,'duration watchdog')
                require(now-last<2,'no serial data')
                ser.set_diagnostic_phase('streaming',n)
                b=ser.read(512)
                if not b:continue
                last=clock()
                require(raw.write(b)==len(b),'raw write failed')
                entry=struct.pack('<QdI',n,last-base,len(b))
                require(times.write(entry)==len(entry),'receipt log write failed')
                n+=len(b)
                require(n<=20*1024*1024,'oversize capture')
                if last>=next_flush:
                    raw.flush();times.flush();next_flush=last+5
                    print(f'US2 received {n} bytes at {last-base:.1f} s',flush=True)
                if len(prefix)<37:
                    prefix=(prefix+b)[:37]
                    if len(prefix)==37:
                        from us2 import check_start
                        check_start(prefix,configuration(bytes(line),(seconds,token)))
                tail=(tail+b)[-37:]
                if len(tail)==37 and tail[:2]==END and tail[2:6]==token.to_bytes(4,'big') and tail[-2:]==crc(tail[:-2]):
                    begun=False
                    break
            for out in (raw,times):out.flush();os.fsync(out.fileno())
            run['elapsed_host_s']=clock()-base
            run['battery_end']=power()
    except BaseException as e:failed=e
    finally:
        try:
            if ser.is_open:
                ser.set_diagnostic_phase('stopping',n)
                try:
                    if begun and ser.baudrate==BAUD:send(ser,command('S',seconds,token))
                finally:
                    try:reset(ser,sleep)
                    finally:ser.close()
            ser.set_diagnostic_phase('closed',n)
            run['closed']=not ser.is_open
            run['windows']=ser.diagnostics_snapshot()
        except BaseException as exc:
            try:ser.close()
            except Exception:pass
            run['close_error']=str(exc);failed=failed or exc
        run['raw_bytes']=n
        run['files']={k:digest(path/k) for k in ['configuration.cfg','frames.raw','receipts.bin'] if (path/k).is_file()}
        if failed is not None:
            run.update(status='INCOMPLETE',failure=repr(failed))
            write_new(path/'capture.json',run)
    if failed is not None:raise failed
    try:
        buf=(path/'frames.raw').read_bytes()
        require(len(buf)==n,'file length changed')
        at=0;previous=0
        for offset,when,count in struct.iter_unpack('<QdI',(path/'receipts.bin').read_bytes()):
            require(at==offset and 0<count<=512 and when>=previous,'receipt ledger mismatch')
            at+=count;previous=when
        require(at==len(buf),'receipt count')
        result=evaluate((path/'configuration.cfg').read_bytes(),buf)
        result['source']=run['source']
        result['physical_validation']=False
        w=run['windows']
        if w['streaming_nonzero_flag_calls'] or w['api_failure_calls'] or w['api_exception_calls'] or not run['closed']:
            result['issues'].append('Windows serial diagnostics or close');result['status']='REVIEW'
        run.update(complete=result['footer'] is not None and result['footer']['reason']==0,status=result['status'])
        write_new(path/'review.json',result)
    except BaseException as e:
        run.update(status='INCOMPLETE',failure=repr(e));raise
    finally:write_new(path/'capture.json',run)
    return result
def arguments(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    for s in ['execute-off-body','confirm-no-body-connections','confirm-battery-mains-unplugged',
              'confirm-local-recording','confirm-cerelog-only']:
        ap.add_argument('--'+s,action='store_true',required=True)
    ap.add_argument('--seconds',type=int,choices=[30,360],required=True)
    ap.add_argument('--port',required=True)
    ap.add_argument('--location',required=True)
    ap.add_argument('--output',type=Path,required=True)
    return ap.parse_args(argv)
def main():
    args=arguments()
    require(not args.output.exists(),'new directory required')
    require(args.output.is_absolute() and re.fullmatch('[A-Za-z]:',args.output.drive) and
            ctypes.windll.kernel32.GetDriveTypeW(args.output.anchor)==3,'local drive required')
    require(shutil.disk_usage(args.output.anchor).free>100*1024*1024,'insufficient free space')
    battery()
    from serial.tools.list_ports import comports
    verify_port(args.port,args.location,list(comports()))
    require(digest(Path(__file__).with_name('windows_serial_diagnostics.py'))=='c652cbf87d1cfe1828a0d892ec326eab6d48e06f3c915c43a6fa2dad290e0f9e','diagnostic backend changed')
    import windows_serial_diagnostics as win
    ser=win.make_serial(port=None,baudrate=BAUD,timeout=.065,write_timeout=1)
    ser.dtr=ser.rts=False;ser.port=args.port
    token=1+secrets.randbelow(2**32-1)
    result=collect(ser,args.output,args.seconds,token,battery,simulated=False)
    print(result['status'],result['issues'])
    return int(bool(result['issues']))
if __name__=='__main__':raise SystemExit(main())

