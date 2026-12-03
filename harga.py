def nama_menu(kode):
    if kode == 1:
        return "Nasi Goreng"
    elif kode == 2:
        return "Mie Ayam"
    elif kode == 3:
        return "Es Teh"
    elif kode == 4:
        return "Es Jeruk"
    elif kode == 5:
        return "Bakso"
    else:
        return "Tidak ada" 
def harga_menu(kode):
    if kode == 1:
        return 15000
    elif kode == 2:
        return 12000
    elif kode == 3:
        return 5000
    elif kode == 4:
        return 6000
    elif kode == 5:
        return 14000
    else:
     return 0

def tampilkan_daftar_menu():
    print("=== KASIR KANTIN KAMPUS ===")
    print("1.", nama_menu(1), "- Rp", harga_menu(1))
    print("2.", nama_menu(2), "-Rp", harga_menu(2))
    print("3.", nama_menu(3), "-Rp", harga_menu(3))
    print("4.", nama_menu(4), "-Rp", harga_menu(4))
    print("5.", nama_menu(5), "-Rp", harga_menu(5))

if __name__ == "__main__":
    print(nama_menu(1), harga_menu(1))
    print(nama_menu(4), harga_menu(4))
    print(nama_menu(5), harga_menu(5))
    print(nama_menu(9), harga_menu(9))