
print("=" * 65)
print("                 NOTA PEMBELIAN BARANG")
print("=" * 65)

# Input data nota
kode_nota = input("Masukkan kode nota    : ")
nama_pembeli = input("Masukkan nama pembeli : ")

# Input barang pertama
print("\n--- Barang 1 ---")
nama1 = input("Nama barang   : ")
harga1 = float(input("Harga satuan  : "))
jumlah1 = int(input("Jumlah barang : "))
total1 = harga1 * jumlah1

# Input barang kedua
print("\n--- Barang 2 ---")
nama2 = input("Nama barang   : ")
harga2 = float(input("Harga satuan  : "))
jumlah2 = int(input("Jumlah barang : "))
total2 = harga2 * jumlah2

# Input barang ketiga
print("\n--- Barang 3 ---")
nama3 = input("Nama barang   : ")
harga3 = float(input("Harga satuan  : "))
jumlah3 = int(input("Jumlah barang : "))
total3 = harga3 * jumlah3

# Input diskon, ongkir, dan pembayaran
print("\n--- Pembayaran ---")
diskon_persen = float(input("Diskon (%)             : "))
ongkir = float(input("Ongkir (Rp)            : "))
uang_diterima = float(input("Uang yang diterima (Rp): "))

# Proses perhitungan
subtotal = total1 + total2 + total3
nominal_diskon = subtotal * diskon_persen / 100
total_bayar = subtotal - nominal_diskon + ongkir
kembalian = uang_diterima - total_bayar

# Output nota
print("\n" + "=" * 65)
print("NOTA PEMBELIAN".center(65))
print("=" * 65)

# Menggunakan sep dan end
print("Kode Nota : ", kode_nota, sep="", end="")
print("    |    Nama Pembeli : ", nama_pembeli, sep="")

print("\n" + "-" * 65)
print("{:<4} {:<22} {:>7} {:>14} {:>15}".format(
    "No.", "Nama Barang", "Jumlah", "Harga Satuan", "Total"
))
print("-" * 65)

# Tabel barang
print("{:<4} {:<22} {:>7} {:>14,.2f} {:>15,.2f}".format(
    "1.", nama1, jumlah1, harga1, total1
))
print("{:<4} {:<22} {:>7} {:>14,.2f} {:>15,.2f}".format(
    "2.", nama2, jumlah2, harga2, total2
))
print("{:<4} {:<22} {:>7} {:>14,.2f} {:>15,.2f}".format(
    "3.", nama3, jumlah3, harga3, total3
))

print("-" * 65)

# Rincian pembayaran
print("Subtotal             : Rp {:,.2f}".format(subtotal))
print("Diskon ({}%)         : Rp {:,.2f}".format(
    diskon_persen, nominal_diskon
))
print("Ongkir               : Rp {:,.2f}".format(ongkir))
print("-" * 65)
print("TOTAL BAYAR          : Rp {:,.2f}".format(total_bayar))
print("Uang Diterima        : Rp {:,.2f}".format(uang_diterima))
print("KEMBALIAN            : Rp {:,.2f}".format(kembalian))

print("=" * 65)
print("             TERIMA KASIH TELAH BERBELANJA!")
print("=" * 65)
