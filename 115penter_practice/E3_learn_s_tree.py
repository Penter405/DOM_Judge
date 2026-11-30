import sys
sys.setrecursionlimit(10**6)
class tree():
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None
nodes,ways=list(map(int,input().split()))
d=list(map(int,input().split()))
way=[]
for _ in range(ways):
    a,b=sorted(list(map(int,input().split())))
    way.append((a-1,b-1))

def init(left,right):#[a,b]
    if left==right:
        return tree(d[left])
    mid=(left+right)//2
    left=init(left,mid)
    right=init(mid+1,right)
    
    me=tree(max(left.value,right.value))
    me.left=left
    me.right=right
    return me
root=init(0,nodes-1)

def dfs(node=root,left=0,right=nodes-1):
    global rright,rleft,target
    if left>rright or right<rleft:
        return 0
    if rleft<=left and right<=rright:
        target=max(target,node.value)
        return 0

    mid=(left+right)//2
    if rright<=mid:
        dfs(node.left,left,mid)
    if mid+1<=rleft:
        dfs(node.right,mid+1,right)
    return 0

for a,b in way:
    rleft,rright=a,b
    target=float('-inf')
    dfs()
    print(target)