"""
base
and 
permutationed
"""
def dfs(node):
    global loop,path,went
    if loop:
        return 0
    went[node]=True
    if node in path:
        place=path.index(min(path))
        loop=path[place:]+path[:place]
    path.append(node)
    dfs(d[node])

for _ in range(int(input())):
    d=[0]+eval(input())
    sizeof=len(d)
    point=[0]*(sizeof+1)
    res=[]
    went=[False]*(sizeof)
    for ind in range(1,sizeof):
        path=[]
        loop=[]
        if went[ind]:
            continue
        if ind==d[ind]:
            res.append([ind])
            went[ind]=True
        else:
            dfs(ind)
            if loop:
                res.append(loop.copy())
    res.sort(key=lambda x:x[0])
    print(res)