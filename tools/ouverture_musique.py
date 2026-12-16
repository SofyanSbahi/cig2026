# Musique originale (synthèse numpy) calée sur l'animation « De la roche à la donnée » — 48 s
import numpy as np, wave
SR=44100; DUR=54.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(2026)
def f(note):  # 'D3' -> Hz
    names={'C':-9,'C#':-8,'Db':-8,'D':-7,'D#':-6,'Eb':-6,'E':-5,'F':-4,'F#':-3,'Gb':-3,'G':-2,'G#':-1,'Ab':-1,'A':0,'A#':1,'Bb':1,'B':2}
    n,o=note[:-1],int(note[-1]); return 440*2**((names[n]+12*(o-4))/12)
def add(sig,t0,pan=0.0,gain=1.0):
    i=int(t0*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt(0.5*(1-pan)); R[i:j]+=s*np.sqrt(0.5*(1+pan))
def env(n,a,r,sus=1.0):
    e=np.ones(n)*sus; ai=int(a*SR); ri=int(r*SR)
    e[:ai]=np.linspace(0,sus,ai); e[-ri:]*=np.linspace(1,0,ri); return e
def saw(freq,dur,bright=6,det=0.0):
    t=np.arange(int(dur*SR))/SR; s=np.zeros_like(t); fr=freq*2**(det/1200)
    for h in range(1,12):
        if fr*h>7000: break
        s+=np.sin(2*np.pi*fr*h*t+rng.uniform(0,6.28))/h*np.exp(-(h-1)/bright)
    return s
def pad(notes,t0,dur,bright=4,gain=.05,a=1.6,r=2.0):
    for k,nn in enumerate(notes):
        for d,p in ((-7,-.6),(0,0),(7,.6)):
            s=saw(f(nn),dur,bright,d)*env(int(dur*SR),a,r); add(s,t0,p*(0.4+0.6*(k%2)),gain)
def bell(freq,t0,gain=.12,pan=0,dec=2.2):
    n=int(3.5*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for p,a in ((1,1),(2.76,.35),(5.4,.15),(8.93,.06)): s+=a*np.sin(2*np.pi*freq*p*t)*np.exp(-t*dec*(1+p/3))
    s*=np.minimum(1,t/0.004); add(s,t0,pan,gain)
def pluck(freq,t0,gain=.10,pan=0):
    n=int(1.2*SR); t=np.arange(n)/SR
    s=(np.sin(2*np.pi*freq*t)+.35*np.sin(4*np.pi*freq*t)+.12*np.sin(6*np.pi*freq*t))*np.exp(-t*4.5)*np.minimum(1,t/0.003)
    add(s,t0,pan,gain); add(s,t0+0.47,-pan,gain*.35)   # écho
def thud(t0,gain=.5,f0=70,f1=38):
    n=int(1.4*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*9))/SR
    s=np.sin(ph)*np.exp(-t*4.0)
    nz=rng.standard_normal(n); nz=np.convolve(nz,np.ones(60)/60,'same')*np.exp(-t*10)*.6
    add(s+nz,t0,0,gain)
def kick(t0,gain=.35):
    n=int(.5*SR); t=np.arange(n)/SR; ph=2*np.pi*np.cumsum(45+90*np.exp(-t*30))/SR
    add(np.sin(ph)*np.exp(-t*7),t0,0,gain)
def hat(t0,gain=.03,pan=.3):
    n=int(.12*SR); t=np.arange(n)/SR; nz=rng.standard_normal(n); nz=nz-np.convolve(nz,np.ones(8)/8,'same')
    add(nz*np.exp(-t*45),t0,pan,gain)
def noise_swell(t0,dur,gain=.12):
    n=int(dur*SR); nz=rng.standard_normal(n); k=np.ones(25)/25; nz=nz-np.convolve(nz,k,'same')
    e=np.linspace(0,1,n)**3; add(nz*e,t0,-.2,gain); add(np.roll(nz,999)*e,t0,.2,gain)
def crash(t0,gain=.10):
    n=int(4*SR); t=np.arange(n)/SR; nz=rng.standard_normal(n); nz=nz-np.convolve(nz,np.ones(6)/6,'same')
    add(nz*np.exp(-t*1.4),t0,-.3,gain); add(np.roll(nz,4321)*np.exp(-t*1.4),t0,.3,gain)

# 1) Bourdon de la Terre (0–48 s)
t=np.arange(N)/SR
dr=(np.sin(2*np.pi*f('D2')*t)+.5*np.sin(2*np.pi*f('A2')*t)+.3*np.sin(2*np.pi*f('D1')*t))
de=np.clip(t/6,0,1)*(1-np.clip((t-50.0)/3.5,0,1))*(0.55+0.15*np.sin(2*np.pi*t/9))
L+=dr*de*.10; R+=dr*de*.10
# 2) Dépôt des strates : impacts sourds (une couche toutes les 0,7 s)
for i in range(9): thud(i*0.7+1.1,gain=.22+.03*i)
# 3) Nappes harmoniques (ré mineur → lumière finale en ré majeur)
pad(['D3','F3','A3','E4'],6.0,7.5,bright=2.5,gain=.020)
pad(['Bb2','D3','F3','A3'],12.5,5.5,bright=3,gain=.022)
pad(['F2','C3','A3','E4'],17.5,5.5,bright=3.5,gain=.022)
pad(['C3','G3','D4','E4'],22.5,5.5,bright=4,gain=.024)
pad(['Bb2','F3','D4','A4'],27.5,5.5,bright=4.5,gain=.024)
pad(['G2','D3','B3','E4','A4'],32.5,6.0,bright=5,gain=.026,a=0.15)
pad(['D2','A2','D3','F#3','A3','E4'],38.0,15.5,bright=5,gain=.028,a=1.0,r=5.5)
# 8) Plan final (logos, 44,5 s) : carillon en ré majeur
thud(44.5,gain=.28,f0=80,f1=40)
for k,(dt,nn) in enumerate([(0,'D6'),(.31,'A6'),(.62,'F#6'),(1.1,'D7'),(2.2,'A6')]):
    bell(f(nn),44.55+dt,gain=.05,pan=(-.35 if k%2 else .35),dec=1.3)
# 4) Transformation en données : arpège montant (96 BPM, croches)
BEAT=60/96; E8=BEAT/2
prog=[(12.5,['D4','F4','A4','C5','E5','A5']),(17.5,['D4','F4','Bb4','D5','F5','A5']),(22.5,['C4','F4','A4','C5','E5','G5']),
      (27.5,['D4','G4','C5','E5','G5','D6']),(32.5,['D4','G4','B4','D5','E5','A5']),(38.0,['D4','F#4','A4','D5','E5','A5'])]
for k,(t0,ns) in enumerate(prog):
    t1=prog[k+1][0] if k+1<len(prog) else 44.0
    x=t0; i=0
    while x<t1-0.05:
        g=.035+.05*min(1,(x-12.5)/10)
        pluck(f(ns[i%len(ns)]),x,gain=g*(0.6 if x>38 else 1),pan=(-.5 if i%2 else .5)); x+=E8; i+=1
# 5) Scintillements : chaque étoile qui rejoint la constellation
penta=['A5','C6','D6','E6','G6','A6','C7']
for i in range(60):
    bell(f(penta[rng.integers(len(penta))]),12.5+i*0.13+2.0+rng.uniform(0,.4),gain=.018,pan=rng.uniform(-.8,.8),dec=3)
# 6) Liens : pulsation douce puis montée
x=23.5
while x<32.4:
    kick(x,gain=.16+.10*min(1,(x-23.5)/7))
    if x>26.9: hat(x+E8,gain=.025)
    x+=BEAT
noise_swell(29.5,3.0,gain=.05)
# 7) « Bienvenue au CIG 2026 » : impact + mélodie de cloches
thud(32.5,gain=.55,f0=90,f1=36); crash(32.5,gain=.045)
for k,(dt,nn) in enumerate([(0,'A5'),(.94,'D6'),(1.56,'E6'),(2.5,'F#6'),(4.4,'A6'),(5.6,'E6'),(6.6,'D6')]):
    bell(f(nn),32.9+dt,gain=.055,pan=(-.3 if k%2 else .3),dec=1.6)
x=33.2
while x<43.5:
    kick(x,gain=.10*(1-max(0,(x-39)/5))); x+=BEAT*2
# Réverbération (convolution FFT, réponse impulsionnelle stéréo de 3 s)
def reverb(sig,seed):
    n=int(3.0*SR); tt=np.arange(n)/SR; ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-tt*2.3); ir[0]=0
    ir/=np.sqrt(np.sum(ir**2)); m=len(sig)+n; F=1<<int(np.ceil(np.log2(m)))
    return np.fft.irfft(np.fft.rfft(sig,F)*np.fft.rfft(ir,F),F)[:len(sig)]
wl,wr=reverb(L,1),reverb(R,2)
L2=L*.78+wl*.30; R2=R*.78+wr*.30
# Fondu de sortie et mastering
fo=1-np.clip((t-51.5)/2.5,0,1); fi=np.clip(t/0.05,0,1)
L2*=fo*fi; R2*=fo*fi
pk=max(np.abs(L2).max(),np.abs(R2).max()); L2=np.tanh(L2/pk*1.3)/np.tanh(1.3)*.89; R2=np.tanh(R2/pk*1.3)/np.tanh(1.3)*.89
st=np.empty(2*N,dtype=np.int16); st[0::2]=(L2*32767).astype(np.int16); st[1::2]=(R2*32767).astype(np.int16)
with wave.open('music.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print('music.wav ok', DUR,'s')
