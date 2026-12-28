# voz_natural.py DIR i n: graba el guion por escenas con la voz natural de Kivoo (voz_kivoo/, inventada por ordenador) en DIR/voces/. Si una frase lleva "v":"vera", la dice la voz de voz_vera/ (una sola voz por escena)
import sys,os,json,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
H=os.path.dirname(os.path.abspath(__file__))+'/';D,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);torch.set_num_threads(max(1,4//n))
m=Qwen3TTSModel.from_pretrained(H+'natural/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
PV={}
def voz(v):
    if v not in PV:PV[v]=m.create_voice_clone_prompt(ref_audio=H+f'voz_{v}/muestra.wav',ref_text=open(H+f'voz_{v}/muestra.txt').read().strip())
    return PV[v]
G={};Q={}
for l in json.load(open(D+'/guion.json')):G.setdefault(l['s'],[]).append(l['t']);Q[l['s']]=l.get('v','kivoo')
os.makedirs(D+'/voces',exist_ok=True)
SO=os.environ.get('SOLO','')  # SOLO=kivoo,vera graba solo esas voces
for k,s in enumerate([s for s in G if not SO or Q[s] in SO.split(',')]):
    f=f'{D}/voces/s{s}.wav'
    if k%n!=i or os.path.exists(f):continue
    t=time.time();torch.manual_seed(int(os.environ.get('SEM','7')));w,sr=m.generate_voice_clone(text=' '.join(G[s]),language='Spanish',voice_clone_prompt=voz(Q[s]),max_new_tokens=300);sf.write(f,w[0],sr,subtype='PCM_16');print(s,round(len(w[0])/sr,1),'s en',round(time.time()-t),flush=True)
print('LISTO')
