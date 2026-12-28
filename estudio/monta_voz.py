# monta_voz.py DIR: corta las escenas de DIR/voces/ en frases, quita silencios largos y escribe voz.wav, voz.npy y tiempos.js
import sys,json,wave,numpy as np
O=sys.argv[1];G=json.load(open(O+'/guion.json'));C=json.load(open(O+'/voz.json'));F=C.get('pausas',.5);TOPE=C.get('tope',.17);SR=44100
def lee(f):
    w=wave.open(f);y=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;r=w.getframerate();n=int(len(y)*SR/r);return np.interp(np.arange(n)*r/SR,np.arange(len(y)),y)
def silencios(y,mn=.09):
    h=SR//100;e=np.array([np.sqrt((y[k:k+h]**2).mean()) for k in range(0,len(y)-h,h)]);q=e<.035*np.percentile(e,97);R=[];a=None
    for k,v in enumerate(list(q)+[False]):
        if v and a is None:a=k
        if not v and a is not None:
            if (k-a)*.01>=mn:R.append((a*h,k*h))
            a=None
    return R
def recorta(y):
    S=silencios(y,.05);a=S[0][1]-400 if S and S[0][0]<h0 else 0;b=S[-1][0]+900 if S and S[-1][1]>len(y)-h0 else len(y);return y[max(0,a):b]
h0=SR//40
def junta(y): # silencios de dentro de la frase, como mucho TOPE
    o=[];p=0
    for a,b in silencios(y):
        m=int(TOPE*SR)
        if b-a>m:o+=[y[p:a+m//2]];p=b-m//2
    return np.concatenate(o+[y[p:]])
E={}
for l in G:E.setdefault(l['s'],[]).append(l)
out=[np.zeros(int(.08*SR))];T=.08;L=[]
for s,ls in E.items():
    y=recorta(lee(f'{O}/voces/s{s}.wav'));S=silencios(y);n=[len(l['t'])+4 for l in ls];cu=[0]
    for j in range(1,len(ls)):
        x=sum(n[:j])/sum(n)*len(y);c=[q for q in S if q[0]>cu[-1]+SR*.25];assert c,(s,'sin pausa')
        a,b=max(c,key=lambda q:(q[1]-q[0])/SR-1.0*abs((q[0]+q[1])/2-x)/SR*.6);cu.append((a+b)//2)
    cu.append(len(y))
    for j,l in enumerate(ls):
        z=junta(recorta(y[cu[j]:cu[j+1]]));z=z/np.sqrt((z**2).mean())*.14;k=min(300,len(z)//4);z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k)
        d=len(z)/SR;L.append({"s":s,"t":l['t'],"a":round(T,3),"b":round(T+d,3),**({"v":l["v"]} if "v" in l else {})});g=max(.12,l.get('p',.18)*F);out+=[z,np.zeros(int(g*SR))];T+=d+int(g*SR)/SR
v=np.concatenate(out+[np.zeros(int(.7*SR))]);T=len(v)/SR;f=SR//30;N=np.array([np.sqrt((v[i*f:(i+1)*f]**2).mean()) if i*f<len(v) else 0 for i in range(int(T*30)+1)]);N=np.clip(N/.22,0,1)**.8
J=lambda q:json.dumps(q,ensure_ascii=False);open(O+'/tiempos.js','w').write(f"const LIN={J(L)},ENV={J([round(float(q),2) for q in N])},DUR={T};")
np.save(O+'/voz.npy',v);w=wave.open(O+'/voz.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(v,-1,1)*32767).astype('<i2').tobytes());w.close();print(round(T,1));[print(l['s'],l['a'],round(l['b']-l['a'],2),round(len(l['t'])/(l['b']-l['a'])),l['t'][:40]) for l in L]
