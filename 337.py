#from math import gcd
#N=int(input().split()[0])
#q=set()
#for p in map(int,input().split()):q^={p}
#dp={1:1}
#for p in sorted(q):
# z=dp|{}
# for l in dp:
#  c=dp[l]
#  k=l*p//gcd(l,p)
#  if k<=N:
#   v=z.get(k,0)-2*c
#   z[k]=v
#   if not v:del z[k]
# dp=z
#print((N-sum(N//z*dp[z]for z in dp))//2)

import math
N,K=map(int,input().split())
c=[0]*51
for x in input().split():c[int(x)]^=1
P=[i for i in range(51)if c[i]]
def f(i,L,s):
 if L>N:return 0
 if i==len(P):return s*(N//L)
 p=P[i]
 return -f(i+1,L,s) if L%p==0 else f(i+1,L,s)+f(i+1,L//math.gcd(L,p)*p,-2*s)
print((N-f(0,1,1))//2)