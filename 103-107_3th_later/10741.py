def dfs(node):
    global res
    if node>=len(d) or d[node]==None:
        return 0
    l=dfs(node*2+1)
    r=dfs(node*2+2)
    if (l+r)>res:
        res=(l+r)
    return max(l,r)+1


for _ in range(int(input())):
    d=eval(input().replace('null','None'))
    res=0
    dfs(0)
    print(res)
'''
5
[6,5,7]
[1,2,3,4,5]
[1,2,3,4,6,null,7]
[1,2,3,4,5,6,7,8,9,10]
[1,2,3,4,5,6,7,8,null,null,null,null,null,null,15] 
'''