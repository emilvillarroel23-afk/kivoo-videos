import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s13/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s);e=[l for l in L if l['s']==3][1]['b'];q=(g(4)-e)/3
json.dump(sorted([[.02,"boom"],[g(0,1),"boom"],[g(0,1)+.35,"pop"],[g(1),"pop"],[g(1)+D(1)*.5,"pop"],[g(2),"tic"],[g(2,1)+.7,"boom"],[g(3)+.7,"pop"],[g(3,1),"pop"]]+[[e+k*q,"tic"] for k in range(3)]+[[g(4),"ding"],[g(4)+D(4)*.62,"pop"],[g(5)+.2,"pop"],[g(5)+D(5)*.45,"boom"],[g(6),"pop"],[g(7)+.1,"boom"]]),open('s13/efectos.json','w'))
