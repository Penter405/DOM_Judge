for _ in range(int(input())):
    d=int(input())
    res=0
    while d>0:
        res+=d&1
        d=d>>1
    print(res)