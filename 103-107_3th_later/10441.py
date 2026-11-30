def dfs(node):
    if node==None:
        return 0
    for child in point[node]:
        dfs(child)

    path.append(str(node))
for _ in range(int(input())):
    nodes=int(input())#>=3
    d=list(map(int,input().split(',')))
    root=d[0]
    point=[[None,None] for _ in range(100)]
    for node in d[1:]:
        seeing=root

        while True:
            if seeing<node:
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