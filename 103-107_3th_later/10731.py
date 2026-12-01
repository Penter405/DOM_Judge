"""
log10 a**b
log 10 10**2
b* log 10 a

"""
import math
from decimal import Decimal,ROUND_UP
for _ in range(int(input())):
    a,b=list(map(int,input().split(',')))
    print(int(b*math.log10(a))+1)
