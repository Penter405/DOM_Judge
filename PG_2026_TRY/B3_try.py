d=input()
ind=0
result=[]
stack=[]

def get_int():
    global ind
    int_char=[]
    while True:
        int_char.append(d[ind])
        d[ind]+=1
        if not('0'<=d[ind]<='9'):
            return int(''.join(int_char))
def f():
    global ind
    ind+=2
    res=[]
    while True:
        res.append(get_int())
        if d[ind]==')':
            ind+=1
            return max(res)-min(res)
        if d[ind]=='f':
            res.append(f())
        else:
            ind+=1

def process_until_end_or_stop(is_stop=False):
    global ind
    int_char=[]
    result=[]
    stack=[]
    while ind<len(d):
        result.append(get_int())
        if ind==len(d):
            break
        if d[ind]=='f':
            return result[0]
        
    return result[0]