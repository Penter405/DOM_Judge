d=[1,2]
want=[]
for _ in range(int(input())):
    want.append(int(input()))
n=max(want)
while True:
    now=d[-1]+d[-2]
    if now>n:
        break
    d.append(now)
for i in want:
    res=[]
    target=i
    for ind in range(len(d)-1,-1,-1):
        if d[ind]<=target:
            target-=d[ind]
            res.append('1')
        else:
            if res:
                res.append('0')
    print("{}={}".format(i,''.join(res)))