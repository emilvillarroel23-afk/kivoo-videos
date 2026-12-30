import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s09/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s);B=L[4]['b'];q=(g(3)-B)/3
json.dump(sorted([[.02,"pop"],[g(0,1)+.3,"ding"],[g(1)+.35,"pop"],[g(1)+.63,"pop"]]+[[g(1,1)+k*.07,"tic"] for k in range(7)]+[[B+k*q,"tic"] for k in range(3)]+[[g(3)+.3,"pop"],[g(4,1),"pop"],[g(5)+.1,"pop"],[g(5,1)+.6,"boom"],[g(6)+.1,"pop"],[g(6,1)+.6,"ding"],[g(7)+.05,"pop"],[g(8)+D(8)*.5,"ding"],[g(9,1),"pop"]]),open('s09/efectos.json','w'))
