import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s08/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
json.dump(sorted([[.02,"boom"],[.1,"pop"],[g(0,1),"pop"]]+[[g(1)+D(1)*(.14+k*.2),"pop"] for k in range(3)]+[[g(2,1),"pop"],[g(2,2),"boom"],[g(3)+.1,"tic"],[g(3,1)+.45,"boom"],[g(4),"ding"],[g(4)+D(4)*.45,"pop"],[g(5),"ding"],[g(5)+D(5)*.62,"pop"],[g(6),"ding"],[g(6)+D(6)*.42,"tic"],[g(7)+D(7)*.42,"pop"],[g(8)+D(8)*.4,"boom"],[g(9)+.1,"pop"],[g(9,1)+1.1,"boom"]]),open('s08/efectos.json','w'))
