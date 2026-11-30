daftar_mapel = [
    "Matematika",
    "Bahasa Indonesia",
    "Bahasa Inggris",
    "IPA",
    "IPS"
]

while True:
    print("==========================================")
    print("   SISTEM PENGHITUNG NILAI & GRADE SISWA  ")
    print("==========================================")
    
    nama_siswa = input("Masukkan Nama Siswa           : ")
    
    hasil_mapel = []
    total_nilai_akhir = 0
    
    for mapel in daftar_mapel:
        print(f"\n--- Mata Pelajaran: {mapel} ---")
        nilai_uh = float(input("Masukkan Nilai Ulangan Harian : "))
        nilai_uts = float(input("Masukkan Nilai UTS            : "))
        nilai_uas = float(input("Masukkan Nilai UAS            : "))
        
        nilai_akhir = (0.2 * nilai_uh) + (0.3 * nilai_uts) + (0.5 * nilai_uas)
        
        if nilai_akhir >= 85:
            grade_mapel = "A"
        elif nilai_akhir >= 70:
            grade_mapel = "B"
        elif nilai_akhir >= 60:
            grade_mapel = "C"
        elif nilai_akhir >= 50:
            grade_mapel = "D"
        else:
            grade_mapel = "E"
            
        total_nilai_akhir += nilai_akhir
        hasil_mapel.append({
            "mapel": mapel,
            "nilai_akhir": nilai_akhir,
            "grade": grade_mapel
        })
        
    rata_rata_akhir = total_nilai_akhir / len(daftar_mapel)
    
    if rata_rata_akhir >= 85:
        grade_total = "A"
    elif rata_rata_akhir >= 70:
        grade_total = "B"
    elif rata_rata_akhir >= 60:
        grade_total = "C"
    elif rata_rata_akhir >= 50:
        grade_total = "D"
    else:
        grade_total = "E"
        
    if rata_rata_akhir >= 60:
        status = "Lulus"
    else:
        status = "Tidak Lulus"
        
    print("\n------------------------------------------")
    print("            HASIL AKADEMIK SISWA          ")
    print("------------------------------------------")
    print(f"Nama Siswa       : {nama_siswa}")
    print("------------------------------------------")
    for item in hasil_mapel:
        print(f"{item['mapel']:<18} : {item['nilai_akhir']:.2f} (Grade {item['grade']})")
    print("------------------------------------------")
    print(f"Rata-rata Nilai  : {rata_rata_akhir:.2f}")
    print(f"Grade Akhir      : {grade_total}")
    print(f"Status Kelulusan : {status}")
    print("------------------------------------------")
    
    ulang = input("\nApakah ingin menghitung ulang nilai? (y/n): ").strip().lower()
    print()
    if ulang != 'y':
        break

print("Program selesai. Terima kasih!")
