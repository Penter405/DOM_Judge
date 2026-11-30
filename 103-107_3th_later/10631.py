for _ in range(int(input())):
    a,b=input().split('/')
    a=list(map(int,a.split('.')))
    b=list(map(int,b.split('.')))
    out=[]
    for ind in range(4):
        out.append(str(a[ind] | (b[ind]^ (2**8-1))))
    print('.'.join(out))
