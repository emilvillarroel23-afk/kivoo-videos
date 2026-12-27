# uso: voz.py guion.json salida_dir  -> voz.wav + tiempos.js
import sherpa_onnx,glob,wave,json,sys,os,numpy as np
O=sys.argv[2];C=json.load(open(O+'/voz.json')) if os.path.exists(O+'/voz.json') else {}
V=os.environ.get('KIVOO_VOZ',os.path.join(os.path.dirname(os.path.abspath(__file__)),C.get('modelo','voz_modelo')))
G=json.load(open(sys.argv[1]));O=sys.argv[2];d=glob.glob(V+"/*/")[0].rstrip('/');m=glob.glob(d+"/*.onnx")[0]
if C.get('motor')=='kokoro':mc=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=m,voices=d+"/voices.bin",tokens=d+"/tokens.txt",data_dir=d+"/espeak-ng-data",lang=C.get('lang','es')),num_threads=2)
else:mc=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=m,tokens=d+"/tokens.txt",data_dir=d+"/espeak-ng-data"),num_threads=2)
t=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=mc))
sr=44100;P=C.get('tono',1.28);Q=C.get('vel',.9);out=[np.zeros(int(.12*sr))];T=.12;L=[]
for e in G:
    a=t.generate(e.get("voz",e["t"]),sid=C.get("sid",0),speed=e.get("v",.98)*Q);y=np.array(a.samples);on=np.where(abs(y)>.02*abs(y).max())[0];y=y[max(0,on[0]-300):on[-1]+900]
    if C.get('viva'): # más entonación (viva) y tono (agudo) sin deformar el timbre
        import pyworld as pw;fs=a.sample_rate;yd=y.astype(np.float64);f0,tt=pw.harvest(yd,fs,f0_floor=70,f0_ceil=420);sp=pw.cheaptrick(yd,f0,tt,fs);ap=pw.d4c(yd,f0,tt,fs);k=f0>0;md=np.median(f0[k]) if k.any() else 1
        f0[k]=np.clip(md*C.get('agudo',1)*(f0[k]/md)**C['viva'],80,400);y=pw.synthesize(f0,sp,ap,fs)
    n=int(len(y)/a.sample_rate/P*sr);y=np.interp(np.linspace(0,len(y)-1,n),np.arange(len(y)),y);y=y/np.sqrt((y**2).mean())*.14
    L.append({"s":e["s"],"t":e["t"],"a":round(T,3),"b":round(T+n/sr,3)});g=e.get("p",.18);out+=[y,np.zeros(int(g*sr))];T+=n/sr+g
v=np.concatenate(out+[np.zeros(int(.5*sr))]);T=len(v)/sr
f=sr//30;E=np.array([np.sqrt((v[i*f:(i+1)*f]**2).mean()) for i in range(int(T*30)+1)]);E=np.clip(E/.22,0,1)**.8
json_=lambda q:json.dumps(q,ensure_ascii=False)
open(O+'/tiempos.js','w').write(f"const LIN={json_(L)},ENV={json_([round(float(q),2) for q in E])},DUR={T};")
np.save(O+'/voz.npy',v);w=wave.open(O+'/voz.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(v,-1,1)*32767).astype('<i2').tobytes());w.close()
print(T);[print(l) for l in L]
