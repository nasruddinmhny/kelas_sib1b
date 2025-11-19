'''
nilai -> 1
nilai -> 3
nilai -> 5
total = 9
'''
total = 0
for i in range(5):
    nilai = int(input(f'Input Nilai ke -> {i+1} : '))
    total+=nilai
    
print('==== HASIL ==== ')
print(f'Total = {total}')