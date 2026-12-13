from glob import*
f=glob('/input/*')[0];t=open(f).read().split();o=[]
for _ in range(int(t.pop(0))):
 r,c=map(int,t[:2]);g='#'.join(t[2:2+r]);t=t[2+r:];c+=1
 d={g.index('S'):0};q=[*d]
 for p in q:
  for n in(p-1,p+1,p-c,p+c):
   if-1<n<len(g)and g[n]!='#'and n not in d:d[n]=d[p]+1;q+=n,
 o+=d.get(g.index('E'),-1),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,o)))
