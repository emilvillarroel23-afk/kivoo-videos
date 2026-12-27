# clon.py voz_base.wav muestra.wav salida.wav [tau]: pone el timbre de la muestra a la voz base
import os,sys,json,torch,librosa,soundfile as sf,numpy as np
O=os.environ.get('KIVOO_CLON',os.path.join(os.path.dirname(os.path.abspath(__file__)),'clon'))+'/'
sys.path.insert(0,O+'src')
from openvoice import utils
from openvoice.models import SynthesizerTrn
from openvoice.mel_processing import spectrogram_torch as sp
C=O+'ck/';h=utils.get_hparams_from_file(C+'config.json');d=h.data
m=SynthesizerTrn(len(getattr(h,'symbols',[])),d.filter_length//2+1,n_speakers=d.n_speakers,**h.model).eval()
print(m.load_state_dict(torch.load(C+'checkpoint.pth',map_location='cpu',weights_only=True)['model'],strict=False))
def S(y):return sp(torch.tensor(y)[None],d.filter_length,d.sampling_rate,d.hop_length,d.win_length,center=False)
def L(p):return librosa.load(p,sr=d.sampling_rate)[0]
def se(y):
    n=d.sampling_rate*10;v=[m.ref_enc(S(y[i:i+n]).transpose(1,2)).unsqueeze(-1) for i in range(0,max(1,len(y)-n//2),n)];return torch.stack(v).mean(0)
with torch.no_grad():
    a,b=L(sys.argv[1]),L(sys.argv[2]);ga,gb=se(a),se(b);out=[];n=d.sampling_rate*20
    for i in range(0,len(a),n):
        s=S(a[i:i+n]);out.append(m.voice_conversion(s,torch.LongTensor([s.shape[-1]]),sid_src=ga,sid_tgt=gb,tau=float(sys.argv[4]) if len(sys.argv)>4 else .3)[0][0,0].numpy())
    o=np.concatenate(out);sf.write(sys.argv[3],o,d.sampling_rate)
    c=lambda x,y:float(torch.cosine_similarity(x.flatten(),y.flatten(),0));go=se(o);print('parecido a la muestra: antes %.2f, despues %.2f; a la base %.2f'%(c(ga,gb),c(go,gb),c(go,ga)))
