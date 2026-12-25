from math import log as l
I=1e300
def G(x):
 r=[]
 while x>0:r+=[x];x=l(x)
 return r
def F(a):
 if a[0]==1:return 1,[]
 if len(a)<2:return a[0],G(l(a[0]))
 v,u=F(a[1:]);c=l(a[0])
 z=I if not v else v*c
 x=a[0]**v if z<690 else 0
 z=min(I,z)
 if z<I:return x,G(z)
 r=[I];j=0
 while j<len(u):
  q=u[j]+l(c) if j==0 else u[j]
  if q<I:return x,r+G(q)
  r+=[I];j+=1
 return x,r
a=[(F(list(map(int,input().split()))[1:])[1],i+1)for i in range(int(input()))]
a.sort()
print(*[x[1]for x in a])