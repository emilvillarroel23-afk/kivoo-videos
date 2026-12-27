import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p06/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
D=lambda s:g(s+1)['a']-g(s)['a']
json.dump([[.1,"ding"],[.9,"ding"],[1.3,"ding"],[g(1)['a']+.5,"ding"],[g(2,1)['a']+.1,"ding"],[g(3)['a']+D(3)*.45,"ding"],[g(4,1)['a'],"pop"],[g(5)['a']+D(5)*.4,"pop"]]+[[g(8)['a']+.2+.5*k,"tic"] for k in range(4)]+[[g(8,1)['a']+.05,"ding"],[g(9)['a']+D(9)*.45,"pop"],[g(10)['a'],"boom"],[g(11)['a']+.1,"tic"],[g(11)['a']+.35,"tic"],[g(14)['a']+.1,"boom"],[g(14)['a']+.45,"ding"],[g(15,1)['a'],"ding"],[g(16)['a'],"ding"],[g(17,1)['a'],"ding"],[g(18)['a']+.4,"ding"],[g(18)['a']+.9,"pop"]],open('p06/efectos.json','w'))
