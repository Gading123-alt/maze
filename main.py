import os
E=os.getenv;d=E('MAKEFUN_INPUT_DIR','/input');f=os.listdir(d)[0]
t=open(d+'/'+f).read().split();o='';p=1
for _ in[0]*int(t[0]):
 R,C=map(int,t[p:p+2]);W=C+1
 s='#'*W+'#'.join(t[p+2:p+R+2])+'#'*W;p+=R+2
 a={s.index('S')};e=s.index('E');n=0;v=set()
 while a and e not in a:
  n+=1;v|=a;a={j+x for j in a for x in(1,-1,W,-W)if s[j+x]!='#'}-v
 o+=str(n if e in a else-1)+'\n'
open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out','w').write(o)
