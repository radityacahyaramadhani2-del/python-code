print("===TENTUKAN KATEGORI UJIAN===")
print("TEORI")
print("PRAKTIK")

kategori = int(input("masukan kategori anda: "))

match kategori:
 case 1:
   print("TEORI")
 case 2:
   print("PRAKTIK")
 case 3:
   print("KATEGORI UJIAN TIDAK VALID")

nilai = int(input("masukan nilai anda: "))

if nilai >= 75:
    print("Selamat Anda Lulus")
else:
    print("Maaf Anda Belum Lulus")