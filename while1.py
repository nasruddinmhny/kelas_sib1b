#menghitung total bayar pembelian bakso
#nama_pelanggan = ['tina','gina','mina']
#menu = ['bakso urat','bakso klereng','bakso jumbo']
#jumlah_porsi = ['2','4','7']
#total_bayar = ['30000','60000','105000']

#deklarasi variabel
nama_pelanggan = []
menu = []
jumlah_porsi = []
harga_list = []
totalBayar = []

while True:
    nama = input('Input Nama Pelanggan = ')
    nama_pelanggan.append(nama)
    
    menuMakanan = input('Input Menu : ')
    menu.append(menuMakanan)
    
    jumlah = int(input('Jumlah Porsi : '))
    jumlah_porsi.append(jumlah)
    
    #kondisi untuk menentukan harga menu
    if menuMakanan.lower() == 'bakso':
        harga = 15000
        harga_list.append(harga)
    elif menuMakanan.lower() == 'nasi goreng':
        harga = 20000
        harga_list.append(harga)
    else:
        harga = 0
        harga_list.append(harga)
    
    totbyr = jumlah * harga
    totalBayar.append(totbyr)
    
    data = input('Apakah Masih Mau input data pelanggan [y/n] : ')
    
    if data.lower() == 'n':
        break

print('Input Data pelanggan selesai.....')
print(f'==== DATA PELANGGAN ====')
for a in range (len(nama_pelanggan)):
    print(f'--- PELANGGAN {a} ---')
    print(f'Nama Pelanggan : {nama_pelanggan[a]}')
    print(f'Menu = {menu[a]}')
    print(f'Harga Menu : Rp. {harga_list[a]}')
    print(f'Jumlah Porsi : {jumlah_porsi[a]}')
    print(f'Total Bayar : {totalBayar[a]}')
'''
print(f'Nama Pelanggan = {nama_pelanggan}')
print(f'Menu = {menu}')
print(f'jumlah Porsi = {jumlah_porsi}')
print(f'Total Bayar = {totbyr}')
'''