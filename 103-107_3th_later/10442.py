from collections import defaultdict
import heapq
for _ in range(int(input())):
    d=[a.split(',') for a in input().split()]
    point=defaultdict(list)
    que=[(0,d[0][0])]
    for a,b,w in d:
        point[a].append((w,b))
        point[b].append((w,a))
    went=set()
    cost=0
    while que:
        myw,node=heapq.heappop(que)
        if node in went:
            continue
        went.add(node)
        cost+=myw
        for w,child in point[node]:
            if child not in went:
                heapq.heappush(que,(int(w),child))
    print(cost)