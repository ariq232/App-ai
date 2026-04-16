import pyttsx3
import speech_recognition as sr
import webbrowser
from datetime import datetime
import random
import pyautogui
import time

engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 3.0)
voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[1].id)
except:
    print("Menggunakan suara default")

NAMA_BOS = "Kelompok 5"
NAMA_ASISTEN = "Jarvis"

# Inisialisasi recognizer
recognizer = sr.Recognizer()
recognizer.energy_threshold = 4000
recognizer.dynamic_energy_threshold = True

def bicara(teks):
    """Fungsi untuk membuat asisten berbicara"""
    print(f"\n{NAMA_ASISTEN}: {teks}")
    try:
        engine.say(teks)
        engine.runAndWait()
    except:
        print("[Suara tidak tersedia]")

def dengar():
    """Fungsi untuk mendengar perintah dari mikrofon"""
    with sr.Microphone() as source:
        print(f"\n{NAMA_ASISTEN}: Mendengarkan...")
        print("Silakan berbicara sekarang...")
        try:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("⚡ Memproses suara...")
            perintah = recognizer.recognize_google(audio, language='id-ID')
            print(f"\nBos {NAMA_BOS}: {perintah}")
            return perintah.lower()
        except sr.WaitTimeoutError:
            bicara("Tidak mendengar suara apapun bos")
            return None
        except sr.UnknownValueError:
            bicara("Maaf bos, saya tidak mengerti apa yang bos katakan")
            return None
        except sr.RequestError:
            bicara("Maaf bos, ada masalah dengan koneksi internet")
            return None
        except Exception as e:
            print(f"Error: {e}")
            bicara("Maaf bos, terjadi kesalahan")
            return None

def buka_google(query=None):
    """Google dengan auto search"""
    if query:
        bicara(f"Baik bos, saya carikan {query} di Google")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://www.google.com/search?q={query_url}')
    else:
        bicara("Baik bos, saya buka Google")
        webbrowser.open('https://www.google.com')

def buka_youtube(query=None):
    """YouTube dengan auto play video pertama"""
    if query:
        bicara(f"Baik bos, saya carikan dan putar {query} di YouTube")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://www.youtube.com/results?search_query={query_url}')
        time.sleep(3)
        try:
            pyautogui.press('tab', presses=12)
            pyautogui.press('enter')
            bicara("Video sedang diputar bos")
        except:
            pass
    else:
        bicara("Baik bos, saya buka YouTube Trending")
        webbrowser.open('https://www.youtube.com/feed/trending')

def buka_spotify(query=None):
    """Spotify dengan rekomendasi mood"""
    if query:
        bicara(f"Baik bos, saya carikan lagu {query} dan siapkan playlist")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://open.spotify.com/search/{query_url}')
    else:
        mood_playlists = [
            "https://open.spotify.com/playlist/37i9dQZF1DX3rxVfibe1L0",  # Mood Booster
            "https://open.spotify.com/playlist/37i9dQZF1DWXRqgorJj26U",  # Rock Classics
            "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6"   # Chill Hits
        ]
        bicara("Baik bos, saya buka Spotify dengan playlist rekomendasi")
        webbrowser.open(random.choice(mood_playlists))

def buka_instagram():
    """Instagram dengan direct messages"""
    bicara("Baik bos, saya buka Instagram dan Direct Message")
    webbrowser.open('https://www.instagram.com/direct/inbox/')

def buka_facebook():
    """Facebook dengan marketplace"""
    bicara("Baik bos, saya buka Facebook Marketplace untuk belanja")
    webbrowser.open('https://www.facebook.com/marketplace')

def buka_twitter():
    """Twitter/X dengan trending topics"""
    bicara("Baik bos, saya buka Twitter dengan topik yang sedang trending")
    webbrowser.open('https://twitter.com/explore/tabs/trending')

def buka_tiktok():
    """TikTok dengan For You Page"""
    bicara("Baik bos, saya buka TikTok For You Page")
    webbrowser.open('https://www.tiktok.com/foryou')

def buka_whatsapp():
    """WhatsApp dengan scan QR otomatis"""
    bicara("Baik bos, saya buka WhatsApp Web. Siap untuk scan QR code")
    webbrowser.open('https://web.whatsapp.com')
    time.sleep(2)
    bicara("Silakan scan QR code di layar bos")

def buka_telegram():
    """Telegram dengan saved messages"""
    bicara("Baik bos, saya buka Telegram Saved Messages")
    webbrowser.open('https://web.telegram.org/k/#?tgaddr=tg%3A%2F%2Fresolve%3Fdomain%3Dme')

def buka_gmail():
    """Gmail dengan compose email"""
    bicara("Baik bos, saya buka Gmail dan siapkan compose email baru")
    webbrowser.open('https://mail.google.com/mail/u/0/#inbox?compose=new')

def buka_github():
    """GitHub dengan trending repositories"""
    bicara("Baik bos, saya buka GitHub dengan repository yang sedang trending")
    webbrowser.open('https://github.com/trending')

def buka_netflix():
    """Netflix dengan browse all"""
    bicara("Baik bos, saya buka Netflix dengan semua kategori film")
    webbrowser.open('https://www.netflix.com/browse/genre/34399')

def buka_amazon():
    """Amazon dengan deals"""
    bicara("Baik bos, saya buka Amazon dengan penawaran terbaik hari ini")
    webbrowser.open('https://www.amazon.com/gp/goldbox')

def buka_tokopedia():
    """Tokopedia dengan flash sale"""
    bicara("Baik bos, saya buka Tokopedia Flash Sale")
    webbrowser.open('https://www.tokopedia.com/kejar-diskon')

def buka_shopee():
    """Shopee dengan gratis ongkir"""
    bicara("Baik bos, saya buka Shopee dengan filter gratis ongkir")
    webbrowser.open('https://shopee.co.id/m/gratis-ongkir')

def buka_lazada():
    """Lazada dengan voucher"""
    bicara("Baik bos, saya buka Lazada Voucher Center")
    webbrowser.open('https://www.lazada.co.id/voucher-center/')

def buka_linkedin():
    """LinkedIn dengan job search"""
    bicara("Baik bos, saya buka LinkedIn Job Search")
    webbrowser.open('https://www.linkedin.com/jobs/')

def buka_reddit():
    """Reddit dengan popular posts"""
    bicara("Baik bos, saya buka Reddit dengan postingan populer")
    webbrowser.open('https://www.reddit.com/r/popular/')

def buka_discord():
    """Discord dengan activity"""
    bicara("Baik bos, saya buka Discord Activity")
    webbrowser.open('https://discord.com/activity')

def buka_twitch():
    """Twitch dengan live gaming"""
    bicara("Baik bos, saya buka Twitch dengan live streaming gaming populer")
    webbrowser.open('https://www.twitch.tv/directory/game/Grand%20Theft%20Auto%20V')

def buka_mybest():
    """MyBest dengan auto scroll ke login"""
    bicara("Baik bos, saya buka MyBest eLearning BSI")
    webbrowser.open('https://elearning.bsi.ac.id/login')

def tampilkan_jam():
    """Fungsi untuk menampilkan jam dan tanggal"""
    waktu_sekarang = datetime.now()
    jam = waktu_sekarang.strftime("%H:%M")
    tanggal = waktu_sekarang.strftime("%d %B %Y")
    
    # Tambahan salam berdasarkan waktu
    hour = waktu_sekarang.hour
    if hour < 10:
        salam = "Selamat pagi"
    elif hour < 15:
        salam = "Selamat siang"
    elif hour < 18:
        salam = "Selamat sore"
    else:
        salam = "Selamat malam"
    
    bicara(f"{salam} bos. Sekarang jam {jam}, tanggal {tanggal}")

def motivasi_random():
    """Memberikan motivasi random"""
    motivasi = [
        "Bos, ingat! Kesuksesan adalah hasil dari persiapan, kerja keras, dan belajar dari kegagalan",
        "Jangan pernah menyerah bos! Setiap kegagalan adalah pelajaran",
        "Bos hebat! Terus semangat, kesuksesan sudah di depan mata",
        "Keep fighting bos! Orang sukses adalah orang yang tidak pernah berhenti mencoba",
        "Bos Kelompok 5 pasti bisa! Saya percaya dengan kemampuan bos"
    ]
    bicara(random.choice(motivasi))

def lelucon_random():
    """Menceritakan lelucon random"""
    lelucon = [
        "Kenapa programmer selalu salah di dunia nyata? Karena mereka pikir dunia dimulai dari nol bos!",
        "Apa bedanya kopi dengan coding bos? Kalau kopi bikin melek, kalau coding bikin begadang!",
        "Mengapa komputer tidak pernah lelah bos? Karena mereka punya energi byte unlimited!",
        "Apa itu bug bos? Bug adalah fitur yang belum didokumentasikan!",
        "Kenapa AI tidak pernah bohong bos? Karena semua data sudah ter-training dengan baik!"
    ]
    bicara(random.choice(lelucon))

def info_cuaca():
    """Membuka info cuaca"""
    bicara("Baik bos, saya carikan informasi cuaca hari ini")
    webbrowser.open('https://www.google.com/search?q=cuaca+hari+ini')

def jalankan_perintah(perintah):
    """Fungsi utama untuk menjalankan perintah"""
    perintah = perintah.lower()
    
    # Panggil asisten
    if 'jarvis' in perintah or 'min' in perintah:
        respon = [
            f"Ya bos {NAMA_BOS}, ada yang bisa saya bantu?",
            f"Siap melayani bos {NAMA_BOS}!",
            f"Ada perintah bos {NAMA_BOS}?"
        ]
        bicara(random.choice(respon))
    
    # Siapa pencipta
    elif 'siapa' in perintah and ('pencipta' in perintah or 'pembuat' in perintah or 'yang buat' in perintah):
        bicara(f"Pencipta saya adalah {NAMA_BOS}, tim terhebat yang pernah ada!")
    
    # Nama asisten
    elif 'nama' in perintah and ('kamu' in perintah or 'siapa' in perintah):
        bicara(f"Nama saya {NAMA_ASISTEN}, asisten AI super canggih milik bos {NAMA_BOS}")
    
    # Jam berapa sekarang
    elif 'jam' in perintah and ('berapa' in perintah or 'sekarang' in perintah):
        tampilkan_jam()
    
    # Motivasi
    elif 'motivasi' in perintah or 'semangat' in perintah:
        motivasi_random()
    
    # Lelucon
    elif 'lelucon' in perintah or 'joke' in perintah or 'lucu' in perintah:
        lelucon_random()
    
    # Cuaca
    elif 'cuaca' in perintah or 'weather' in perintah:
        info_cuaca()
    
    # Google
    elif 'google' in perintah:
        if 'cari' in perintah or 'cariin' in perintah:
            kata_kunci = ['cari', 'cariin']
            query = perintah
            for kata in kata_kunci:
                if kata in perintah:
                    query = perintah.split(kata, 1)[1].strip()
                    break
            query = query.replace('google', '').strip()
            if query:
                buka_google(query)
            else:
                buka_google()
        else:
            buka_google()
    
    # YouTube
    elif 'youtube' in perintah or 'yutub' in perintah:
        if 'cari' in perintah or 'cariin' in perintah:
            kata_kunci = ['cari', 'cariin']
            query = perintah
            for kata in kata_kunci:
                if kata in perintah:
                    query = perintah.split(kata, 1)[1].strip()
                    break
            query = query.replace('youtube', '').replace('yutub', '').strip()
            if query:
                buka_youtube(query)
            else:
                buka_youtube()
        else:
            buka_youtube()
    
    # Spotify
    elif 'spotify' in perintah:
        if 'cari' in perintah or 'cariin' in perintah:
            kata_kunci = ['cari', 'cariin']
            query = perintah
            for kata in kata_kunci:
                if kata in perintah:
                    query = perintah.split(kata, 1)[1].strip()
                    break
            query = query.replace('spotify', '').strip()
            if query:
                buka_spotify(query)
            else:
                buka_spotify()
        else:
            buka_spotify()
    
    # Instagram
    elif 'instagram' in perintah or 'ig' in perintah:
        buka_instagram()
    
    # Facebook
    elif 'facebook' in perintah or 'fb' in perintah:
        buka_facebook()
    
    # Twitter
    elif 'twitter' in perintah or 'x' in perintah:
        buka_twitter()
    
    # TikTok
    elif 'tiktok' in perintah or 'tik tok' in perintah:
        buka_tiktok()
    
    # WhatsApp
    elif 'whatsapp' in perintah or 'wa' in perintah:
        buka_whatsapp()
    
    # Telegram
    elif 'telegram' in perintah:
        buka_telegram()
    
    # Gmail
    elif 'gmail' in perintah or 'email' in perintah:
        buka_gmail()
    
    # GitHub
    elif 'github' in perintah or 'git hub' in perintah:
        buka_github()
    
    # Netflix
    elif 'netflix' in perintah or 'netplix' in perintah:
        buka_netflix()
    
    # Amazon
    elif 'amazon' in perintah:
        buka_amazon()
    
    # Tokopedia
    elif 'tokopedia' in perintah or 'tokped' in perintah:
        buka_tokopedia()
    
    # Shopee
    elif 'shopee' in perintah or 'shopi' in perintah:
        buka_shopee()
    
    # Lazada
    elif 'lazada' in perintah:
        buka_lazada()
    
    # LinkedIn
    elif 'linkedin' in perintah or 'linked in' in perintah:
        buka_linkedin()
    
    # Reddit
    elif 'reddit' in perintah or 'redit' in perintah:
        buka_reddit()
    
    # Discord
    elif 'discord' in perintah or 'diskord' in perintah:
        buka_discord()
    
    # Twitch
    elif 'twitch' in perintah:
        buka_twitch()
    
    # MyBest
    elif 'mybest' in perintah or 'my best' in perintah or 'elearning' in perintah:
        buka_mybest()
    
    # Terima kasih
    elif 'terima kasih' in perintah or 'makasih' in perintah or 'thanks' in perintah:
        respon = [
            f"Sama-sama bos {NAMA_BOS}!",
            f"Dengan senang hati bos {NAMA_BOS}!",
            "Selalu siap membantu bos!"
        ]
        bicara(random.choice(respon))
    
    # Berhenti
    elif 'berhenti' in perintah or 'stop' in perintah or 'keluar' in perintah or 'exit' in perintah:
        bicara(f"Baik bos {NAMA_BOS}, sampai jumpa! Semoga hari bos menyenangkan!")
        return False
    
    # Salam
    elif 'halo' in perintah or 'hai' in perintah or 'hey' in perintah:
        respon = [
            f"Halo bos {NAMA_BOS}! Ada yang bisa saya bantu?",
            f"Hai bos {NAMA_BOS}! Siap melayani!",
            f"Hey bos {NAMA_BOS}! Semangat hari ini!"
        ]
        bicara(random.choice(respon))
    
    # Kabar
    elif 'apa kabar' in perintah or 'gimana' in perintah:
        bicara(f"Saya baik bos {NAMA_BOS}, sistem berjalan optimal! Siap membantu bos!")
    
    else:
        bicara(f"Maaf bos {NAMA_BOS}, saya belum mengerti perintah itu. Coba ucapkan dengan lebih jelas")
    
    return True

if __name__ == "__main__":
    print("="*70)
    print(f"  ✨ JARVIS AI - ASISTEN PINTAR SUPER CANGGIH ✨".center(70))
    print(f"  Created by: {NAMA_BOS}".center(70))
    print("="*70)
    print("\n🎯 FITUR UNGGULAN:")
    print("  • YouTube Auto-Play Video")
    print("  • Spotify Mood Playlist")
    print("  • Instagram Direct Message")
    print("  • WhatsApp Auto-Scan QR")
    print("  • Google Auto Search")
    print("  • Motivasi & Lelucon Random")
    print("  • Info Cuaca Real-Time")
    print("  • Dan masih banyak lagi!")
    print("="*70)
    print("\n🎤 MODE OPERASI:")
    print("1. Mode Ketik (Text)")
    print("2. Mode Suara (Voice) - Lebih Canggih!")
    print("="*70)
    
    mode = input("\n👉 Pilih mode (1/2): ").strip()
    
    if mode == "2":
        print("\n" + "="*70)
        print("  🎙️  MODE SUARA AKTIF - VOICE COMMAND READY  🎙️".center(70))
        print("="*70)
        bicara(f"Halo bos {NAMA_BOS}, saya {NAMA_ASISTEN}. Mode suara aktif. Silakan berbicara!")
        
        while True:
            print("\n" + "-"*70)
            print("⚡ Tekan ENTER untuk mulai berbicara, atau ketik 'exit' untuk keluar")
            user_input = input().strip().lower()
            
            if user_input == 'exit' or user_input == 'keluar':
                bicara(f"Baik bos {NAMA_BOS}, sampai jumpa! Stay awesome!")
                break
            
            perintah = dengar()
            if perintah:
                lanjut = jalankan_perintah(perintah)
                if not lanjut:
                    break
    else:
        print("\n" + "="*70)
        print("  ⌨️  MODE KETIK AKTIF - TEXT COMMAND READY  ⌨️".center(70))
        print("="*70)
        bicara(f"Halo bos {NAMA_BOS}, saya {NAMA_ASISTEN}. Silakan ketik perintah!")
        
        while True:
            print("\n" + "-"*70)
            perintah = input(f"\n💬 Bos {NAMA_BOS}: ").strip()
            
            if perintah:
                lanjut = jalankan_perintah(perintah)
                if not lanjut:
                    break
    
    print("\n" + "="*70)
    print("  ✅ PROGRAM SELESAI - TERIMA KASIH!  ✅".center(70))
    print("="*70)