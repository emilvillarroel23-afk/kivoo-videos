import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p09/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a'];D=lambda s:g(s+1)-g(s)
e=[[.02,"boom"],[.15,"pop"],[g(0,1)+.1,"ding"],[g(1)+D(1)*.45,"pop"],[g(2)+D(2)*.5,"tic"],[g(2)+D(2)*.55,"pop"],[g(3)+D(3)*.5,"ding"],[g(4)+.15,"pop"],[g(4)+.6,"ding"],[g(5)+.2,"pop"],[g(6)-.45,"boom"]]
e+=[[g(5,1)+.3+k*.18,"tic"] for k in range(7)]+[[g(6)+D(6)*q,"tic"] for q in(.28,.53,.78)]
e+=[[g(7)+.4,"ding"],[g(7,1)+.05,"boom"],[g(7,1)+.5,"tic"],[g(7,1)+.65,"tic"],[g(8),"pop"],[g(9)+D(9)*.64,"pop"],[g(10)+D(10)*.4,"tic"],[g(11)+.22,"boom"],[g(11,1)+.9,"ding"],[g(12)+.1,"pop"],[g(12)+.6,"ding"],[g(13)+D(13)*.5,"boom"],[g(15)+D(15)*.5,"boom"],[g(16)+.5,"ding"]]
json.dump(sorted(e),open('p09/efectos.json','w'))
