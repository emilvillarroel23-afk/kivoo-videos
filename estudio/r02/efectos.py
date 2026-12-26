import json,re,sys
D=sys.argv[1]
L=json.loads(re.search(r'LIN=(\[.*?\]),ENV',open(D+'/tiempos.js').read()).group(1));g=lambda s,k=0:[l for l in L if l['s']==s][k]
json.dump([[0,"boom"],[g(1)['a'],"ding"],[g(3)['a']+1.6,"pop"],[g(4)['a']+.9,"pop"],[g(5)['a'],"boom"],[g(6)['a']+.6,"boom"],[g(7,1)['a'],"pop"],[g(9)['a'],"ding"],[g(10)['b']-.6,"boom"],[g(11)['a'],"pop"],[g(12)['a']+.95,"boom"],[g(12)['b']+.3,"boom"]],open(D+'/efectos.json','w'))
print(g(7)['a']+.5,g(7,1)['a']+.4,g(8)['a']+.8,g(10)['a']+.5,g(10)['b'],g(12)['a']+.9,g(12)['a']+1.2,g(12)['b'],g(12)['b']+.6,g(12)['b']+1,g(12)['b']+1.15,g(12)['b']+1.3,sep=',')
