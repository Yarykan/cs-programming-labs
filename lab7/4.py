strok, stolb = map(int, input().split())

table = []
for k in range(strok):
    tablet = list(map(int, input().split()))
    table.append(tablet)
    
sum_strok = []
for i in range(strok):
    summ_stroki = 0
    for j in range(stolb):
        summ_stroki += table[i][j]
    sum_strok.append(summ_stroki)

sum_stolb = []
for j in range(stolb):         
    summ_stolbi = 0             
    for i in range(strok):     
        summ_stolbi += table[i][j]
    sum_stolb.append(summ_stolbi)

print(f"Суммы строк: {sum_strok}")
print(f"Суммы столбцов: {sum_stolb}")
