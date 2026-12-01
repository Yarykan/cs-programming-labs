s = input().split()
f = []
g = []
for x in s:
    f.append(int(x))
for i in range(len(s)):
    if int(s[i]) < 0:
        s[i] = 0
    g.append(int(s[i]))
print(f'Исходные остатки: {f}')
print(f'Исправленные остатки: {g}')
