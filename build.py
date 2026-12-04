import json, os, re
from html import escape as E

BASE = "https://geturnet.github.io"
ADS = "ca-pub-4549220738609468"
GA = "G-L925W0XS2V"   # Google Analytics 4 (aliran data geturnet.github.io)
ANALYTICS = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());
var __ua=navigator.userAgent;var __inApp=/GeturnetApp/i.test(__ua)||__ua.indexOf('; wv)')>-1||(!!window.GeturnetBridge);
gtag('config','{GA}',{{custom_map:{{dimension1:'platform'}},platform:__inApp?'webview_app':'web'}});
if(__inApp){{document.documentElement.classList.add('gn-app');}}
</script>"""
EMAIL = "redaksi@geturnet.com"   # GANTI dengan email resmi Anda
OUT = os.path.dirname(os.path.abspath(__file__))
IMG = {
 "ai": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=80",
 "biz": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=80",
 "team": "https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=1200&q=80",
 "car": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?auto=format&fit=crop&w=1200&q=80",
 "gen": "https://images.unsplash.com/photo-1526738549149-8e07eca6c147?auto=format&fit=crop&w=1200&q=80",
 "news": "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=1200&q=80",
 "dash": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
 "robot": "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?auto=format&fit=crop&w=1200&q=80",
 "ev": "https://images.unsplash.com/photo-1593941707882-a5bba14938c7?auto=format&fit=crop&w=1200&q=80",
 "solar": "https://images.unsplash.com/photo-1497435334941-8c899ee9e8e9?auto=format&fit=crop&w=1200&q=80",
 "doctor": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1200&q=80",
 "code": "https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?auto=format&fit=crop&w=1200&q=80",
 "office": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1200&q=80",
 "city": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80",
 "slide": "https://images.unsplash.com/photo-1542744173-8e7e53415bb0?auto=format&fit=crop&w=1200&q=80",
}
BLN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
def tgl(iso):
    y, m, d = iso.split("-"); return f"{int(d)} {BLN[int(m)]} {y}"

NAV = [("Terkini","terkini/index.html"),("Terpopuler","terpopuler/index.html"),("Bisnis","bisnis/index.html"),
 ("Green","green/index.html"),("Tech","tech/index.html"),("Bola","bola/index.html"),("Lifestyle","lifestyle/index.html"),
 ("Otomotif","otomotif/index.html"),("Tekno","tekno/index.html"),("Health","health/index.html"),("Opini","opini/index.html"),
 ("Tools","tools.html")]
WILAYAH = "Jakarta Jabar Jatim Jateng Sumut Banten Sulsel Bali Sumsel Jogja Riau Lampung Kaltim Kalbar Sumbar Bogor Bekasi Malang Surakarta Batam".split()
RISET = [("Data Riset & Pengembangan AI","riset-ai.html"),("Media Monitoring","media-monitoring.html"),("Generative Engine Optimization","geo.html")]
CATS = ["Bisnis","Green","Tech","Bola","Lifestyle","Otomotif","Tekno","Health","Opini","Regional"]

# ---------------- ARTIKEL (konten edukatif/analisis, tanpa klaim peristiwa fiktif) ----------------
A = [
 dict(slug="generative-engine-optimization-konten-di-jawaban-ai", cat="Tech", img="ai", date="2026-12-02", pop=1,
  title="Mengenal Generative Engine Optimization: Cara Konten Muncul di Jawaban AI",
  desc="GEO adalah pendekatan menyusun konten agar mudah dipahami dan dikutip mesin jawaban berbasis AI. Ini prinsip dasarnya.",
  body=["Pencarian kini tidak berhenti pada daftar tautan biru. Banyak pengguna membaca ringkasan yang disusun asisten AI, lalu memutuskan apakah perlu membuka sumbernya. Generative Engine Optimization (GEO) adalah upaya menyusun konten agar sumbernya mudah dipahami, dipercaya, dan dikutip dalam ringkasan semacam itu.",
  "## Apa bedanya dengan SEO?","SEO klasik berfokus pada peringkat halaman untuk kata kunci tertentu. GEO melengkapinya dengan pertanyaan lain: apakah isi halaman cukup jelas untuk diringkas tanpa kehilangan makna, dan apakah ada tanda-tanda otoritas yang bisa diverifikasi? Keduanya saling menguatkan, bukan saling menggantikan.",
  "## Prinsip dasar yang bisa diterapkan","Pertama, jawab pertanyaan inti di paragraf awal, lalu perluas. Kedua, gunakan judul dan subjudul deskriptif sehingga setiap bagian bisa berdiri sendiri. Ketiga, cantumkan nama penulis, tanggal terbit, dan sumber data agar pembaca dan mesin bisa menilai kredibilitas. Keempat, gunakan data terstruktur (schema.org) untuk artikel, organisasi, dan tanya-jawab.",
  "Terakhir, jangan mengejar celah teknis. Mesin jawaban dirancang menyaring konten dangkal. Investasi paling tahan lama tetap pada informasi yang akurat, diperbarui, dan ditulis untuk manusia lebih dulu."]),
 dict(slug="riset-pengembangan-ai-indonesia-peluang-tantangan", cat="Tech", img="gen", date="2026-12-01", pop=0,
  title="Riset dan Pengembangan AI di Indonesia: Peluang, Tantangan, dan Kebutuhan Talenta",
  desc="Memetakan peluang dan hambatan riset kecerdasan buatan di Indonesia, dari data berbahasa lokal hingga infrastruktur komputasi.",
  body=["Kecerdasan buatan memasuki sektor perbankan, pendidikan, layanan publik, hingga pertanian. Namun riset dan pengembangan yang menyesuaikan teknologi ini dengan konteks Indonesia masih menghadapi beberapa pekerjaan rumah.",
  "## Peluang","Keragaman bahasa dan budaya membuka ruang bagi model yang memahami bahasa daerah, dialek, dan istilah lokal. Sektor seperti logistik kepulauan, perikanan, dan kebencanaan juga memiliki masalah khas yang jarang tercakup solusi global.",
  "## Tantangan","Ketersediaan data berkualitas dan berlisensi jelas menjadi hambatan utama. Akses ke komputasi berkinerja tinggi, kolaborasi kampus-industri, serta jalur karier peneliti juga perlu diperkuat. Di sisi lain, isu pelindungan data pribadi dan transparansi model harus berjalan bersama inovasi.",
  "## Yang dibutuhkan","Kurikulum yang menggabungkan statistika, rekayasa perangkat lunak, dan etika; dataset terbuka untuk bahasa lokal; serta pendanaan riset jangka panjang. Tanpa ketiganya, adopsi AI cenderung berhenti pada penggunaan produk impor tanpa kemampuan menyesuaikannya."]),
 dict(slug="lima-langkah-umkm-go-digital-cloud", cat="Bisnis", img="biz", date="2026-12-01", pop=1,
  title="Lima Langkah UMKM Go Digital dengan Layanan Cloud",
  desc="Panduan praktis bagi pelaku UMKM untuk memulai digitalisasi: dari pencatatan, toko daring, hingga penyimpanan awan.",
  body=["Digitalisasi tidak harus mahal atau rumit. Pelaku UMKM bisa memulainya secara bertahap dengan layanan cloud berbasis langganan yang bisa dihentikan kapan saja.",
  "## 1. Rapikan pencatatan","Mulailah dari pencatatan penjualan dan stok. Aplikasi kasir atau lembar kerja daring sudah cukup untuk melihat produk mana yang paling laku dan kapan stok menipis.",
  "## 2. Bangun kehadiran daring","Daftarkan usaha di peta digital, buat akun media sosial usaha, dan pertimbangkan toko di marketplace. Gunakan foto produk yang jelas dan deskripsi jujur.",
  "## 3. Simpan data di awan","Cadangkan data transaksi, daftar pelanggan, dan dokumen usaha di penyimpanan cloud agar aman dari kerusakan perangkat.",
  "## 4. Terima pembayaran nontunai","QRIS dan dompet digital memudahkan pelanggan sekaligus menghasilkan rekam transaksi yang rapi, berguna saat mengajukan pembiayaan.",
  "## 5. Ukur dan perbaiki","Tinjau data bulanan: biaya iklan, margin, dan pelanggan berulang. Keputusan berbasis data lebih mudah daripada menebak."]),
 dict(slug="memahami-arus-kas-usaha-kecil", cat="Bisnis", img="team", date="2026-11-29", pop=0,
  title="Memahami Arus Kas: Fondasi Kesehatan Keuangan Usaha Kecil",
  desc="Laba di atas kertas belum tentu berarti uang tersedia. Pahami arus kas agar usaha tetap sehat.",
  body=["Banyak usaha kecil yang tampak untung tetapi kesulitan membayar pemasok. Penyebabnya sering sama: arus kas tidak dikelola.",
  "## Laba berbeda dengan kas","Laba dihitung dari pendapatan dikurangi biaya, sedangkan arus kas mencatat uang yang benar-benar masuk dan keluar. Penjualan kredit yang belum dibayar, stok yang menumpuk, atau cicilan alat dapat menggerus kas meski laba positif.",
  "## Kebiasaan sederhana","Pisahkan rekening pribadi dan usaha. Catat tagihan masuk dan jatuh tempo mingguan. Siapkan dana cadangan setara beberapa bulan biaya tetap. Tagih piutang tepat waktu dan negosiasikan tempo pembayaran pemasok.",
  "## Peringatan dini","Waspadai saldo yang terus menipis, ketergantungan pada satu pelanggan besar, dan kebiasaan menutup utang lama dengan utang baru. Gunakan kalkulator cicilan di halaman Tools untuk menguji kemampuan bayar sebelum mengambil pinjaman."]),
 dict(slug="net-zero-emission-arti-bagi-perusahaan-dan-konsumen", cat="Green", img="car", date="2026-11-30", pop=0,
  title="Net Zero Emission: Apa Artinya bagi Perusahaan dan Konsumen",
  desc="Net zero bukan berarti nol aktivitas, melainkan menyeimbangkan emisi yang dihasilkan dengan yang diserap. Ini penjelasannya.",
  body=["Istilah net zero emission semakin sering muncul dalam laporan keberlanjutan perusahaan. Intinya: emisi gas rumah kaca yang dilepaskan harus diimbangi dengan emisi yang dikurangi atau diserap.",
  "## Urutan yang benar","Langkah pertama adalah mengurangi emisi langsung melalui efisiensi energi dan beralih ke sumber terbarukan. Penyeimbangan karbon (offset) sebaiknya hanya untuk sisa emisi yang sulit dihilangkan, bukan jalan pintas.",
  "## Tiga lingkup emisi","Lingkup 1 adalah emisi langsung dari operasi, lingkup 2 dari listrik yang dibeli, dan lingkup 3 dari rantai pasok serta penggunaan produk. Lingkup 3 biasanya terbesar dan paling sulit diukur.",
  "## Peran konsumen","Konsumen dapat menilai klaim hijau dengan bertanya: apakah ada target berbatas waktu, laporan terukur, dan verifikasi pihak ketiga? Klaim samar tanpa data patut dicurigai sebagai greenwashing."]),
 dict(slug="panduan-memilih-kendaraan-listrik-pertama", cat="Otomotif", img="car", date="2026-11-28", pop=1,
  title="Panduan Memilih Kendaraan Listrik Pertama: Baterai, Jangkauan, dan Biaya Kepemilikan",
  desc="Hal yang perlu dibandingkan sebelum membeli mobil atau motor listrik: baterai, tempat mengisi daya, dan total biaya.",
  body=["Kendaraan listrik menawarkan biaya energi yang lebih rendah dan perawatan lebih sederhana, tetapi tidak cocok untuk semua pola penggunaan. Pertimbangkan beberapa hal berikut.",
  "## Jangkauan sesuai kebutuhan","Hitung jarak harian Anda, lalu tambahkan cadangan. Jangkauan klaim pabrikan biasanya lebih tinggi daripada kondisi jalan nyata, terutama saat AC menyala atau membawa beban.",
  "## Tempat mengisi daya","Pengisian di rumah adalah yang paling praktis. Periksa daya listrik terpasang dan kemungkinan memasang pengisi daya. Jika tinggal di apartemen, pastikan pengelola mengizinkan dan ketersediaan stasiun umum di rute harian.",
  "## Baterai dan purna jual","Tanyakan masa garansi baterai, kebijakan penggantian, dan jaringan bengkel resmi. Nilai jual kembali masih berubah cepat, jadi bandingkan total biaya kepemilikan selama beberapa tahun, bukan hanya harga beli."]),
 dict(slug="telemedicine-kapan-cocok-digunakan", cat="Health", img="gen", date="2026-11-27", pop=0,
  title="Telemedicine: Kapan Cocok Digunakan dan Kapan Harus ke Fasilitas Kesehatan",
  desc="Konsultasi daring memudahkan akses layanan kesehatan, tetapi ada kondisi yang tetap memerlukan pemeriksaan langsung.",
  body=["Telemedicine memungkinkan konsultasi dengan tenaga kesehatan melalui video, telepon, atau pesan. Layanan ini membantu terutama bagi yang tinggal jauh dari fasilitas kesehatan atau memiliki mobilitas terbatas.",
  "## Cocok untuk","Konsultasi keluhan ringan, kontrol rutin penyakit kronis yang stabil, pembahasan hasil laboratorium, informasi obat, serta konsultasi kesehatan mental. Siapkan catatan gejala, riwayat penyakit, dan obat yang sedang dikonsumsi.",
  "## Tidak cocok untuk","Nyeri dada, sesak napas berat, penurunan kesadaran, perdarahan hebat, atau gejala mendadak yang parah. Kondisi darurat memerlukan layanan gawat darurat segera, bukan konsultasi daring.",
  "Pastikan layanan yang dipakai terdaftar dan dokternya memiliki izin praktik. Artikel ini bersifat informasi umum dan bukan pengganti nasihat medis profesional."]),
 dict(slug="keamanan-siber-pengguna-rumahan-delapan-kebiasaan", cat="Tekno", img="ai", date="2026-11-26", pop=1,
  title="Keamanan Siber untuk Pengguna Rumahan: Delapan Kebiasaan yang Menutup Celah Terbesar",
  desc="Sebagian besar peretasan akun terjadi karena kebiasaan, bukan teknologi canggih. Delapan langkah sederhana ini membantu.",
  body=["Kebanyakan insiden yang menimpa pengguna rumahan berasal dari kata sandi lemah, tautan palsu, dan perangkat yang tidak diperbarui. Berikut kebiasaan yang paling berdampak.",
  "## Delapan kebiasaan","- Gunakan kata sandi unik dan panjang untuk setiap akun, simpan di pengelola kata sandi.\n- Aktifkan verifikasi dua langkah, terutama untuk email dan perbankan.\n- Perbarui sistem operasi dan aplikasi secara berkala.\n- Jangan klik tautan atau lampiran dari pengirim tak dikenal; periksa alamat situs sebelum login.\n- Ganti kata sandi bawaan router dan nonaktifkan fitur yang tidak dipakai.\n- Cadangkan data penting di dua tempat.\n- Unduh aplikasi hanya dari toko resmi.\n- Jangan pernah membagikan kode OTP kepada siapa pun, termasuk yang mengaku petugas.",
  "## Jika sudah terlanjur","Segera ganti kata sandi dari perangkat yang aman, keluarkan sesi aktif di semua perangkat, hubungi bank bila menyangkut keuangan, dan laporkan ke platform terkait."]),
 dict(slug="desain-interior-minimalis-hunian-kompak", cat="Lifestyle", img="team", date="2026-11-25", pop=0,
  title="Desain Interior Minimalis untuk Hunian Kompak di Perkotaan",
  desc="Ruang kecil tetap nyaman dengan palet warna terang, furnitur multifungsi, dan penataan penyimpanan yang cermat.",
  body=["Hunian perkotaan yang ringkas menuntut penataan yang cermat. Minimalis bukan soal memiliki sedikit barang, melainkan soal menempatkan setiap barang sesuai fungsinya.",
  "## Warna dan cahaya","Palet netral dan terang membuat ruang terasa lapang. Manfaatkan cahaya alami dengan tirai tipis, dan tambahkan cermin di sisi yang berseberangan dengan jendela.",
  "## Furnitur multifungsi","Sofa dengan laci, meja lipat, dan tempat tidur dengan penyimpanan bawah mengurangi kebutuhan lemari tambahan. Pilih furnitur berkaki agar lantai terlihat lebih luas.",
  "## Penyimpanan vertikal","Gunakan rak dinding hingga dekat plafon dan sekat terbuka. Sisakan area kosong sebagai ruang bernapas; ruangan yang terlalu penuh terasa lebih sempit."]),
 dict(slug="cara-membaca-klasemen-dan-statistik-sepak-bola", cat="Bola", img="news", date="2026-11-24", pop=1,
  title="Cara Membaca Klasemen dan Statistik Sepak Bola Tanpa Tertipu Angka",
  desc="Selisih gol, ekspektasi gol, hingga penguasaan bola: apa yang benar-benar dikatakan statistik pertandingan.",
  body=["Klasemen menunjukkan hasil, tetapi tidak selalu menggambarkan kualitas permainan. Beberapa statistik membantu memberi konteks.",
  "## Selisih gol dan jumlah laga","Bandingkan tim dengan jumlah laga yang sama. Selisih gol sering dipakai sebagai penentu bila poin sama, tetapi tidak semua kompetisi memakai aturan yang sama; periksa regulasi liga.",
  "## Ekspektasi gol (xG)","xG memperkirakan peluang sebuah tembakan menjadi gol berdasarkan posisi dan situasinya. Tim yang terus menang dengan xG rendah mungkin sedang beruntung, dan sebaliknya.",
  "## Hati-hati dengan penguasaan bola","Penguasaan bola tinggi tidak otomatis berarti dominan. Tim yang bertahan rapi lalu menyerang balik bisa menang dengan penguasaan rendah. Lihat juga jumlah tembakan tepat sasaran dan peluang berbahaya."]),
 dict(slug="opini-literasi-digital-kebiasaan-memeriksa", cat="Opini", img="news", date="2026-11-23", pop=0,
  title="Opini: Literasi Digital Bukan Soal Gawai, tetapi Soal Kebiasaan Memeriksa",
  desc="Kemampuan menggunakan aplikasi tidak sama dengan kemampuan menilai informasi. Yang kita butuhkan adalah kebiasaan memeriksa.",
  body=["Kita sering mengira masyarakat yang mahir memakai ponsel otomatis melek digital. Kenyataannya, kemahiran teknis dan kemampuan menilai informasi adalah dua hal berbeda.",
  "## Kebiasaan kecil, dampak besar","Sebelum membagikan kabar, tanyakan tiga hal: siapa sumbernya, kapan diterbitkan, dan apakah media lain yang kredibel melaporkan hal sama. Kebiasaan yang memakan satu menit ini menahan banyak hoaks.",
  "## Tanggung jawab bersama","Pendidikan literasi tidak cukup dibebankan kepada sekolah. Media wajib menyajikan sumber yang transparan, platform perlu memperjelas asal konten, dan keluarga bisa menjadikan diskusi berita sebagai kebiasaan di rumah.",
  "Tulisan ini adalah opini redaksi dan tidak mewakili pandangan pihak mana pun di luar penulisnya."]),
 dict(slug="rob-dan-penurunan-tanah-kota-pesisir-jawa-tengah", cat="Regional", wil="Jateng", img="car", date="2026-11-22", pop=0,
  title="Rob dan Penurunan Tanah di Kota Pesisir: Mengapa Perlu Ditangani Terpadu",
  desc="Banjir rob di kota pesisir Jawa Tengah dipengaruhi penurunan tanah dan kenaikan muka air laut. Pendekatan terpadu dinilai kunci.",
  body=["Kota-kota pesisir di Jawa, termasuk di Jawa Tengah, akrab dengan banjir rob. Fenomena ini dipengaruhi kombinasi pasang laut, kenaikan muka air laut, dan penurunan permukaan tanah.",
  "## Mengapa tanah turun","Pengambilan air tanah berlebihan, beban bangunan di atas tanah lunak, dan proses alami pemadatan sedimen mempercepat penurunan tanah di dataran aluvial.",
  "## Pendekatan terpadu","Tanggul dan pompa menahan air untuk sementara, tetapi tidak menyelesaikan akar masalah. Pengendalian penggunaan air tanah, penyediaan air perpipaan, pemulihan mangrove, dan penataan ruang yang mempertimbangkan risiko perlu berjalan bersamaan.",
  "## Peran warga","Warga dapat memantau informasi pasang dari BMKG, mengurangi penyedotan air tanah, serta ikut menjaga saluran dan vegetasi pesisir di lingkungannya."]),
 dict(slug="transportasi-publik-terintegrasi-kota-besar", cat="Regional", wil="Jakarta", img="biz", date="2026-11-21", pop=0,
  title="Transportasi Publik Terintegrasi di Kota Besar: Apa yang Membuat Orang Beralih",
  desc="Keterpaduan rute, tarif, dan informasi menjadi faktor penting agar warga mau meninggalkan kendaraan pribadi.",
  body=["Banyak kota besar membangun moda transportasi massal, tetapi jumlah penumpang baru naik signifikan ketika sistemnya terasa menyatu.",
  "## Empat faktor penentu","Pertama, integrasi fisik: halte dan stasiun yang mudah dijangkau dengan berjalan kaki. Kedua, integrasi tarif: satu kartu atau akun untuk banyak moda. Ketiga, keandalan jadwal dan informasi waktu nyata. Keempat, rasa aman, terutama bagi perempuan dan penyandang disabilitas.",
  "## Jarak terakhir","Masalah sering ada pada kilometer terakhir dari halte ke tujuan. Trotoar layak, jalur sepeda, dan angkutan pengumpan menentukan apakah warga benar-benar beralih.",
  "Transportasi ramah lingkungan juga berkaitan dengan kualitas udara kota. Perluasan armada listrik akan lebih bermanfaat bila disertai pasokan listrik yang kian bersih."]),
]
from articles2 import B
from articles3 import C
A += B + C
for a in A:
    a["url"] = a["cat"].lower() + "/" + a["slug"] + ".html"; a["image"] = IMG[a["img"]]
    a["rt"] = max(1, round(len(" ".join(a["body"]).split()) / 200))
A.sort(key=lambda a: a["date"], reverse=True)
POP = [a for a in A if a["pop"]]

# ---------------- TEMPLATE ----------------
THEME_JS = "<script>try{var t=localStorage.getItem('gn_theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>"
LANGS = [("id","Indonesia"),("en","English"),("ms","Melayu"),("zh-CN","中文"),("ja","日本語"),("ko","한국어"),("ar","العربية"),("es","Español"),("fr","Français"),("de","Deutsch"),("hi","हिन्दी")]
LANGSEL = '<select id="langSel" class="notranslate" translate="no" aria-label="Bahasa">' + "".join(f'<option value="{c}">{n}</option>' for c, n in LANGS) + '</select>'
def head(title, desc, path, kind="website", image=IMG["news"], ld=None, robots="index, follow", home=False):
    t = title if home else f"{title} | Geturnet"
    url = BASE + "/" + (path[:-10] if path.endswith("index.html") else path)
    depth = path.count("/")
    base = '<base href="' + "../" * depth + '">' if depth else ('<base href="/">' if path == "404.html" else "")
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
{base}
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(t)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="Geturnet, berita terbaru, bisnis, teknologi, bola, otomotif, regional, riset AI">
<meta name="author" content="Redaksi Geturnet Ltd">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#d32f2f">
<link rel="canonical" href="{url}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23d32f2f'/%3E%3Ctext x='32' y='46' font-size='40' font-weight='800' text-anchor='middle' fill='white' font-family='Arial'%3EG%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<link rel="stylesheet" href="assets/style.css">
<meta name="google-adsense-account" content="{ADS}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS}" crossorigin="anonymous"></script>
<meta property="og:type" content="{kind}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(t)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{image}">
<meta property="og:site_name" content="Geturnet">
<meta property="og:locale" content="id_ID">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(t)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{image}">
<link rel="sitemap" type="application/xml" href="sitemap.xml">
{ldj}
{ANALYTICS}
{THEME_JS}
</head>
<body>
<div class="progress" id="progress"></div>
<div id="google_translate_element" style="display:none"></div>
<div class="overlay" id="overlay"></div>
'''

def header(active=""):
    items = "".join(f'<li><a href="{h}"{" class=active" if h==active else ""}>{l}</a></li>' for l, h in NAV)
    reg = "".join(f'<li><a href="regional/index.html?wilayah={w}">{w}</a></li>' for w in WILAYAH)
    ris = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in RISET)
    return f'''<div class="top-bar"><div class="container top-bar-flex">
<div id="tanggal">Geturnet Indonesia Newsroom</div>
<div class="top-tools">{LANGSEL}<button class="icon-btn" id="themeBtn" aria-label="Mode gelap atau terang"><i class="fas fa-moon"></i></button></div>
<div class="social-icons"><a href="#" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a><a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a><a href="#" aria-label="Instagram"><i class="fab fa-instagram"></i></a><a href="#" aria-label="YouTube"><i class="fab fa-youtube"></i></a></div>
</div></div>
<header>
<div class="container main-header">
<div class="header-left"><button class="menu-toggle" id="menuToggle" aria-label="Buka menu"><i class="fas fa-bars"></i></button><a href="index.html" class="logo notranslate" translate="no">GETUR<span>NET</span></a></div>
<form class="search-box" id="searchForm" role="search"><input type="text" id="q" placeholder="Cari berita atau data riset..." aria-label="Cari"><button aria-label="Cari"><i class="fas fa-search"></i></button></form>
</div>
<nav><div class="container nav-container">
<ul class="nav-links" id="navLinks">
<li><button class="sidebar-close" id="sidebarClose" aria-label="Tutup menu"><i class="fas fa-times"></i></button></li>
{items}
<li class="dropdown-container"><a href="#" class="dropdown-toggle">Regional <i class="fas fa-chevron-down" style="font-size:10px"></i></a><ul class="dropdown-menu"><li><a href="regional/index.html">Semua Regional</a></li>{reg}</ul></li>
<li class="dropdown-container"><a href="#" class="dropdown-toggle">Riset &amp; AI <i class="fas fa-chevron-down" style="font-size:10px"></i></a><ul class="dropdown-menu">{ris}</ul></li>
</ul></div></nav>
</header>
'''

def card(a, desc=True):
    w = f' data-wilayah="{a["wil"]}"' if a.get("wil") else ""
    p = f'<p>{E(a["desc"])}</p>' if desc else ""
    return f'''<div class="news-card"{w}><a href="{a["url"]}"><img loading="lazy" src="{a["image"]}" alt="{E(a["title"])}"></a><span class="category-tag">{a["cat"]}</span><h3><a href="{a["url"]}">{E(a["title"])}</a></h3>{p}<div class="meta-info">{tgl(a["date"])} &bull; {a["rt"]} mnt baca</div></div>'''

def sidebar():
    tr = "".join(f'<div class="trending-item"><div class="trending-num">{i}</div><div><span class="category-tag" style="margin-top:0">{a["cat"]}</span><h4><a href="{a["url"]}">{E(a["title"])}</a></h4><div class="meta-info">{tgl(a["date"])}</div></div></div>' for i, a in enumerate(POP[:5], 1))
    cats = "".join(f'<li><a href="{c.lower()}/index.html">{c}</a></li>' for c in CATS)
    return f'''<aside>
<div class="sidebar-box"><div class="section-title" style="margin-top:0">Terpopuler</div>{tr}</div>
<div class="sidebar-box"><div class="section-title" style="margin-top:0">Tools Gratis</div><ul><li><a href="tools.html#kata">Penghitung Kata</a></li><li><a href="tools.html#cicilan">Kalkulator Cicilan</a></li><li><a href="tools.html#bmi">Kalkulator BMI</a></li><li><a href="tools.html#meta">Generator Meta Tag</a></li></ul></div>
<div class="sidebar-box"><div class="section-title" style="margin-top:0">Kategori</div><ul>{cats}</ul></div>
</aside>'''

JARINGAN = r'''<div class="footer-col"><h4>Jaringan Kami</h4><ul><li><a href="https://web.alhikmah.eu.org" target="_blank" rel="noopener">Web Alhikmah</a></li><li><a href="https://app.alhikmah.eu.org" target="_blank" rel="noopener">Aplikasi Alhikmah</a></li><li><a href="https://us.alhikmah.eu.org" target="_blank" rel="noopener">Alhikmah US</a></li><li><a href="https://alhikmah.my.id" target="_blank" rel="noopener">Alhikmah (my.id)</a></li><li><a href="https://www.alhikmah.my.id" target="_blank" rel="noopener">Alhikmah www (my.id)</a></li><li><a href="https://app.alhikmah.my.id" target="_blank" rel="noopener">Aplikasi Alhikmah (my.id)</a></li><li><a href="https://awdev.my.id" target="_blank" rel="noopener">AWDev</a></li><li><a href="https://www.awdev.my.id" target="_blank" rel="noopener">AWDev www</a></li><li><a href="https://app.awdev.my.id" target="_blank" rel="noopener">Aplikasi AWDev</a></li><li><a href="https://awdev.eu.org" target="_blank" rel="noopener">AWDev (eu.org)</a></li><li><a href="https://www.awdev.eu.org" target="_blank" rel="noopener">AWDev www (eu.org)</a></li><li><a href="https://waumkm.xyz" target="_blank" rel="noopener">WA UMKM</a></li><li><a href="https://relmusic.github.io" target="_blank" rel="noopener">Relmusic</a></li><li><a href="https://geturnet.github.io" target="_blank" rel="noopener">Geturnet</a></li><li><a href="https://rumus-music.github.io" target="_blank" rel="noopener">Rumus Music</a></li><li><a href="https://wahyu9kdl.github.io" target="_blank" rel="noopener">Wahyu9KDL</a></li><li><a href="https://indoinves.github.io" target="_blank" rel="noopener">Indo Inves</a></li><li><a href="https://mikrodinet.eu.org" target="_blank" rel="noopener">Mikrodinet</a></li><li><a href="https://www.mikrodinet.eu.org" target="_blank" rel="noopener">Mikrodinet www</a></li><li><a href="https://ai.alhikmah.eu.org" target="_blank" rel="noopener">Alhikmah AI</a></li><li><a href="https://ar.alhikmah.eu.org" target="_blank" rel="noopener">Alhikmah Arab</a></li><li><a href="https://blog.alhikmah.eu.org" target="_blank" rel="noopener">Blog Alhikmah</a></li><li><a href="https://id.alhikmah.eu.org" target="_blank" rel="noopener">Alhikmah Indonesia</a></li><li><a href="https://islamiaplication.alhikmah.eu.org" target="_blank" rel="noopener">Aplikasi Islami</a></li></ul></div>'''

ADS_BLOCK = r'''<div class="container" style="margin:20px auto;text-align:center">
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-4549220738609468" data-ad-slot="2679669770" data-ad-format="auto" data-full-width-responsive="true"></ins>
<ins class="adsbygoogle" style="display:block" data-ad-format="autorelaxed" data-ad-client="ca-pub-4549220738609468" data-ad-slot="5445174341"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({});(adsbygoogle = window.adsbygoogle || []).push({});</script>
</div>'''

def footer():
    return f'''{ADS_BLOCK}<footer><div class="container footer-grid">
<div class="footer-col"><h3 class="logo notranslate" translate="no">GETUR<span>NET</span></h3><p style="font-size:13px;color:#aaa;margin-top:10px">Portal berita nasional dan teknologi yang menyajikan informasi seputar bisnis, riset AI, regional, dan gaya hidup.</p></div>
<div class="footer-col"><h3>Informasi Redaksi</h3><ul><li><a href="redaksi.html">Redaksi</a></li><li><a href="kontak.html">Kontak</a></li><li><a href="tentang-kami.html">Tentang Kami</a></li><li><a href="karir.html">Karir</a></li></ul></div>
<div class="footer-col"><h3>Kebijakan &amp; Legalitas</h3><ul><li><a href="pedoman-media-siber.html">Pedoman Media Siber</a></li><li><a href="kebijakan-privasi.html">Kebijakan Privasi</a></li><li><a href="syarat-ketentuan.html">Syarat &amp; Ketentuan</a></li><li><a href="disclaimer.html">Disclaimer</a></li><li><a href="saran-kritik.html">Saran dan Kritik</a></li><li><a href="site-map.html">Site Map</a></li></ul></div>
<div class="footer-col"><h3>Layanan</h3><ul><li><a href="tools.html">Tools</a></li><li><a href="riset-ai.html">Data Riset &amp; AI</a></li><li><a href="media-monitoring.html">Media Monitoring</a></li><li><a href="geo.html">Generative Engine Optimization</a></li></ul></div>
{JARINGAN}</div><div class="copyright">&copy; 2026 Geturnet Ltd. All Rights Reserved.</div></footer>
<div class="cookie" id="cookie" role="dialog" aria-label="Persetujuan cookie"><span>Kami dan mitra iklan (Google AdSense) memakai cookie untuk menampilkan konten dan iklan. Selengkapnya di <a href="kebijakan-privasi.html">Kebijakan Privasi</a>.</span><button class="btn" id="cookieOk">Mengerti</button></div>
<script src="assets/data.js"></script>
<script src="assets/app.js"></script>
'''

def write(name, html):
    os.makedirs(os.path.dirname(os.path.join(OUT, name)), exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(html)

def md(body):
    out, lst = [], []
    def flush():
        if lst: out.append("<ul>" + "".join(f"<li>{E(x)}</li>" for x in lst) + "</ul>"); lst.clear()
    first = True
    for b in body:
        if b.startswith("## "): flush(); out.append(f"<h2>{E(b[3:])}</h2>")
        elif b.startswith("- "): lst.extend(x[2:] for x in b.split("\n"))
        elif b.startswith("[[fig:"):
            flush(); k, c = b[6:-2].split("|", 1)
            out.append(f'<figure><img loading="lazy" src="{IMG[k]}" alt="{E(c)}"><figcaption>{E(c)}</figcaption></figure>')
        elif b.startswith("> "): flush(); out.append(f"<blockquote>{E(b[2:])}</blockquote>")
        else:
            flush(); out.append(f'<p class="lead">{E(b)}</p>' if first else f"<p>{E(b)}</p>"); first = False
    flush(); return "".join(out)

# ---------------- HALAMAN ----------------
pages = []  # (file, priority)

# Artikel
CATFIG = {"Tech":"robot","Bisnis":"dash","Green":"solar","Otomotif":"ev","Health":"doctor","Tekno":"code","Lifestyle":"office","Bola":"news","Opini":"slide","Regional":"city"}
from urllib.parse import quote
def related(a, n=4):
    sc = lambda x: (3 if x["cat"] == a["cat"] else 0) + (1 if x.get("wil") and x.get("wil") == a.get("wil") else 0) + (1 if x["pop"] else 0)
    r = sorted([x for x in A if x is not a], key=lambda x: x["date"], reverse=True)
    r.sort(key=lambda x: -sc(x))
    return r[:n]
PLAYER = '<div class="player" id="player"><button class="btn" id="plPlay"><i class="fas fa-play"></i> Dengarkan</button><button class="btn alt" id="plStop" aria-label="Berhenti"><i class="fas fa-stop"></i></button><select id="plSpeed" aria-label="Kecepatan suara"><option value="0.85">0.85x</option><option value="1" selected>1x</option><option value="1.25">1.25x</option><option value="1.5">1.5x</option></select><span class="st" id="plStatus">Dengarkan artikel ini</span></div>'
for a in A:
    cs = a["cat"].lower()
    body = list(a["body"])
    if not any(b.startswith("[[fig:") for b in body) and len(body) > 3:
        body.insert(3, f"[[fig:{CATFIG[a['cat']]}|Ilustrasi pendukung artikel.]]")
    rt = a["rt"]
    ld = {"@context":"https://schema.org","@type":"NewsArticle","headline":a["title"],"description":a["desc"],"image":[a["image"]],
          "datePublished":a["date"]+"T08:00:00+07:00","dateModified":a["date"]+"T08:00:00+07:00","articleSection":a["cat"],
          "author":{"@type":"Organization","name":"Redaksi Geturnet"},
          "publisher":{"@type":"Organization","name":"Geturnet","logo":{"@type":"ImageObject","url":BASE+"/assets/logo.svg"}},
          "mainEntityOfPage":{"@type":"WebPage","@id":f"{BASE}/{a['url']}"},"inLanguage":"id-ID"}
    catlink = f"{cs}/index.html"
    u = f"{BASE}/{a['url']}"
    cl = [x for x in A if x["cat"] == a["cat"]]
    i = cl.index(a)
    newer = cl[i-1] if i > 0 else None
    older = cl[i+1] if i + 1 < len(cl) else None
    pn = ""
    if newer or older:
        pn = '<div class="prevnext">' + (f'<a href="{older["url"]}"><small>&laquo; Sebelumnya</small>{E(older["title"])}</a>' if older else '<span></span>') + (f'<a href="{newer["url"]}" style="text-align:right"><small>Berikutnya &raquo;</small>{E(newer["title"])}</a>' if newer else '<span></span>') + '</div>'
    if a.get("vid"):
        vid = f'<div class="video-box"><div class="section-title">Video</div><iframe src="https://www.youtube-nocookie.com/embed/{a["vid"]}" title="{E(a["title"])}" loading="lazy" allowfullscreen></iframe></div>'
    else:
        qq = a.get("q") or a["title"]
        vid = f'<div class="video-box"><div class="section-title">Video Terkait</div><a class="video-fac" href="https://www.youtube.com/results?search_query={quote(qq)}" target="_blank" rel="noopener"><img loading="lazy" src="{a["image"]}" alt=""><span class="pl"><i class="fab fa-youtube"></i><b>Tonton video terkait di YouTube</b><small>{E(qq)}</small></span></a></div>'
    share = f'<div class="share"><b>Bagikan:</b><a href="https://wa.me/?text={E(a["title"])}%20{u}" rel="noopener" target="_blank">WhatsApp</a><a href="https://www.facebook.com/sharer/sharer.php?u={u}" rel="noopener" target="_blank">Facebook</a><a href="https://twitter.com/intent/tweet?url={u}&amp;text={E(a["title"])}" rel="noopener" target="_blank">X</a><button id="copyLink">Salin tautan</button></div>'
    html = head(a["title"], a["desc"], a["url"], "article", a["image"], ld) + header(catlink) + f'''<div class="container main-container"><main><article class="article">
<div class="breadcrumb"><a href="index.html">Beranda</a> &rsaquo; <a href="{catlink}">{a["cat"]}</a> &rsaquo; <span>{E(a["title"][:48])}...</span></div>
<span class="category-tag">{a["cat"]}{" - "+a["wil"] if a.get("wil") else ""}</span>
<h1>{E(a["title"])}</h1>
<div class="meta-row"><span><i class="far fa-calendar"></i>{tgl(a["date"])}</span><span><i class="far fa-user"></i>Redaksi Geturnet</span><span><i class="far fa-clock"></i>{rt} menit baca</span><span><i class="far fa-eye"></i><span id="views" data-key="{cs}-{a["slug"]}">-</span> dibaca</span></div>
<img class="hero" src="{a["image"]}" alt="{E(a["title"])}" fetchpriority="high">
{PLAYER}
<div class="article-body">{md(body)}</div>
{vid}
{share}
{pn}
<div class="section-title">Artikel Terkait</div><div class="news-grid">{"".join(card(x, False) for x in related(a))}</div>
</article></main>{sidebar()}</div>''' + footer() + "</body></html>"
    write(a["url"], html); pages.append((a["url"], "0.8"))

# Beranda
h = A[0]
hl = f'''<div class="headline-main"><a href="{h["url"]}"><img src="{h["image"]}" alt="{E(h["title"])}" fetchpriority="high"></a><div class="hl-text"><span class="category-tag">{h["cat"]} &amp; AI</span><h1><a href="{h["url"]}">{E(h["title"])}</a></h1><div class="meta-info"><i class="far fa-clock"></i> {tgl(h["date"])} &bull; {h["rt"]} menit baca &bull; Redaksi Geturnet</div><p>{E(h["desc"])}</p></div></div>'''
reg = [a for a in A if a["cat"] == "Regional"]
home_ld = {"@context":"https://schema.org","@type":"WebSite","name":"Geturnet","url":BASE+"/","inLanguage":"id-ID",
 "potentialAction":{"@type":"SearchAction","target":BASE+"/cari.html?q={search_term_string}","query-input":"required name=search_term_string"},
 "publisher":{"@type":"Organization","name":"Geturnet Ltd","url":BASE+"/"}}
write("index.html", head("Geturnet - Portal Berita Nasional, Teknologi, Bisnis, & Regional Terkini",
 "Portal berita terpercaya Geturnet menyajikan informasi Terkini, Terpopuler, Bisnis, Teknologi, Bola, Otomotif, Regional Jakarta hingga Papua, serta Data Riset & Pengembangan AI.",
 "", "website", IMG["news"], home_ld, home=True) + header() + f'''<div class="container main-container"><main>{hl}
<div class="section-title">Berita Terkini &amp; Pilihan</div><div class="news-grid">{"".join(card(x) for x in A[1:9])}</div>
<div class="section-title">Dari Setiap Kategori</div><div class="news-grid">{"".join(card(next(x for x in A if x["cat"]==c)) for c in CATS if c!="Regional")}</div>
<div class="section-title">Regional</div><div class="news-grid">{"".join(card(x) for x in reg)}</div>
<div class="section-title">Tools Geturnet</div><div class="empty">Penghitung kata, kalkulator cicilan, BMI, konverter satuan, dan generator meta tag tersedia gratis. <a href="tools.html" style="color:#d32f2f;font-weight:600">Buka Tools</a></div>
</main>{sidebar()}</div>''' + footer() + "</body></html>")
pages.append(("index.html", "1.0"))

# Kategori
def catpage(slug, label, items, desc):
    body = "".join(card(x) for x in items) or '<div class="empty">Belum ada artikel pada kategori ini.</div>'
    write(f"{slug}/index.html", head(label, desc, f"{slug}/index.html") + header(f"{slug}/index.html") + f'''<div class="container main-container"><main>
<div class="breadcrumb"><a href="index.html">Beranda</a> &rsaquo; {label}</div><div class="section-title" style="margin-top:0">{label}</div><div class="news-grid">{body}</div></main>{sidebar()}</div>''' + footer() + "</body></html>")
    pages.append((f"{slug}/index.html", "0.6"))
catpage("terkini", "Terkini", A, "Berita dan artikel terbaru dari Geturnet.")
catpage("terpopuler", "Terpopuler", POP, "Artikel yang paling banyak dibaca di Geturnet.")
for c in CATS:
    if c == "Regional": continue
    catpage(c.lower(), c, [a for a in A if a["cat"] == c], f"Kumpulan artikel {c} terbaru dari Geturnet.")
write("regional/index.html", head("Regional", "Berita regional dari Jakarta, Jawa, Sumatra, Kalimantan, Sulawesi, hingga Bali di Geturnet.", "regional/index.html") + header() + f'''<div class="container main-container"><main>
<div class="breadcrumb"><a href="index.html">Beranda</a> &rsaquo; Regional</div><div class="section-title" style="margin-top:0" id="judulRegional">Regional</div>
<div class="empty" id="regionalKosong" style="display:none;margin-bottom:20px">Belum ada artikel untuk wilayah <b id="wilayahNama"></b>. Berikut semua berita regional.</div>
<div class="news-grid" id="regionalList">{"".join(card(x) for x in reg)}</div></main>{sidebar()}</div>''' + footer() + "</body></html>")
pages.append(("regional/index.html", "0.6"))

# Cari
write("cari.html", head("Cari Berita", "Cari artikel dan berita di Geturnet.", "cari.html", robots="noindex, follow") + header() + f'''<div class="container main-container"><main><div class="section-title" style="margin-top:0" id="judulCari">Cari berita</div><div class="news-grid" id="hasil"></div></main>{sidebar()}</div>''' + footer() + "</body></html>")

# Halaman statis
def static(file, title, desc, body, updated="2 Desember 2026", pr="0.4", extra=""):
    ld = {"@context":"https://schema.org","@type":"WebPage","name":title,"url":f"{BASE}/{file}","inLanguage":"id-ID"}
    write(file, head(title, desc, file, ld=ld) + header() + f'''<div class="container main-container"><main><div class="page-body">
<div class="breadcrumb"><a href="index.html">Beranda</a> &rsaquo; {E(title)}</div><h1>{E(title)}</h1><div class="updated">Terakhir diperbarui: {updated}</div>{body}</div>{extra}</main>{sidebar()}</div>''' + footer() + "</body></html>")
    pages.append((file, pr))

static("tentang-kami.html","Tentang Kami","Mengenal Geturnet, portal berita nasional, teknologi, bisnis, dan regional di Indonesia.",
 f'''<p>Geturnet adalah portal berita berbahasa Indonesia yang menyajikan informasi seputar bisnis, teknologi, kecerdasan buatan, otomotif, kesehatan, gaya hidup, olahraga, serta kabar dari berbagai daerah.</p>
<h2>Visi</h2><p>Menjadi sumber informasi yang jelas, akurat, dan bermanfaat bagi pembaca Indonesia di era digital.</p>
<h2>Misi</h2><ul><li>Menyajikan informasi yang diverifikasi dan mudah dipahami.</li><li>Membedakan secara tegas antara berita, analisis, dan opini.</li><li>Menyediakan perangkat gratis yang berguna bagi pembaca.</li><li>Mengoreksi kesalahan secara terbuka dan cepat.</li></ul>
<h2>Cara kami bekerja</h2><p>Setiap artikel ditulis dan disunting oleh redaksi mengikuti <a href="pedoman-media-siber.html">Pedoman Media Siber</a>. Iklan ditampilkan melalui Google AdSense dan tidak memengaruhi isi redaksi.</p>
<h2>Hubungi kami</h2><p>Kirim pertanyaan melalui halaman <a href="kontak.html">Kontak</a> atau <a href="saran-kritik.html">Saran dan Kritik</a>.</p>''', pr="0.5")

static("redaksi.html","Redaksi","Susunan redaksi dan penanggung jawab Geturnet.",
 f'''<p>Geturnet dikelola oleh Geturnet Ltd. Isi halaman ini perlu disesuaikan dengan susunan redaksi sebenarnya sesuai kewajiban transparansi media siber.</p>
<h2>Penanggung Jawab</h2><p>[Nama Penanggung Jawab]</p><h2>Pemimpin Redaksi</h2><p>[Nama Pemimpin Redaksi]</p><h2>Redaktur &amp; Reporter</h2><p>Tim Redaksi Geturnet</p>
<h2>Alamat Redaksi</h2><p>[Alamat lengkap redaksi], Indonesia<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Hak jawab dan koreksi</h2><p>Pihak yang merasa dirugikan oleh pemberitaan dapat mengajukan hak jawab atau koreksi melalui email redaksi di atas sesuai Pedoman Media Siber.</p>''')

form = f'''<form onsubmit="event.preventDefault();var f=this;location.href='mailto:{EMAIL}?subject='+encodeURIComponent(f.s.value)+'&body='+encodeURIComponent('Nama: '+f.n.value+'\\nEmail: '+f.e.value+'\\n\\n'+f.m.value)">
<label class="field">Nama<input name="n" required></label><label class="field">Email<input name="e" type="email" required></label>
<label class="field">Subjek<input name="s" required></label><label class="field">Pesan<textarea name="m" required></textarea></label><button class="btn">Kirim melalui email</button></form>'''
static("kontak.html","Kontak","Hubungi redaksi Geturnet untuk pertanyaan, kerja sama, atau pengaduan.",
 f'''<p>Anda dapat menghubungi kami melalui email <a href="mailto:{EMAIL}">{EMAIL}</a> atau mengisi formulir di bawah. Formulir akan membuka aplikasi email Anda.</p>{form}
<h2>Jenis pesan</h2><ul><li>Pertanyaan umum dan masukan</li><li>Hak jawab, koreksi, dan pengaduan</li><li>Kerja sama dan periklanan</li><li>Pelaporan konten bermasalah</li></ul>''', pr="0.5")
static("saran-kritik.html","Saran dan Kritik","Sampaikan saran dan kritik Anda untuk Geturnet.",
 f'''<p>Masukan Anda membantu kami memperbaiki mutu berita dan layanan. Silakan tulis saran atau kritik di bawah ini.</p>{form}''')
static("karir.html","Karir","Informasi lowongan dan kesempatan berkarir di Geturnet.",
 f'''<p>Kami terbuka bagi penulis, penyunting, desainer, dan pengembang web yang peduli pada akurasi dan etika jurnalistik.</p><p>Saat ini belum ada lowongan terbuka. Kirim CV dan contoh karya ke <a href="mailto:{EMAIL}">{EMAIL}</a> dengan subjek "Lamaran - [posisi]". Kami akan menyimpan berkas Anda untuk kesempatan berikutnya.</p>''')

static("pedoman-media-siber.html","Pedoman Media Siber","Pedoman Media Siber Geturnet: verifikasi, hak jawab, pencabutan berita, iklan, dan komentar.",
 '''<p>Geturnet berpegang pada Kode Etik Jurnalistik dan prinsip Pedoman Pemberitaan Media Siber yang ditetapkan Dewan Pers. Ringkasan penerapannya di Geturnet:</p>
<h2>1. Verifikasi dan keberimbangan</h2><p>Berita wajib melalui verifikasi. Informasi yang belum terkonfirmasi diberi keterangan jelas. Pihak yang diberitakan negatif diupayakan diberi kesempatan menanggapi.</p>
<h2>2. Isi buatan pengguna</h2><p>Jika komentar atau kiriman pembaca diaktifkan, redaksi berhak menghapus isi yang mengandung kebohongan, fitnah, SARA, pornografi, atau kekerasan.</p>
<h2>3. Ralat, koreksi, dan hak jawab</h2><p>Kesalahan dikoreksi secepatnya dan ditandai secara terbuka. Hak jawab dilayani melalui halaman <a href="kontak.html">Kontak</a>.</p>
<h2>4. Pencabutan berita</h2><p>Berita yang sudah dipublikasikan tidak dicabut kecuali terkait SARA, kesusilaan, masa depan anak, pengalaman traumatik, atau atas pertimbangan Dewan Pers dan redaksi.</p>
<h2>5. Iklan</h2><p>Konten iklan dibedakan jelas dari konten redaksi dan tidak memengaruhi pemberitaan.</p>
<h2>6. Hak cipta</h2><p>Karya Geturnet dilindungi hak cipta. Kutipan dengan menyebut sumber dan tautan diperbolehkan secara wajar.</p>
<h2>7. Pencantuman pedoman</h2><p>Pedoman ini dipublikasikan agar pembaca dapat menilai tanggung jawab redaksi.</p>''', pr="0.5")

static("kebijakan-privasi.html","Kebijakan Privasi","Kebijakan privasi Geturnet: data yang dikumpulkan, cookie, Google AdSense, dan hak pengguna.",
 f'''<p>Privasi pengunjung penting bagi kami. Halaman ini menjelaskan informasi apa yang dapat dikumpulkan saat Anda memakai geturnet.github.io dan bagaimana informasi itu digunakan.</p>
<h2>Informasi yang dikumpulkan</h2><p>Kami tidak mewajibkan pendaftaran. Data teknis seperti alamat IP, jenis peramban, dan halaman yang dikunjungi dapat dicatat oleh penyedia hosting dan layanan pihak ketiga. Jika Anda mengirim email melalui formulir kontak, kami menyimpan isi pesan dan alamat email Anda untuk menanggapinya.</p>
<h2>Cookie</h2><p>Cookie adalah berkas kecil yang disimpan peramban. Kami memakai penyimpanan lokal untuk mengingat persetujuan cookie Anda. Anda dapat menghapus atau memblokir cookie lewat pengaturan peramban.</p>
<h2>Google AdSense dan iklan pihak ketiga</h2><p>Kami memakai Google AdSense untuk menayangkan iklan. Google sebagai vendor pihak ketiga menggunakan cookie, termasuk cookie DoubleClick, untuk menayangkan iklan berdasarkan kunjungan Anda ke situs ini dan situs lain. Anda dapat memilih keluar dari iklan yang dipersonalisasi melalui <a href="https://adssettings.google.com" rel="noopener">Pengaturan Iklan Google</a> atau <a href="https://www.aboutads.info" rel="noopener">aboutads.info</a>. Informasi lebih lanjut: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cara Google menggunakan data dari situs mitra</a>.</p>
<h2>Tautan eksternal</h2><p>Artikel dapat memuat tautan ke situs lain. Kami tidak bertanggung jawab atas praktik privasi situs tersebut.</p>
<h2>Pelindungan data pribadi</h2><p>Kami berupaya memproses data pribadi sesuai peraturan pelindungan data pribadi yang berlaku di Indonesia. Anda dapat meminta akses, koreksi, atau penghapusan data yang pernah Anda kirimkan melalui <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Anak-anak</h2><p>Situs ini tidak ditujukan untuk mengumpulkan data pribadi anak di bawah 13 tahun secara sengaja.</p>
<h2>Perubahan kebijakan</h2><p>Kebijakan ini dapat diperbarui. Tanggal pembaruan terakhir tercantum di bagian atas halaman.</p>''', pr="0.5")

static("syarat-ketentuan.html","Syarat dan Ketentuan","Syarat dan ketentuan penggunaan situs Geturnet.",
 '''<p>Dengan mengakses Geturnet, Anda menyetujui syarat berikut.</p>
<h2>Penggunaan konten</h2><p>Konten disediakan untuk keperluan informasi pribadi. Dilarang menyalin seluruh atau sebagian artikel untuk dipublikasikan ulang tanpa izin tertulis. Kutipan singkat dengan atribusi dan tautan ke artikel asli diperbolehkan.</p>
<h2>Perilaku pengguna</h2><p>Anda tidak boleh mengganggu keamanan situs, melakukan pengambilan data otomatis berlebihan, atau menggunakan situs untuk tujuan melanggar hukum.</p>
<h2>Tools</h2><p>Perangkat di halaman Tools disediakan apa adanya sebagai alat bantu. Hasil perhitungan tidak menjadi dasar keputusan keuangan, kesehatan, atau hukum.</p>
<h2>Batasan tanggung jawab</h2><p>Kami berupaya menyajikan informasi akurat, namun tidak menjamin kelengkapan dan ketepatannya setiap saat. Lihat juga <a href="disclaimer.html">Disclaimer</a>.</p>
<h2>Hukum yang berlaku</h2><p>Syarat ini tunduk pada hukum Republik Indonesia.</p>''')
static("disclaimer.html","Disclaimer","Disclaimer Geturnet mengenai akurasi informasi, opini, kesehatan, keuangan, dan iklan.",
 '''<h2>Informasi umum</h2><p>Seluruh konten di Geturnet bersifat informasi umum dan tidak menggantikan nasihat profesional.</p>
<h2>Kesehatan</h2><p>Artikel kesehatan bukan pengganti diagnosis atau pengobatan dari tenaga kesehatan. Dalam keadaan darurat, segera hubungi layanan gawat darurat.</p>
<h2>Keuangan dan hukum</h2><p>Artikel bisnis dan perhitungan di Tools bukan nasihat investasi, pajak, atau hukum.</p>
<h2>Opini</h2><p>Artikel berkategori Opini mencerminkan pandangan penulis. Bedakan dengan berita yang disusun redaksi.</p>
<h2>Iklan dan tautan</h2><p>Iklan ditayangkan oleh pihak ketiga dan bukan merupakan endorsemen redaksi. Kami tidak bertanggung jawab atas isi situs yang ditautkan.</p>
<h2>Gambar</h2><p>Ilustrasi disediakan melalui layanan foto stok dan hanya bersifat gambaran, bukan dokumentasi peristiwa yang dibahas.</p>''')

static("riset-ai.html","Data Riset & Pengembangan AI","Ringkasan layanan riset dan pengembangan AI Geturnet: kurasi data, analisis topik, dan laporan.",
 '''<p>Geturnet mengkurasi informasi seputar riset dan pengembangan kecerdasan buatan di Indonesia: tren teknologi, regulasi, adopsi di sektor industri, dan kebutuhan talenta.</p>
<h2>Cakupan</h2><ul><li>Rangkuman perkembangan AI dan dampaknya bagi bisnis lokal</li><li>Analisis topik dan sentimen pemberitaan</li><li>Panduan penerapan AI yang etis dan aman</li></ul>
<h2>Bacaan terkait</h2><ul><li><a href="tech/riset-pengembangan-ai-indonesia-peluang-tantangan.html">Riset dan Pengembangan AI di Indonesia</a></li><li><a href="tech/generative-engine-optimization-konten-di-jawaban-ai.html">Mengenal Generative Engine Optimization</a></li></ul>
<p>Untuk permintaan data atau kerja sama riset, hubungi redaksi lewat halaman <a href="kontak.html">Kontak</a>.</p>''', pr="0.5")
static("media-monitoring.html","Media Monitoring","Apa itu media monitoring dan bagaimana membantu organisasi memantau pemberitaan.",
 '''<p>Media monitoring adalah proses memantau pemberitaan dan percakapan publik tentang sebuah merek, tokoh, atau isu, lalu merangkumnya menjadi wawasan yang dapat ditindaklanjuti.</p>
<h2>Manfaat</h2><ul><li>Mengetahui cepat bila ada pemberitaan yang perlu ditanggapi</li><li>Mengukur jangkauan dan nada pemberitaan kampanye</li><li>Memetakan pesaing dan topik yang berkembang</li></ul>
<h2>Praktik yang baik</h2><p>Tetapkan kata kunci yang jelas, tinjau hasil secara manusiawi sebelum menyimpulkan, dan simpan arsip sumber. Otomatisasi membantu skala, tetapi penilaian konteks tetap perlu manusia.</p>''')
static("geo.html","Generative Engine Optimization","Pengantar Generative Engine Optimization (GEO) dan checklist praktis untuk penerbit konten.",
 '''<p>Generative Engine Optimization (GEO) adalah praktik menyusun konten agar mudah dipahami dan dikutip mesin jawaban berbasis AI. Baca penjelasan lengkap di <a href="tech/generative-engine-optimization-konten-di-jawaban-ai.html">artikel GEO kami</a>.</p>
<h2>Checklist cepat</h2><ul><li>Jawaban inti di paragraf pertama</li><li>Judul dan subjudul deskriptif</li><li>Nama penulis, tanggal, dan sumber data</li><li>Data terstruktur schema.org</li><li>Konten diperbarui berkala</li><li>Halaman cepat dan ramah seluler</li></ul>
<p>Gunakan <a href="tools.html#meta">Generator Meta Tag</a> untuk menyiapkan judul dan deskripsi yang rapi.</p>''', pr="0.5")

# Tools
tools_body = '''<div class="tabs">
<button data-tool="kata">Penghitung Kata</button><button data-tool="bmi">BMI</button><button data-tool="cicilan">Cicilan</button><button data-tool="ppn">Pajak &amp; Diskon</button><button data-tool="konversi">Konverter</button><button data-tool="slug">Slug URL</button><button data-tool="meta">Meta Tag</button></div>
<section class="tool" id="t-kata"><h2>Penghitung Kata dan Karakter</h2><label class="field">Tempel teks<textarea id="kataIn"></textarea></label><div class="stats" id="kataOut"></div></section>
<section class="tool" id="t-bmi"><h2>Kalkulator BMI</h2><div class="row2"><label class="field">Berat (kg)<input id="bmiB" inputmode="decimal"></label><label class="field">Tinggi (cm)<input id="bmiT" inputmode="decimal"></label></div><button class="btn" id="bmiGo">Hitung</button><div class="result" id="bmiOut">Hasil akan tampil di sini.</div></section>
<section class="tool" id="t-cicilan"><h2>Kalkulator Cicilan</h2><label class="field">Pokok pinjaman (Rp)<input id="cilP" inputmode="decimal"></label><div class="row2"><label class="field">Bunga per tahun (%)<input id="cilR" inputmode="decimal"></label><label class="field">Tenor (bulan)<input id="cilN" inputmode="numeric"></label></div><button class="btn" id="cilGo">Hitung</button><div class="result" id="cilOut">Hasil akan tampil di sini.</div></section>
<section class="tool" id="t-ppn"><h2>Kalkulator Pajak dan Diskon</h2><label class="field">Harga (Rp)<input id="ppnH" inputmode="decimal"></label><div class="row2"><label class="field">Diskon (%)<input id="ppnD" inputmode="decimal" value="0"></label><label class="field">Tarif pajak (%)<input id="ppnT" inputmode="decimal" value="11"></label></div><button class="btn" id="ppnGo">Hitung</button><div class="result" id="ppnOut">Ubah tarif pajak sesuai ketentuan yang berlaku untuk barang Anda.</div></section>
<section class="tool" id="t-konversi"><h2>Konverter Satuan</h2><div class="row2"><label class="field">Jenis<select id="kvJ"><option value="suhu">Suhu</option><option value="panjang">Panjang</option><option value="berat">Berat</option></select></label><label class="field">Nilai<input id="kvV" inputmode="decimal"></label><label class="field">Dari<select id="kvA"></select></label><label class="field">Ke<select id="kvB"></select></label></div><button class="btn" id="kvGo">Konversi</button><div class="result" id="kvOut">Hasil akan tampil di sini.</div></section>
<section class="tool" id="t-slug"><h2>Pembuat Slug URL</h2><label class="field">Judul artikel<input id="slugIn"></label><div class="result" id="slugOut">(slug akan tampil di sini)</div></section>
<section class="tool" id="t-meta"><h2>Generator Meta Tag dan Pratinjau SEO</h2><label class="field">Judul <small id="mTc">0/60</small><input id="mT"></label><label class="field">Deskripsi <small id="mDc">0/160</small><textarea id="mD" style="min-height:80px"></textarea></label><div class="row2"><label class="field">URL<input id="mU" placeholder="https://geturnet.github.io/"></label><label class="field">URL gambar (opsional)<input id="mI"></label></div><div class="serp" id="mSerp"></div><div class="result" id="mOut"></div><p style="margin-top:10px"><button class="btn alt" id="mCopy">Salin kode</button></p></section>
<script src="assets/tools.js"></script>'''
write("tools.html", head("Tools Gratis", "Tools gratis Geturnet: penghitung kata, BMI, cicilan, pajak dan diskon, konverter satuan, slug URL, dan generator meta tag.", "tools.html") + header("tools.html") + f'''<div class="container main-container"><main><div class="breadcrumb"><a href="index.html">Beranda</a> &rsaquo; Tools</div><div class="section-title" style="margin-top:0">Tools Gratis</div>{tools_body}</main>{sidebar()}</div>''' + footer().replace('<script src="assets/data.js">','<script src="assets/data.js">') + "</body></html>")
pages.append(("tools.html", "0.7"))

# Site map HTML
sm = "<h2>Halaman Utama</h2><ul><li><a href='index.html'>Beranda</a></li><li><a href='tools.html'>Tools</a></li></ul><h2>Kategori</h2><ul>" + "".join(f"<li><a href='{s}/index.html'>{l}</a></li>" for s, l in [("terkini","Terkini"),("terpopuler","Terpopuler")]+[(c.lower(),c) for c in CATS]) + "</ul><h2>Artikel</h2><ul>" + "".join(f"<li><a href='{a['url']}'>{E(a['title'])}</a></li>" for a in A) + "</ul><h2>Informasi</h2><ul>" + "".join(f"<li><a href='{f}'>{t}</a></li>" for f, t in [("tentang-kami.html","Tentang Kami"),("redaksi.html","Redaksi"),("kontak.html","Kontak"),("karir.html","Karir"),("saran-kritik.html","Saran dan Kritik"),("pedoman-media-siber.html","Pedoman Media Siber"),("kebijakan-privasi.html","Kebijakan Privasi"),("syarat-ketentuan.html","Syarat dan Ketentuan"),("disclaimer.html","Disclaimer"),("riset-ai.html","Data Riset & AI"),("media-monitoring.html","Media Monitoring"),("geo.html","Generative Engine Optimization")]) + "</ul>"
static("site-map.html", "Site Map", "Peta situs Geturnet: seluruh halaman, kategori, dan artikel.", sm)

# 404
write("404.html", head("Halaman Tidak Ditemukan", "Halaman yang Anda cari tidak ditemukan di Geturnet.", "404.html", robots="noindex") + header() + '''<div class="container main-container"><main><div class="page-body"><h1>404 - Halaman tidak ditemukan</h1><p>Alamat yang Anda buka tidak tersedia atau sudah dipindahkan. Coba cari dengan kolom pencarian atau kembali ke <a href="index.html">beranda</a>.</p></div></main>''' + sidebar() + "</div>" + footer() + "</body></html>")

# Data, SEO files
write_js = "window.GN_ARTICLES=" + json.dumps([{"t":a["title"],"u":a["url"],"c":a["cat"],"d":a["desc"],"i":a["image"],"dt":tgl(a["date"]),"rt":a["rt"]} for a in A], ensure_ascii=False) + ";"
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
open(os.path.join(OUT, "assets/data.js"), "w", encoding="utf-8").write(write_js)
open(os.path.join(OUT, "assets/logo.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" width="240" height="60"><text x="0" y="44" font-family="Arial" font-weight="800" font-size="40" fill="#d32f2f">GETUR<tspan fill="#111">NET</tspan></text></svg>')
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}/{f[:-10] if f.endswith('index.html') else f}</loc><lastmod>2026-12-02</lastmod><priority>{p}</priority></url>\n" for f, p in pages) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /cari.html\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT, "ads.txt"), "w").write("google.com, pub-4549220738609468, DIRECT, f08c47fec0942fa0\n")
open(os.path.join(OUT, "app-ads.txt"), "w").write("google.com, pub-4549220738609468, DIRECT, f08c47fec0942fa0\n")
print(len(pages), "halaman terdaftar di sitemap;", len(A), "artikel")
