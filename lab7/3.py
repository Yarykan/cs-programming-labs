s = list(map(int, input().split()))
f = int(input())
indices = []
for i, num in enumerate(s):
    if num == f:
        indices.append(i)
print(f"Индексы: {indices}")  
