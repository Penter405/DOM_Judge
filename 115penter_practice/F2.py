from collections import deque
nodes, ways=list(map(int,input().split()))
point=[[] for _ in range(nodes+1)]
parent=[[] for _ in range(nodes+1)]
be=[0 for _ in range(nodes+1)]
for _ in range(ways):
    a,b=list(map(int,input().split()))
    point[a].append(b)
    parent[b].append(a)
    be[b]+=1
result=[0 for _ in range(nodes+1)]
to_do=deque()
for ind in range(1,nodes+1):
    if not be[ind]:
        to_do.append(ind)

while True:
    out=[]
    while to_do:
        node=to_do.popleft()
        if len(parent[node])==0:
            result[node]=1
        out.append(node)

    if len(out)==0:
        break
    for node in out:
        for friend in point[node]:
            be[friend]-=1
            if be[friend]==0:
                to_do.append(friend)
            result[friend]=max(result[friend],result[node]+1)
if result.count(0)!=1:
    print(-1)
else:
    print(max(result))
    print(' '.join(list(map(str,result[1:]))))
