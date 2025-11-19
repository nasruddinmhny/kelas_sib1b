#kategori predikat
# nilai >= 80 -> A, nilai >= 70 -> B, nilai >= 60 -> C, nilai >= 50 -> D, nilai <= 49 -> E, T
nim = input('Silahkan masukkan NIM : ')
nama = input('Silahkan Masukkan Nama : ')
matakuliah = input('Silahkan masukkan nama matakuliah : ')
nilai = input('silahkan masukkan nilai ujian : ')

if nilai >= 80:
    predikat = 'A'
elif nilai >= 70:
    predikat = 'B'
elif nilai >= 60:
    predikat = 'C'
elif nilai >= 50:
    predikat = 'D'
elif nilai <= 49:
    predikat = 'E'
else:
    predikat = 'T'

print('======= KARTU UJIAN ======')
print(f'Nim : {nim}')
print(f'Nama : {nama}')
print(f'Matakuliah : {matakuliah}')
print(f'Nilai Ujian Akhir Semester : {nilai}')
print(f'Predikat : {predikat}')

