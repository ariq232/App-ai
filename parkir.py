# DATA PARKIR (Tempat nyimpen semua data)
lantai_1 = {"mobil": [], "motor": []}
lantai_2 = {"mobil": [], "motor": []}
lantai_3 = {"mobil": [], "motor": []}
pendapatan = 0

KAPASITAS_MOBIL = 30
KAPASITAS_MOTOR = 20

# ==================== FUNGSI CEK SLOT ====================
def cek_slot_tersedia(lantai, jenis):
    """Cek berapa slot kosong"""
    if jenis == "mobil":
        terisi = len(lantai["mobil"])
        return KAPASITAS_MOBIL - terisi
    else:
        terisi = len(lantai["motor"])
        return KAPASITAS_MOTOR - terisi

# ==================== FUNGSI CARI KENDARAAN ====================
def cari_kendaraan(plat):
    """Cari kendaraan di semua lantai"""
    if plat in lantai_1["mobil"] or plat in lantai_1["motor"]:
        return 1
    elif plat in lantai_2["mobil"] or plat in lantai_2["motor"]:
        return 2
    elif plat in lantai_3["mobil"] or plat in lantai_3["motor"]:
        return 3
    else:
        return None

# ==================== FUNGSI TAMPILKAN STATUS ====================
def tampilkan_status_lantai():
    """Tampilkan info semua lantai"""
    print("\n" + "="*50)
    print("STATUS PARKIR MALL")
    print("="*50)
    
    # Lantai 1
    print(f"\n LANTAI 1")
    print(f"  Mobil: {len(lantai_1['mobil'])}/{KAPASITAS_MOBIL} terisi | {cek_slot_tersedia(lantai_1, 'mobil')} kosong")
    print(f"  Motor: {len(lantai_1['motor'])}/{KAPASITAS_MOTOR} terisi | {cek_slot_tersedia(lantai_1, 'motor')} kosong")
    
    # Lantai 2
    print(f"\n LANTAI 2")
    print(f"  Mobil: {len(lantai_2['mobil'])}/{KAPASITAS_MOBIL} terisi | {cek_slot_tersedia(lantai_2, 'mobil')} kosong")
    print(f"  Motor: {len(lantai_2['motor'])}/{KAPASITAS_MOTOR} terisi | {cek_slot_tersedia(lantai_2, 'motor')} kosong")
    
    # Lantai 3
    print(f"\n LANTAI 3")
    print(f"  Mobil: {len(lantai_3['mobil'])}/{KAPASITAS_MOBIL} terisi | {cek_slot_tersedia(lantai_3, 'mobil')} kosong")
    print(f"  Motor: {len(lantai_3['motor'])}/{KAPASITAS_MOTOR} terisi | {cek_slot_tersedia(lantai_3, 'motor')} kosong")
    
    # Total
    total_mobil = len(lantai_1['mobil']) + len(lantai_2['mobil']) + len(lantai_3['mobil'])
    total_motor = len(lantai_1['motor']) + len(lantai_2['motor']) + len(lantai_3['motor'])
    
    print(f"\n TOTAL: {total_mobil + total_motor} kendaraan parkir")
    print(f" Pendapatan: Rp {pendapatan:,}")

# ==================== FUNGSI MASUK PARKIR ====================
def masuk_parkir():
    """Kendaraan masuk parkir"""
    global pendapatan
    
    print("\n" + "="*50)
    print(" KENDARAAN MASUK")
    print("="*50)
    
    # 1. Pilih jenis kendaraan
    print("\nPilih jenis kendaraan:")
    print("1. Mobil (Rp 5.000/jam)")
    print("2. Motor (Rp 3.000/jam)")
    
    pilih_jenis = input("Pilih (1/2): ").strip()
    
    if pilih_jenis == "1":
        jenis = "mobil"
        tarif = 5000
    elif pilih_jenis == "2":
        jenis = "motor"
        tarif = 3000
    else:
        print("Pilihan salah!")
        return
    
    # 2. Input data
    plat = input("\n Plat Nomor: ").strip().upper()
    
    # Cek apakah sudah parkir
    if cari_kendaraan(plat):
        print(f" Plat {plat} sudah parkir!")
        return
    
    nama = input(" Nama: ").strip()
    
    # 3. Tampilkan status lantai
    print(f"\n STATUS LANTAI ({jenis.upper()}):")
    print(f"Lantai 1: {cek_slot_tersedia(lantai_1, jenis)} slot tersedia")
    print(f"Lantai 2: {cek_slot_tersedia(lantai_2, jenis)} slot tersedia")
    print(f"Lantai 3: {cek_slot_tersedia(lantai_3, jenis)} slot tersedia")
    
    # 4. Pilih lantai
    pilih_lantai = input("\n🏢 Pilih lantai (1/2/3): ").strip()
    
    if pilih_lantai == "1":
        lantai_pilihan = lantai_1
        nomor_lantai = 1
    elif pilih_lantai == "2":
        lantai_pilihan = lantai_2
        nomor_lantai = 2
    elif pilih_lantai == "3":
        lantai_pilihan = lantai_3
        nomor_lantai = 3
    else:
        print(" Pilihan lantai salah!")
        return
    
    # Cek apakah masih ada slot
    if cek_slot_tersedia(lantai_pilihan, jenis) == 0:
        print(f" Lantai {nomor_lantai} PENUH!")
        return
    
    # 5. Input durasi
    durasi = int(input("\n Durasi parkir (jam): "))
    
    if durasi <= 0:
        print(" Durasi minimal 1 jam!")
        return
    
    # 6. Hitung biaya
    total_biaya = tarif * durasi
    
    # 7. Simpan data kendaraan
    data_kendaraan = {
        "plat": plat,
        "nama": nama,
        "durasi": durasi,
        "biaya": total_biaya
    }
    
    lantai_pilihan[jenis].append(data_kendaraan)
    
    # 8. Tampilkan info parkir
    print("\n BERHASIL PARKIR!")
    print(f" Nama   : {nama}")
    print(f" Plat   : {plat}")
    print(f" Jenis  : {jenis.upper()}")
    print(f"Lantai : {nomor_lantai}")
    print(f" Durasi : {durasi} jam")
    print(f"Biaya  : Rp {total_biaya:,}")
    print("\n🚧 PALANG TERBUKA - Silakan masuk!")

# ==================== FUNGSI KELUAR PARKIR ====================
def keluar_parkir():
    """Kendaraan keluar parkir"""
    global pendapatan
    
    print("\n" + "="*50)
    print(" KENDARAAN KELUAR")
    print("="*50)
    
    # 1. Input plat nomor
    plat = input("\n Plat Nomor: ").strip().upper()
    
    # 2. Cari kendaraan
    nomor_lantai = cari_kendaraan(plat)
    
    if nomor_lantai is None:
        print(f" Plat {plat} tidak ditemukan!")
        return
    
    # 3. Ambil data lantai
    if nomor_lantai == 1:
        lantai_pilihan = lantai_1
    elif nomor_lantai == 2:
        lantai_pilihan = lantai_2
    else:
        lantai_pilihan = lantai_3
    
    # 4. Cari di mobil atau motor
    kendaraan = None
    jenis = None
    
    for k in lantai_pilihan["mobil"]:
        if k["plat"] == plat:
            kendaraan = k
            jenis = "mobil"
            break
    
    if kendaraan is None:
        for k in lantai_pilihan["motor"]:
            if k["plat"] == plat:
                kendaraan = k
                jenis = "motor"
                break
    
    # 5. Tampilkan info
    print(f"\n Nama   : {kendaraan['nama']}")
    print(f" Plat   : {kendaraan['plat']}")
    print(f" Jenis  : {jenis.upper()}")
    print(f" Lantai : {nomor_lantai}")
    print(f" Total  : Rp {kendaraan['biaya']:,}")
    
    # 6. Pembayaran
    bayar = int(input("\n Bayar: Rp "))
    
    if bayar < kendaraan['biaya']:
        print(f" Uang kurang! Minimal Rp {kendaraan['biaya']:,}")
        return
    
    kembalian = bayar - kendaraan['biaya']
    
    # 7. Hapus kendaraan dari parkir
    lantai_pilihan[jenis].remove(kendaraan)
    pendapatan += kendaraan['biaya']
    
    # 8. Tampilkan struk
    print("\n PEMBAYARAN BERHASIL")
    print(f" Total     : Rp {kendaraan['biaya']:,}")
    print(f" Dibayar   : Rp {bayar:,}")
    print(f" Kembalian : Rp {kembalian:,}")
    print("\n PALANG TERBUKA - Hati-hati di jalan!")

# ==================== MENU UTAMA ====================
def menu_utama():
    """Menu utama sistem parkir"""
    while True:
        print("\n" + "="*50)
        print("  SISTEM PARKIR MALL")
        print("="*50)
        print("1.  Kendaraan Masuk")
        print("2.  Kendaraan Keluar")
        print("3.  Lihat Status Parkir")
        print("4.  Keluar Program")
        print("="*50)
        
        pilihan = input("Pilih menu (1-4): ").strip()
        
        if pilihan == "1":
            masuk_parkir()
        elif pilihan == "2":
            keluar_parkir()
        elif pilihan == "3":
            tampilkan_status_lantai()
        elif pilihan == "4":
            print("\n Terima kasih! Program selesai.")
            break
        else:
            print(" Pilihan tidak valid!")
        
        input("\n⏎ Tekan ENTER untuk lanjut...")

# ==================== JALANKAN PROGRAM ====================
if __name__ == "__main__":
    print("\n SELAMAT DATANG DI SISTEM PARKIR MALL")
    menu_utama()