"""
kriteria untuk jadi teman
1. apakah dia orangnya baik? -> 1-20
2. apakah dia pintar? -> 1-20
3. apakah dia sudah Haji? -> 1-20
4. apakah dia punya kenderaan ? -> 1-20
5. apakah dia orang kaya? -> 1-20
"""
print("===== Ketentuan =====")
print("nilai bobot untuk setiap kriteria yang di input harus berada dalam range 1 - 20")
kriteria_1 = int(input("Apakah dia orang baik ? : "))
kriteria_2 = int(input("Apakah dia Orangnya Pintar ? : "))
kriteria_3 = int(input("Apakah Dia Sudah Haji ? : "))
kriteria_4 = int(input("Apakah Dia Punya Kenderaan ? : "))
kriteria_5 = int(input("Apakah Dia orang kaya ?: "))

total_bobot = kriteria_1 + kriteria_2 + kriteria_3 + kriteria_4 + kriteria_5

#jika bobot lebih besar dari 60 maka kita berteman selain itu maaf kita tidak bisa berteman
if total_bobot >= 60:
    print("Kita berteman...")
else:
    print("Maaf kita tidak bisa berteman....")