from collections import defaultdict

def dfs(node,parent=-1):
    global loop
    went.add(node)
    if loop:
        return 0
    if node in path:
        loop=path[path.index(node):]
        return 0
    path.append(node)
    for child in point[node]:
        if child!=parent:
            dfs(child,node)
    path.pop()


for _ in range(int(input())):
    d=input().split()
    point=defaultdict(list)
    root=None
    for line in d:
        a,b=line.split(',')
        a=int(a)
        root=a
        b=int(b)
        point[a].append(b)
        point[b].append(a)
    went=set()
    path=[]
    loop=[]
    is_tree=(len(d)==len(point)-1)
    dfs(root)
    if loop:
        loop.sort()
        print(', '.join(list(map(str,loop))))
    else:
        if is_tree:
            print('T')
        else:
            print('F')
'''
1, 2, 3, 4 
'''
