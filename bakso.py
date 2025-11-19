#inputan
pelanggan_id = input("Masukkan ID Pelanggan: ")
nama_pelanggan = input("Masukkan Nama Pelanggan: ")
menu_pesanan_makanan = input("Mau pesan apa [Bakso / mie ayam ]: ")
jumlah_porsi_makanan = int(input("Mau pesan berapa porsi: "))
menu_pesanan_minuman = input("Mau pesan apa [Es teh / Es jeruk]: ")
jumlah_porsi_minuman = int(input("Mau pesan berapa porsi: "))
#menuju ke kasir
print("\n=== List Pesanan ===")
print(f"ID Pelanggan: {pelanggan_id}")
print(f"Nama Pelanggan: {nama_pelanggan}")
print(f"Pesanan Makanan: {menu_pesanan_makanan}")
print(f"Jumlah Porsi: {jumlah_porsi_makanan}")
print(f"Pesanan Minuman: {menu_pesanan_minuman}")
print(f"Jumlah Porsi: {jumlah_porsi_minuman}")

#hitung total harga
harga_menu = float(input("input Harga Menu Makanan:Rp. "))
harga_minuman = float(input("input Harga Menu Minuman:Rp. "))

total_harga = harga_menu * jumlah_porsi_makanan + harga_minuman * jumlah_porsi_minuman
print(f"Total Harga: Rp. {total_harga}")

#hitung pajak 11%

pajak = 0.11 * total_harga

#total yang harus dibayar + pajak001
total_bayar = total_harga + pajak
print(f"Total yang harus dibayar + pajak 11%: Rp. {total_bayar}")

#melakukan transaksi
terima_uang = float(input("Masukkan Nominal Uang Diterima: Rp. "))
angsul = terima_uang - total_bayar

