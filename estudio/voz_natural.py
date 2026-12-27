# voz_natural.py DIR i n: graba el guion por escenas con la voz natural de Kivoo (voz_kivoo/, inventada por ordenador) en DIR/voces/
import sys,os,json,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
H=os.path.dirname(os.path.abspath(__file__))+'/';D,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);torch.set_num_threads(max(1,4//n))
m=Qwen3TTSModel.from_pretrained(H+'natural/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
P=m.create_voice_clone_prompt(ref_audio=H+'voz_kivoo/muestra.wav',ref_text=open(H+'voz_kivoo/muestra.txt').read().strip())
G={}
for l in json.load(open(D+'/guion.json')):G.setdefault(l['s'],[]).append(l['t'])
os.makedirs(D+'/voces',exist_ok=True)
for k,s in enumerate(G):
    f=f'{D}/voces/s{s}.wav'
    if k%n!=i or os.path.exists(f):continue
    t=time.time();torch.manual_seed(int(os.environ.get('SEM','7')));w,sr=m.generate_voice_clone(text=' '.join(G[s]),language='Spanish',voice_clone_prompt=P,max_new_tokens=300);sf.write(f,w[0],sr,subtype='PCM_16');print(s,round(len(w[0])/sr,1),'s en',round(time.time()-t),flush=True)
print('LISTO')
