import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('c02/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
json.dump([[0,"boom"],[g(2,1)['a'],"pop"],[g(2,2)['a'],"boom"],[g(5)['a'],"ding"],[g(6)['a'],"ding"],[g(7)['a'],"ding"],[g(9)['a'],"ding"],[g(9,1)['a'],"pop"],[g(10)['a']+1,"boom"]],open('c02/efectos.json','w'))
o=[0,1]
for l in L:o.append(l['a']+.65*(l['b']-l['a']))
o+=[L[-1]['b']+.6];print(','.join('%.2f'%q for q in o))
