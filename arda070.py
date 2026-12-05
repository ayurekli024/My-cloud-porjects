e,b = input().split(" ")
e = int(e)
b = int(b)
factors = list()
x = 0 #sum of factors
n = 0 #our number
for n in range(1,10**18+1):
    if e == b*n:
        break
    elif e == (1/b)*n:
        break
print(n)
