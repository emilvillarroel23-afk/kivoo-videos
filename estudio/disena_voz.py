# disena_voz.py N1 N2 N3: crea muestras de voces nuevas (no son de nadie) a partir de una descripción, en natural/
import sys,os,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'natural/')
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained(O+'Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
T="En mi pueblo, cuando alguien piensa en ti, se te enciende una luz encima. Aquí todos tienen una... Menos yo. Y la del alcalde no se apaga nunca. Piensa en sí mismo."
D={'N1':"Voz masculina joven, de unos veinte años, con acento de España (castellano peninsular). Cuenta una historia a sus amigos con total naturalidad: tono cercano, un poco pícaro, con sonrisa en la voz, ritmo tranquilo, pausas naturales y entonación muy expresiva. Nada de voz de locutor ni de robot.",
'N2':"Chico adolescente de España, voz ligera, fresca y curiosa, algo aguda. Habla de forma espontánea, como quien cuenta un secreto increíble, con sorpresa, humor y pausas naturales.",
'N3':"Hombre joven español de voz cálida y suave, media, narrador de cuentos divertido y seco, cercano al micrófono, íntimo, con ironía y pausas antes de cada chiste, muy humano y natural."}
for k in sys.argv[1:]:
    t=time.time();torch.manual_seed(7);w,sr=m.generate_voice_design(text=T,language='Spanish',instruct=D[k]);sf.write(O+k+'.wav',w[0],sr);print(k,round(len(w[0])/sr,1),'s audio en',round(time.time()-t),'s',flush=True)
