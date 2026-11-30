for _ in range(int(input())):
    stack=[]
    d=input().split()
    for rs in d:
        try:
            rs=int(rs)
            stack.append(rs)
        except:
            if rs=='/':
                rs='//'
                
            a=stack.pop()
            b=stack.pop()
            stack.append(eval(str(b)+rs+str(a)))
    print(stack[0])