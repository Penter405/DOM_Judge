def dfs(ind):
    if ind>=len(d):
        return 0
    dfs(ind*2+1)
    path.append(d[ind])
    dfs(ind*2+2)
for _ in range(int(input())):
    d=list(map(int,input().split(',')))
    good=True
    for ind in range(len(d)):
        if ind*2+1<len(d):
            if not(d[ind]<d[ind*2+1]):
                good=False
                break
        if ind*2+2<len(d):
            if not(d[ind]<d[ind*2+2]):
                good=False
                break
    if good:
        print('H')
        continue
    good=True
    for ind in range(len(d)):
        if ind*2+1<len(d):
            if not (d[ind]>d[ind*2+1]):
                good=False
                break
        if ind*2+2<len(d):
            if not(d[ind]>d[ind*2+2]):
                good=False
                break
    if good:
        print('H')
        continue
    path=[]
    dfs(0)
    if path==sorted(path):
        print('B')
        continue
    print('F')
    