#mencari nilai akhir mahasiswa untuk menentukan kelulusan matakuliah dan predikat
#prameter yang kita gunakan untuk menentukan nilai akhir (nk,nks,nt,nut,nuas)
# nk -> 20% , nks -> 15%, nt -> 20%, nut -> 20%, nuas -> 25% total = 100%

#input
nim = input('Silahkan masukkan NIM : ')
nama = input('Silahkan Masukkan Nama : ')
matakuliah = input('Silahkan masukkan nama matakuliah : ')
nilai_kehadiran = float(input('Input nilai kehadiran [1-100] :'))
nilai_kuis = float(input('Input nilai Kuis [1-100] : '))
nilai_tugas = float(input('INput nilai Tugas [1-100] : '))
nilai_uts = float(input('Input nilai Ujian Tengah Ssemester [1-100] : '))
nilai_uas = float(input('input nilai ujian akhir semester [1-100] : '))

#proses
total_nilai_kehadiran = nilai_kehadiran * 0.2
total_nilai_kuis = nilai_kuis * 0.15
total_nilai_tugas = nilai_tugas * 0.2
total_nilai_uts =   nilai_uts * 0.2
total_nilai_uas = nilai_uas * 0.25

na = total_nilai_kehadiran + total_nilai_kuis + total_nilai_tugas + total_nilai_uts + total_nilai_uas

# nilai >= 80 -> A, nilai >= 70 -> B, nilai >= 60 -> C, nilai >= 50 -> D, nilai <= 49 -> E, T
if na >= 80:
    predikat = 'A'
    keterangan = 'Sangat Memuaskan'
elif na >= 70:
    predikat ='B'
    keterangan = 'Memuaskan'
elif na >= 60:
    predikat = 'C'
    keterangan = 'Cukup'
elif na >= 50:
    predikat = 'D'
    keterangan = 'Kurang'
elif na <= 49 :
    predikat = 'E'
    keterangan = 'Sangat Kurang'
else:
    predikat ='T'
    keterangan = 'Belum Ada'
    
print('======== INFORMASI ========')
print(f'Nim : {nim}')
print(f'Nama : {nama}')
print(f'Matakuliah : {matakuliah}')
print(f'Nilai Kehadiran : {nilai_kehadiran}')
print(f'Nilai Kuis : {nilai_kuis}')
print(f'Nilai Tugas : {nilai_tugas}')
print(f'Nilai Ujian Tengah Semester : {nilai_uts}')
print(f'Nilai Ujian Akhir Semester : {nilai_uas}')
print(f'Nilai Akhir : {na}')
print(f'Predikat : {predikat}')
print(f'Keterangan : {keterangan}')