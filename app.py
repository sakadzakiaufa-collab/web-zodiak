from flask import Flask, render_template, request
import random

app = Flask(__name__)

ZODIAK_DATA = {
    "Capricorn": {"elemen": "Tanah", "sifat": "Disiplin, bertanggung jawab, praktis, dan berjiwa pemimpin tinggi."},
    "Aquarius": {"elemen": "Udara", "sifat": "Mandiri, kreatif, penuh inovasi baru, dan sangat menghargai kebebasan."},
    "Pisces": {"elemen": "Air", "sifat": "Empatis, penuh kasih sayang, artistik, dan memiliki kekuatan intuisi yang kuat."},
    "Aries": {"elemen": "Api", "sifat": "Berani, penuh energi membara, kompetitif, dan selalu bersemangat memimpin."},
    "Taurus": {"elemen": "Tanah", "sifat": "Setia, sangat sabar, dapat diandalkan, dan menyukai kenyamanan hidup."},
    "Gemini": {"elemen": "Udara", "sifat": "Cerdas, sangat komunikatif, seru diajak ngobrol, dan mudah beradaptasi."},
    "Cancer": {"elemen": "Air", "sifat": "Penyayang, protektif, peka terhadap perasaan orang, dan berhati lembut."},
    "Leo": {"elemen": "Api", "sifat": "Percaya diri tinggi, karismatik, berjiwa pemimpin, dan sangat murah hati."},
    "Virgo": {"elemen": "Tanah", "sifat": "Analitis, sangat praktis, perfeksionis dalam bekerja, dan berwawasan luas."},
    "Libra": {"elemen": "Udara", "sifat": "Diplomatis, cinta damai, adil, dan sangat pandai menjaga keharmonisan."},
    "Scorpio": {"elemen": "Air", "sifat": "Fokus tinggi, penuh gairah, setia kawan, dan memiliki daya tarik misterius."},
    "Sagittarius": {"elemen": "Api", "sifat": "Optimis, berjiwa petualang bebas, jujur, dan suka mengeksplorasi hal baru."}
}

LUCKY_PHRASES = [
    "Sangat Beruntung! Hari ini adalah waktu terbaik untuk memulai hal baru.",
    "Keuangan Stabil, ada kejutan kecil menantimu sore ini.",
    "Kesehatan prima! Kurangi overthinking agar energi positifmu terjaga.",
    "Hari yang penuh inspirasi, ide-ide kodemu akan mengalir lancar!"
]

def hitung_zodiak(bulan, tanggal):
    if (bulan == 12 and tanggal >= 22) or (bulan == 1 and tanggal <= 19): return "Capricorn"
    elif (bulan == 1 and tanggal >= 20) or (bulan == 2 and tanggal <= 18): return "Aquarius"
    elif (bulan == 2 and tanggal >= 19) or (bulan == 3 and tanggal <= 20): return "Pisces"
    elif (bulan == 3 and tanggal >= 21) or (bulan == 4 and tanggal <= 19): return "Aries"
    elif (bulan == 4 and tanggal >= 20) or (bulan == 5 and tanggal <= 20): return "Taurus"
    elif (bulan == 5 and tanggal >= 21) or (bulan == 6 and tanggal <= 20): return "Gemini"
    elif (bulan == 6 and tanggal >= 21) or (bulan == 7 and tanggal <= 22): return "Cancer"
    elif (bulan == 7 and tanggal >= 23) or (bulan == 8 and tanggal <= 22): return "Leo"
    elif (bulan == 8 and tanggal >= 23) or (bulan == 9 and tanggal <= 22): return "Virgo"
    elif (bulan == 9 and tanggal >= 23) or (bulan == 10 and tanggal <= 22): return "Libra"
    elif (bulan == 10 and tanggal >= 23) or (bulan == 11 and tanggal <= 21): return "Scorpio"
    elif (bulan == 11 and tanggal >= 22) or (bulan == 12 and tanggal <= 21): return "Sagittarius"
    return None

@app.route('/', methods=['GET', 'POST'])
def home():
    hasil = None
    if request.method == 'POST':
        tanggal_input = request.form.get('tanggal_lahir')
        if tanggal_input:
            tahun, bulan, tanggal = map(int, tanggal_input.split('-'))
            nama_zodiak = hitung_zodiak(bulan, tanggal)
            
            if nama_zodiak:
                # Gunakan seed agar angka hoki konsisten berdasarkan tanggal lahir yang diinput
                random.seed(tanggal + bulan)
                angka_hoki = random.randint(1, 99)
                lucky_status = random.choice(LUCKY_PHRASES)
                
                hasil = {
                    "nama": nama_zodiak,
                    "elemen": ZODIAK_DATA[nama_zodiak]["elemen"],
                    "sifat": ZODIAK_DATA[nama_zodiak]["sifat"],
                    "angka_hoki": angka_hoki,
                    "lucky_status": lucky_status
                }
                
    return render_template('index.html', hasil=hasil)

if __name__ == '__main__':
    app.run(debug=True)