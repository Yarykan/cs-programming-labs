s = input().split()
c = []
for i in range(len(s)):
    if int(s[i]) > 0 and int(s[i]) % 2 != 0:
        c.append(int(s[i]) ** 2)
print(f'Квадраты: {c}')
