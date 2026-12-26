import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('c03/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
d5=[l for l in L if l['s']==5][0];d3=[l for l in L if l['s']==3][0]
json.dump([[0,'boom'],[g(2,1)['a'],'pop'],[g(2,2)['a'],'boom'],[d3['a']-.08+.42*(g(4)['a']-d3['a']),'boom'],[g(4)['a'],'ding'],[d5['a']-.08+.5*(g(6)['a']-d5['a']),'ring'],[g(6)['a'],'pop'],[g(7)['a'],'ding'],[g(8)['a']+.2,'ding'],[g(9,1)['a'],'pop'],[g(10,1)['a'],'boom']],open('c03/efectos.json','w'))
o=[0,1]
for l in L:o.append(l['a']+.65*(l['b']-l['a']))
o+=[L[-1]['b']+.6];print(','.join('%.2f'%q for q in o))
