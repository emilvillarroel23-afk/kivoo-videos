import json,re,sys
D=sys.argv[1]
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open(D+'/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
json.dump([[0,"boom"],[g(0,1)['b']-.25,"boom"],[g(1,1)['b'],"boom"],[g(2)['a'],"pop"],[g(2)['b'],"boom"],[g(3)['a'],"tic"],[g(3,1)['a'],"tic"],[g(3,1)['a']+.7,"tic"],[g(3,1)['a']+1.4,"tic"],[g(4,1)['a']-.05,"boom"],[g(5,1)['a'],"ding"],[g(6)['a'],"pop"],[g(6,1)['a'],"boom"],[g(6,2)['b']-.3,"boom"],[g(7,1)['a'],"pop"],[g(8)['a'],"boom"],[g(8,1)['a'],"ding"],[g(8,1)['b']+.4,"boom"]],open(D+'/efectos.json','w'))
