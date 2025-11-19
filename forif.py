#penggabungan antara for dengan IF

#menentukan bilangan genap dan ganjil


    
# contoh kasus
#menampilkan keterangan genap atau ganjil pada bilangan yang di input
#2 genap
#5 ganjil
#6 genap
#9 ganjil
'''
jumlahData = int(input('Input Jumlah Banyaknya Data : '))
for i in range(1,jumlahData):
    bilangan = int(input(f'Input Bilangan ke -> {i}: '))
    if bilangan % 2 == 0:
        print(f'{bilangan} bilangan Genap')
    else:
        print(f'{bilangan} adalah Ganjil')
'''

#deklarasi variabel list
bilangan = []

#menentukan batas perulangan
jumlahData = int(input('Input Banyaknya Data : '))

for i in range(jumlahData):
    nilai = int(input(f'Masukkan nilai ke -> {i+1} : '))
    bilangan.append(nilai)

#menampilkan isi atau nilai dari variabel bilangan
for nilai in bilangan:
    if nilai % 2 == 0:
        print(f'{nilai} adalah bilangan Genap')
    else:
        print(f'{nilai} adalah bilangan Ganjil')

 