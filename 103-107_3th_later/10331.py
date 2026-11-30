from collections import Counter
def cheak5(d):
    d=sorted(d)
    color=[(n-1)//13 for n in d]
    point=[(n-1)%13 for n in d]
    point.sort()
    if color.count(color[0])==5:
        if point[0]==0 and (point[1:]==[1,2,3,4] or point[1:]==[9,10,11,12]):
            return 7
        good=True
        for a in range(4):
            if not(d[a]+1==d[a+1]):
                good=False
                break
        if good:
            return 7
    if point.count(point[0])==4:
        return 6
    if point.count(point[0])==3 and point[-2]==point[-1]:
        return 5

    if point[0]==0 and (point[1:]==[1,2,3,4] or point[1:]==[9,10,11,12]):
        return 4
    good=True
    for a in range(4):
        if point[a]+1!=point[a+1]:
            good=False
            break
    if good:
        return 4
    me=list(dict(Counter(point)).items())
    me.sort(key= lambda x:(-x[1],x[0]))
    if me[0][1]>=3:
        return 3
    if len(me)>=2 and me[0][1]>=2 and me[1][1]>=2:
        return 2
    if me[0][1]>=2:
        return 1
    return 0



for _ in range(int(input())):
    d=list(map(int,input().split()))
    res=0
    for a in range(6):
        res=max(res,cheak5(d[:a]+d[a+1:]))
    print(res)
