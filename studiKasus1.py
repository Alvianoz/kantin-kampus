while True:
    print("==========================================")
    print("     SISTEM PEMESANAN TIKET BIOSKOP       ")
    print("==========================================")
    
    nama_pembeli = input("Masukkan Nama Pembeli                   : ")
    jumlah_tiket = int(input("Masukkan Total Tiket yang Ingin Dibeli  : "))
    
    sisa_tiket = jumlah_tiket
    total_harga = 0
    rincian_pesanan = []

    while sisa_tiket > 0:
        print(f"\n[Sisa tiket yang perlu diatur: {sisa_tiket} tiket]")
        tiket_hari = int(input("Masukkan jumlah tiket untuk hari ini    : "))
        
        if tiket_hari <= 0:
            print("[!] Jumlah tiket harus lebih dari 0!")
            continue
        if tiket_hari > sisa_tiket:
            print(f"[!] Jumlah tiket melebihi sisa tiket ({sisa_tiket})! Silakan masukkan ulang.")
            continue

        hari_input = input("Masukkan Hari Pemesanan (Senin-Minggu)  : ").strip().lower()

        if hari_input in ["senin", "selasa", "rabu", "kamis"]:
            harga_satuan = 35000
        elif hari_input == "jumat":
            harga_satuan = 40000
        elif hari_input in ["sabtu", "minggu"]:
            harga_satuan = 50000
        else:
            print("\n[!] Nama hari tidak valid! Tarif diset default ke Senin (Rp35.000).")
            hari_input = "senin (default)"
            harga_satuan = 35000

        subtotal = harga_satuan * tiket_hari
        total_harga += subtotal
        sisa_tiket -= tiket_hari

        rincian_pesanan.append({
            "hari": hari_input.capitalize(),
            "jumlah": tiket_hari,
            "harga_satuan": harga_satuan,
            "subtotal": subtotal
        })

    print("\n------------------------------------------")
    print("             DETAIL PEMESANAN             ")
    print("------------------------------------------")
    print(f"Nama Pembeli      : {nama_pembeli}")
    print(f"Total Tiket       : {jumlah_tiket}")
    print("------------------------------------------")
    for idx, item in enumerate(rincian_pesanan, start=1):
        print(f"{idx}. Hari {item['hari']} ({item['jumlah']} tiket x Rp{item['harga_satuan']:,.2f}) = Rp{item['subtotal']:,.2f}")
    print("------------------------------------------")
    print(f"Total Harga       : Rp{total_harga:,.2f}")
    print("------------------------------------------")

    ulang = input("\nApakah ingin membuat pesanan baru? (y/n): ").strip().lower()
    print()
    if ulang != 'y':
        break

print("Terima kasih telah menggunakan layanan pemesanan tiket kami!")
