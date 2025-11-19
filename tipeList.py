#append -> digunakan untuk memasukkan data ke dalam list

#deklarasi variabel tipe List
nama_pelanggan = []

#batasan data input
jumlahData = int(input('Input Banyaknya Data : '))

#perulangan start dari 0 - jumlahData -> 0,1,2,3,4
for i in range(jumlahData):
    nama = input('Input Nama Pelanggan : ')
    nama_pelanggan.append(nama)

#len -> digunakan untuk mengetahui jumlah index pada variabel List
jumlahIndex = len(nama_pelanggan)
print(f'Jumlah Index = {jumlahIndex}')

#menampilkan data pada variabel nama_pelanggan
print('==== LIST NAMA PELANGGAN ====')
for i,p in enumerate(nama_pelanggan):
    print(f'index ke -> {i} = {p}')