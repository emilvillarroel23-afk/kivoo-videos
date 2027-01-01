import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s11/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s);e=L[8]['b'];q=(g(5)-e)/3
json.dump(sorted([[.02,"boom"],[g(0,1),"pop"],[g(1),"pop"],[g(2),"boom"],[g(2,1)+.3,"tic"],[g(2,1)+.9,"boom"]]+[[g(3)+D(3)*(.04+j*.27)+.25,"pop"] for j in range(3)]+[[g(4)+.9,"pop"],[g(4,1),"pop"]]+[[e+k*q,"tic"] for k in range(3)]+[[g(5),"ding"],[g(5)+D(5)*.6,"tic"],[g(6)+1,"pop"],[g(7),"pop"],[g(8)+.1,"boom"]]),open('s11/efectos.json','w'))
