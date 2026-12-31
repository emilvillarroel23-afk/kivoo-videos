import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('s10/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
json.dump(sorted([[.02,"boom"],[.1,"ding"]]+[[g(0,1)+j*.09,"tic"] for j in range(12)]+[[g(1)+j*.8,"ding"] for j in range(int(D(1)/.8)+1)]+[[g(2,1),"pop"],[g(2,2),"boom"],[g(3)+D(3)*.82,"boom"],[g(4)+D(4)*.12,"pop"],[g(4,1)+.3,"tic"],[g(5),"pop"],[g(5)+D(5)*.72,"pop"],[g(6)+D(6)*.52,"pop"],[g(7),"boom"],[g(7,1)+.45,"pop"],[g(8),"ding"],[g(9)+1,"pop"],[g(9,1),"ding"]]),open('s10/efectos.json','w'))
