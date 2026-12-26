import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s04/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
c=lambda s,p:g(s)['a']-.08+p*(g(s+1)['a']-g(s)['a'])
json.dump([[0,"boom"],[g(2,1)['a'],"pop"],[g(2,2)['a'],"boom"],[c(3,.45),"boom"],[g(4)['a'],"ding"],[c(5,.6),"pop"],[g(5)['a'],"ding"],[c(4,.36)+.5,"pop"],[c(7,.3)+.3,"boom"],[g(8)['a'],"ding"],[g(8,1)['a'],"pop"],[g(9)['a']+1,"pop"],[g(9,1)['a'],"boom"]],open('s04/efectos.json','w'))
o=[0]
for l in L:o.append(l['a']+.75*(l['b']-l['a']))
o+=[g(3)['a']+.7,g(5)['a']+.9,g(7)['a']+.5,L[-1]['b']+.7];print(','.join('%.2f'%q for q in sorted(o)))
