from glob import*
p,=glob('/input/*.in')
t=iter(open(p).read().split())
a=[]
for _ in range(int(next(t))):
 r,c=int(next(t)),int(next(t))
 g=''.join(next(t)for _ in range(r))
 f=v={g.index('S')};d=0
 while f and g.index('E')not in f:
  f={j for i in f for j in(i-c,i+c,i-1,i+1)if 0<=j<r*c and g[j]!='#'and abs(i//c-j//c)+abs(i%c-j%c)==1}-v
  v|=f;d+=1
 a+=[str(d if f else -1)]
open(p.replace('input','output')[:-2]+'out','w').write('\n'.join(a))
