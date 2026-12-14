import os
f,=os.listdir('/input')
L=open('/input/'+f).read().split();o=[];i=1
for _ in range(int(L[0])):
 R,C=map(int,L[i:i+2]);g='#'.join(L[i+2:i+2+R]);C+=1;i+=R+2
 q=[g.index('S')];d=[-1]*len(g);d[q[0]]=0;a=-1
 for x in q:
  if g[x]=='E':a=d[x];break
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(g)and g[y]!='#'and d[y]<0:d[y]=d[x]+1;q+=y,
 o+=a,
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))
