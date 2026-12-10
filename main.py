from bisect import*
from glob import*
g=glob('/input/*.in')[0]
d=map(int,open(g).read().split())
o=[]
for _ in range(next(d)):
 n=next(d);s=[]
 for _ in range(n):
  x=next(d);j=bisect_left(s,x);s[j:j+1]=[x]
 o.append(len(s))
print(*o,sep='\n',file=open('/output/'+g[7:-3]+'.out','w'))
