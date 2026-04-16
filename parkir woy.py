"""
SISTEM PARKIR MALL OTOMATIS
Dibuat oleh: Mahasiswa Teknik Informatika
Fitur: Deteksi Kendaraan + Tiket Parkir + Real-Time
"""

import cv2
import time
from datetime import datetime

# Cek library
try:
    from ultralytics import YOLO
    yolo_tersedia = True
except:
    yolo_tersedia = False
    print("PERINGATAN: YOLO tidak terinstall, deteksi manual")

# DATA PARKIR
data_lantai_1 = {"mobil": [], "motor": []}
data_lantai_2 = {"mobil": [], "motor": []}
data_lantai_3 = {"mobil": [], "motor": []}
total_pendapatan = 0

KAPASITAS_MOBIL = 30
KAPASITAS_MOTOR = 20

# ==================== FUNGSI DETEKSI KENDARAAN ====================
def deteksi_kendaraan_kamera():
    """Deteksi jenis kendaraan dengan kamera"""
    
    if not yolo_tersedia:
        print("\nDETEKSI MANUAL")
        print("1. Mobil")
        print("2. Motor")
        pilih = input("Pilih jenis (1/2): ").strip()
        return "mobil" if pilih == "1" else "motor"
    
    print("\nMENYALAKAN KAMERA...")
    print("Arahkan kamera ke kendaraan")
    print("Tekan SPACE untuk capture, Q untuk batal")
    
    model_yolo = YOLO('yolov8n.pt')
    kamera = cv2.VideoCapture(0)
    
    mapping_kendaraan = {2: "mobil", 3: "motor", 5: "mobil", 7: "mobil"}
    jenis_terdeteksi = None
    foto_kendaraan = None
    
    while kamera.isOpened():
        sukses, frame = kamera.read()
        if not sukses:
            break
        
        hasil_deteksi = model_yolo(frame, verbose=False)
        kendaraan_ditemukan = None
        
        for hasil in hasil_deteksi:
            for box in hasil.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                
                if class_id in mapping_kendaraan and confidence > 0.5:
                    kendaraan_ditemukan = mapping_kendaraan[class_id]
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(frame, kendaraan_ditemukan.upper(), (x1, y1-10),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        status = "TERDETEKSI: " + kendaraan_ditemukan.upper() if kendaraan_ditemukan else "Mencari kendaraan..."
        warna = (0, 255, 0) if kendaraan_ditemukan else (0, 0, 255)
        cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, warna, 2)
        cv2.putText(frame, "SPACE = OK | Q = Batal", (10, 460),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        cv2.imshow('DETEKSI KENDARAAN - Sistem Parkir Mall', frame)
        tombol = cv2.waitKey(1) & 0xFF
        
        if tombol == ord(' ') and kendaraan_ditemukan:
            jenis_terdeteksi = kendaraan_ditemukan
            foto_kendaraan = frame.copy()
            print(f"\nBERHASIL: {jenis_terdeteksi.upper()} terdeteksi")
            break
        elif tombol == ord('q'):
            print("\nDibatalkan")
            break
    
    kamera.release()
    cv2.destroyAllWindows()
    
    return jenis_terdeteksi, foto_kendaraan

# ==================== FUNGSI SIMPAN FOTO ====================
def simpan_foto_kendaraan(foto, nama_plat):
    """Simpan foto kendaraan"""
    if foto is not None:
        nama_file = f"kendaraan_{nama_plat}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        cv2.imwrite(nama_file, foto)
        return nama_file
    return None

# ==================== FUNGSI CETAK TIKET ====================
def cetak_tiket_parkir(data_kendaraan, nomor_lantai):
    """Cetak tiket parkir untuk pelanggan"""
    
    waktu_sekarang = datetime.now()
    waktu_masuk = waktu_sekarang.strftime("%d/%m/%Y %H:%M:%S")
    nomor_tiket = f"PKR-{data_kendaraan['plat']}-{waktu_sekarang.strftime('%H%M%S')}"
    
    print("\n" + "="*50)
    print("           TIKET PARKIR MALL")
    print("="*50)
    print(f"Nomor Tiket  : {nomor_tiket}")
    print(f"Waktu Masuk  : {waktu_masuk}")
    print(f"Nama         : {data_kendaraan['nama']}")
    print(f"Plat Nomor   : {data_kendaraan['plat']}")
    print(f"Jenis        : {data_kendaraan['jenis'].upper()}")
    print(f"Lantai       : {nomor_lantai}")
    print(f"Durasi       : {data_kendaraan['durasi']} jam")
    print(f"Tarif/jam    : Rp {data_kendaraan['tarif']:,}")
    print(f"Total Bayar  : Rp {data_kendaraan['biaya']:,}")
    print("="*50)
    print("   SIMPAN TIKET INI UNTUK KELUAR")
    print("   Tunjukkan saat pembayaran")
    print("="*50)
    
    return nomor_tiket

# ==================== FUNGSI CEK SLOT ====================
def hitung_slot_kosong(data_lantai, jenis_kendaraan):
    """Menghitung slot kosong di lantai"""
    jumlah_terisi = len(data_lantai[jenis_kendaraan])
    
    if jenis_kendaraan == "mobil":
        return KAPASITAS_MOBIL - jumlah_terisi
    else:
        return KAPASITAS_MOTOR - jumlah_terisi

# ==================== FUNGSI CARI KENDARAAN ====================
def cari_plat_kendaraan(plat_nomor):
    """Mencari kendaraan berdasarkan plat nomor"""
    
    # Cek lantai 1
    for kendaraan in data_lantai_1["mobil"]:
        if kendaraan["plat"] == plat_nomor:
            return 1, "mobil", kendaraan
    for kendaraan in data_lantai_1["motor"]:
        if kendaraan["plat"] == plat_nomor:
            return 1, "motor", kendaraan
    
    # Cek lantai 2
    for kendaraan in data_lantai_2["mobil"]:
        if kendaraan["plat"] == plat_nomor:
            return 2, "mobil", kendaraan
    for kendaraan in data_lantai_2["motor"]:
        if kendaraan["plat"] == plat_nomor:
            return 2, "motor", kendaraan
    
    # Cek lantai 3
    for kendaraan in data_lantai_3["mobil"]:
        if kendaraan["plat"] == plat_nomor:
            return 3, "mobil", kendaraan
    for kendaraan in data_lantai_3["motor"]:
        if kendaraan["plat"] == plat_nomor:
            return 3, "motor", kendaraan
    
    return None, None, None

# ==================== FUNGSI TAMPILKAN STATUS REAL-TIME ====================
def tampilkan_status_realtime():
    """Menampilkan status parkir real-time"""
    
    waktu_sekarang = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    print("\n" + "="*50)
    print("     STATUS PARKIR MALL - REAL TIME")
    print(f"     Update: {waktu_sekarang}")
    print("="*50)
    
    # Lantai 1
    mobil_l1 = len(data_lantai_1["mobil"])
    motor_l1 = len(data_lantai_1["motor"])
    kosong_mobil_l1 = KAPASITAS_MOBIL - mobil_l1
    kosong_motor_l1 = KAPASITAS_MOTOR - motor_l1
    
    print("\nLANTAI 1")
    print(f"  Mobil: {mobil_l1}/{KAPASITAS_MOBIL} terisi, {kosong_mobil_l1} kosong")
    print(f"  Motor: {motor_l1}/{KAPASITAS_MOTOR} terisi, {kosong_motor_l1} kosong")
    
    # Lantai 2
    mobil_l2 = len(data_lantai_2["mobil"])
    motor_l2 = len(data_lantai_2["motor"])
    kosong_mobil_l2 = KAPASITAS_MOBIL - mobil_l2
    kosong_motor_l2 = KAPASITAS_MOTOR - motor_l2
    
    print("\nLANTAI 2")
    print(f"  Mobil: {mobil_l2}/{KAPASITAS_MOBIL} terisi, {kosong_mobil_l2} kosong")
    print(f"  Motor: {motor_l2}/{KAPASITAS_MOTOR} terisi, {kosong_motor_l2} kosong")
    
    # Lantai 3
    mobil_l3 = len(data_lantai_3["mobil"])
    motor_l3 = len(data_lantai_3["motor"])
    kosong_mobil_l3 = KAPASITAS_MOBIL - mobil_l3
    kosong_motor_l3 = KAPASITAS_MOTOR - motor_l3
    
    print("\nLANTAI 3")
    print(f"  Mobil: {mobil_l3}/{KAPASITAS_MOBIL} terisi, {kosong_mobil_l3} kosong")
    print(f"  Motor: {motor_l3}/{KAPASITAS_MOTOR} terisi, {kosong_motor_l3} kosong")
    
    # Total
    total_kendaraan = mobil_l1 + mobil_l2 + mobil_l3 + motor_l1 + motor_l2 + motor_l3
    
    print("\n" + "="*50)
    print(f"Total Kendaraan Parkir: {total_kendaraan}")
    print(f"Pendapatan Hari Ini: Rp {total_pendapatan:,}")
    print("="*50)

# ==================== FUNGSI KENDARAAN MASUK ====================
def proses_kendaraan_masuk():
    """Proses kendaraan masuk parkir"""
    global total_pendapatan
    
    print("\n" + "="*50)
    print("       KENDARAAN MASUK - GATE IN")
    print("="*50)
    
    # Deteksi kendaraan dengan kamera
    hasil_deteksi = deteksi_kendaraan_kamera()
    
    if hasil_deteksi is None:
        print("Deteksi dibatalkan")
        return
    
    if isinstance(hasil_deteksi, tuple):
        jenis_kendaraan, foto_kendaraan = hasil_deteksi
    else:
        jenis_kendaraan = hasil_deteksi
        foto_kendaraan = None
    
    if jenis_kendaraan is None:
        print("Deteksi gagal")
        return
    
    # Tentukan tarif
    if jenis_kendaraan == "mobil":
        tarif_perjam = 5000
    else:
        tarif_perjam = 3000
    
    print(f"\nJenis Kendaraan: {jenis_kendaraan.upper()}")
    print(f"Tarif: Rp {tarif_perjam:,} per jam")
    
    # Input data pelanggan
    nomor_plat = input("\nMasukkan Plat Nomor: ").strip().upper()
    
    # Cek apakah sudah parkir
    lantai_cek, jenis_cek, data_cek = cari_plat_kendaraan(nomor_plat)
    if lantai_cek is not None:
        print(f"DITOLAK: Plat {nomor_plat} sudah parkir di Lantai {lantai_cek}")
        return
    
    nama_pelanggan = input("Masukkan Nama: ").strip()
    
    # Simpan foto
    if foto_kendaraan is not None:
        nama_file_foto = simpan_foto_kendaraan(foto_kendaraan, nomor_plat)
        print(f"\nFoto kendaraan disimpan: {nama_file_foto}")
    
    # Tampilkan status lantai real-time
    print(f"\nSTATUS LANTAI PARKIR ({jenis_kendaraan.upper()}):")
    
    slot_l1 = hitung_slot_kosong(data_lantai_1, jenis_kendaraan)
    slot_l2 = hitung_slot_kosong(data_lantai_2, jenis_kendaraan)
    slot_l3 = hitung_slot_kosong(data_lantai_3, jenis_kendaraan)
    
    print(f"Lantai 1: {slot_l1} slot tersedia")
    print(f"Lantai 2: {slot_l2} slot tersedia")
    print(f"Lantai 3: {slot_l3} slot tersedia")
    
    # Pilih lantai
    nomor_lantai_pilihan = input("\nPilih Lantai (1/2/3): ").strip()
    
    if nomor_lantai_pilihan == "1":
        lantai_dipilih = data_lantai_1
        nomor_lantai = 1
    elif nomor_lantai_pilihan == "2":
        lantai_dipilih = data_lantai_2
        nomor_lantai = 2
    elif nomor_lantai_pilihan == "3":
        lantai_dipilih = data_lantai_3
        nomor_lantai = 3
    else:
        print("DITOLAK: Pilihan lantai tidak valid")
        return
    
    # Cek slot tersedia
    if hitung_slot_kosong(lantai_dipilih, jenis_kendaraan) == 0:
        print(f"DITOLAK: Lantai {nomor_lantai} penuh untuk {jenis_kendaraan}")
        return
    
    # Input durasi
    durasi_jam = int(input("\nDurasi Parkir (jam): "))
    
    if durasi_jam <= 0:
        print("DITOLAK: Durasi minimal 1 jam")
        return
    
    # Hitung total biaya
    total_biaya = tarif_perjam * durasi_jam
    
    # Buat data kendaraan
    data_kendaraan_baru = {
        "plat": nomor_plat,
        "nama": nama_pelanggan,
        "jenis": jenis_kendaraan,
        "durasi": durasi_jam,
        "tarif": tarif_perjam,
        "biaya": total_biaya,
        "waktu_masuk": datetime.now(),
        "nomor_tiket": None
    }
    
    # Cetak tiket dan simpan nomor tiket
    nomor_tiket_baru = cetak_tiket_parkir(data_kendaraan_baru, nomor_lantai)
    data_kendaraan_baru["nomor_tiket"] = nomor_tiket_baru
    
    # Simpan ke database lantai
    lantai_dipilih[jenis_kendaraan].append(data_kendaraan_baru)
    
    print("\nPALANG TERBUKA - Silakan masuk")
    print("Selamat berbelanja di mall kami")

# ==================== FUNGSI KENDARAAN KELUAR ====================
def proses_kendaraan_keluar():
    """Proses kendaraan keluar parkir"""
    global total_pendapatan
    
    print("\n" + "="*50)
    print("       KENDARAAN KELUAR - GATE OUT")
    print("="*50)
    
    # Input plat nomor atau scan tiket
    nomor_plat = input("\nMasukkan Plat Nomor: ").strip().upper()
    
    # Cari kendaraan
    nomor_lantai, jenis_kendaraan, data_kendaraan = cari_plat_kendaraan(nomor_plat)
    
    if nomor_lantai is None:
        print(f"DITOLAK: Plat {nomor_plat} tidak ditemukan")
        return
    
    # Hitung waktu parkir sebenarnya
    waktu_sekarang = datetime.now()
    waktu_masuk = data_kendaraan['waktu_masuk']
    durasi_parkir = waktu_sekarang - waktu_masuk
    
    # Hitung jam parkir (dibulatkan ke atas)
    jam_parkir = int(durasi_parkir.total_seconds() / 3600)
    if durasi_parkir.total_seconds() % 3600 > 0:
        jam_parkir += 1
    
    # Hitung biaya real berdasarkan waktu sebenarnya
    biaya_real = data_kendaraan['tarif'] * jam_parkir
    
    # Tampilkan info kendaraan dengan waktu masuk dari tiket
    waktu_masuk_str = waktu_masuk.strftime("%d/%m/%Y %H:%M:%S")
    waktu_keluar_str = waktu_sekarang.strftime("%d/%m/%Y %H:%M:%S")
    
    print("\n" + "="*50)
    print("         INFORMASI TIKET PARKIR")
    print("="*50)
    print(f"Nomor Tiket  : {data_kendaraan['nomor_tiket']}")
    print(f"Nama         : {data_kendaraan['nama']}")
    print(f"Plat Nomor   : {data_kendaraan['plat']}")
    print(f"Jenis        : {data_kendaraan['jenis'].upper()}")
    print(f"Lantai       : {nomor_lantai}")
    print("="*50)
    print(f"Waktu Masuk  : {waktu_masuk_str}")
    print(f"Waktu Keluar : {waktu_keluar_str}")
    print(f"Durasi Parkir: {jam_parkir} jam")
    print(f"Tarif/jam    : Rp {data_kendaraan['tarif']:,}")
    print("="*50)
    print(f"Total Bayar  : Rp {biaya_real:,}")
    print("="*50)
    
    # Proses pembayaran
    jumlah_bayar = int(input("\nJumlah Bayar: Rp "))
    
    if jumlah_bayar < biaya_real:
        print(f"DITOLAK: Uang kurang, minimal Rp {biaya_real:,}")
        return
    
    uang_kembalian = jumlah_bayar - biaya_real
    
    # Hapus dari database
    if nomor_lantai == 1:
        lantai_dipilih = data_lantai_1
    elif nomor_lantai == 2:
        lantai_dipilih = data_lantai_2
    else:
        lantai_dipilih = data_lantai_3
    
    lantai_dipilih[jenis_kendaraan].remove(data_kendaraan)
    total_pendapatan += biaya_real
    
    # Cetak struk pembayaran
    print("\n" + "="*50)
    print("         STRUK PEMBAYARAN")
    print("="*50)
    print(f"Nomor Tiket  : {data_kendaraan['nomor_tiket']}")
    print(f"Waktu Masuk  : {waktu_masuk_str}")
    print(f"Waktu Keluar : {waktu_keluar_str}")
    print(f"Durasi       : {jam_parkir} jam")
    print("="*50)
    print(f"Total Biaya  : Rp {biaya_real:,}")
    print(f"Jumlah Bayar : Rp {jumlah_bayar:,}")
    print(f"Kembalian    : Rp {uang_kembalian:,}")
    print("="*50)
    print("   Terima kasih telah parkir di mall kami")
    print("         Hati-hati di jalan")
    print("="*50)
    
    print("\nPALANG TERBUKA - Silakan keluar")

# ==================== MENU UTAMA ====================
def menu_sistem_parkir():
    """Menu utama sistem parkir"""
    
    while True:
        print("\n" + "="*50)
        print("        SISTEM PARKIR MALL OTOMATIS")
        print("   Dikembangkan oleh Mahasiswa Teknik Informatika")
        print("="*50)
        print("1. Kendaraan Masuk (Gate In)")
        print("2. Kendaraan Keluar (Gate Out)")
        print("3. Lihat Status Parkir Real-Time")
        print("4. Keluar Program")
        print("="*50)
        
        pilihan_menu = input("Pilih Menu (1-4): ").strip()
        
        if pilihan_menu == "1":
            proses_kendaraan_masuk()
        elif pilihan_menu == "2":
            proses_kendaraan_keluar()
        elif pilihan_menu == "3":
            tampilkan_status_realtime()
        elif pilihan_menu == "4":
            print("\nTerima kasih telah menggunakan sistem parkir")
            print("Program ditutup")
            break
        else:
            print("DITOLAK: Pilihan menu tidak valid")

# ==================== JALANKAN PROGRAM ====================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("  SELAMAT DATANG DI SISTEM PARKIR MALL")
    print("="*50)
    print("Sistem parkir otomatis dengan teknologi:")
    print("- Deteksi kendaraan otomatis")
    print("- Tiket parkir digital")
    print("- Monitoring real-time")
    print("="*50)
    
    menu_sistem_parkir()