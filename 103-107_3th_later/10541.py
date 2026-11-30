for _ in range(int(input())):
    a=input()
    b=input()
    memo=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for y in range(1,len(a)+1):
        for x in range(1,len(b)+1):
            t=0
            if a[y-1]==b[x-1]:
                t=1
            memo[y][x]=max(memo[y-1][x-1]+t,memo[y-1][x],memo[y][x-1])
    print(memo[-1][-1])
"""
2
ACCGATGCAGCGCTC
CCGATGA
abcdghxy
aedfhrz
2
13567
24680
ab12
Abc1
"""