from collections import defaultdict
import heapq
def dfs(node,depth=0):
    if len(point[node])==0:
        result[node]=str(depth)
        return 0
    dfs(point[node][0],depth+1)
    dfs(point[node][1],depth+1)
for _ in range(int(input())):
    d=list(map(int,input().split(',')))
    sizeof=len(d)
    que=[(big,i) for i, big in enumerate(d)]
    heapq.heapify(que)
    point=defaultdict(list)
    new=sizeof-1
    while que:
        new+=1
        aw,a=heapq.heappop(que)
        bw,b=heapq.heappop(que)
        point[new]=[b,a]
        if len(que)==0:
            root=new
            break
        heapq.heappush(que,((aw+bw),new))
    result=[0]*sizeof
    dfs(root)
    print(','.join(result))
