import numpy as np, soundfile as sf, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=44100; DUR=float(sys.argv[1]); HITS=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else []
BPM=100; beat=60/BPM; bar=4*beat; N=int(SR*DUR); t=np.arange(N)/SR
mid=lambda m:440*2**((m-69)/12)
prog=[[57,60,64,67],[53,57,60,64],[48,52,55,60],[55,59,62,67]]  # Am7 F C G
L=np.zeros(N); Rr=np.zeros(N)
def add(a,v,pan=.5):
    b=min(N,a+len(v)); 
    if a>=N: return
    L[a:b]+=v[:b-a]*(1-pan); Rr[a:b]+=v[:b-a]*pan
for i in range(int(DUR/bar)+2):
    c=prog[i%4]; s0=i*bar; a=int(s0*SR); n=int(bar*SR)+int(.3*SR); tt=np.arange(n)/SR
    env=np.minimum(1,tt/.25)*np.exp(-tt*.25)
    for k,m in enumerate(c):
        f=mid(m); v=sum(np.sin(2*np.pi*f*(1+d/300)*tt+k)/3 for d in (-1,0,1))*env*.035
        add(a,v,.3+.4*(k%2))
    fb=mid(c[0]-24)
    for j in range(8):
        aa=a+int(j*beat/2*SR); m=np.arange(int(beat/2*SR*.9))/SR
        add(aa,np.sin(2*np.pi*fb*m)*np.exp(-m*5)*.16)
# drums (start after hook 0.0 soft, full from bar 1)
for j in range(int(DUR/beat)+1):
    st=j*beat; a=int(st*SR); full=st>=4.8
    m=np.arange(int(.35*SR))/SR
    if full or j%2==0:
        f=60+90*np.exp(-m*35); kick=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-m*9)*(.5 if full else .25); add(a,kick)
    if full:
        hh=np.random.default_rng(j).standard_normal(int(.05*SR))*np.exp(-np.arange(int(.05*SR))/SR*90)*.05
        add(a+int(beat/2*SR),hh,.6)
        if j%2==1:
            sn=np.random.default_rng(99+j).standard_normal(int(.2*SR)); sn=sn*np.exp(-np.arange(len(sn))/SR*18)*.09
            add(a,sn,.45)
# arp
for j in range(int(DUR/(beat/2))):
    st=j*beat/2
    if st<4.8: continue
    c=prog[int(st//bar)%4]; m=c[[0,2,1,3,2,1,3,2][j%8]]+12; f=mid(m); n=int(.5*SR); tt=np.arange(n)/SR
    add(int(st*SR),np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*.05,.3+.4*(j%2))
# whoosh on transitions
for h in HITS:
    n=int(.7*SR); tt=np.arange(n)/SR; no=np.random.default_rng(int(h*10)).standard_normal(n)
    sos=butter(2,[300,4000],'band',fs=SR,output='sos'); no=sosfilt(sos,no)
    env=np.sin(np.pi*tt/.7)**2*.12; add(int(max(0,h-.35)*SR),no*env,.5)
for X,sd in ((L,1),(Rr,2)):
    ir_t=np.arange(int(1.2*SR))/SR; ir=np.random.default_rng(sd).standard_normal(len(ir_t))*np.exp(-ir_t*4); ir/=np.sqrt((ir**2).sum())
    X+=fftconvolve(X,ir)[:N]*.18
fade=np.minimum(1,t/.4)*np.minimum(1,(DUR-t)/2.5)
st=np.stack([L*fade,Rr*fade],1); st/=np.abs(st).max()/.85
sf.write('music.wav',st.astype(np.float32),SR); print('ok')
