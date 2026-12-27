import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p08/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]['a']
D=lambda s:g(s+1)-g(s)
json.dump([[.1,"ding"],[.7,"ding"],[1.1,"ding"],[g(0,1)+.6,"pop"],[g(0,2),"ding"],[g(1)+.5,"ding"],[g(2,1)+.1,"ding"],[g(3,1),"pop"],[g(4)+.2,"boom"],[g(5)+D(5)*.45,"pop"],[g(6),"boom"],[g(7)+.5,"pop"],[g(7)+1.5,"pop"],[g(7,1),"boom"],[g(8)+D(8)*.4,"pop"],[g(10)+.1,"tic"],[g(10)+.35,"tic"],[g(13)+.1,"boom"],[g(13)+.45,"ding"],[g(14)+.2,"ding"],[g(15)+.2,"pop"],[g(16)+.4,"pop"],[g(17)+.4,"ding"],[g(17)+.9,"pop"]],open('p08/efectos.json','w'))
