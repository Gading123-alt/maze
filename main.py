import os,glob
E=os.getenv
f=glob.glob(E('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
t=open(f).read().split();o=[];p=1
for _ in range(int(t[0])):
 R,C=map(int,t[p:p+2]);p+=2
 b=bytearray(('#'*(C+1)+'#'.join(t[p:p+R])+'#'*(C+1)).encode());p+=R
 a={b.index(83)};e=b.index(69);n=0
 while a and e not in a:
  n+=1;a={j+d for j in a for d in(1,-1,C+1,-C-1)if b[j+d]!=35}
  for j in a:b[j]=35
 o+=[str(n if e in a else-1)]
open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.split('/')[-1][:-3]+'.out','w').write('\n'.join(o))
