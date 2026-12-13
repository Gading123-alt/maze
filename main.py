from os import listdir
f=listdir('/input')[0]
t=iter(open('/input/'+f).read().split())
a=''
for _ in[0]*int(next(t)):
 r=int(next(t));c=int(next(t))+1
 g='#'.join(next(t)for _ in[0]*r);n=len(g)
 s,e=map(g.index,'SE');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if 0<=y<n and g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 a+=str(d.get(e,-1))+'\n'
open('/output/'+f[:-3]+'.out','w').write(a)
