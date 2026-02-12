num = int(input())
res = 1
for i in range(num+1):
    if i == 0 or i == 1:
        continue
    else:
       res = res*i
print(res)