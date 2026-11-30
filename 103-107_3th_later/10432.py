for _ in range(int(input())):
    y,n,n,x=list(map(int,input().split(',')))
    a=[]
    b=[]
    ab=[]
    for _ in range(y):
        a.append(list(map(int,input().split())))
    for _ in range(n):
        b.append(list(map(int,input().split())))
    for _ in range(y):
        ab.append(list(map(int,input().split())))
    b=list(zip(*b))
    bad=0#1,2 : a,b
    did=False
    for my in range(y):
        if did:
            break
        for mx in range(x):
            if 9999 in a[my]:
                now=0
                friend=0
                mat=ab[my][mx]
                point=0
                for ind in range(n):
                    if a[my][ind]==9999:
                        friend=b[mx][ind]
                        point=ind
                    else:
                        now+=a[my][ind]*b[mx][ind]
                if friend==0:
                    continue
                print((mat-now)//friend)
                did=True
                break
            if 9999 in b[mx]:
                now=0
                friend=0
                mat=ab[my][mx]
                point=0
                for ind in range(n):
                    if b[mx][ind]==9999:
                        friend=a[my][ind]
                        point=ind
                    else:
                        now+=a[my][ind]*b[mx][ind]
                if friend==0:
                    continue
                print((mat-now)//friend)
                did=True
                break

