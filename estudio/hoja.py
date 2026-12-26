# hoja.py DIR : tiempos de prueba, repartidos por líneas
import json,re,sys
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open(sys.argv[1]+'/tiempos.js').read()).group(1));o=[.0]
for l in L:o+=[l['a']+.3*(l['b']-l['a']),l['a']+.85*(l['b']-l['a'])]
print(','.join('%.2f'%q for q in o+[L[-1]['b']+.4,L[-1]['b']+1.2]))
