import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s05/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
json.dump([[0,"pop"],[.3,"boom"],[g(1)['a']+.4,"boom"],[g(1)['a']+.55*(g(2)['a']-g(1)['a']),"ding"],[g(2)['a'],"pop"],[g(3,1)['a'],"boom"],[g(5)['a']+.8,"ding"],[g(6,1)['a'],"pop"],[g(7,1)['a'],"boom"],[g(8)['b']-.2,"ding"],[g(9)['a'],"pop"]],open('s05/efectos.json','w'))
o=[0]
for l in L:o.append(l['a']+.75*(l['b']-l['a']))
o+=[.6,g(2)['a']+.35,g(4)['a']+.5,g(6)['a']+.8,g(8)['a']+.4,g(8)['b']+.2,L[-1]['b']+.1];print(','.join('%.2f'%q for q in sorted(o)))
