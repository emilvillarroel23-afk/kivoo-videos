# disena_personajes.py [vera alcalde tortuga]: inventa la voz de cada personaje (no son de nadie) y guarda su muestra en voz_NOMBRE/
import sys,os,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
O=os.path.dirname(os.path.abspath(__file__))+'/';torch.set_num_threads(int(os.environ.get('HILOS','4')))
m=Qwen3TTSModel.from_pretrained(O+'natural/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
D={'vera':("Mujer joven española, acento peninsular, voz dulce, clara y luminosa, algo aguda. Habla con ternura, sorpresa y una sonrisa, muy natural y expresiva, como hablando con un amigo.","Kivoo, mira eso de ahí abajo... ¡No me lo puedo creer! Ven, dame la mano. ¡Es lo más bonito que he visto nunca!"),
'alcalde':("Hombre español de unos sesenta años, alcalde de pueblo, voz grave y ronca, mandón y pomposo, exagerado y cómico. Habla alto, con autoridad y un poco nervioso.","¡Atención, vecinos! ¡Aquí mando yo, y he dicho que no! ¡Está prohibido, y punto! ¿Me habéis oído todos?"),
'cunado':("Hombre español de unos cuarenta y cinco años, el típico cuñado listillo y fanfarrón, voz media algo nasal, muy expresiva y cómica, chulito y seguro de sí mismo. Español de España, habla rápido y con gracia, muy natural.","¡Eso lo sé yo de toda la vida, hombre! Tú hazme caso a mí, que de esto entiendo un montón. ¡Que no pasa nada!"),
'bebe':("Niño muy pequeño de cuatro años, personaje de dibujos animados, voz agudísima, tierna, ilusionada y un poco tímida. Español de España, muy natural y adorable.","¡Hola! ¿Tú quién eres? Yo soy muy pequeñito... ¿Has visto a mi papá? ¡Lo estoy buscando por todo el mar!"),
'tortuga':("Criatura gigante y muy anciana, voz masculina profundísima, muy grave, lenta, cavernosa y somnolienta, pero buena y tierna, como un abuelo gigante que acaba de despertar. Español de España, con pausas largas.","Hola, pequeños... He dormido mucho tiempo. ¿Qué ha pasado aquí arriba? No tengáis miedo... Me gusta mucho vuestro pueblo.")}
for k in sys.argv[1:]:
    t=time.time();torch.manual_seed(int(os.environ.get('SEM','7')));w,sr=m.generate_voice_design(text=D[k][1],language='Spanish',instruct=D[k][0]);os.makedirs(O+'voz_'+k,exist_ok=True);sf.write(O+'voz_'+k+'/muestra.wav',w[0],sr);open(O+'voz_'+k+'/muestra.txt','w').write(D[k][1]+'\n');print(k,round(len(w[0])/sr,1),'s en',round(time.time()-t),flush=True)
