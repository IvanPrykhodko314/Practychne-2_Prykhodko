a = 'abc'
b = 'def'
c = 'ghj'

list1 = [a[i] for i in range(len(a))]
list2 = [b[i] for i in range(len(b))]
list3 = [c[i] for i in range(len(c))]

combo = [(i, j, y) for i in list1 for j in list2 for y in list3]
print(combo)