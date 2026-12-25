n,m=map(int,input().split())
f=lambda y:y//k//2*k+y//k%2*y%k
print(sum((k:=1<<i)*((b:=f(m+1))*n+b+f(n+1)*(m+1-2*b))for i in range(30)))

