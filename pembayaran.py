
def cek_pembayaran(uang, tagihan):
    if uang < 0:
        return "Nominal pembayaran tidak valid."
    elif uang >= tagihan:
        return "Pembayaran berhasil!"
    else:
        return "Uang tidak cukup."


def hitung_kembalian(uang, tagihan):
    if uang < 0:
        return 0
    elif uang >= tagihan:
        return uang - tagihan
    else:
        return 0


if __name__ == "__main__":
    print(cek_pembayaran(60000, 54000))
    print(hitung_kembalian(60000, 54000))

    print(cek_pembayaran(54000, 54000))
    print(hitung_kembalian(54000, 54000))

    print(cek_pembayaran(50000, 54000))
    print(hitung_kembalian(50000, 54000))

    print(cek_pembayaran(-1000, 54000))
    print(hitung_kembalian(-1000, 54000))