def dfs(node):
    if node==None:
        return 0
    for child in point[node]:
        dfs(child)
    path.append(str(node))
for _ in range(int(input())):
    ino=list(map(int,input().split(',')))
    pre=list(map(int,input().split(',')))
    lr=dict()
    for ind in range(len(ino)):
        lr[ino[ind]]=ind
    root=pre[0]
    point=dict()
    point[root]=[None,None]
    for node in pre[1:]:
        seeing=root
        point[node]=[None,None]
        while True:
            if lr[seeing]<lr[node]:
                if point[seeing][1]==None:
                    point[seeing][1]=node
                    break
                else:
                    seeing=point[seeing][1]
            else:
                if point[seeing][0]==None:
                    point[seeing][0]=node
                    break
                else:
                    seeing=point[seeing][0]
    path=[]
    dfs(root)
    print(','.join(path))