a, s = 33, 0
while a > 0:
    s += a % 16
    a = a >> 2# it is  2, not 1
print(s % 4)