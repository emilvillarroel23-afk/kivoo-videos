import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s12/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
json.dump(sorted([[.02,"pop"],[g(0,1),"boom"],[g(1),"pop"],[g(2)+.1,"pop"],[g(2,1),"tic"]]+[[g(4)-k,"tic"] for k in(1,2,3,4)]+[[g(4),"ding"],[g(5)+.5,"pop"],[g(5,1),"boom"],[g(6)+D(6)*.45,"pop"],[g(7),"boom"],[g(8)+.6,"pop"],[g(8)+.9,"pop"]]),open('s12/efectos.json','w'))
