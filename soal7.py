print("==MENU MINUMAN==")
print("1.ES TEH")
print("2.ES JERUK")
print("3.KOPI")
print("4.SUSU")

menu = int(input("masukan menu pilihan: "))

match menu:
 case 1:
   print("1.ES TEH")
   print("Harga Rp.5000")
 case 2: 
   print("2.ES JERUK")
   print("Harga Rp.7000")
 case 3:
   print("3.KOPI")
   print("Harga Rp.8000")
 case 4:
   print("4.SUSU")
   print("Harga Rp.6000")
 case _:
   print("Menu Tidak Tersedia")