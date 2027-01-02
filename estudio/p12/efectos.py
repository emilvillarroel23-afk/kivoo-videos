import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p12/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s);B=lambda s:max(l['b'] for l in L if l['s']==s);d=B(6)-g(6)
e=[[.05,"tic"],[.45,"tic"],[.85,"tic"],[g(0,1),"boom"],[g(0,1)+.6,"pop"],[g(1)+.2,"boom"],[g(1,1)+.3,"ding"],[g(2)+.5,"pop"],[g(2,1)+.4,"pop"],[g(3)+.5,"boom"],[g(4)+.3,"tic"],[g(5)+.3,"pop"]]+[[g(6)+k*d/3,"boom"] for k in range(3)]+[[g(7),"ding"],[g(7,1)+.5,"boom"],[g(8)+D(8)*.5,"pop"],[g(9)+D(9)*.45,"boom"],[g(10)+D(10)*.7,"ding"],[g(11)+D(11)*.4,"pop"],[g(12)+D(12)*.45,"boom"],[g(13)+D(13)*.55,"tic"],[B(14)+.35,"boom"],[B(14)+.5,"pop"]]
json.dump(sorted(e),open('p12/efectos.json','w'))
