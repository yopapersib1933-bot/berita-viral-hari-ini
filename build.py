#!/usr/bin/env python3
"""Build Berita Viral Hari Ini - original summaries of 9 Dec 2026 trending news.
All factual claims attributed; source links included per article."""
import html, json, os, shutil
BASE="https://yopapersib1933-bot.github.io/berita-viral-hari-ini"
ROOT=os.path.dirname(os.path.abspath(__file__))
DATE="9 Desember 2026"; ISO="2026-12-09"
A=[
dict(slug="kombes-iman-kaus-acab-bantah-makar",cat="Nasional",color="#991b1b",
title="Kombes Iman Bantah Kaus ACAB untuk Makar, Kuasa Hukum Sebut Bentuk Kecewa",
desc="Kuasa hukum Kombes Iman Imanuddin membantah kaus ACAB dibuat untuk mobilisasi massa atau makar; kaus itu disebut ungkapan kecewa setelah mutasi.",
paras=[
"Mantan Direktur Reserse Kriminal Umum Polda Metro Jaya Kombes Iman Imanuddin membantah ratusan kaus bertuliskan ACAB dibuat untuk melakukan makar terhadap Presiden Prabowo Subianto. Bantahan itu disampaikan kuasa hukumnya, Petrus Selestinus, kepada wartawan dan dikutip sejumlah media pada Rabu (9/12/2026).",
"Menurut Petrus, kaus ACAB dan salam tiga jari dibuat setelah Iman dimutasi dari Polda Metro Jaya ke Lemdiklat Polri. Pembuatannya disebut sebagai bentuk kekecewaan kepada pimpinan Polri dan sejumlah rekan seangkatan di Akpol dan Sespim yang dinilai tidak membantu dirinya.",
"Petrus juga membantah kaus tersebut disiapkan untuk mobilisasi massa demonstrasi. Ia mengatakan kaus itu rencananya dibagikan kepada sopir yang melintas di wilayah Jawa Barat sebagai pelampiasan kekesalan, karena Iman saat itu masih berstatus anggota Polri aktif.",
"Keterangan kuasa hukum berbeda dengan dugaan penyidik. Kepala Bareskrim Polri Komjen Asep Safrudin sebelumnya menyatakan Iman diduga memesan 500 kaus bermotif tiga jari yang direncanakan dipakai dalam kegiatan demonstrasi, menurut laporan media.",
"Iman merupakan satu dari enam tersangka dugaan makar yang diumumkan Bareskrim. Petrus menyatakan kliennya kaget ditetapkan sebagai tersangka, membantah terlibat makar, dan mempertanyakan bukti keterlibatannya. Status tersebut adalah dugaan penyidik dan proses hukumnya masih berjalan, bukan putusan pengadilan."],
sources=[("Lapor.co.id - Kombes Iman Ngaku Bikin Kaus ACAB Bentuk Kecewa ke Kapolri Suyudi","https://lapor.co.id/berita/kombes-iman-ngaku-bikin-kaus-acab-bentuk-kecewa-ke-kapolri-suyudi"),("Literasi Hukum - Kuasa Hukum: Kaus ACAB Kombes Iman Dibuat karena Kecewa Dimutasi","https://literasihukum.com/berita/kaus-acab-kombes-iman-imanuddin-kecewa-mutasi")]),
dict(slug="kpi-panggil-pagi-pagi-ambyar-trans-tv",cat="Hiburan",color="#be185d",
title="KPI Siapkan Pemanggilan Tim Pagi-Pagi Ambyar Trans TV soal Dugaan Pelanggaran",
desc="KPI menyiapkan pemanggilan penanggung jawab dan pengisi acara Pagi-Pagi Ambyar Trans TV terkait dugaan pelanggaran P3SPS dalam tayangan 2 Desember 2026.",
paras=[
"Komisi Penyiaran Indonesia atau KPI menyiapkan pemanggilan penanggung jawab program Pagi-Pagi Ambyar Trans TV beserta para pengisi acaranya. Langkah itu diambil setelah KPI menemukan dugaan pelanggaran Pedoman Perilaku Penyiaran dan Standar Program Siaran atau P3SPS, menurut keterangan KPI yang dilaporkan media pada 9 Desember 2026.",
"Persoalan tersebut berkaitan dengan ucapan atau candaan pembawa acara dalam tayangan yang disiarkan Rabu (2/12/2026). Kritik warganet terutama diarahkan pada candaan kepada mantan anggota JKT48 Indira Putri Seruni yang dinilai tidak pantas, merendahkan perempuan, dan mengandung konotasi seksual.",
"Koordinator Bidang Pengawasan Isi Siaran KPI Pusat Amin Shabana mengatakan pemanggilan bertujuan meminta pertanggungjawaban pihak terkait atas pernyataan yang muncul dalam tayangan. KPI berharap lembaga penyiaran mengikutsertakan talent atau pengisi acara yang terlibat untuk hadir.",
"Hingga berita ini ditulis, KPI masih menyiapkan proses pemanggilan dan belum mengumumkan sanksi. Dugaan pelanggaran tersebut masih harus melalui proses klarifikasi, sehingga pembaca perlu menunggu keputusan resmi KPI."],
sources=[("LimaPagi - KPI Panggil Tim Pagi-Pagi Ambyar Trans TV atas Dugaan Pelanggaran","https://www.limapagi.id/kpi-panggil-tim-pagi-pagi-ambyar"),("InfoNasional - KPI Panggil Tim Pagi-Pagi Ambyar Trans TV Terkait Dugaan Pelanggaran","https://www.infonasional.com/kpi-panggil-tim-pagi-pagi-ambyar")]),
dict(slug="sby-pemilihan-wapres-kedaulatan-anggota-mpr",cat="Politik",color="#6d28d9",
title="SBY: Pemilihan Wapres di MPR Kedaulatan Anggota, Bukan Partai Politik",
desc="SBY menegaskan pemilihan wapres pada Paripurna MPR 11 Desember 2026 adalah kedaulatan masing-masing anggota MPR, bukan kedaulatan partai politik.",
paras=[
"Presiden keenam RI Susilo Bambang Yudhoyono atau SBY ikut angkat suara soal pemilihan wakil presiden dalam Sidang Paripurna MPR pada 11 Desember 2026. Menurut SBY, pengisian kekosongan jabatan wapres melalui MPR merupakan hak dan kewenangan masing-masing anggota MPR, bukan kedaulatan partai politik.",
"Pernyataan itu disampaikan SBY dalam video di kanal YouTube pribadinya pada Senin (7/12/2026) dan dikutip sejumlah media pada 8-9 Desember 2026. Ia menjelaskan pemilihan langsung oleh rakyat dan pemilihan di tengah masa jabatan oleh MPR sama-sama diatur konstitusi sehingga memiliki legitimasi.",
"SBY mengakui adanya garis kebijakan partai politik, tetapi menekankan mandat konstitusional berada di tangan anggota MPR yang terdiri dari anggota DPR dan DPD sebagai representasi rakyat. Ia mengingatkan anggota MPR agar mendengar aspirasi publik dan tidak mereduksi proses tersebut menjadi transaksi politik segelintir elite.",
"Dua nama calon wakil presiden yang dilaporkan diajukan Presiden Prabowo Subianto adalah Andi Amran Sulaiman dan Sugiono. Dalam pernyataan yang dikutip media, SBY tidak menyatakan dukungan kepada salah satu nama tersebut."],
sources=[("NTV News - Jelang Pemilihan Wapres 11 Desember, SBY Minta MPR Dengar Suara Rakyat","https://www.ntvnews.id/news/01129707/jelang-pemilihan-wapres-11-desember-sby-minta-mpr-dengar-suara-rakyat"),("Politik Indonesia - Jelang Paripurna MPR 11 Desember, SBY Tegaskan Pemilihan Wapres Bukan Urusan Partai","https://www.politikindonesia.id/jelang-paripurna-mpr-11-desember-sby-tegaskan-pemilihan-wapres-bukan-urusan-partai")]),
dict(slug="cellebrite-kasus-dugaan-makar-listyo-sigit",cat="Nasional",color="#b91c1c",
title="Apa Itu Cellebrite yang Disita di Kasus Dugaan Makar Listyo Sigit?",
desc="Polri menyita tiga set Cellebrite dalam kasus dugaan makar Listyo Sigit. Ini fungsi alat forensik digital itu dan barang bukti lain menurut Bareskrim.",
paras=[
"Nama Cellebrite mendadak ramai dicari setelah Bareskrim Polri mengungkap penyitaan tiga set perangkat tersebut dalam penyidikan dugaan makar yang melibatkan mantan Kapolri Listyo Sigit Prabowo dan sejumlah pihak lain. Kabareskrim Polri Komjen Asep Safrudin menyampaikan penyitaan itu dalam konferensi pers di Mabes Polri, sebagaimana dikutip sejumlah media pada Rabu (9/12/2026).",
"Menurut keterangan yang dikutip media, penyitaan merupakan hasil penggeledahan dan olah tempat kejadian perkara di 42 lokasi, terdiri dari tujuh posko kegiatan tersangka serta 35 kediaman tersangka dan saksi. Selain Cellebrite dan satu PC all-in-one, penyidik mengamankan 119 telepon genggam, 23 laptop, satu MacBook, tiga notebook, enam tablet, sembilan CPU, tiga server, delapan hard disk, tiga SSD, dan 10 flash disk.",
"Polisi juga menyebut menyita 86 pucuk senjata api, 21.832 butir peluru tajam, dan 24 butir peluru karet, serta uang tunai Rp3.259.505.000, US$156.500, 221.200 dolar Singapura, dan 61.260 baht Thailand. Angka-angka tersebut adalah keterangan penyidik yang dilaporkan media; proses hukumnya masih berjalan dan para pihak berstatus tersangka, bukan terpidana.",
"Lalu apa sebenarnya Cellebrite? Perangkat ini dikenal sebagai alat forensik digital untuk mengekstrak dan menganalisis data dari perangkat elektronik seperti telepon genggam yang terhubung secara fisik. Ia berbeda dari perangkat lunak penyadap jarak jauh. Hingga berita ini ditulis, polisi belum merinci model Cellebrite yang disita maupun dugaan penggunaannya secara spesifik dalam perkara tersebut.",
"Kasus ini dilaporkan sebagai pengembangan penyidikan dugaan penyadapan ilegal terhadap Presiden Prabowo Subianto dan sejumlah tokoh, yang kemudian berkembang ke dugaan tindak pidana makar dengan enam tersangka. Pembaca disarankan mengikuti perkembangan resmi dari Polri dan proses peradilan, serta membedakan dugaan penyidik dari putusan pengadilan."],
sources=[("Kilas Rakyat - Polri Sita Tiga Set Cellebrite","https://www.kilasrakyat.com/polri-sita-cellebrite-kasus-makar"),("Langit7 - Barang Bukti Kasus Dugaan Makar","https://langit7.id/read/64237/1/dari-cellebrite-hingga-ribuan-butir-peluru-skala-besar-barang-bukti-kasus-dugaan-makar-listyo-sigit-dan-gengnya-1796778727")]),
dict(slug="jadwal-persib-vs-lion-city-sailors-shopee-cup",cat="Bola",color="#1d4ed8",
title="Jadwal Persib vs Lion City Sailors di Shopee Cup: Kamis 10 Desember 2026",
desc="Persib Bandung bertandang ke Lion City Sailors di Shopee Cup 2026/2027, Kamis 10 Desember 2026 pukul 18.30 WIB di Jalan Besar Stadium, Singapura.",
paras=[
"Jadwal Persib di Shopee Cup menjadi pencarian teratas pendukung Maung Bandung pekan ini. Persib Bandung dijadwalkan bertandang menghadapi Lion City Sailors pada lanjutan Grup B ASEAN Club Championship atau Shopee Cup 2026/2027, Kamis (10/12/2026).",
"Pertandingan tersebut digelar di Jalan Besar Stadium, Kallang, Singapura, dengan kick-off pukul 18.30 WIB atau 19.30 waktu Singapura, menurut jadwal yang dilaporkan sejumlah media olahraga. Laga ini merupakan pertandingan ketiga Persib di fase grup.",
"Sejumlah laporan menyebut pertandingan disiarkan melalui RCTI dan GTV serta layanan streaming Vision+. Meski demikian, jadwal siaran dapat berubah mengikuti kebijakan pemegang hak siar, sehingga pendukung sebaiknya memeriksa pengumuman resmi klub dan stasiun televisi menjelang hari pertandingan.",
"Setelah dari Singapura, agenda Desember Persib masih padat. Jadwal yang beredar mencantumkan Persib melawan PSS Sleman pada 14 Desember, Johor Darul Ta'zim pada 17 Desember, Arema FC pada 20 Desember, Bhayangkara FC pada 23 Desember, dan PSIM Yogyakarta pada 27 Desember 2026. Tanggal dan jam tetap perlu dicocokkan dengan pengumuman resmi operator kompetisi karena dapat berubah."],
sources=[("Voks Radio - Jadwal Lion City Sailors vs Persib","https://voksradio.com/jadwal-lion-city-sailors-vs-persib-bandung-di-shopee-cup-2026-2027-kick-off-10-desember/"),("Albadar Post - Jadwal Shopee Cup","https://albadarpost.com/arena/jadwal-shopee-cup/")]),
dict(slug="bsu-rp600-ribu-cair-setelah-14-desember-2026",cat="Ekonomi",color="#047857",
title="BSU Rp600 Ribu Disiapkan Cair Setelah 14 Desember 2026, Ini Syaratnya",
desc="Pemerintah menyiapkan BSU 2026 sebesar Rp600.000 setelah 14 Desember. Simak syarat penerima menurut Permenaker 18/2026 dan cara cek resminya.",
paras=[
"Bantuan Subsidi Upah atau BSU 2026 kembali ramai dicari pekerja. Pemerintah menyiapkan penyaluran BSU sebesar Rp600.000 yang diharapkan mulai dilakukan setelah 14 Desember 2026, menurut pernyataan Menteri Koordinator Bidang Perekonomian Airlangga Hartarto yang dilaporkan media pada 8-9 Desember 2026.",
"Airlangga menyampaikan program tersebut sudah disiapkan sebagai bagian dari stimulus ekonomi untuk menjaga daya beli masyarakat menjelang Natal 2026 dan Tahun Baru 2027. Tanggal 14 Desember disebut sebagai perkiraan awal penyaluran, bukan jaminan seluruh penerima menerima dana pada hari yang sama.",
"Nominal Rp600.000 dibayarkan sekaligus dan tertuang dalam Peraturan Menteri Ketenagakerjaan Nomor 18 Tahun 2026 yang ditetapkan 4 Desember 2026, mengubah rencana sebelumnya sebesar Rp900.000. Syarat yang dilaporkan antara lain peserta aktif BPJS Ketenagakerjaan sampai Agustus 2026 dan upah paling banyak Rp3,5 juta per bulan atau sebesar upah minimum kabupaten/kota yang berlaku.",
"Data upah yang menjadi acuan adalah upah pokok dan tunjangan tetap terakhir yang dilaporkan perusahaan kepada BPJS Ketenagakerjaan pada Agustus 2026. Pekerja diimbau memantau informasi melalui laman resmi BSU Kemnaker dan waspada terhadap tautan palsu yang meminta biaya, PIN, atau kode OTP."],
sources=[("iNews - BSU Rp600.000 Cair setelah 14 Desember","https://beta.inews.co.id/news/nasional/bsu-rp600000-cair-setelah-14-desember-cek-lagi-syarat-penerimanya"),("Bernasnews - BSU 2026 Disiapkan Cair Mulai 14 Desember","https://bernasnews.com/2026/12/08/bsu-2026-disiapkan-cair-mulai-14-desember-ini-syarat-penerimanya/")]),
dict(slug="cuaca-hari-ini-9-desember-2026-bmkg-hujan",cat="Cuaca",color="#0369a1",
title="Cuaca Hari Ini 9 Desember 2026: BMKG Prakirakan Hujan di Banyak Wilayah",
desc="BMKG memperkirakan hujan ringan di sebagian besar Indonesia Rabu 9 Desember 2026, hujan petir di Padang, Bandung, Banjarmasin, Manado, dan Ambon.",
paras=[
"Badan Meteorologi, Klimatologi, dan Geofisika atau BMKG memperkirakan sebagian besar wilayah Indonesia mengalami hujan ringan pada Rabu (9/12/2026). Potensi hujan mencakup sejumlah daerah di Sumatera, Jawa, Bali, Nusa Tenggara, Kalimantan, Sulawesi, Maluku, hingga Papua, menurut prakiraan yang disampaikan prakirawan BMKG Rana melalui kanal YouTube BMKG.",
"Hujan disertai petir berpeluang terjadi di Padang, Bandung, Banjarmasin, Manado, dan Ambon. Sementara itu hujan intensitas sedang diperkirakan mengguyur Serang, Tanjung Selor, dan Merauke. Jakarta, Semarang, Yogyakarta, dan Surabaya termasuk wilayah yang diprakirakan hujan ringan.",
"BMKG juga mengingatkan potensi gelombang laut setinggi 1,25 hingga 2,5 meter di sejumlah perairan Indonesia, sehingga nelayan dan pengguna transportasi laut diminta memperhatikan peringatan resmi. Sejumlah laporan turut menyebut potensi banjir rob di beberapa pesisir.",
"Prakiraan cuaca bersifat dinamis dan dapat berubah. Masyarakat disarankan memeriksa prakiraan per kecamatan melalui aplikasi Info BMKG atau situs resmi BMKG sebelum bepergian, terutama bila ada peringatan dini hujan lebat di wilayahnya."],
sources=[("NTV News - BMKG Hujan Ringan Rabu","https://www.ntvnews.id/news/01129911/bmkg-hujan-ringan-berpotensi-guyur-sejumlah-wilayah-indonesia-pada-rabu"),("Aktualita - Cuaca Hari Ini 9 Desember 2026","https://aktualita.co/cuaca-bencana/cuaca-hari-ini-9-desember-2026-jakarta-makassar-seluruh-indonesia")]),
dict(slug="persija-kalah-isenmulang-1-0-super-league",cat="Bola",color="#ea580c",
title="Persija Kalah 0-1 dari Isenmulang, Gol Brayen Pondaag Jadi Pembeda",
desc="Persija Jakarta takluk 0-1 dari Isenmulang Kalteng FC pada pekan ke-13 Super League 2026/2027, Selasa 8 Desember 2026 di Stadion Tuah Pahoe.",
paras=[
"Persija Jakarta menelan kekalahan saat bertandang ke markas Isenmulang Kalteng FC pada pekan ke-13 Super League 2026/2027. Bermain di Stadion Tuah Pahoe, Palangka Raya, Selasa (8/12/2026) malam WIB, Macan Kemayoran takluk dengan skor 0-1.",
"Gol semata wayang tuan rumah dicetak Brayen Pondaag pada menit-menit akhir pertandingan; sejumlah laporan menyebut menit ke-87 atau ke-88. Ia menyambar bola liar dari sepak sudut untuk memastikan kemenangan Isenmulang.",
"Pertandingan berlangsung dramatis. Laporan media menyebut dua gol Persija dianulir, termasuk gol Kwon Chang-hoon yang dibatalkan karena Rayhan Hannan dinilai lebih dahulu offside, dan laga sempat terhenti akibat cuaca ekstrem atau petir.",
"Pelatih Persija Shin Tae-yong dilaporkan melontarkan kritik keras terhadap kepemimpinan wasit usai pertandingan. Hasil ini membuat Persija pulang tanpa poin, sementara Isenmulang meraih tambahan tiga poin penting di hadapan pendukungnya."],
sources=[("Bola.net - Hasil Isenmulang FC vs Persija","https://www.bola.net/indonesia/hasil-isenmulang-fc-vs-persija-gol-menit-akhir-brayen-pondaag-bikin-macan-kemayoran-tumbang-9c033c.html"),("iNews - Shin Tae-yong Murka usai Persija Kalah","https://beta.inews.co.id/sport/soccer/shin-tae-yong-murka-usai-persija-kalah-dari-isenmulang-sebut-kepemimpinan-wasit-paling-buruk")]),
dict(slug="rupiah-hari-ini-9-desember-2026-rp18389",cat="Ekonomi",color="#0f766e",
title="Rupiah Hari Ini 9 Desember 2026 Menguat Tipis ke Rp18.389 per Dolar AS",
desc="Rupiah dibuka menguat tipis ke Rp18.389 per dolar AS Rabu pagi 9 Desember 2026, dari penutupan sebelumnya Rp18.402 menurut data Bloomberg.",
paras=[
"Nilai tukar rupiah terhadap dolar Amerika Serikat bergerak menguat pada pembukaan perdagangan Rabu (9/12/2026). Rupiah naik sekitar 13 poin atau 0,07 persen ke level Rp18.389 per dolar AS, dibandingkan penutupan perdagangan sebelumnya di posisi Rp18.402 per dolar AS, menurut laporan media yang mengutip data Bloomberg.",
"Data lain yang dikutip pada pagi yang sama menunjukkan rupiah berada di kisaran Rp18.389 hingga Rp18.391 per dolar AS. Kurs referensi Jakarta Interbank Spot Dollar Rate atau JISDOR Bank Indonesia sebelumnya tercatat Rp18.380 per dolar AS.",
"Rupiah diproyeksikan bergerak dalam rentang sekitar Rp18.350 hingga Rp18.450 per dolar AS pada perdagangan hari ini menurut sejumlah analis yang dikutip media. Proyeksi tersebut bukan kepastian karena nilai tukar dapat berubah mengikuti sentimen pasar global dan domestik.",
"Bagi masyarakat yang membutuhkan valuta asing, kurs jual dan beli di bank dapat berbeda dari kurs spot maupun kurs transaksi Bank Indonesia. Periksa tanggal dan jam pembaruan kurs sebelum bertransaksi."],
sources=[("NTV News - Rupiah Rabu Pagi Menguat Tipis","https://www.ntvnews.id/ekonomi/01129921/rupiah-rabu-pagi-menguat-tipis-ke-rp18389-per-dolar-as"),("Investor Daily - Kurs Dolar AS di Bank Hari Ini","https://investor.id/market/465005/kurs-dolar-as-di-bca-bank-mandiri-bri-bni-hari-ini-rabu-9-desember-2026")]),
dict(slug="harga-emas-antam-hari-ini-9-desember-2026",cat="Ekonomi",color="#b45309",
title="Harga Emas Antam Hari Ini 9 Desember 2026 Turun ke Rp2.510.000 per Gram",
desc="Harga emas Antam turun Rp15.000 menjadi Rp2.510.000 per gram Rabu 9 Desember 2026, buyback Rp2.235.000 menurut laman Logam Mulia.",
paras=[
"Harga emas batangan PT Aneka Tambang atau Antam turun lagi pada Rabu (9/12/2026). Di laman Logam Mulia, harga emas Antam tercatat Rp2.510.000 per gram, turun Rp15.000 dari sebelumnya Rp2.525.000 per gram, menurut laporan sejumlah media ekonomi.",
"Harga jual kembali atau buyback juga turun Rp15.000 menjadi Rp2.235.000 per gram dari sebelumnya Rp2.250.000. Penurunan ini melanjutkan koreksi pada hari sebelumnya.",
"Untuk pecahan lain, harga yang tercatat antara lain 0,5 gram Rp1.305.000, 2 gram Rp4.960.000, 3 gram Rp7.415.000, 5 gram Rp12.325.000, dan 10 gram Rp24.595.000, belum termasuk pajak. Harga di Pegadaian dapat berbeda; laporan menyebut Antam 1 gram di Pegadaian Rp2.563.000 pada hari yang sama.",
"Harga emas dapat berubah sewaktu-waktu. Pembeli disarankan memeriksa harga resmi terbaru di Logam Mulia atau Pegadaian sebelum bertransaksi dan membedakan harga jual dengan harga buyback."],
sources=[("NTV News - Harga Emas Antam Lanjut Melemah","https://www.ntvnews.id/ekonomi/01129943/harga-emas-antam-lanjut-melemah-kini-dibanderol-rp251-juta-per-gram"),("Investor Daily - Harga Emas Antam Terkikis","https://investor.id/market/465053/harga-emas-antam-antm-terkikis-rp-15000-buyback-ikut-terpangkas")]),
dict(slug="telkom-bpjs-ketenagakerjaan-layanan-digital-pekerja",cat="Nasional",color="#15803d",
title="Telkom dan BPJS Ketenagakerjaan Sepakat Kembangkan Layanan Digital Pekerja",
desc="Telkom dan BPJS Ketenagakerjaan menandatangani MoU transformasi digital untuk meningkatkan layanan dan memperluas perlindungan pekerja Indonesia.",
paras=[
"PT Telkom Indonesia dan BPJS Ketenagakerjaan menjajaki kerja sama strategis dalam transformasi digital dan peningkatan perlindungan ketenagakerjaan. Langkah awalnya ditandai penandatanganan Nota Kesepahaman atau MoU pada Senin (7/12/2026), menurut keterangan yang dilaporkan media pada 9 Desember 2026.",
"Penandatanganan dilakukan Direktur Utama Telkom Nanang Hendarno dan Direktur Utama BPJS Ketenagakerjaan Saiful Hidayat. Kolaborasi ini disebut bertujuan mengoptimalkan teknologi digital untuk meningkatkan kualitas layanan, memperluas jangkauan kepesertaan, dan memperkuat perlindungan pekerja Indonesia.",
"BPJS Ketenagakerjaan menyebut kerja sama tersebut sejalan dengan sasaran Coverage, Care, dan Credibility serta mendukung perlindungan pekerja yang terintegrasi dan berkesinambungan.",
"MoU merupakan langkah awal penjajakan, sehingga bentuk layanan baru yang konkret masih menunggu tindak lanjut kedua institusi. Peserta disarankan tetap menggunakan aplikasi dan kanal resmi BPJS Ketenagakerjaan untuk layanan kepesertaan dan klaim."],
sources=[("Gudang Berita - Telkom dan BPJS Ketenagakerjaan","https://gudangberita.co.id/telkom-dan-bpjs-ketenagakerjaan-sepakat-kembangkan-layanan-digital-untuk-pekerja/"),("IDN News - Telkom dan BPJS Ketenagakerjaan","https://idnnews.co.id/telkom-dan-bpjs-ketenagakerjaan-sepakat-kembangkan-layanan-digital-untuk-pekerja/")]),
dict(slug="jadwal-salat-jakarta-hari-ini-9-desember-2026",cat="Layanan",color="#065f46",
title="Jadwal Salat Jakarta Hari Ini 9 Desember 2026: Subuh 04.08, Magrib 18.02 WIB",
desc="Jadwal salat Jakarta Rabu 9 Desember 2026 menurut rujukan Kemenag: Subuh 04.08, Zuhur 11.48, Asar 15.14, Magrib 18.02, Isya 19.18 WIB.",
paras=[
"Jadwal salat Jakarta hari ini, Rabu (9/12/2026), menurut data yang merujuk Kementerian Agama adalah Imsak 03.58, Subuh 04.08, Terbit 05.27, Zuhur 11.48, Asar 15.14, Magrib 18.02, dan Isya 19.18 WIB.",
"Waktu tersebut adalah jadwal untuk wilayah Jakarta dengan zona Waktu Indonesia Barat. Jadwal di kota lain berbeda mengikuti posisi geografis dan zona waktu setempat, sehingga pembaca di luar Jakarta perlu memeriksa jadwal kotanya masing-masing.",
"Perbedaan satu hingga beberapa menit dapat muncul antar-sumber karena titik koordinat dan pembulatan perhitungan. Untuk salat berjemaah, ikuti pengumuman masjid terdekat.",
"Jadwal salat resmi dapat diperiksa melalui layanan Direktorat Jenderal Bimbingan Masyarakat Islam Kementerian Agama dengan memilih provinsi serta kabupaten atau kota tujuan."],
sources=[("Jadwal Sholat Indonesia - Jakarta","https://jadwalsholatindonesia.com/jakarta/"),("Hikmal - Prayer Times Kota Jakarta","https://apps.hikmal.id/prayer-times/kota-jakarta")]),
dict(slug="pemilihan-wapres-mpr-11-desember-2026-puan-megawati-prabowo",cat="Politik",color="#7c3aed",
title="Jelang Pemilihan Wapres 11 Desember, Puan Beri Sinyal Megawati Bertemu Prabowo",
desc="Puan Maharani memberi sinyal Megawati Soekarnoputri akan bertemu Presiden Prabowo sebelum sidang MPR pemilihan wapres Jumat 11 Desember 2026.",
paras=[
"Ketua DPP PDI Perjuangan Puan Maharani memberi sinyal Ketua Umum PDIP Megawati Soekarnoputri akan bertemu Presiden Prabowo Subianto menjelang sidang paripurna MPR untuk memilih wakil presiden. Kemungkinan pertemuan itu dibuka sebelum sidang Jumat (11/12/2026), meski waktu dan tempatnya belum diungkapkan, menurut laporan media pada 9 Desember 2026.",
"Puan menyampaikan sinyal tersebut di Kompleks Parlemen, Senayan, Jakarta, Selasa (8/12/2026). Ditanya soal dukungan PDIP, ia mengatakan partainya masih mencermati perkembangan hingga mendekati hari pelaksanaan.",
"Dua nama calon wakil presiden yang dilaporkan diajukan Presiden Prabowo adalah Menteri Pertanian Andi Amran Sulaiman sebagai calon nomor satu dan Sugiono sebagai calon nomor dua. Mekanisme pemilihan disebut mengutamakan musyawarah untuk mufakat, dan pemungutan suara ditempuh apabila kesepakatan tidak tercapai.",
"Sidang paripurna MPR dilaporkan dijadwalkan dibuka pukul 09.00 WIB pada 11 Desember 2026, dengan skenario berjenjang dari musyawarah hingga pemungutan suara. Perkembangan resmi perlu diikuti dari pengumuman MPR."],
sources=[("KuninganID - Puan Beri Sinyal Megawati Bertemu Prabowo","https://kuninganid.com/puan-sinyal-megawati-bertemu-prabowo-pemilihan-wapres/"),("Cempa - Tiga Skenario Pemilihan Wapres","https://cempa.id/tiga-skenario-pemilihan-wapres-11-desember-2026/")]),
]
def e(s): return html.escape(str(s),quote=True)
def layout(title,desc,body,path="",article=False):
    title=title.upper()
    can=f"{BASE}/{path}"; pre="../" if article else ""
    schema=""
    if article:
        d={"@context":"https://schema.org","@type":"NewsArticle","headline":title,"description":desc,
        "datePublished":ISO,"dateModified":ISO,"author":{"@type":"Organization","name":"Berita Viral Hari Ini"},
        "publisher":{"@type":"Organization","name":"Berita Viral Hari Ini"},"mainEntityOfPage":can}
        schema='<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+"</script>"
    return (f'<!doctype html><html lang="id"><head><meta charset="utf-8">'
    f'<meta name="viewport" content="width=device-width,initial-scale=1">'
    f'<title>{e(title)} | BERITA VIRAL HARI INI</title><meta name="description" content="{e(desc)}">'
    f'<link rel="canonical" href="{can}"><meta property="og:title" content="{e(title)}">'
    f'<meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{"article" if article else "website"}">'
    f'<link rel="stylesheet" href="{pre}assets/style.css">{schema}</head><body>'
    f'<header><a class="logo" href="{pre}index.html">Berita Viral Hari Ini</a>'
    f'<nav><a href="{pre}index.html">Beranda</a><a href="{pre}tentang.html">Tentang</a><a href="{pre}privasi.html">Privasi</a></nav></header>'
    f'<main>{body}</main><footer>© 2026 Berita Viral Hari Ini. Ringkasan berita viral Indonesia dengan tautan sumber.</footer></body></html>')
def banner(a):
    return (f'<svg viewBox="0 0 800 300" role="img" aria-label="Ilustrasi {e(a["cat"])}">'
    f'<rect width="800" height="300" fill="{a["color"]}"/><circle cx="650" cy="60" r="120" fill="#fff" opacity=".15"/>'
    f'<text x="48" y="140" font-size="52" font-family="Arial" font-weight="700" fill="white">{e(a["cat"])}</text>'
    f'<text x="50" y="190" font-size="24" font-family="Arial" fill="#eef">Berita Viral Hari Ini • {DATE}</text></svg>')
def build():
    adir=os.path.join(ROOT,"articles")
    if os.path.isdir(adir): shutil.rmtree(adir)
    os.makedirs(adir); os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    css=("body{font-family:Arial,sans-serif;margin:0;color:#111827;background:#f8fafc;line-height:1.65}"
    "header{background:#b91c1c;color:#fff;padding:16px 5%;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}"
    "header a{color:#fff;text-decoration:none;margin-right:16px}.logo{font-weight:800;font-size:22px}"
    "main{max-width:900px;margin:auto;padding:24px 18px 48px}article,.card{background:#fff;border-radius:14px;padding:22px;margin:18px 0;box-shadow:0 2px 12px #0001}"
    "h1{line-height:1.25}.tag{color:#b91c1c;font-weight:700;text-transform:uppercase;font-size:13px}"
    "svg{width:100%;height:auto;border-radius:12px}a{color:#b91c1c}footer{text-align:center;padding:24px;color:#475569}")
    open(os.path.join(ROOT,"assets/style.css"),"w").write(css)
    cards=""
    for i,a in enumerate(A):
        rel=[x for j,x in enumerate(A) if j!=i][:3]
        relhtml="".join(f'<li><a href="{x["slug"]}.html">{e(x["title"].upper())}</a></li>' for x in rel)
        src="".join(f'<li><a href="{e(u)}" rel="noopener noreferrer" target="_blank">{e(n)}</a></li>' for n,u in a["sources"])
        paras="".join(f"<p>{e(p)}</p>" for p in a["paras"])
        body=(f'<article><p class="tag">{e(a["cat"])} • {DATE}</p><h1>{e(a["title"].upper())}</h1>{banner(a)}'
        f'<p><strong>{e(a["desc"])}</strong></p>{paras}<h2>Sumber</h2><ul>{src}</ul>'
        f'<h2>Berita viral lainnya</h2><ul>{relhtml}</ul></article>')
        open(os.path.join(adir,a["slug"]+".html"),"w").write(
            layout(a["title"],a["desc"],body,f'articles/{a["slug"]}.html',True))
        cards+=(f'<div class="card"><p class="tag">{e(a["cat"])} • {DATE}</p>'
        f'<h2><a href="articles/{a["slug"]}.html">{e(a["title"].upper())}</a></h2><p>{e(a["desc"])}</p></div>')
    home=(f'<h1>BERITA VIRAL HARI INI, {DATE.upper()}</h1><p>Berita paling ramai dicari di Indonesia hari ini: '
    f'nasional, bola, ekonomi, cuaca, dan layanan publik. Setiap artikel ditulis ulang secara orisinal dan dilengkapi tautan sumber.</p>{cards}')
    open(os.path.join(ROOT,"index.html"),"w").write(layout(
        f"Berita Viral Hari Ini {DATE}: Nasional, Bola, Ekonomi, Cuaca",
        "Berita viral Indonesia hari ini 9 Desember 2026: kaus ACAB Kombes Iman, KPI Pagi-Pagi Ambyar, SBY soal wapres, Cellebrite, jadwal Persib, dan BSU.",home))
    tentang=("<article><h1>TENTANG BERITA VIRAL HARI INI</h1><p>Berita Viral Hari Ini merangkum topik yang ramai dicari "
    "masyarakat Indonesia setiap hari, mulai dari berita nasional, sepak bola, ekonomi, cuaca, hingga layanan publik.</p>"
    "<p>Artikel ditulis ulang dengan bahasa sendiri, mengatribusikan klaim kepada sumbernya, dan menyertakan tautan sumber "
    "agar pembaca dapat memeriksa laporan aslinya. Kami tidak mengklaim sebagai media arus utama dan menyarankan pembaca "
    "mengikuti pengumuman resmi untuk keputusan penting.</p></article>")
    open(os.path.join(ROOT,"tentang.html"),"w").write(layout("Tentang Kami","Tentang Berita Viral Hari Ini dan cara kami merangkum berita dengan sumber.",tentang,"tentang.html"))
    privasi=("<article><h1>KEBIJAKAN PRIVASI</h1><p>Situs ini adalah halaman statis dan tidak meminta pembaca membuat akun "
    "atau mengirim data pribadi. Tautan sumber mengarah ke situs pihak ketiga yang memiliki kebijakan privasi masing-masing.</p>"
    "<p>Bila iklan atau analitik ditambahkan di kemudian hari, kebijakan ini akan diperbarui untuk menjelaskan layanan yang digunakan.</p></article>")
    open(os.path.join(ROOT,"privasi.html"),"w").write(layout("Kebijakan Privasi","Kebijakan privasi Berita Viral Hari Ini.",privasi,"privasi.html"))
    open(os.path.join(ROOT,"404.html"),"w").write(layout("Halaman Tidak Ditemukan","Halaman tidak ditemukan.",
        '<article><h1>404</h1><p>Halaman tidak ditemukan. <a href="index.html">Kembali ke beranda</a>.</p></article>',"404.html"))
    urls=["", "tentang.html","privasi.html"]+[f'articles/{a["slug"]}.html' for a in A]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm+="".join(f"<url><loc>{BASE}/{u}</loc><lastmod>{ISO}</lastmod></url>\n" for u in urls)+"</urlset>\n"
    open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
    open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(ROOT,".nojekyll"),"w").write("")
    readme=("# Berita Viral Hari Ini\n\nBlog berita viral Indonesia. Artikel orisinal hasil ringkasan "
    f"topik trending {DATE}, masing-masing dengan tautan sumber.\n\nTarget URL: {BASE}/\n\n"
    "Bangun ulang: `python3 build.py`\n")
    open(os.path.join(ROOT,"README.md"),"w").write(readme)
    print(f"Built {len(A)} articles")
if __name__=="__main__": build()
