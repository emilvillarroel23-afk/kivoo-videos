import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p10/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
e=[[.02,"pop"],[.53,"boom"],[1.48,"boom"],[g(0,1)+.1,"ding"],[g(4)+.15,"boom"],[g(5,1)+.8,"ding"],[g(7)+.1,"boom"],[g(8)+.15,"ding"],[g(9)+D(9)*.5,"pop"],[g(10)+D(10)*.45,"pop"],[g(11)+D(11)*.48,"ding"],[g(11)+D(11)*.8,"pop"],[g(12)-.05,"pop"],[g(12)+1.04,"boom"],[g(12)+1.2,"boom"],[g(13)-.95,"boom"],[g(13)-.4,"ding"],[g(14)+D(14)*.45,"pop"],[g(15)+D(15)*.5,"ding"],[g(16)+D(16)*.5,"ding"],[g(17)+.1,"boom"],[g(18)+.25,"pop"],[g(19,1)+.1,"ding"]]
e+=[[g(1)+k*.45,"tic"] for k in range(int(D(1)/.45))]+[[g(2)+k*.39,"tic"] for k in range(int(D(2)/.39))]+[[g(3)+D(3)*.05,"pop"],[g(3)+D(3)*.36,"tic"]]+[[g(17)+D(17)*q,"boom"] for q in(.6,.85)]+[[g(19)+.3+k*.3,"tic"] for k in range(4)]
json.dump(sorted(e),open('p10/efectos.json','w'))
