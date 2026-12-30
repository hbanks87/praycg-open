"""Cerelog V1 US2 compact protocol. No serial import or device access."""
from __future__ import annotations
import binascii, json, struct
from pathlib import Path
import numpy as np

IDENT='CERELOG_V1_EMG3_EOG2_ALS1_1K_US2'
BAUD=460800
CONFIG_BYTES=39+len(IDENT)
START=b'\xd6\xa2'
END=b'\xd6\xe2'
SIZE=37
REGS=bytes.fromhex('3e b4 d0 e8 00 81 81 60 60 00 60 60 60 00 00 00 00 00 00 00 0f 00 00 00')
LABELS=('CH3_L_temporalis','CH4_R_temporalis','CH5_ALS','CH6_R_frontalis','CH7_HEOG','CH8_VEOG')

def require(ok,why):
    if not ok:raise ValueError(why)
def write_new(path,data):
    with Path(path).open('x',encoding='utf8') as f:json.dump(data,f,indent=2,allow_nan=False)
def crc(v):
    return binascii.crc_hqx(v,65535).to_bytes(2,'big')
def u(v):return int.from_bytes(v,'big')
def command(op,seconds,token):
    require(op in ('P','G','S') and type(seconds) is int and 1<=seconds<=86400
            and type(token) is int and 0<token<2**32,'invalid command, time or session')
    b=b'CM'+op.encode('ascii')+struct.pack('>BII',2,seconds,token)
    return b+crc(b)
def registers(b):
    require(len(b)==24 and all((b[i] & (254 if i==3 else 255))==REGS[i]
             for i in (*range(18),21,22,23)),'unexpected ADC identity / routing / gain')
def configuration(b,expected=None):
    require(len(b)==CONFIG_BYTES and b[:4]==b'CMR\x02' and b[37:-2]==IDENT.encode()
            and b[12]==1 and b[-2:]==crc(b[:-2]),'invalid US2 configuration reply')
    seconds,token=struct.unpack('>II',b[4:12])
    command('P',seconds,token)
    if expected is not None:require((seconds,token)==expected,'wrong duration or session')
    registers(b[13:37])
    return dict(firmware=IDENT,seconds=seconds,token=token,registers=list(b[13:37]))
def check_start(b,c):
    require(len(b)==SIZE and b[:2]==START and b[34]==2 and crc(b[:35])==b[35:]
            and u(b[2:6])==c['token'] and u(b[6:10])==c['seconds'],'missing or mismatched US2 start')
    registers(b[10:34])
def footer(b,token):
    require(len(b)==SIZE and b[:2]==END and u(b[2:6])==token and b[35:]==crc(b[:35]),
            'invalid US2 footer')
    return dict(reason=b[34],postcheck_ok=not bool(b[34]&128),elapsed_us=u(b[6:11]),
                edges=u(b[11:15]),attempts=u(b[15:19]),skipped=u(b[19:23]),
                race_or_late=u(b[23:27]),invalid_status=u(b[27:31]),worst_read_lag_us=u(b[31:34]))
def packet_ok(b):
    return len(b)==SIZE and b[0]==0xd6 and (b[1]>>4==12 or b[:2]==END) and b[35:]==crc(b[:35])

class Framer:
    """Receive arbitrary byte fragments after the fixed start. Preserve offsets.
    After framing damage require a second valid packet, or a session-matched end.
    A lone trailing data candidate without confirmation is left untrusted.
    """
    def __init__(self,token):
        self.buf=bytearray()
        self.token=token
        self.offset=SIZE
        self.end=None
        self.extra=0
        self.recovering=False
    def feed(self,block):
        if self.end is not None:
            self.extra+=len(block)
            return
        b=self.buf
        b.extend(block)
        i=0
        while len(b)-i>=SIZE:
            j=b.find(0xd6,i)
            if j!=i:self.recovering=True
            if j<0:i=len(b);break
            i=j
            if len(b)-i<SIZE:break
            pkt=bytes(b[i:i+SIZE])
            if not packet_ok(pkt):
                i+=1;self.recovering=True;continue
            if pkt[:2]==END:
                self.end=footer(pkt,self.token)
                self.end['offset']=self.offset+i
                self.extra+=len(b)-i-SIZE
                i=len(b)
                break
            if self.recovering:
                if len(b)-i<2*SIZE:break
                if not packet_ok(b[i+SIZE:i+2*SIZE]):i+=1;continue
            self.recovering=False
            yield self.offset+i,pkt
            i+=SIZE
        self.offset+=i
        del b[:i]

def field(m,j,n):
    out=m[:,j].astype('i8')
    for k in range(1,n):out=(out<<8)|m[:,j+k]
    return out
def decode(cfg,raw,block_size=8192):
    """Decode saved runs. Return intact records and explicit review boundaries.
    Input order is preserved. Never synthesize a sample or adjust its time.
    For long acquisitions use Framer incrementally with bounded storage.
    """
    c=configuration(cfg)
    require(isinstance(block_size,int) and block_size>0,'block size')
    check_start(raw[:SIZE],c)
    reader=Framer(c['token'])
    packets=bytearray()
    offsets=[]
    for at in range(SIZE,len(raw),block_size):
        for offset,b in reader.feed(raw[at:at+block_size]):
            packets.extend(b);offsets.append(offset)
    rows=np.frombuffer(packets,'u1').reshape(-1,SIZE)
    t,edge,tx=field(rows,4,5),field(rows,9,4),field(rows,13,4)
    status=field(rows,1,3)
    counts=np.column_stack([field(rows,j,3) for j in range(17,35,3)])
    counts=((counts^0x800000)-0x800000).astype('i4')
    off=np.asarray(offsets,dtype='i8')
    dt=np.diff(t)
    de=np.diff(edge,prepend=0)
    ds=np.diff(tx,prepend=0)
    byte_gap=np.diff(off,prepend=0)!=SIZE
    time_gap=np.r_[False,(dt<=0)|(dt>1500)] if len(t) else np.zeros(0,dtype=bool)
    boundary=byte_gap|(de!=1)|(ds!=1)|time_gap
    bad_clock=(t>=c['seconds']*1_000_000)
    if len(t) and t[0]>1500:bad_clock[0]=True
    boundary|=bad_clock
    issues=[]
    def issue(b,msg):
        if b:issues.append(msg)
    issue(not len(t),'no verified samples')
    issue(np.any(time_gap|bad_clock),'device clock gap, reversal or bounds')
    issue(np.any(de!=1),'data-ready counter discontinuity')
    issue(np.any(ds!=1),'write-attempt counter discontinuity')
    issue(np.any((ds<=0)|(de<ds)),'inconsistent counter ordering')
    f=reader.end
    pending=missing=None
    discarded=len(raw)-SIZE*(1+len(rows)+int(f is not None))-reader.extra
    issue(discarded,'untrusted or unframed bytes')
    issue(reader.extra,'bytes after end')
    issue(f is None,'missing verified end')
    issue(abs(len(t)/(1000*c['seconds'])-1)>.01,'sample count outside 1% bench screen')
    if f:
        issue(f['reason']!=0,'incomplete stop or final register check failed')
        duration=c['seconds']*1_000_000
        issue(not duration<=f['elapsed_us']<=duration+5000,'end time outside bench limits')
        if len(t):
            issue(not 0<duration-int(t[-1])<=1500,'tail timing gap')
            issue(int(edge[-1])>f['edges'] or int(tx[-1])>f['attempts'],'counters exceed end')
        lost=f['skipped']+f['race_or_late']+f['invalid_status']
        pending=f['edges']-f['attempts']-lost
        issue(lost,'board reported discarded conversions')
        issue(pending not in (0,1),'unaccounted data-ready edges')
        issue(f['worst_read_lag_us']>=1000,'late read')
        if np.all(ds>0) and (not len(tx) or tx[-1]<=f['attempts']):
            missing=f['attempts']-len(t)
        issue(missing!=0,'write attempts unmatched at host')
        if len(t) and (f['attempts']!=tx[-1] or duration-int(t[-1])>1500
                       or f['offset']!=off[-1]+SIZE):boundary[-1]=True
    elif len(t):boundary[-1]=True
    # Mark both sides so a window ending inside a gap is not cleared either.
    mask=boundary.copy()
    if len(mask)>1:mask[:-1]|=boundary[1:]
    report=dict(status='REVIEW' if issues else 'CONTINUOUS',issues=issues,
        firmware=IDENT,requested_seconds=c['seconds'],token=c['token'],frames=len(t),
        untrusted_bytes=discarded,bytes_after_end=reader.extra,footer=f,
        pending_at_stop=pending,unmatched_attempts=missing,
        data_ready_discontinuities=int(np.sum(de!=1)),write_discontinuities=int(np.sum(ds!=1)),
        nonpositive_steps=int(np.sum(dt<=0)),over_1500_us=int(np.sum(dt>1500)),
        min_step_us=int(dt.min()) if len(dt) else None,max_step_us=int(dt.max()) if len(dt) else None,
        boundary_rows=int(mask.sum()),first_boundary_rows=np.flatnonzero(mask)[:32].tolist(),
        scope='Observed continuity only. No clock synchronization or body-use qualification.')
    return report,dict(us=t,drdy=edge,tx=tx,counts=counts,status=status,offset=off,boundary=mask)

def evaluate(cfg,raw):
    return decode(cfg,raw)[0]

def review_stream(data,role):
    """Adapter for offline review_pilot.summarize_phase, seconds from US2 start.
    No LSL timestamps or host receipt times are substituted for the device clock.
    """
    idx={'emg':[0,1,3],'eog':[4,5],'als':[2]}[role]
    t=data['us']/1_000_000.
    channels=[{'label':[LABELS[i]]} for i in idx]
    scale=4.5/8388607*(1.0 if role=='als' else 1e6/24)
    return dict(time_stamps=t,time_series=data['counts'][:,idx]*scale,
                info={'nominal_srate':['1000'],'desc':[{'channels':[{'channel':channels}]}]},
                source_boundary_times=t[data['boundary']])

