"""
(a+b)%m==(a-b)%m
% same = their diff can %m==0
a+b-a+b )%m==0
2b%m==0
"""
for _ in range(int(input())):
    amin,abig,bmin,bbig,mmin,mbig=list(map(int,input().split()))
    res=0
    for b in range(bmin,bbig+1):
        for m in range(mmin,mbig+1):
            if (b*2)%m==0:
                res+=1
    res*=abs(abig-amin+1)
    print(res)