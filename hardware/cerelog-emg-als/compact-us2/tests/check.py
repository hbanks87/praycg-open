"""Read synthetic peripherals only. No serial, device discovery, or hardware commands."""
from pathlib import Path
import argparse,copy,hashlib,json,struct,sys,tempfile,time,io,contextlib,types
from unittest.mock import patch
D=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D))
import us2 as diag
import capture
from us2 import require,command,crc,configuration,evaluate
import numpy as np
if not __debug__:raise SystemExit('Run without -O')
O=D/'offline'
def pair(n):
    return (O/(n+'.cfg')).read_bytes(),(O/(n+'.raw')).read_bytes()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def doc(p,data):p.write_text(json.dumps(data,indent=2,allow_nan=False),encoding='utf8')
tests=[]
def record(name,ok=True):
    if not ok:raise AssertionError(name)
    tests.append(name)
def reject(f,name):
    try:f()
    except (ValueError,TypeError):record(name);return
    raise AssertionError(name)
def edit(b,i,offset,value,size):
    x=bytearray(b)
    j=i*37
    x[j+offset:j+offset+size]=value.to_bytes(size,'big')
    x[j+35:j+37]=crc(x[j:j+35])
    return bytes(x)
class Clock:
    def __init__(self):self.t=0.
    def now(self):return self.t
    def sleep(self,n):self.t+=n
class MockUSB:
    def __init__(self,c,name,change=''):
        self.c=c;self.port='MOCK';self.is_open=False;self.mode='';self.at=0;self.baudrate=460800
        self.reply,self.src=pair(name)
        self.sends=[];self.change=change
        self.expected=configuration(self.reply)
        if change in ('wrong_token','bad_config','wrong_id'):
            b=bytearray(self.reply[:-2])
            b[{'wrong_token':8,'bad_config':20,'wrong_id':37}[change]]^=1
            self.reply=bytes(b)+crc(b)
        if change=='badstart':self.src=edit(self.src,0,2,1,4)
        if change=='missing_footer':self.src=self.src[:-37]
        if change=='wrong_footer':self.src=edit(self.src,len(self.src)//37-1,2,1,4)
        if change=='timeout':self.src=b''
        if change=='corrupt':self.src=self.src[:312]+b'\xaa'+self.src[313:]
    def open(self):self.is_open=True
    def set_diagnostic_phase(self,phase,n=0):self.mode=phase
    def reset_input_buffer(self):pass
    def flush(self):pass
    def close(self):self.is_open=False
    def diagnostics_snapshot(self):
        return dict(streaming_nonzero_flag_calls=int(self.change=='windows'),api_failure_calls=0,api_exception_calls=0)
    def write(self,v):
        self.sends.append(v)
        if v[2:3]==b'S':
            assert v==command('S',self.expected['seconds'],self.expected['token']);return len(v)
        op='G' if len(self.sends)==2 else 'P'
        assert v==command(op,self.expected['seconds'],self.expected['token'])
        assert self.baudrate==460800 and self.is_open
        return len(v) if self.change!='short_command' else len(v)-1
    def read(self,k):
        if self.mode=='configuring':
            assert self.baudrate==460800 and self.sends
            out,self.reply=self.reply[:k],self.reply[k:];self.c.sleep(.001 if out else .065)
            return out
        assert self.baudrate==460800 and self.mode=='streaming'
        count=min(k,[1,511,128,37,400,512,509][self.at%7])
        if self.at>13000 and self.change=='disconnect':raise OSError('simulated cable loss')
        s=self.src[self.at:self.at+count];self.c.sleep(len(s)/37000 if s else .065)
        self.at+=len(s)
        return s
def host_case(case,name='clean'):
    clock=Clock();ser=MockUSB(clock,name,case)
    def guard():
        if case=='ac_before' or (case=='ac_during' and ser.at>8000):raise ValueError('simulated AC')
        if case=='stop' and ser.at>8000:(dst/'STOP').touch()
        return 92
    with tempfile.TemporaryDirectory(dir=O) as root:
        dst=Path(root)/'test'
        if case=='reuse':dst.mkdir()
        p=ser.expected
        bad={'ac_before','ac_during','disconnect','bad_config','wrong_token','wrong_id','timeout','short_command','badstart','missing_footer','wrong_footer','reuse','stop'}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                res=capture.collect(ser,dst,p['seconds'],p['token'],guard,clock.now,clock.sleep)
        except (ValueError,OSError) as exc:
            if case not in bad:raise
            if case!='reuse':
                rec=json.loads((dst/'capture.json').read_text())
                assert not rec['complete'] and rec['status']=='INCOMPLETE'
            if case in ('wrong_id','bad_config','wrong_token','ac_before','short_command','reuse'):assert len(ser.sends)<2
            if case in ('ac_during','disconnect'):assert (dst/'frames.raw').stat().st_size>0
        else:
            assert case not in bad
            assert res['source']=='synthetic' and res['physical_validation'] is False
            assert res['status']==('REVIEW' if case in ('windows','corrupt') else 'CONTINUOUS')
            assert (dst/'frames.raw').read_bytes()==ser.src
            assert ser.baudrate==460800
        assert not ser.is_open
        if case in ('stop','disconnect','timeout','ac_during','wrong_footer','missing_footer','badstart'):assert ser.sends[-1][2:3]==b'S'
    record('mock USB '+name+' '+case)

def main():
    record('CRC check vector',crc(b'123456789')==b'\x29\xb1')
    for op in ('P','G','S'):
        for length in (1,30,360,86400):
            b=command(op,length,0xffffffff)
            record(f'{op} {length}',len(b)==14 and b[:4]==b'CM'+op.encode()+b'\2'
                   and b[4:12]==struct.pack('>II',length,0xffffffff) and crc(b[:12])==b[-2:])
    for op,n,k in [('X',30,1),('P',False,1),('G',30,True),('S',0,1),('P',86401,1),('G',30,0),('P',30,2**32)]:
        reject(lambda:command(op,n,k),f'invalid command {op} {n} {k}')
    cfg,raw=pair('clean')
    conf=configuration(cfg,(30,0x74657374))
    record('real config identity',conf['firmware']==diag.IDENT and conf['registers'][5:13]==[129,129,96,96,0,96,96,96])
    for name,b in [('legacy',b'CERELOG_CFG {}'),('diagnostic',b'ST_CFG {}'),('short',cfg[:-1]),('extra',cfg+b'0')]:
        reject(lambda:configuration(b),name+' reply')
    for i in range(len(cfg)):
        b=bytearray(cfg);b[i]^=1
        reject(lambda:configuration(b),'configuration byte integrity '+str(i))
    for j in [*range(18),21,22,23]:
        for bit in range(8):
            b=bytearray(cfg[:-2]);b[j+13]^=(1<<bit);b=b+crc(b)
            if (j,bit)==(3,0):configuration(b);continue
            reject(lambda:configuration(b),f'register {j} bit {bit} CRC intact')
    for j in [0,1,2,6,10,11,16,21,34]:
        reject(lambda:diag.check_start(edit(raw[:37],0,j,raw[j]^2,1),conf),'start mismatch '+str(j))
    reject(lambda:diag.check_start(b'\x00'+raw[:36],conf),'startup byte')
    r,d=diag.decode(cfg,raw)
    record('clean decoded',r['status']=='CONTINUOUS' and r['frames']==30000 and not d['boundary'].any())
    record('exact clock',np.array_equal(d['us'],500+1000*np.arange(30000)))
    record('exact channel order and signs',d['counts'][0].tolist()==[-8388608,8388607,5,-6,7,-8])
    record('exact edge and tx',np.array_equal(d['drdy'],d['tx']) and np.array_equal(d['tx'],np.arange(1,30001)))
    for role,idx in [('emg',[0,1,3]),('eog',[4,5]),('als',[2])]:
        got=diag.review_stream(d,role)
        scale=4.5/8388607*(1 if role=='als' else 1e6/24)
        record(role+' scale and alignment',np.allclose(got['time_series'],scale*d['counts'][:,idx])
               and np.array_equal(got['time_stamps'],d['us']/1e6))
    for size in (1,13,36,37,38,511,512,8200):
        rr,dd=diag.decode(cfg,raw,block_size=size)
        record('read size '+str(size),r==rr and all(np.array_equal(d[k],dd[k]) for k in d))
    for bit in range(37*8):
        damaged=bytearray(raw[37:74]);damaged[bit//8]^=1<<(bit%8)
        record('frame bit '+str(bit),not diag.packet_ok(damaged))
    reviews={'clean':r}
    for name in 'wrap long boundary pending skip race late status badpost stall write stop noirq'.split():
        q=evaluate(*pair(name))
        reviews[name]=q
        record(name+' outcome',(q['status']=='CONTINUOUS')==(name in ('wrap','long','boundary')))
        if name in ('skip','race','late','status'):
            record(name+' loss before send',q['unmatched_attempts']==0 and q['data_ready_discontinuities']==1
                   and q['footer'][dict(skip='skipped',race='race_or_late',late='race_or_late',status='invalid_status')[name]]==(2 if name=='race' else 1))
        if name=='noirq':
            record('missing edge without counter gap',q['over_1500_us']==1 and q['write_discontinuities']==q['data_ready_discontinuities']==0)
        if name=='write':record('driver failure',q['footer']['reason']==2 and q['unmatched_attempts']==1)
        if name=='boundary':record('edge at cutoff',q['pending_at_stop']==1)
        if name=='pending':record('unserved in-window edge',q['footer']['reason']==64)
    day=pair('day')
    dayreview,tail=diag.decode(*day)
    record('24 h endpoint only, never a complete run',dayreview['status']=='REVIEW'
           and tail['us'].tolist()==[86399998500,86399999500] and tail['drdy'].tolist()==tail['tx'].tolist()==[86399999,86400000]
           and dayreview['footer']['elapsed_us']==86400000000)
    k=5001
    a=37*k
    bad=bytearray(raw);bad[a+26]^=128
    for name,x in [('drop',raw[:a]+raw[a+37:]),('first drop',raw[:37]+raw[74:]),('last drop',raw[:-74]+raw[-37:]),
                   ('middle byte lost',raw[:a+13]+raw[a+14:]),('bit flip',bytes(bad)),('insert',raw[:a]+b'x'+raw[a:]),
                   ('duplicate',raw[:a+37]+raw[a:]),('end cut',raw[:-1]),('end missing',raw[:-37]),
                   ('damaged last row',raw[:-40]+b'xyz'+raw[-37:]),('after end',raw+b'x'),
                   ('nonmonotonic',edit(raw,k,4,1,5)),('late',edit(raw,k,4,5001300,5)),
                   ('wrong tx',edit(raw,k,13,932,4)),('wrong edge',edit(raw,k,9,900000,4)),
                   ('end count',edit(raw,30001,15,30001,4)),('lost status',edit(raw,k,1,0,1)),
                   ('end status',edit(raw,30001,34,128,1))]:
        q,s=diag.decode(cfg,x,block_size=113)
        record('transport '+name,q['status']=='REVIEW')
        if name in ('drop','first drop','last drop','middle byte lost','bit flip','damaged last row','lost status'):
            record('one missing '+name,q['unmatched_attempts']==1 and q['frames']==29999 and q['boundary_rows']>=1)
        if name in ('drop','middle byte lost','bit flip'):
            record('recovered exact suffix '+name,np.array_equal(s['counts'][k-1:],d['counts'][k:])
                and np.array_equal(s['us'][k-1:],d['us'][k:]) and np.flatnonzero(s['boundary']).tolist()==[k-2,k-1])
        reviews['transport_'+name]=q
    reject(lambda:evaluate(cfg,edit(raw,30001,2,100,4)),'foreign footer')
    reject(lambda:evaluate(cfg,edit(raw,0,6,360,4)),'wrong duration')
    reject(lambda:evaluate(cfg,b'\x00'+raw),'unexpected startup')
    mock=types.SimpleNamespace(device='COM19',vid=0x1a86,pid=0x7523,location='mock')
    capture.verify_port('COM19','mock',[mock])
    for port,loc in [('COM19',''),('COM19','different'),('COM2','mock')]:
        reject(lambda:capture.verify_port(port,loc,[mock]),'unexpected port '+port+'/'+loc)
    reject(lambda:capture.verify_port('COM19','mock',[mock,mock]),'duplicate port')
    for case in 'normal windows corrupt wrong_token wrong_id bad_config badstart short_command timeout missing_footer wrong_footer disconnect ac_before ac_during stop reuse'.split():
        host_case(case)
    host_case('normal','long')
    record('backend bytes unchanged',sha(D/'windows_serial_diagnostics.py')=='c652cbf87d1cfe1828a0d892ec326eab6d48e06f3c915c43a6fa2dad290e0f9e')
    sources={p.relative_to(D).as_posix():sha(p) for p in [D/'capture.py',D/'us2.py',D/'windows_serial_diagnostics.py',
             *sorted((D/'firmware').glob('*/*.ino')),*sorted((D/'tests').rglob('*.py')),*sorted((D/'tests').rglob('*.h')),
             D/'tests/actual.cpp']}
    doc(O/'synthetic_reviews.json',reviews)
    doc(O/'offline_checks.json',dict(status='OFFLINE_PASS',hardware_observed=False,counts=len(tests),tests=tests,sources=sources))
    print('OFFLINE_PASS',len(tests),'checks including 17 mock USB captures and all single-bit frame flips')
if __name__=='__main__':main()

