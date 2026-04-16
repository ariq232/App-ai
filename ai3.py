import pyttsx3
import webbrowser
from datetime import datetime


engine = pyttsx3.init()
engine.setProperty('rate', 150) 
engine.setProperty('volume', 3.0)


voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[0].id)
except:
    print("Menggunakan suara default")

NAMA_BOS = "Kelompok 5"
NAMA_ASISTEN = "Jarvis"

def bicara(teks):
    """Fungsi untuk membuat asisten berbicara"""
    print(f"\n{NAMA_ASISTEN}: {teks}")
    try:
        engine.say(teks)
        engine.runAndWait()
    except:
        print("[Suara tidak tersedia]")

def buka_google(query=None):
    """Fungsi untuk membuka Google atau melakukan pencarian"""
    if query:
        bicara(f"Baik bos, tunggu sebentar. Saya carikan {query} di Google")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://www.google.com/search?q={query_url}')
    else:
        bicara("Baik bos, tunggu sebentar. Saya buka Google")
        webbrowser.open('https://www.google.com')

def buka_youtube(query=None):
    """Fungsi untuk membuka YouTube atau mencari video"""
    if query:
        bicara(f"Baik bos, tunggu sebentar. Saya carikan {query} di YouTube")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://www.youtube.com/results?search_query={query_url}')
    else:
        bicara("Baik bos, tunggu sebentar. Saya buka YouTube")
        webbrowser.open('https://www.youtube.com')

def buka_spotify(query=None):
    """Fungsi untuk membuka Spotify atau mencari lagu"""
    if query:
        bicara(f"Baik bos, tunggu sebentar. Saya carikan lagu {query}")
        query_url = query.replace(' ', '+')
        webbrowser.open(f'https://open.spotify.com/search/{query_url}')
    else:
        bicara("Baik bos, tunggu sebentar. Saya buka Spotify")
        webbrowser.open('https://open.spotify.com')

def buka_instagram():
    """Fungsi untuk membuka Instagram"""
    bicara("Baik bos, tunggu sebentar. Saya buka Instagram")
    webbrowser.open('https://www.instagram.com')

def buka_facebook():
    """Fungsi untuk membuka Facebook"""
    bicara("Baik bos, tunggu sebentar. Saya buka Facebook")
    webbrowser.open('https://www.facebook.com')

def buka_twitter():
    """Fungsi untuk membuka Twitter"""
    bicara("Baik bos, tunggu sebentar. Saya buka Twitter")
    webbrowser.open('https://www.twitter.com')

def buka_tiktok():
    """Fungsi untuk membuka TikTok"""
    bicara("Baik bos, tunggu sebentar. Saya buka TikTok")
    webbrowser.open('https://www.tiktok.com')

def buka_whatsapp():
    """Fungsi untuk membuka WhatsApp Web"""
    bicara("Baik bos, tunggu sebentar. Saya buka WhatsApp Web")
    webbrowser.open('https://web.whatsapp.com')

def buka_telegram():
    """Fungsi untuk membuka Telegram Web"""
    bicara("Baik bos, tunggu sebentar. Saya buka Telegram")
    webbrowser.open('https://web.telegram.org')

def buka_gmail():
    """Fungsi untuk membuka Gmail"""
    bicara("Baik bos, tunggu sebentar. Saya buka Gmail")
    webbrowser.open('https://mail.google.com')

def buka_github():
    """Fungsi untuk membuka GitHub"""
    bicara("Baik bos, tunggu sebentar. Saya buka GitHub")
    webbrowser.open('https://www.github.com')

def buka_netflix():
    """Fungsi untuk membuka Netflix"""
    bicara("Baik bos, tunggu sebentar. Saya buka Netflix")
    webbrowser.open('https://www.netflix.com')

def buka_amazon():
    """Fungsi untuk membuka Amazon"""
    bicara("Baik bos, tunggu sebentar. Saya buka Amazon")
    webbrowser.open('https://www.amazon.com')

def buka_tokopedia():
    """Fungsi untuk membuka Tokopedia"""
    bicara("Baik bos, tunggu sebentar. Saya buka Tokopedia")
    webbrowser.open('https://www.tokopedia.com')

def buka_shopee():
    """Fungsi untuk membuka Shopee"""
    bicara("Baik bos, tunggu sebentar. Saya buka Shopee")
    webbrowser.open('https://www.shopee.co.id')

def buka_lazada():
    """Fungsi untuk membuka Lazada"""
    bicara("Baik bos, tunggu sebentar. Saya buka Lazada")
    webbrowser.open('https://www.lazada.co.id')

def buka_linkedin():
    """Fungsi untuk membuka LinkedIn"""
    bicara("Baik bos, tunggu sebentar. Saya buka LinkedIn")
    webbrowser.open('https://www.linkedin.com')

def buka_reddit():
    """Fungsi untuk membuka Reddit"""
    bicara("Baik bos, tunggu sebentar. Saya buka Reddit")
    webbrowser.open('https://www.reddit.com')

def buka_discord():
    """Fungsi untuk membuka Discord"""
    bicara("Baik bos, tunggu sebentar. Saya buka Discord")
    webbrowser.open('https://discord.com/app')

def buka_twitch():
    """Fungsi untuk membuka Twitch"""
    bicara("Baik bos, tunggu sebentar. Saya buka Twitch")
    webbrowser.open('https://www.twitch.tv')

def buka_mybest():
    """Fungsi untuk membuka eLearning BSI"""
    bicara("Baik bos, tunggu sebentar. Saya buka MyBest eLearning BSI")
    webbrowser.open('https://elearning.bsi.ac.id/login')



def tampilkan_jam():
    """Fungsi untuk menampilkan jam dan tanggal"""
    waktu_sekarang = datetime.now()#Ambil waktu sekarang
    jam = waktu_sekarang.strftime("%H:%M")#buat jam = waktu sekarang
    tanggal = waktu_sekarang.strftime("%d %B %Y") #amsbil waktu sekarang dan tanggal
    bicara(f"Sekarang jam {jam}, tanggal {tanggal} bos")

def jalankan_perintah(perintah):
    """Fungsi utama untuk menjalankan perintah"""
    perintah = perintah.lower()
    
    # Panggil asisten
    if 'jarvis' in perintah or 'min' in perintah:
        bicara(f"Ya bos {NAMA_BOS}, ada yang bisa saya bantu?")
    
    # Siapa pencipta
    elif 'siapa' in perintah and ('pencipta' in perintah or 'pembuat' in perintah or 'yang buat' in perintah):
        bicara(f"Pencipta saya adalah {NAMA_BOS}")
    
    # Nama asisten
    elif 'nama' in perintah and ('kamu' in perintah or 'siapa' in perintah):
        bicara(f"Nama saya {NAMA_ASISTEN}, asisten pribadi bos {NAMA_BOS}")
    
    # Jam berapa sekarang
    elif 'jam' in perintah and ('berapa' in perintah or 'sekarang' in perintah):
        tampilkan_jam() 
    
    # Google - cari otomatis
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
    
    # Spotify - cari otomatis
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
    
#    buka lazada
    elif 'lazada' in perintah:
        buka_lazada()
    
#   buka linkedin
    elif 'linkedin' in perintah or 'linked in' in perintah:
        buka_linkedin()
    
# buka raddit
    elif 'reddit' in perintah or 'redit' in perintah:
        buka_reddit()
    
# buka discord
    elif 'discord' in perintah or 'diskord' in perintah:
        buka_discord()
    
#    buka twich
    elif 'twitch' in perintah:
        buka_twitch()
    
#   buka mybest elearning bsi
    elif 'mybest' in perintah or 'my best' in perintah or 'elearning' in perintah:
        buka_mybest()
    
# mengucapkan sama sama bos saat user bilang terimakasih atau makasih
    elif 'terima kasih' in perintah or 'makasih' in perintah:
        bicara(f"Sama-sama bos {NAMA_BOS}!")
    
# mengucapkan baik bos dan bakal berhentiin program saat kita perintah berhenti atau stop
    elif 'berhenti' in perintah or 'stop' in perintah or 'keluar' in perintah or 'exit' in perintah:
        bicara(f"Baik bos {NAMA_BOS}, sampai jumpa!")
        return False  
    
    # saat user perintah halo atau hai ai akan menjawab halo bos nama ada yang bisa saya bantu
    elif 'halo' in perintah or 'hai' in perintah or 'hey' in perintah:
        bicara(f"Halo bos {NAMA_BOS}! Ada yang bisa saya bantu?")
    
    # saat user nanya apa kabar atau gimana akan dijawab saya baik bos ,siap memabantu
    elif 'apa kabar' in perintah or 'gimana' in perintah:
        bicara(f"Saya baik bos {NAMA_BOS}, siap membantu!")
    
  
    else:
        bicara(f"Maaf bos {NAMA_BOS}, saya belum mengerti perintah itu")
    
    return True
    # buat ulangin lagi

if __name__ == "__main__": #halaman utama yg pertama kali muncul
    print("="*60)
    print(f" ASISTEN {NAMA_ASISTEN} - MODE KETIK")#asisten -mode ketik
    print("="*60)
    
    bicara(f"Halo bos {NAMA_BOS}, saya {NAMA_ASISTEN}. Silakan ketik perintah!")
    #halo bos nama,saya asisten,silahkan mengetik perintahnya
   
    while True:
        print("\n" + "-"*60)
        perintah = input(f"\nBos {NAMA_BOS}: ").strip()#saat user klik printah
        
        if perintah:
            lanjut = jalankan_perintah(perintah)# jalankan perintah jika tidak ada berhenti pemograman
            if not lanjut: #User ngetik perintah
                break
    
    print("\n[Program selesai]")