get="NONE D E F G H I J K L M N O P Q R S T U V W X Y Z A B C".split()

for _ in range(int(input())):
    d=input()
    res=[]
    meet=False
    now=0
    for guy in d:
        if guy=='1':
            if not(meet):
                now+=2
            else:
                now+=1
                res.append(str(now))
                now=0
                meet=False
        else:
            if meet:
                res.append(str(now))
                now=0
                meet=False
            else:
                meet=True
            
    print(get[int(''.join(res))])
'''
3
00100
0111100
1001101
'''