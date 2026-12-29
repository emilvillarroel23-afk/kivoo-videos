import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s07/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
json.dump(sorted([[0.02,"boom"],[.25,"pop"],[g(0,1),"pop"]]+[[g(1)+D(1)*k/3,"tic"] for k in range(3)]+[[g(2,1),"pop"],[g(2,2),"boom"],[g(3)+D(3)*.45,"pop"],[g(4),"ding"],[g(4)+D(4)*.45,"pop"],[g(5),"ding"],[g(5)+D(5)*.6,"pop"],[g(6)+.4,"boom"],[g(6)+D(6)*.55,"pop"],[g(7)+D(7)*.3,"pop"],[g(7)+D(7)*.72,"ding"],[g(8)+D(8)*.42,"ding"],[g(9),"pop"],[g(9,1)+.1,"boom"]]),open('s07/efectos.json','w'))
