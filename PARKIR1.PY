import cv2
from datetime import datetime

# ================= SETUP YOLO =================
try:
    from ultralytics import YOLO
    yolo_ok = True
except:
    print("YOLO tidak tersedia, gunakan mode manual")
    yolo_ok = False

# ================= DATABASE =================
KAP_MOBIL, KAP_MOTOR = 30, 20  # Kapasitas parkir per lantai
lantai = {
    1: {"mobil": [], "motor": []},
    2: {"mobil": [], "motor": []},
    3: {"mobil": [], "motor": []}
}
pendapatan = 0

# ================= FUNGSI UMUM =================
def slot_kosong(l, jenis):
    """Menghitung slot kosong yang tersedia"""
    kapasitas = KAP_MOBIL if jenis == "mobil" else KAP_MOTOR
    terisi = len(lantai[l][jenis])
    return kapasitas - terisi

def cari_plat(plat):
    """Mencari kendaraan berdasarkan plat nomor"""
    for l in lantai:
        for j in ("mobil", "motor"):
            for k in lantai[l][j]:
                if k["plat"] == plat:
                    return l, j, k
    return None, None, None

def simpan_foto(foto, plat):
    """Menyimpan foto kendaraan"""
    if foto is None:
        return None
    try:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        nama = f"foto_{plat}_{timestamp}.jpg"
        cv2.imwrite(nama, foto)
        return nama
    except Exception as e:
        print(f"[!] Gagal menyimpan foto: {e}")
        return None

# ================= DETEKSI KAMERA =================
def deteksi_kamera():
    """Deteksi jenis kendaraan menggunakan YOLO atau input manual"""
    if not yolo_ok:
        print("\n=== DETEKSI MANUAL ===")
        pilihan = input("1. Mobil\n2. Motor\nPilih jenis kendaraan: ")
        jenis = "mobil" if pilihan == "1" else "motor"
        return jenis, None
    
    try:
        # Gunakan YOLO untuk deteksi otomatis
        model = YOLO("yolov8n.pt")
        cam = cv2.VideoCapture(0)
        
        if not cam.isOpened():
            print("[!] Kamera tidak terdeteksi, gunakan mode manual")
            pilihan = input("1. Mobil\n2. Motor\nPilih jenis kendaraan: ")
            jenis = "mobil" if pilihan == "1" else "motor"
            return jenis, None
        
        # Mapping ID COCO dataset ke jenis kendaraan
        mapping = {
            2: "mobil",   # car
            3: "motor",   # motorcycle
            5: "mobil",   # bus
            7: "mobil"    # truck
        }
        
        jenis, foto = None, None
        
        print("\n=== DETEKSI KAMERA ===")
        print("Tekan SPASI untuk konfirmasi")
        print("Tekan Q untuk batal")
        
        while cam.isOpened():
            ok, frame = cam.read()
            if not ok:
                break
            
            # Deteksi objek dengan YOLO
            hasil = model(frame, verbose=False)
            ditemukan = None
            
            for r in hasil:
                for box in r.boxes:
                    cid = int(box.cls[0])
                    conf = float(box.conf[0])
                    
                    # Hanya deteksi kendaraan dengan confidence > 50%
                    if cid in mapping and conf > 0.5:
                        ditemukan = mapping[cid]
                        
                        # Gambar bounding box
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                        cv2.putText(frame, f"{ditemukan.upper()} ({conf:.2f})", 
                                  (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            
            # Tampilkan instruksi
            cv2.putText(frame, "SPACE=OK, Q=Batal", (10, 450), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.imshow("Deteksi Kendaraan", frame)
            
            # Handle input keyboard
            tombol = cv2.waitKey(1) & 0xFF
            if tombol == ord(' ') and ditemukan:  # Spasi untuk konfirmasi
                jenis = ditemukan
                foto = frame.copy()
                break
            elif tombol == ord('q'):  # Q untuk batal
                break
        
        cam.release()
        cv2.destroyAllWindows()
        return jenis, foto
        
    except Exception as e:
        print(f"[!] Error kamera: {e}")
        print("Gunakan mode manual")
        pilihan = input("1. Mobil\n2. Motor\nPilih jenis kendaraan: ")
        jenis = "mobil" if pilihan == "1" else "motor"
        return jenis, None

# ================= CETAK TIKET =================
def cetak_tiket(data, lantai_parkir):
    """Mencetak tiket parkir"""
    waktu = data['masuk'].strftime("%d/%m/%Y %H:%M:%S")
    print("\n" + "="*40)
    print("          TIKET PARKIR MALL")
    print("="*40)
    print(f"Tiket ID : PKR-{data['plat']}")
    print(f"Waktu    : {waktu}")
    print(f"Nama     : {data['nama']}")
    print(f"Plat     : {data['plat']}")
    print(f"Jenis    : {data['jenis'].upper()}")
    print(f"Lantai   : {lantai_parkir}")
    print(f"Tarif    : Rp {data['tarif']:,}/jam")
    print("="*40)
    print("   Simpan tiket ini untuk keluar")
    print("="*40)

# ================= STATUS REALTIME =================
def status():
    """Menampilkan status parkir real-time"""
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print("\n" + "="*50)
    print("          STATUS PARKIR REAL-TIME")
    print("="*50)
    print(f"Update: {timestamp}\n")
    
    total_kendaraan = 0
    for l in lantai:
        mobil_count = len(lantai[l]["mobil"])
        motor_count = len(lantai[l]["motor"])
        
        print(f"Lantai {l}:")
        print(f"  Mobil : {mobil_count}/{KAP_MOBIL} ({slot_kosong(l, 'mobil')} slot kosong)")
        print(f"  Motor : {motor_count}/{KAP_MOTOR} ({slot_kosong(l, 'motor')} slot kosong)")
        print()
        
        total_kendaraan += mobil_count + motor_count
    
    print(f"Total Kendaraan     : {total_kendaraan}")
    print(f"Pendapatan Hari Ini : Rp {pendapatan:,}")
    print("="*50)

# ================= KENDARAAN MASUK =================
def masuk():
    """Proses kendaraan masuk dengan waktu real-time"""
    print("\n" + "="*50)
    print("          KENDARAAN MASUK")
    print("="*50)
    
    # Deteksi jenis kendaraan
    jenis, foto = deteksi_kamera()
    if jenis is None:
        print("[X] Deteksi dibatalkan")
        return
    
    # Tentukan tarif
    tarif = 5000 if jenis == "mobil" else 3000
    print(f"\n[OK] Jenis: {jenis.upper()}")
    print(f"[Rp] Tarif: Rp {tarif:,}/jam")
    
    # Input plat nomor
    plat = input("\nPlat Nomor: ").strip().upper()
    if not plat:
        print("[X] Plat nomor tidak boleh kosong")
        return
    
    # Cek apakah plat sudah terdaftar
    l, j, k = cari_plat(plat)
    if l:
        print(f"[X] Plat nomor {plat} sudah parkir di Lantai {l}")
        return
    
    # Input nama pemilik
    nama = input("Nama Pemilik: ").strip()
    if not nama:
        print("[X] Nama tidak boleh kosong")
        return
    
    # Simpan foto kendaraan
    nama_foto = simpan_foto(foto, plat)
    
    # Tampilkan ketersediaan slot
    print("\nKetersediaan Slot:")
    for i in lantai:
        sisa = slot_kosong(i, jenis)
        status_slot = "Tersedia" if sisa > 0 else "Penuh"
        print(f"  Lantai {i}: {sisa} slot [{status_slot}]")
    
    # Pilih lantai parkir
    pilih = input("\nPilih Lantai (1/2/3): ").strip()
    if pilih not in ("1", "2", "3"):
        print("[X] Lantai tidak valid")
        return
    
    pilih = int(pilih)
    
    # Cek ketersediaan slot
    if slot_kosong(pilih, jenis) == 0:
        print(f"[X] Lantai {pilih} penuh")
        return
    
    # Simpan data kendaraan dengan waktu masuk real-time
    waktu_masuk = datetime.now()
    data = {
        "plat": plat,
        "nama": nama,
        "jenis": jenis,
        "tarif": tarif,
        "masuk": waktu_masuk,
        "foto": nama_foto
    }
    
    # Tambahkan ke database
    lantai[pilih][jenis].append(data)
    
    # Cetak tiket
    cetak_tiket(data, pilih)
    print("\n[OK] Palang terbuka, silakan masuk!")

# ================= KENDARAAN KELUAR =================
def keluar():
    """Proses kendaraan keluar dengan perhitungan biaya"""
    global pendapatan
    
    print("\n" + "="*50)
    print("          KENDARAAN KELUAR")
    print("="*50)
    
    # Input plat nomor
    plat = input("\nPlat Nomor: ").strip().upper()
    if not plat:
        print("[X] Plat nomor tidak boleh kosong")
        return
    
    # Cari kendaraan
    l, j, k = cari_plat(plat)
    if not l:
        print(f"[X] Kendaraan dengan plat {plat} tidak ditemukan")
        return
    
    # Hitung durasi parkir
    waktu_keluar = datetime.now()
    durasi = waktu_keluar - k["masuk"]
    jam = durasi.total_seconds() / 3600
    jam_penuh = int(jam) + (1 if jam % 1 > 0 else 0)  # Pembulatan ke atas
    
    # Hitung biaya
    biaya = k["tarif"] * jam_penuh
    
    # Tampilkan detail pembayaran
    print("\n" + "="*40)
    print("          DETAIL PEMBAYARAN")
    print("="*40)
    print(f"Nama     : {k['nama']}")
    print(f"Plat     : {k['plat']}")
    print(f"Jenis    : {k['jenis'].upper()}")
    print(f"Lantai   : {l}")
    print(f"Masuk    : {k['masuk'].strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Keluar   : {waktu_keluar.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Durasi   : {jam:.2f} jam -> {jam_penuh} jam (dibulatkan)")
    print(f"Tarif    : Rp {k['tarif']:,}/jam")
    print("-"*40)
    print(f"TOTAL    : Rp {biaya:,}")
    print("="*40)
    
    # Konfirmasi pembayaran
    bayar = input("\nSudah bayar? (y/n): ").strip().lower()
    if bayar != 'y':
        print("[X] Pembayaran dibatalkan")
        return
    
    # Hapus dari database
    lantai[l][j].remove(k)
    pendapatan += biaya
    
    print("\n[OK] Pembayaran berhasil!")
    print("[OK] Palang terbuka, terima kasih!")

# ================= MENU UTAMA =================
def main():
    """Program utama"""
    print("\n" + "="*50)
    print("    SISTEM PARKIR MALL - INISIALISASI")
    print("="*50)
    print(f"[OK] OpenCV versi: {cv2.__version__}")
    print(f"[OK] YOLO: {'Tersedia' if yolo_ok else 'Tidak tersedia (mode manual)'}")
    print("="*50)
    
    while True:
        print("\n" + "="*50)
        print("       SISTEM PARKIR MALL - 3 LANTAI")
        print("="*50)
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print("3. Status Parkir")
        print("4. Keluar Program")
        print("="*50)
        
        pilihan = input("Pilih menu (1-4): ").strip()
        
        if pilihan == "1":
            masuk()
        elif pilihan == "2":
            keluar()
        elif pilihan == "3":
            status()
        elif pilihan == "4":
            print("\n[OK] Terima kasih telah menggunakan sistem parkir!")
            break
        else:
            print("[X] Pilihan tidak valid, silakan pilih 1-4")

# ================= JALANKAN PROGRAM =================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Program dihentikan oleh user")
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")
        import traceback
        traceback.print_exc()