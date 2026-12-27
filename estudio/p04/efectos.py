import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p04/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
D=lambda s:g(s+1)['a']-g(s)['a']
json.dump([[0,"boom"],[g(1)['a']+.5,"ding"],[g(1)['a']+.6,"boom"],[g(3)['a']+D(3)*.62,"pop"],[g(4)['a']+.2,"tic"],[g(5)['a']+D(5)*.22,"pop"],[g(5,1)['a']+.3,"boom"],[g(6)['a']+D(6)*.5,"boom"],[g(7)['a']+.3,"tic"],[g(7)['a']+.8,"tic"],[g(7)['a']+1.3,"tic"],[g(7)['a']+D(7)*.6,"boom"],[g(8)['a']+.2,"ding"],[g(9)['a']+D(9)*.3,"ding"],[g(10)['a']+D(10)*.42,"ding"],[g(10)['a']+D(10)*.42+.35,"tic"],[g(10)['a']+D(10)*.42+.7,"ding"],[g(11)['b']+.2,"boom"]],open('p04/efectos.json','w'))
