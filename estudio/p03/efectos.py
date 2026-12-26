import json,re
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open('p03/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
a=g(9)['a']-.08;D=g(10)['a']-.08-a;c=[a+D*.45+(D-.35-D*.45)*(n/13.99) for n in range(1,14)]
json.dump([[0,"pop"],[g(1)['a'],"pop"],[g(4)['a'],"pop"],[g(5,1)['a']+.3,"boom"],[g(6)['a']+(g(7)['a']-g(6)['a'])*.62,"tic"],[g(7)['a']+.2,"ding"],[g(8)['a']+(g(8)['b']-g(8)['a'])*.55,"ding"]]+[[q,"ding"] for q in c]+[[g(10)['b']+.12,"pop"]],open('p03/efectos.json','w'))
