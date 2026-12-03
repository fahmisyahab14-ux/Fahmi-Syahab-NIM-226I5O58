print("NAMA : Fahmi Syahab")
print("NIM  : 22615058 ")
print("kelas B")
print("\nPROGRAM MENGHITUNG BANGUN DATAR DAN BANGUN RUANG")
pi = 3.14

print("\n1. segitiga")
alas = float(input("masukkan alas segitiga: "))
tinggi = float(input("masukkan tinggi segitiga: "))
luas_segitiga = 0.5 * alas * tinggi
print("luas segitiga =", round(luas_segitiga, 2))

print("\n2. persegi")
sisi = float(input("masukkan sisi: "))
luas_persegi = sisi ** 2
keliling_persegi = 4 * sisi
print("luas persegi =", round(luas_persegi, 2))
print("keliling_persegi =", round(keliling_persegi, 2))

print("\n3. persegi panjang")
panjang_pp = float(input("masukkan panjang: "))
lebar_pp = float(input("masukkan lebar: "))
luas_pp = panjang_pp * lebar_pp
keliling_pp = 2 * (panjang_pp + lebar_pp)
print("luas persegi panjang =", round(luas_pp, 2))
print("keliling persegi panjang =", round(panjang_pp, 2))

print("\n4. trapesium")
sisi_a = float(input("masukkan sisi sejajar atas: "))
sisi_b = float(input("masukkan sisi sejajar bawah: "))
tinggi_trapesium = float(input("masukkan tinggi trapesium: "))
luas_trapesium = 0.5 * (sisi_a + sisi_b) * tinggi_trapesium
print("luas trapesium =", round(luas_trapesium, 2))

print("\n5. kubus")
rusuk = float(input("masukkan panjang rusuk kubus: "))
v_kubus = rusuk ** 3
lp_kubus = 6 * (rusuk ** 2)
print("volume kubus =", round(v_kubus, 2))
print("luas permukaan kubus =", round(lp_kubus, 2))

print("\n6. balok")
p_balok = float(input("masukkan panjang balok: "))
l_balok = float(input("masukkan lebar balok: "))
t_balok = float(input("masukkan tinggi balok: "))
v_balok = p_balok * l_balok * t_balok
lp_balok = 2 * (p_balok * l_balok) + (p_balok * t_balok) + (l_balok * t_balok)
print("volume balok =", round(v_balok, 2))
print("luas permukaan balok =", round(lp_balok, 2))

print("\n7. tabung")
r_tabung = float(input("masukkan jari-jari tabung: "))
t_tabung = float(input("masukkan tinggi tabung: "))
v_tabung = pi * (r_tabung ** 2) * t_tabung
lp_tabung = 2 * pi * r_tabung * (r_tabung + t_tabung)
print("volume tabung =", round(v_tabung, 2))
print("luas permukaan tabung =", round(lp_tabung, 2))

print("\n8. bola/sphere")
r_bola = float(input("masukkan jari-jari bola: "))
v_bola = (4/3) * pi * (r_bola ** 3)
lp_bola = 4 * pi * (r_bola ** 2)
print("volume bola =", round(v_bola, 2))
print("luas permukaan bola =", round(lp_bola, 2))

print("\n9. kerucut")
r_kerucut = float(input("masukkan jari-jari alas kerucut: "))
t_kerucut = float(input("masukka tinggi kerucut: "))
v_kerucut = (1/3) * pi *(r_kerucut ** 2) * t_kerucut
print("volume kerucut =", round(v_kerucut, 2))

print("\n10. lingkaran")
import math
r = float(input("Masukkan jari-jari lingkaran: "))
luas = math.pi * r * r
keliling = 2 * math.pi * r
print("Luas lingkaran =", luas)
print("Keliling lingkaran =", keliling)

print("\n11. limas segiempat")
sisi = float(input("Masukkan panjang sisi alas: "))
tinggi = float(input("Masukkan tinggi limas: "))
tinggi_segitiga = float(input("Masukkan tinggi sisi tegak: "))
volume = (1/3) * sisi * sisi * tinggi
luas_permukaan = (sisi * sisi) + (4 * 0.5 * sisi * tinggi_segitiga)
print("Volume limas segiempat =", volume)
print("Luas permukaan limas segiempat =", luas_permukaan)