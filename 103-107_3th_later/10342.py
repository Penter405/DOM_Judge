g=[]
for _ in range(int(input())):
    nodes,trees,target=list(map(int,input().split(',')))
    parent=[[n for n in range(nodes)] for _ in range(trees)]
    root=[None]*trees
    for _ in range(nodes):
        d,*ps=list(map(int,input().split()))
        for ind in range(trees):
            if ps[ind]==999:
                root[ind]=d
                continue
            parent[ind][d]=ps[ind]

    result=[]
    for ind in range(trees):
        depth=0
        guy=target
        while parent[ind][guy]!=guy:
            guy=parent[ind][guy]
            depth+=1
        result.append(str(depth))
    g.append(','.join(result))

print('\n'.join(g))
'''
1
7,4,6
0 999 999 999 999
1 0 2 6 3
2 1 0 4 3
3 1 2 4 5
4 3 2 6 5
5 3 4 6 0
6 1 4 0 5
'''