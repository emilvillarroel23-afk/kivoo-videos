# mezcla.py DIR : musica suave + efectos + voz -> DIR/a.wav
import numpy as np,json,re,wave,sys
D=sys.argv[1];v=np.load(D+'/voz.npy');sr=44100;N=len(v);T0=N/sr;o=np.zeros(N);rg=np.random.default_rng(2)
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open(D+'/tiempos.js').read()).group(1))
def add(a,at,g):
    i=max(0,int(at*sr));a=a[:max(0,N-i)];o[i:i+len(a)]+=a*g
def pl(f,d=.3):
    q=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q))*np.exp(-q*11)*np.minimum(1,q*300)
def ns(d,k):return np.convolve(rg.standard_normal(int(d*sr)),np.ones(k)/k**.5,'same')
ch=[220,261.6,329.6,261.6,174.6,220,261.6,220,196,246.9,293.7,246.9,164.8,207.7,246.9,207.7]
for b in range(int(T0/.28)):
    add(pl(ch[(b//2)%16]*(2 if b%2 else 1)),b*.28,.03)
    if b%4==0:
        q=np.arange(int(.22*sr))/sr;add(np.sin(2*np.pi*(50*q+7*(1-np.exp(-q*28))))*np.exp(-q*15),b*.28,.12)
prev=0
for l in L:
    if l['s']!=prev:
        prev=l['s'];q=np.linspace(0,1,int(.35*sr));add(ns(.35,8)[:len(q)]*np.sin(np.pi*q)**2,l['a']-.27,.05)
for at,k in json.load(open(D+'/efectos.json')):
    q=np.arange(int(.4*sr))/sr
    if k=='pop':add(np.sin(2*np.pi*np.cumsum(900*np.exp(-q*9)+120)/sr)*np.exp(-q*12),at,.22)
    if k=='ding':add(pl(1318,.6)+pl(1975,.6),at,.05)
y=np.tanh((v+o)*1.5);y*=.89/abs(y).max();w=wave.open(D+'/a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes());w.close()
