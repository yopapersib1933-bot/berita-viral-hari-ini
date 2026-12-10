#!/usr/bin/env python3
"""Build Berita Viral Hari Ini - original summaries of 9 Dec 2026 trending news.
All factual claims attributed; source links included per article."""
import html, json, os, shutil
BASE="https://yopapersib1933-bot.github.io/berita-viral-hari-ini"
ROOT=os.path.dirname(os.path.abspath(__file__))
DATE="10 Desember 2026"; ISO="2026-12-10"
A=[
dict(slug="korban-phk-jkp-100-persen-upah-6-bulan-2026",cat="Ekonomi",color="#047857",
title="Korban PHK Berupah di Bawah Rp2,3 Juta Disiapkan Terima 100 Persen Upah 6 Bulan",
desc="Pemerintah menyiapkan aturan JKP baru: pekerja berupah di bawah Rp2,3 juta yang terkena PHK menerima 100 persen upah selama 6 bulan, menurut Menko Perekonomian Airlangga Hartarto.",
paras=[
"Pemerintah tengah menyiapkan perubahan manfaat Jaminan Kehilangan Pekerjaan atau JKP bagi pekerja yang terkena pemutusan hubungan kerja. Menteri Koordinator Bidang Perekonomian Airlangga Hartarto menyampaikan pekerja dengan upah di bawah Rp2,3 juta akan mendapatkan manfaat sebesar 100 persen dari upahnya selama enam bulan, menurut laporan media pada Rabu (9/12/2026).",
"Airlangga menjelaskan skema tersebut disesuaikan dengan kelompok upah. Pekerja dengan upah antara Rp3,83 juta hingga Rp5 juta disebut akan memperoleh manfaat JKP sebesar 60 persen dari upah selama enam bulan.",
"Ketentuan perubahan manfaat JKP itu akan dituangkan dalam Peraturan Pemerintah yang saat ini masih dalam tahap persiapan, kata Airlangga. Karena itu, pekerja perlu menunggu aturan resmi terbit untuk mengetahui syarat, tata cara klaim, dan waktu berlakunya secara pasti.",
"Kebijakan ini dilaporkan sebagai bagian dari rangkaian stimulus dan perlindungan pekerja yang disiapkan pemerintah untuk 2027, bersama program magang nasional, program vokasi, serta diskon iuran Jaminan Kecelakaan Kerja dan Jaminan Kematian bagi pekerja bukan penerima upah, menurut laporan Fortune Indonesia.",
"Dalam pemberitaan yang sama, pemerintah juga menyebut Bantuan Subsidi Upah 2026 telah disiapkan dan diharapkan mulai disalurkan setelah 14 Desember 2026. Pembaca yang menunggu BSU maupun JKP disarankan memeriksa pengumuman resmi kementerian terkait dan BPJS Ketenagakerjaan, bukan tautan pendaftaran tidak resmi."],
sources=[("NTV News - Pemerintah Siapkan Aturan Korban PHK Terima 100 Persen Upah Selama 6 Bulan","https://www.ntvnews.id/ekonomi/01130050/pemerintah-siapkan-aturan-korban-phk-terima-100-persen-upah-selama-6-bulan-ini-syaratnya"),("Fortune Indonesia - Pemerintah Siapkan Stimulus Ekonomi 2027, dari JKP hingga PPN DTP","https://www.fortuneidn.com/news/pemerintah-menyiapkan-sejumlah-stimulus-untuk-menjaga-pertumbuhan-ekonomi-nasional-pada-2027-00-6cmtl-42h0r2")]),
dict(slug="ibunda-kris-dayanti-yuni-shara-dimakamkan-jeruk-purut",cat="Hiburan",color="#be185d",
title="Ibunda Kris Dayanti dan Yuni Shara Dimakamkan di TPU Jeruk Purut Hari Ini",
desc="Rochma Widadiningsih, ibunda Kris Dayanti dan Yuni Shara, dimakamkan di TPU Jeruk Purut Jakarta Selatan Rabu 9 Desember 2026 setelah wafat Selasa sore pada usia 76 tahun.",
paras=[
"Suasana duka menyelimuti pemakaman Rochma Widadiningsih, ibunda penyanyi Kris Dayanti dan Yuni Shara, di Tempat Pemakaman Umum Jeruk Purut, Jakarta Selatan, Rabu (9/12/2026) pagi. Keluarga dan pelayat mengantar almarhumah ke tempat peristirahatan terakhir, menurut laporan media hiburan.",
"Rochma Widadiningsih yang akrab disapa Mama Yaya meninggal dunia pada Selasa (8/12/2026) sekitar pukul 16.11 WIB di Rumah Sakit Mayapada Lebak Bulus, Jakarta Selatan, pada usia 76 tahun, menurut pengumuman keluarga yang dikutip sejumlah media.",
"Jenazah dilaporkan tiba di TPU Jeruk Purut sekitar pukul 09.40 WIB setelah disalatkan di dekat rumah duka di kawasan Pondok Labu. Kris Dayanti dan Yuni Shara tampak mengawal prosesi bersama keluarga besar.",
"Atta Halilintar dilaporkan ikut turun ke liang lahat untuk mengazankan jenazah. Raul Lemos juga dilaporkan datang ke area pemakaman dan memanjatkan doa di pusara almarhumah setelah prosesi utama selesai.",
"Sejumlah laporan menyebut almarhumah memiliki riwayat stroke dan sempat menjalani perawatan karena masalah kesehatan. Keluarga memasuki masa berkabung secara privat setelah rangkaian pemakaman selesai pada Rabu siang."],
sources=[("iNews - Profil Rochma Widadiningsih, Ibunda KD dan Yuni Shara Meninggal Dunia di Usia 76 Tahun","https://beta.inews.co.id/amp/lifestyle/seleb/profil-rochma-widadiningsih-ibunda-kd-dan-yuni-shara-meninggal-dunia-di-usia-76-tahun"),("Haibunda - Ibunda Krisdayanti Meninggal, Aurel Ungkap Kondisi Terakhir Sang Nenek","https://www.haibunda.com/moms-life/20261209100022-76-401509/ibunda-krisdayanti-meninggal-aurel-ungkap-kondisi-terakhir-sang-nenek")]),
dict(slug="helikopter-jatuh-jayawijaya-pilot-tewas-1-kru-dicari",cat="Nasional",color="#991b1b",
title="Helikopter Jatuh di Jayawijaya: 3 Penumpang Selamat, Pilot Tewas, 1 Kru Dicari",
desc="Helikopter Bell 206L PK-IWD jatuh di Jayawijaya Papua Pegunungan; tiga penumpang selamat dievakuasi ke Wamena, pilot meninggal, satu kru masih dicari tim SAR gabungan.",
paras=[
"Tim SAR gabungan mengevakuasi tiga penumpang selamat dari kecelakaan helikopter Bell 206L bernomor registrasi PK-IWD di Kabupaten Jayawijaya, Papua Pegunungan, menyusul pembaruan operasi pada Rabu (9/12/2026) pagi, menurut laporan TRT Indonesia.",
"Helikopter yang dioperasikan PT Intan Angkasa Air Service itu jatuh di Desa Onggobaga, Distrik Bipri, pada Selasa (8/12/2026) sekitar pukul 10.00 WIT. Pesawat membawa lima orang: dua kru dan tiga penumpang karyawan PT Palapa Timur Telematika, berdasarkan kronologi Basarnas yang dikutip media.",
"Pilot Kapten Edwin dilaporkan meninggal dunia dan ditemukan tertimpa badan helikopter. Jenazahnya belum dapat dievakuasi karena terjepit badan pesawat di lokasi dekat tebing, sementara satu kru bernama Andre masih dalam pencarian hingga Rabu.",
"Korban selamat terakhir dilaporkan dievakuasi pada Rabu pagi pukul 06.40 WIT ke Wamena, menyusul dua penumpang lain yang lebih dulu dievakuasi pada Selasa sore. Operasi pencarian dan evakuasi dilanjutkan dengan memperhatikan cuaca dan keselamatan personel.",
"Indikasi awal yang disampaikan Kantor SAR Jayapura menyebut baling-baling helikopter diduga mengenai pepohonan saat penerbangan kembali menuju Wamena. Penyebab resmi belum ditetapkan dan masih menunggu penyelidikan otoritas terkait, termasuk Komite Nasional Keselamatan Transportasi."],
sources=[("TRT Indonesia - Tim SAR Evakuasi Tiga Korban Selamat Helikopter Bell 206L di Jayawijaya","https://www.trtindonesia.com/article/fc5a3edc44b7"),("Koran Papua - Hari Kedua Pencarian Helikopter Jatuh di Jayawijaya, Satu Korban Masih Hilang","https://koranpapua.id/2026/12/09/hari-kedua-pencarian-helikopter-jatuh-di-jayawijaya-satu-korban-masih-hilang/")]),
dict(slug="prabowo-resmikan-pabrik-baterai-karawang-9-desember-2026",cat="Ekonomi",color="#166534",
title="Prabowo Resmikan Pabrik Baterai Kendaraan Listrik di Karawang Hari Ini",
desc="Presiden Prabowo meresmikan pabrik baterai kendaraan listrik CATIB di Karawang Rabu 9 Desember 2026, kapasitas awal 6,9 GWh dan menyerap sekitar 3.000 pekerja.",
paras=[
"Presiden Prabowo Subianto meresmikan pabrik baterai kendaraan listrik di Karawang, Jawa Barat, pada Rabu (9/12/2026) siang. Dalam acara yang sama, Prabowo juga melakukan peletakan batu pertama pembangunan smelter berbasis teknologi High Pressure Acid Leaching atau HPAL konsorsium Antam, IBC, dan CATL Group, menurut siaran Sekretariat Presiden yang dikutip sejumlah media.",
"Pabrik tersebut dioperasikan PT Contemporary Amperex Technology Indonesia Battery atau CATIB, perusahaan patungan konsorsium asal China yang terdiri dari CATL, Brunp, dan Lygend dengan PT Aneka Tambang Tbk melalui Indonesia Battery Corporation. Fasilitas ini disebut sebagai ekosistem baterai kendaraan listrik terintegrasi ketiga di Indonesia.",
"Kapasitas produksi tahap awal pabrik dilaporkan sebesar 6,9 gigawatt-jam atau GWh per tahun, dengan rencana pengembangan hingga sekitar 15 GWh. Menteri Koordinator Bidang Hilirisasi dan Energi Bahlil Lahadalia menyampaikan target pembangunan tambahan sekitar 9 sampai 10 GWh pada 2027, menurut laporan Investor Daily.",
"Soal nilai investasi, laporan media berbeda. NTV News dan Investor Daily menyebut investasi awal 670 juta dolar AS atau sekitar Rp12,3 triliun, sedangkan laporan lain menyebut sekitar Rp7 triliun untuk pabrik berkapasitas 6,9 GWh. Pembaca perlu membedakan angka investasi proyek terintegrasi dengan nilai fasilitas pabriknya.",
"Pabrik CATIB dilaporkan menyerap sekitar 3.000 tenaga kerja dan memproduksi sel baterai untuk kendaraan listrik serta sistem penyimpanan energi. Smelter HPAL di Halmahera, Maluku Utara, dirancang menghasilkan mixed hydroxide precipitate dengan kapasitas setara 55.000 ton per tahun dan ditargetkan mulai berproduksi pada 2028, menurut laporan media."],
sources=[("NTV News - Prabowo Resmikan Pabrik Baterai EV Ketiga di Karawang","https://www.ntvnews.id/ekonomi/01129996/tok-prabowo-resmikan-pabrik-baterai-ev-ketiga-di-karawang-investasi-rp1233-triliun"),("Investor Daily - Pabrik Baterai EV Ketiga di Indonesia Diresmikan","https://investor.id/business/465095/pabrik-baterai-ev-ketiga-di-indonesia-diresmikan-investasi-rp-123-triliun")]),
dict(slug="bantuan-pangan-beras-sphp-dipercepat-desember-2026",cat="Ekonomi",color="#047857",
title="Bantuan Pangan dan Beras SPHP Dipercepat, Stok Diklaim Aman 6-7 Bulan",
desc="Prabowo meminta penyaluran bantuan pangan dan beras SPHP dipercepat jelang Natal 2026; Menko Pangan menyebut stok beras, ayam, telur, jagung, dan ikan aman 6-7 bulan.",
paras=[
"Presiden Prabowo Subianto meminta penyaluran bantuan pangan dan beras program Stabilisasi Pasokan dan Harga Pangan atau SPHP dipercepat. Arahan itu disampaikan dalam rapat terbatas kesiapan pangan di Istana Merdeka, Jakarta, dan diungkapkan Menteri Koordinator Bidang Pangan Zulkifli Hasan kepada wartawan pada Selasa (8/12/2026), menurut laporan media pada Rabu (9/12/2026).",
"Zulkifli menyatakan stok beras, ayam, telur, jagung, dan ikan saat ini cukup untuk memenuhi kebutuhan sekitar enam sampai tujuh bulan ke depan. Ia menyebut persediaan dari Natal dan Tahun Baru sampai Lebaran diharapkan aman.",
"Meski stok diklaim aman, pemerintah mengantisipasi penurunan produksi padi pada Desember 2026 dan Januari 2027 karena musim tanam berlangsung di musim hujan. Panen diperkirakan baru dimulai pada Februari 2027, sehingga percepatan distribusi dinilai penting agar harga tidak keburu naik.",
"Pemerintah juga dilaporkan telah menetapkan bantuan pangan senilai Rp1 juta bagi 33,2 juta kepala keluarga, dan penyalurannya belum menjangkau separuh penerima sehingga perlu dikebut. Laporan lain menyebut bantuan beras 10 kilogram disalurkan kepada 33,24 juta keluarga penerima manfaat.",
"Masyarakat diimbau memantau pengumuman resmi pemerintah daerah dan Bulog mengenai jadwal penyaluran di wilayahnya, serta waspada terhadap pihak yang meminta biaya atau data pribadi dengan mengatasnamakan bantuan pangan."],
sources=[("Kawula.id - Prabowo Minta Bantuan Pangan dan Beras SPHP Dipercepat","https://kawula.id/prabowo-minta-bantuan-pangan-dan-beras-sphp-dipercepat-jelang-natal-2026"),("Libas Jatim - Stok Ayam Telur dan Beras Aman, Prabowo Minta Bantuan Pangan Dipercepat","https://libasjatim.com/stok-ayam-telur-dan-beras-aman-prabowo-minta-bantuan-pangan-dipercepat/")]),
dict(slug="banjir-rob-jakarta-utara-9-11-desember-2026-bpbd",cat="Cuaca",color="#0369a1",
title="Waspada Banjir Rob Jakarta Utara 9-11 Desember 2026, Ini Imbauan BPBD",
desc="BPBD DKI Jakarta memperingatkan potensi banjir rob di pesisir Jakarta Utara pada 9-11 Desember 2026 akibat pasang maksimum, puncak diperkirakan pagi hingga siang.",
paras=[
"Warga pesisir Jakarta Utara diminta meningkatkan kewaspadaan terhadap potensi banjir rob pada 9 sampai 11 Desember 2026. Badan Penanggulangan Bencana Daerah atau BPBD DKI Jakarta mengeluarkan peringatan menyusul fenomena pasang maksimum air laut, menurut keterangan BPBD yang dilaporkan media pada Rabu (9/12/2026).",
"Informasi peringatan disampaikan berdasarkan pemberitahuan Badan Meteorologi, Klimatologi, dan Geofisika atau BMKG. BMKG Stasiun Meteorologi Kelas I Maritim Tanjung Priok memperkirakan puncak pasang maksimum berlangsung pada pukul 06.00 sampai 13.00 WIB, menurut laporan yang mengutip BPBD Jakarta Utara.",
"Dinas Sumber Daya Air DKI Jakarta sebelumnya menyebut sejumlah kawasan yang perlu waspada antara lain Tanjungan, Muara Angke, Muara Baru, Pasar Ikan, Ancol Marina dan Jakarta International Stadium, Tanjung Priok dan Kali Baru, serta Marunda. Sebanyak 194 unit pompa stasioner di 71 lokasi disiagakan untuk mendukung penanganan genangan di Jakarta Utara.",
"BPBD mengingatkan masyarakat memperhatikan perubahan cuaca dan kondisi permukaan air laut selama periode peringatan. Warga yang menemukan potensi genangan atau banjir diminta melaporkannya melalui aplikasi JAKI, dan untuk situasi darurat menghubungi layanan Jakarta Siaga 112.",
"Peringatan ini bersifat kewaspadaan dini dan hasil pemodelan pasang dapat berubah mengikuti dinamika kondisi pesisir. Pantau informasi resmi BPBD DKI Jakarta dan BMKG sebelum beraktivitas di kawasan pesisir."],
sources=[("Lensa Hukum - BPBD Peringatkan Ancaman Banjir Rob di Jakarta Utara","https://lensahukum.co.id/bpbd-peringatkan-banjir-rob-jakarta-utara"),("Dinas SDA Jakarta - Hadapi Potensi Rob Desember, 194 Pompa Disiagakan","https://dsda.jakarta.go.id/detail-artikel/hadapi-potensi-rob-desember-194-pompa-disiagakan-di-pesisir-jakarta-utara/210")]),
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
dict(slug="kapolri-39-aksi-papua-hoaks-kendari-8-tersangka-ditahan",cat="Nasional",color="#b91c1c",
title="Kapolri Ungkap 39 Aksi di 5 Provinsi Papua, 8 Tersangka Hoaks Kendari Ditahan",
desc="Kapolri Jenderal Suyudi Ario Seto menyebut kerusuhan Kendari memicu 39 aksi di lima provinsi Papua, dan delapan tersangka penyebaran hoaks telah ditahan sementara dua orang masih buron.",
paras=[
"Kapolri Jenderal Suyudi Ario Seto mengungkapkan kerusuhan di Kendari, Sulawesi Tenggara, memicu 39 aksi massa di lima provinsi di Tanah Papua. Aksi tersebut tersebar di 65 titik pada 15 kabupaten dan kota, kata Suyudi dalam acara Silaturahmi Kamtibmas Menyambut Natal dan Tahun Baru di Papua, Rabu (9/12/2026), menurut laporan Channel9.id.",
"Menurut Suyudi, situasi di Papua meluas akibat penyebaran informasi palsu mengenai 18 mahasiswa Papua yang dikabarkan tewas saat berunjuk rasa di Kendari. Ia menyatakan kabar mengenai 18 orang yang disebut meninggal dunia di mes mahasiswa di Kendari ternyata tidak sesuai fakta setelah dilakukan pengecekan.",
"Polri juga mengumumkan perkembangan penanganan kasus penyebaran berita bohong tersebut. Suyudi menyatakan 10 orang telah ditetapkan sebagai tersangka, delapan di antaranya sudah ditahan, sedangkan dua orang lainnya masih dalam pencarian atau masuk daftar pencarian orang, menurut laporan media pada 9 Desember 2026.",
"Sebelumnya, Kepala Divisi Humas Polri Irjen Johnny Eddizon Isir menyampaikan total korban meninggal dunia akibat kerusuhan di sejumlah wilayah Papua mencapai 62 orang, dengan jumlah terbanyak tercatat di Kota Wamena, Kabupaten Jayawijaya. Ia juga menyebut sekitar 69 orang terluka dan 11.111 warga mengungsi, menurut keterangan pers di Polda Papua pada Jumat (4/12/2026).",
"Suyudi turut menyoroti penyebaran konten provokatif di media sosial yang dinilai memperkeruh situasi. Masyarakat diimbau memeriksa kebenaran informasi dari sumber resmi sebelum membagikannya, terutama kabar yang menyangkut korban jiwa dan kerusuhan."],
sources=[("Channel9.id - Kapolri Ungkap Kerusuhan Kendari Picu 39 Aksi di 5 Provinsi Papua","https://channel9.id/kapolri-ungkap-kerusuhan-kendari-picu-39-aksi-di-5-provinsi-papua/"),("News Online - Hoaks 18 Mahasiswa Papua Tewas di Kendari, 8 Tersangka Ditahan, 2 Buron","https://nwonline.or.id/hoaks-mahasiswa-papua-kendari-8-tersangka-ditahan/")]),
dict(slug="rendy-hermawan-tangan-kanan-the-doctor-ditangkap-soetta",cat="Hukum",color="#7c2d12",
title="Rendy Hermawan Tangan Kanan The Doctor Ditangkap di Bandara Soekarno-Hatta",
desc="Polri menangkap Rendy Hermawan, buronan kasus narkoba dan pencucian uang jaringan Ko Erwin, di Bandara Soekarno-Hatta setelah tiba dari Bangkok, Thailand.",
paras=[
"Pelarian Rendy Hermawan (25), buronan kasus narkotika dan tindak pidana pencucian uang jaringan Erwin Iskandar alias Ko Erwin, berakhir di Bandara Internasional Soekarno-Hatta, Tangerang, Banten. Rendy diduga menjadi tangan kanan bandar narkoba Andre Fernando alias The Doctor, menurut keterangan Polri yang dilaporkan media pada Rabu (9/12/2026).",
"Kepala Divisi Hubungan Internasional Polri Irjen Untung Widyatmoko membenarkan penangkapan tersebut merupakan hasil kerja sama NCB Interpol Indonesia dengan Direktorat Tindak Pidana Narkoba Bareskrim Polri. Rendy ditangkap sesaat setelah pesawat yang ditumpanginya dari Thailand mendarat di Indonesia.",
"Direktur Tindak Pidana Narkoba Bareskrim Polri Brigjen Kristian Parluhutan Siagian menjelaskan penangkapan bermula dari informasi Atase Polri di Bangkok mengenai red notice atas nama Rendy yang bertolak menuju Indonesia. Tim gabungan kemudian melakukan penindakan di Terminal 3 Internasional dan mengamankan Rendy bersama seorang perempuan berinisial IDP yang berstatus saksi, sekitar pukul 01.15 WIB pada Senin (7/12/2026).",
"Dari tangan Rendy, penyidik menyita dua unit telepon seluler, satu paspor, tiga kartu kredit, satu kartu ATM, uang tunai 12.440 baht Thailand, dan uang tunai Rp150 ribu, menurut laporan media. Polisi kini mendalami dugaan perannya dalam aliran dana jaringan narkotika tersebut.",
"Dari pemeriksaan awal, Rendy mengaku mendapat perintah dari Andre Fernando alias The Doctor untuk menyiapkan rekening penampung dana. Rendy kemudian meminta Priyo Handoko membuat rekening menggunakan identitas Muhammad Rikki dengan imbalan Rp5 juta, kata Kristian. Andre sebelumnya telah ditangkap di Malaysia dan disebut memasok narkotika, termasuk sabu, etomidate, dan happy water, kepada jaringan Ko Erwin."],
sources=[("NTV News - Polri Tangkap Buronan Kasus TPPU Jaringan Narkoba Koko Erwin di Bandara Soekarno-Hatta","https://www.ntvnews.id/news/01130030/polri-tangkap-buronan-kasus-tppu-jaringan-narkoba-koko-erwin-di-bandara-soekarno-hatta"),("AFU.id - Tangan Kanan Bandar Narkoba The Doctor Jaringan Ko Erwin Ditangkap di Bandara Soekarno-Hatta","https://afu.id/hukum-kriminal/tiba-dari-thailand-tangan-kanan-bandar-narkoba-the-doctor-jaringan-ko-erwin-ditangkap-di-bandara-soekarnohatta")]),
dict(slug="ruu-pidana-mati-disetujui-ke-paripurna-dpr-9-desember-2026",cat="Politik",color="#1e40af",
title="RUU Pidana Mati Disetujui Komisi III DPR Dibawa ke Paripurna, Atur Masa Percobaan 10 Tahun",
desc="Komisi III DPR dan pemerintah menyepakati RUU Tata Cara Pelaksanaan Pidana Mati dibawa ke rapat paripurna, dengan pengaturan masa percobaan 10 tahun dan peluang perubahan menjadi penjara seumur hidup.",
paras=[
"Komisi III DPR RI bersama pemerintah menyetujui Rancangan Undang-Undang tentang Tata Cara Pelaksanaan Pidana Mati untuk dibawa ke rapat paripurna guna disahkan menjadi undang-undang. Kesepakatan diambil dalam rapat kerja pengambilan keputusan tingkat I di Kompleks Parlemen, Senayan, Jakarta, Rabu (9/12/2026), dan seluruh fraksi menyatakan setuju, menurut laporan media.",
"Rapat dipimpin Wakil Ketua Komisi III DPR Ahmad Sahroni, yang mengetok palu persetujuan setelah fraksi-fraksi menyampaikan pandangan. Wakil Ketua Panitia Kerja Soedeson Tandra menyampaikan laporan hasil pembahasan bersama pemerintah, yang disebut mencakup 208 daftar inventarisasi masalah sejak panja dibentuk pada 24 November 2026.",
"Soedeson menjelaskan ada enam pokok pengaturan dalam RUU tersebut, antara lain penegasan dasar konstitusional dan asas penghormatan hak asasi manusia, definisi serta batasan waktu masa percobaan dan masa tunggu, mekanisme pembinaan terpidana, pemenuhan hak dan kewajiban, serta kesempatan menyampaikan pesan terakhir sebelum eksekusi.",
"Salah satu poin krusial adalah penilaian perilaku terpidana selama masa percobaan 10 tahun. Terpidana mati berpeluang mendapatkan perubahan pidana menjadi penjara seumur hidup apabila menunjukkan sikap dan perbuatan terpuji selama masa percobaan tersebut, menurut laporan pembahasan panja.",
"RUU ini disebut menjadi tindak lanjut Pasal 102 KUHP baru dan menggantikan aturan lama dari era 1964. Setelah disetujui di tingkat komisi, RUU dijadwalkan memasuki pembicaraan tingkat II pada rapat paripurna DPR terdekat, yang direncanakan pada pembukaan masa persidangan berikutnya, 7 Januari 2027. Persetujuan tingkat I ini belum menjadikannya undang-undang."],
sources=[("AFU.id - Komisi III DPR Setujui RUU Pidana Mati ke Paripurna","https://afu.id/hukum-kriminal/komisi-iii-dpr-setujui-ruu-pidana-mati-ke-paripurna-ini-enam-poin-krusial-yang-diatur-di-dalamnya"),("Owrite - Komisi III dan Pemerintah Sepakat RUU Tata Cara Pelaksanaan Pidana Mati Dibawa ke Paripurna","https://www.owrite.id/politik/2026/12/09/komisi-iii-dan-pemerintah-sepakat-ruu-tata-cara-pelaksanaan-pidana-mati-dibawa-ke-paripurna/")]),
dict(slug="prabowo-tegang-menanti-wapres-terpilih-11-desember-2026",cat="Politik",color="#7c3aed",
title="Prabowo Mengaku Ikut Tegang Menanti Wapres Terpilih di Sidang MPR 11 Desember",
desc="Presiden Prabowo mengaku ikut tegang menanti siapa wakil presiden terpilih antara Sugiono dan Andi Amran Sulaiman pada Sidang Paripurna MPR Jumat 11 Desember 2026.",
paras=[
"Presiden Prabowo Subianto mengaku ikut merasakan ketegangan menanti sosok yang akan resmi mendampinginya sebagai Wakil Presiden RI untuk sisa masa jabatan 2024-2029. Pernyataan bernada kelakar itu disampaikan Prabowo di sela sambutan peresmian pabrik ekosistem baterai kendaraan listrik di Karawang, Jawa Barat, Rabu (9/12/2026), menurut laporan Investor Daily.",
"Dalam sambutannya, Prabowo menyebut semua pihak sedang tegang menunggu dua hari lagi siapa yang menjadi wakil presiden, dan ia sendiri ikut tegang menanti siapa wakil presidennya. Ucapan tersebut disambut tawa dan tepuk tangan tamu undangan, menurut laporan media yang mengutip siaran Sekretariat Presiden.",
"Keputusan itu akan ditentukan dalam Sidang Paripurna MPR RI pada Jumat (11/12/2026). Dua kandidat yang diusulkan Presiden adalah Menteri Koordinator Bidang Pembangunan Manusia dan Kebudayaan Sugiono serta Menteri Pertanian Andi Amran Sulaiman.",
"Pemilihan wakil presiden untuk sisa masa jabatan 2024-2029 merupakan tindak lanjut amanat Pasal 8 ayat (2) Undang-Undang Dasar Negara Republik Indonesia Tahun 1945, yang memberi kewenangan kepada MPR memilih satu dari dua calon yang diusulkan Presiden, menurut laporan media.",
"Dalam kesempatan yang sama, Prabowo juga menyampaikan dirinya lebih memilih menghadiri peresmian proyek yang sudah selesai ketimbang peletakan batu pertama, dan berharap agenda peletakan batu pertama ke depan dapat diserahkan kepada wakil presiden terpilih. Hasil resmi tetap menunggu sidang paripurna MPR pada Jumat mendatang."],
sources=[("Investor Daily - Prabowo Mengaku Ikut Tegang Menanti Sosok Wapres Terpilih","https://investor.id/national/465105/prabowo-mengaku-ikut-tegang-menanti-sosok-wapres-terpilih"),("Holopis - Jelang Penetapan MPR soal Wapres, Prabowo: Saya Tegang","https://holopis.com/2026/12/09/jelang-penetapan-mpr-soal-wapres-prabowo-saya-tegang/")]),
dict(slug="diskon-tarif-tol-30-persen-27-ruas-nataru-2026-2027",cat="Layanan",color="#0369a1",
title="Diskon Tarif Tol 30 Persen di 27 Ruas saat Nataru, Ini Jadwal di Jawa dan Sumatra",
desc="Pemerintah menyiapkan diskon tarif tol 30 persen di 27 ruas selama libur Natal 2026 dan Tahun Baru 2027; di Jawa berlaku 21-22 dan 28 Desember, di Sumatra 21-22 dan 29 Desember 2026.",
paras=[
"Pemerintah melalui Kementerian Pekerjaan Umum menyiapkan diskon tarif tol sebesar 30 persen di 27 ruas jalan tol selama periode libur Natal 2026 dan Tahun Baru 2027. Kebijakan ini tersebar di wilayah Jabodetabek, Trans Jawa, Non-Trans Jawa, dan Trans Sumatra, menurut keterangan Sekretariat Negara.",
"Untuk wilayah Pulau Jawa, diskon berlaku pada 21-22 Desember 2026 dan 28 Desember 2026. Sementara itu, di wilayah Pulau Sumatra, diskon diberikan pada 21-22 Desember 2026 dan 29 Desember 2026, menurut pengumuman resmi Badan Pengatur Jalan Tol yang dikutip sejumlah media.",
"Di koridor Trans Jawa, ruas yang masuk program antara lain Jakarta-Cikampek, Jalan Layang Sheikh Mohamed Bin Zayed, Cikampek-Palimanan khusus Golongan I, Palimanan-Kanci, Batang-Semarang, dan Semarang Seksi ABC. Ruas Kanci-Pejagan dan Pejagan-Pemalang menerapkan diskon satu arah: 21 Desember untuk arah Cikampek Utama menuju Kalikangkung, dan 28 Desember untuk arah sebaliknya.",
"Sejumlah ruas Jabodetabek memiliki jadwal berbeda. Tol Cimanggis-Cibitung dan Kelapa Gading-Pulogebang memberikan diskon pada 25 Desember 2026 dan 1 Januari 2027, dengan ketentuan arah khusus untuk Cimanggis-Cibitung, menurut laporan NTV News.",
"Diskon hanya berlaku untuk transaksi nontunai menggunakan uang elektronik, dan untuk perjalanan jarak jauh dari gerbang tol asal hingga gerbang tol tujuan di koridor Trans Jawa dan Trans Sumatra, menurut keterangan BPJT. Pengguna jalan disarankan memastikan saldo uang elektronik cukup dan memeriksa ketentuan ruas yang akan dilalui sebelum berangkat."],
sources=[("Sekretariat Negara - Pemerintah Siapkan Diskon Tarif Tol 30 Persen di 27 Ruas saat Nataru","https://www.setneg.go.id/baca/index/pemerintah_siapkan_diskon_tarif_tol_30_persen_di_27_ruas_saat_nataru"),("NTV News - Jadwal Lengkap Diskon Tarif Tol 30 Persen saat Libur Nataru 2026/2027","https://www.ntvnews.id/news/01129803/jadwal-lengkap-diskon-tarif-tol-30-persen-saat-libur-nataru-20262027")]),
dict(slug="bsu-2026-tetap-rp900-ribu-sisa-rp300-ribu-januari-2027",cat="Ekonomi",color="#047857",
title="BSU 2026 Tetap Rp900 Ribu, Airlangga: Sisa Rp300 Ribu Cair Januari 2027",
desc="Menko Perekonomian Airlangga Hartarto memastikan BSU 2026 tidak dipangkas dan tetap Rp900.000; Rp600.000 untuk November-Desember 2026 dan sisa Rp300.000 dicairkan Januari 2027.",
paras=[
"Menteri Koordinator Bidang Perekonomian Airlangga Hartarto memastikan Bantuan Subsidi Upah atau BSU 2026 tidak mengalami pemangkasan dan tetap sebesar Rp900.000 per pekerja. Penegasan itu disampaikan Airlangga di Kantor Kemenko Perekonomian pada Selasa (8/12/2026) dan dilaporkan sejumlah media ekonomi pada 9 Desember 2026.",
"Menurut Airlangga, BSU dihitung Rp300.000 per bulan selama tiga bulan. Penyaluran sebesar Rp600.000 dilakukan untuk periode November-Desember 2026, sedangkan sisa Rp300.000 akan digeser dan diperkirakan cair pada Januari 2027 karena tahun anggaran 2026 segera berakhir.",
"Sebelumnya, Kementerian Ketenagakerjaan menetapkan nominal BSU periode kuartal IV-2026 sebesar Rp600.000 per pekerja yang dibayarkan sekaligus, tertuang dalam Peraturan Menteri Ketenagakerjaan Nomor 18 Tahun 2026 yang ditetapkan pada 4 Desember 2026. Aturan itu belum memuat ketentuan penyaluran sisa Rp300.000 pada 2027, sehingga mekanisme dan dasar hukumnya masih ditunggu, menurut laporan AFU.id.",
"BSU ditujukan bagi warga negara Indonesia peserta aktif BPJS Ketenagakerjaan hingga Agustus 2026 dengan batas upah tertentu, dan dikecualikan bagi aparatur sipil negara, prajurit TNI, dan anggota Polri, menurut ringkasan Fortune Indonesia.",
"Penyaluran Rp600.000 diharapkan mulai dilakukan setelah 14 Desember 2026 melalui bank-bank Himpunan Bank Milik Negara dan PT Pos Indonesia bagi penerima tanpa rekening bank tersebut. Pekerja diimbau memantau laman resmi BSU Kemnaker dan waspada terhadap tautan palsu yang meminta biaya atau kode OTP."],
sources=[("Fortune Indonesia - BSU 2026 Tetap Rp900 Ribu, Sisa Rp300 Ribu Cair 2027","https://www.fortuneidn.com/news/airlangga-tegaskan-bsu-2026-tetap-rp900-ribu-rp300-ribu-cair-januari-2027-00-6cmtl-d8skl8"),("Investor Daily - Airlangga Pastikan BSU Tetap Rp900.000, Sisa Rp300.000 Cair Januari 2027","https://investor.id/macroeconomy/464987/airlangga-pastikan-bsu-tetap-rp-900000-sisa-rp-300000-cair-januari-2027")]),
dict(slug="mk-tolak-pembalut-bebas-ppn-9-desember-2026",cat="Nasional",color="#991b1b",
title="MK Tolak Gugatan Pembalut Bebas PPN, Ini Alasan Majelis Hakim",
desc="Mahkamah Konstitusi menolak permohonan agar pembalut dan produk sanitasi menstruasi dibebaskan dari PPN dalam putusan perkara 406/PUU-XXIV/2026, Rabu 9 Desember 2026.",
paras=[
"Mahkamah Konstitusi (MK) menolak permohonan pengujian Undang-Undang Nomor 7 Tahun 2021 tentang Harmonisasi Peraturan Perpajakan yang meminta produk sanitasi menstruasi, termasuk pembalut, dimasukkan sebagai barang kebutuhan pokok bebas Pajak Pertambahan Nilai (PPN). Putusan perkara Nomor 406/PUU-XXIV/2026 itu dibacakan Ketua MK Suhartoyo di Jakarta pada Rabu (9/12/2026), menurut laporan sejumlah media.",
"Permohonan tersebut diajukan Bernita Matondang terhadap Pasal 16B ayat (1a) huruf j angka 1 beserta penjelasannya dalam UU HPP. Pemohon menilai kebutuhan sanitasi menstruasi merupakan kebutuhan esensial perempuan yang berkaitan dengan hak dasar atas kesehatan.",
"Dalam pertimbangannya, MK mengakui kebutuhan pokok dalam arti luas tidak hanya pangan, tetapi juga dapat mencakup sandang, bahan bakar, dan produk kebersihan termasuk sanitasi menstruasi. Namun, majelis menilai kebutuhan pokok nonpangan umumnya dihasilkan industri manufaktur dengan rantai nilai tambah lebih panjang.",
"MK menyebut pembatasan barang kebutuhan pokok bebas PPN pada komoditas pangan diperlukan untuk menjaga netralitas sistem perpajakan dan kepastian hukum. Perluasan kategori tanpa batas yang jelas dinilai berpotensi menimbulkan ketidakpastian terhadap berbagai produk industri.",
"Dengan putusan itu, ketentuan pembebasan PPN barang kebutuhan pokok tidak berubah dan pembalut tetap dikenai PPN sesuai aturan yang berlaku. MK juga menegaskan penentuan barang yang memperoleh fasilitas perpajakan merupakan kewenangan pembentuk undang-undang."],
sources=[("AFU.id - Gugatan Pembalut Bebas Pajak Ditolak MK","https://afu.id/hukum-kriminal/gugatan-pembalut-bebas-pajak-ditolak-mk-hakim-khawatirkan-ketidakpastian-hukum-barang-industri"),("Sewaktu.id - MK Tolak Gugatan Pembebasan PPN Pembalut, Ini Alasannya","https://sewaktu.id/berita/mk-tolak-gugatan-pembebasan-ppn-pembalut-ini-alasannya")]),
dict(slug="jambret-gunung-sahari-viral-tabrak-ojol-ditangkap",cat="Hukum",color="#7c2d12",
title="Viral Jambret di Gunung Sahari Lawan Arus Tabrak Ojol, 2 Terduga Pelaku Ditangkap",
desc="Dua terduga penjambret iPhone 18 Pro Max di Gunung Sahari, Jakarta Pusat, ditangkap setelah melawan arus dan menabrak pengemudi ojol, menurut Polres Metro Jakarta Pusat.",
paras=[
"Aksi penjambretan di kawasan Gunung Sahari, Jakarta Pusat, viral di media sosial setelah dua pria terduga pelaku dikejar warga dan polisi, melawan arus lalu lintas, lalu menabrak pengemudi ojek online (ojol). Peristiwa itu terjadi di sekitar lampu merah Gunung Sahari pada Selasa (8/12/2026) sekitar pukul 22.40 WIB, menurut laporan media yang mengutip Polres Metro Jakarta Pusat.",
"Kasi Humas Polres Metro Jakarta Pusat Kompol Akhmadi membenarkan peristiwa tersebut merupakan kasus penjambretan. Dua pria yang diamankan berinisial HD (26) dan ES (28), diduga menjambret telepon genggam iPhone 18 Pro Max milik korban berinisial MIB.",
"Menurut Akhmadi, korban berteriak meminta pertolongan sehingga anggota Unit Reserse Kriminal Polsek Sawah Besar yang sedang berpatroli di sekitar lokasi langsung melakukan pengejaran. Dalam upaya melarikan diri, kedua terduga pelaku diduga melawan arus dan menabrak pengemudi ojol di persimpangan lampu merah Gunung Sahari hingga terjatuh.",
"Petugas bersama warga kemudian mengamankan keduanya di lokasi kejadian. Polisi juga menemukan benda menyerupai pistol, tetapi Akhmadi memastikan benda itu merupakan senjata api mainan, bukan senjata api sungguhan.",
"HD dan ES kini diamankan di Polsek Sawah Besar untuk pemeriksaan lebih lanjut. Polisi masih mendalami peran masing-masing terduga pelaku dan rangkaian kejadian penjambretan tersebut."],
sources=[("CariFakta - Viral Jambret di Jakpus, Dikejar Warga hingga Lawan Arus Lalu Tabrak Ojol","https://www.carifakta.com/2026/12/viral-jambret-di-jakpus-dikejar-warga.html"),("BeritaNow - Dikejar Polisi, Penjambret iPhone 18 Pro Max Tabrak Ojol","https://beritanow.com/dikejar-polisi-usai-jambret-iphone-18-pro-max-dua-pelaku-tabrak-ojol")]),
dict(slug="kebakaran-gudang-kosambi-tangerang-9-desember-2026-malam",cat="Nasional",color="#b91c1c",
title="Kebakaran Gudang di Kosambi Tangerang Malam Ini, Petugas Kerahkan 2 Unit Damkar",
desc="Kebakaran melanda gudang di Kompleks Pergudangan Pantai Indah Dadap, Kosambi, Kabupaten Tangerang, Rabu malam 9 Desember 2026; laporan diterima pukul 18.21 WIB menurut Pusdalops Damkar.",
paras=[
"Kebakaran melanda sebuah gudang di Kompleks Pergudangan Pantai Indah Dadap, Blok HB Nomor 15, Kelurahan Dadap, Kecamatan Kosambi, Kabupaten Tangerang, Banten, pada Rabu (9/12/2026) malam. Informasi itu dilaporkan Liputan6.com berdasarkan keterangan Pusat Pengendalian Operasi (Pusdalops) Pemadam Kebakaran Kabupaten Tangerang.",
"Menurut laporan Pusdalops, laporan kebakaran diterima pada pukul 18.21 WIB. Petugas tiba di lokasi pada pukul 18.32 WIB dan mulai melakukan operasi pemadaman satu menit kemudian, yakni pukul 18.33 WIB.",
"Sebanyak dua unit kendaraan pemadam kebakaran jenis MP dan QR dengan total 10 personel dikerahkan untuk menangani kebakaran tersebut, demikian keterangan dalam laporan Pusdalops yang dikutip media.",
"Hingga laporan awal diterbitkan, proses pemadaman masih berlangsung. Penyebab kebakaran maupun ada atau tidaknya korban dalam peristiwa tersebut belum diketahui.",
"Warga di sekitar kawasan pergudangan diimbau menjauhi lokasi dan memberi ruang bagi petugas pemadam yang bekerja. Informasi resmi lanjutan mengenai penyebab, luas area terbakar, dan kerugian masih menunggu keterangan BPBD dan Damkar Kabupaten Tangerang."],
sources=[("Liputan6 via Scrollink Media - Gudang di Kosambi Tangerang Terbakar","https://m.scrollinkmedia.com/id/news/detail/22807380")]),
dict(slug="xiaomi-18-pro-series-resmi-indonesia-harga-rp18-juta",cat="Teknologi",color="#ea580c",
title="Xiaomi 18 Pro Series Resmi di Indonesia, Harga Promo Mulai Rp18,4 Juta",
desc="Xiaomi 18 Pro dan 18 Pro Max resmi meluncur di Jakarta 9 Desember 2026 dengan kamera Leica Dual-200MP dan layar belakang; harga promo mulai Rp18.499.000.",
paras=[
"Xiaomi resmi memperkenalkan Xiaomi 18 Pro Series di Jakarta pada Rabu (9/12/2026). Lini flagship itu terdiri dari Xiaomi 18 Pro dan Xiaomi 18 Pro Max, menurut laporan Telset.id dan sejumlah media teknologi.",
"Kedua model membawa layar belakang atau Back Display berbasis AI serta sistem kamera Leica Dual-200MP. Xiaomi 18 Pro memakai layar utama 6,4 inci, sedangkan versi Pro Max berukuran 6,9 inci, menurut laporan peluncuran.",
"Untuk performa, Xiaomi 18 Pro ditenagai Snapdragon 8 Elite Gen 6, sementara Xiaomi 18 Pro Max memakai Snapdragon 8 Elite Extreme Gen 6. Baterainya masing-masing 6.000 mAh dengan pengisian kabel 90W dan 7.050 mAh dengan pengisian kabel 100W, menurut laporan media.",
"Soal harga, Xiaomi 18 Pro 12/256 GB dibanderol Rp20.999.000 dan Xiaomi 18 Pro Max 12/256 GB Rp24.999.000. Selama promo 9-13 Desember 2026, harganya masing-masing menjadi Rp18.499.000 dan Rp21.999.000 di kanal tertentu, menurut laporan Selular.ID.",
"Periode pemesanan awal berlangsung 9-17 Desember 2026 dan pengiriman unit dijadwalkan mulai 18 Desember 2026. Pembeli disarankan memeriksa kanal resmi Xiaomi dan ketentuan promo, karena harga khusus dapat berbeda antarplatform."],
sources=[("Telset.id - Xiaomi 18 Pro Series Resmi Meluncur, Back Display dan Leica 200MP","https://telset.id/gizmo/xiaomi-18-pro-series-resmi-meluncur-bawa-back-display-dan-leica-dual-200mp"),("Selular.ID - Xiaomi 18 Pro Series Harga Mulai Belasan Juta","https://selular.id/2026/12/xiaomi-18-pro-series-sah-jadi-flagship-termurah-saat-ini-harga-mulai-belasan-juta/")]),
dict(slug="mogok-tahu-tempe-dki-batal-operasi-pasar-kedelai",cat="Ekonomi",color="#047857",
title="Mogok Tahu Tempe di DKI Batal, Pemerintah Gelar Operasi Pasar Kedelai",
desc="Produsen tahu tempe DKI Jakarta membatalkan rencana mogok 14-16 Desember 2026 setelah operasi pasar kedelai; Mendag menyiapkan insentif Rp2.000 per kg.",
paras=[
"Rencana penghentian produksi tahu dan tempe di DKI Jakarta pada 14-16 Desember 2026 resmi dibatalkan. Keputusan itu tertuang dalam surat pemberitahuan Pengurus Puskopti DKI Jakarta bertanggal 9 Desember 2026, menurut laporan media yang mengutip Detik Finance.",
"Pembatalan diambil setelah pemerintah melalui Badan Pangan Nasional dan Kementerian Pertanian bekerja sama dengan importir kedelai mengadakan operasi pasar untuk menekan kenaikan harga bahan baku, menurut laporan tersebut. Anggota koperasi dipersilakan kembali berproduksi dan berjualan seperti biasa.",
"Sekretaris Jenderal Gakoptindo Wibowo Nurcahyo menyebut ada Gerakan Pangan Murah kedelai dari pemerintah dan importir untuk anggota Kopti se-DKI dengan harga Rp11.000 per kilogram, yang menjadi pertimbangan pembatalan mogok, menurut kutipan media.",
"Di sisi lain, Menteri Perdagangan Budi Santoso mengatakan harga kedelai global hingga Oktober 2026 naik 19,8 persen dibanding awal tahun. Pemerintah menyiapkan insentif Rp2.000 per kilogram melalui skema SPHP apabila harga melampaui harga acuan Rp12.000 per kilogram, kata Budi di Kompleks Parlemen, Jakarta, Rabu (9/12/2026).",
"Kenaikan biaya produksi sebelumnya mendorong penyesuaian harga tempe di tingkat perajin, antara lain dari Rp5.000 menjadi Rp6.000 per kilogram menurut surat edaran Puskopti DKI 2 Desember 2026. Jadwal dan titik operasi pasar lanjutan masih dibahas pemerintah bersama Bapanas."],
sources=[("Lensa Hukum - Produsen Tahu Tempe DKI Jakarta Batalkan Mogok Produksi","https://lensahukum.co.id/produsen-tahu-tempe-batalkan-mogok"),("NTV News - Mendag Siapkan Operasi Pasar untuk Jaga Stabilitas Harga Kedelai","https://www.ntvnews.id/news/01130012/mendag-siapkan-operasi-pasar-untuk-jaga-stabilitas-harga-kedelai")]),
dict(slug="psim-menang-derbi-diy-pss-sleman-2-1-vidal",cat="Bola",color="#166534",
title="PSIM Menang Derbi DIY 2-1 atas PSS Sleman, Vidal Cetak Dua Gol",
desc="PSIM Yogyakarta mengalahkan PSS Sleman 2-1 pada Derbi DIY pekan ke-13 Super League 2026/2027, Rabu 9 Desember 2026, lewat dua gol Ezequiel Vidal.",
paras=[
"PSIM Yogyakarta memenangi Derbi Daerah Istimewa Yogyakarta (DIY) setelah mengalahkan PSS Sleman dengan skor 2-1 pada pekan ke-13 Super League 2026/2027. Pertandingan berlangsung di Stadion Sultan Agung, Bantul, Rabu (9/12/2026) sore WIB, menurut laporan sejumlah media olahraga.",
"Dua gol kemenangan Laskar Mataram diborong Ezequiel Vidal. Gol pertama lahir pada menit ke-25 setelah memanfaatkan kemelut di depan gawang PSS, membuat PSIM unggul 1-0 hingga turun minum, menurut laporan Espos.id.",
"Vidal menggandakan keunggulan pada menit ke-65. Ia menuntaskan umpan Raka Cahyana dari sisi kanan dengan tendangan keras yang tidak mampu diantisipasi kiper PSS, Pedro Caracoci, menurut laporan media.",
"PSS Sleman hanya mampu memperkecil ketertinggalan pada masa tambahan waktu melalui Christophe Nduwarugira. Gol itu membuat skor menjadi 2-1 dan bertahan sampai peluit panjang, menurut laporan pertandingan.",
"Kemenangan ini memberi tambahan tiga poin penting bagi PSIM yang tengah berjuang memperbaiki posisi di klasemen. Pada laga lain Rabu sore, Java United dilaporkan menang 3-0 atas Arema FC di Stadion Kanjuruhan, Malang."],
sources=[("Espos.id - Derby DIY: PSIM Kalahkan PSS Sleman 2-1, Vidal Cetak Brace","https://sport.espos.id/derby-diy-psim-kalahkan-pss-sleman-2-1-vidal-cetak-brace-2274155"),("Astakom - PSIM Menangi Derbi DIY, Java United Sikat Arema","https://astakom.com/2026/12/09/psim-menangi-derbi-diy-java-united-sikat-arema")]),
dict(slug="borneo-fc-kalah-0-4-kuching-city-shopee-cup-hattrick-etame",cat="Bola",color="#ea580c",
title="Borneo FC Kalah Telak 0-4 dari Kuching City, Etame Cetak Hattrick Pertama Shopee Cup",
desc="Borneo FC Samarinda takluk 0-4 dari Kuching City FC di Grup A Shopee Cup 2026/2027, Rabu 9 Desember 2026; Jerome Mpacko Etame mencetak hattrick dan João Pedro satu gol.",
paras=[
"Borneo FC Samarinda menelan kekalahan telak saat bertandang ke markas Kuching City FC pada lanjutan Grup A ASEAN Club Championship atau Shopee Cup 2026/2027. Bermain di Stadion Taha Ariffin, Rabu (9/12/2026), Pesut Etam takluk dengan skor 0-4, menurut laporan Skor.id dan laman resmi ASEAN United FC.",
"Penyerang Kuching City Jerome Mpacko Etame menjadi mimpi buruk bagi pertahanan Borneo FC. Pemain asal Kamerun itu memborong tiga gol pada menit ke-15, 62, dan 83, sekaligus menjadi pemain pertama yang mencatatkan hattrick pada Shopee Cup musim ini, menurut laporan Skor.id.",
"Satu gol tuan rumah lainnya disumbangkan João Pedro pada menit ke-31. Kuching City pun sudah unggul 2-0 pada babak pertama, lalu menambah dua gol lagi setelah turun minum hingga menutup pertandingan dengan kemenangan empat gol tanpa balas.",
"Kemenangan ini memperpanjang catatan tak terkalahkan Kuching City di Grup A. Tim besutan Aidil Sharin Sahak mengoleksi empat poin dari dua pertandingan, menyamai perolehan Borneo FC yang sudah memainkan tiga laga, menurut laporan Skor.id.",
"Bagi Borneo FC, hasil tersebut menjadi kekalahan perdana di fase grup Shopee Cup musim ini setelah sebelumnya mencatatkan satu kemenangan dan satu hasil imbang, menurut laporan media. Pesut Etam kini harus bangkit pada laga berikutnya agar peluang lolos dari Grup A tetap terjaga."],
sources=[("Skor.id - Pemain Kuching City Cetak Hat-trick Pertama di ASEAN Club Championship 2026-2027, Borneo FC Kalah Telak","https://skor.id/posts/796780/pemain-kuching-city-cetak-hat-trick-pertama-di-asean-club-championship-2026-2027-borneo-fc-kalah-telak"),("ASEAN United FC - Shopee Cup Group A: Kuching City FC 4-0 Borneo FC Samarinda","https://aseanutdfc.com/asean-club-championship/2026/preview_news/shopee-cup-group-a-kuching-city-fc-4-0-borneo-fc-samarinda")]),
dict(slug="iwan-bule-laporkan-dirut-phe-sunaryanto-dugaan-uu-ite",cat="Hukum",color="#7c2d12",
title="Terungkap, Iwan Bule yang Laporkan Dirut Pertamina Hulu Energi hingga Ditangkap",
desc="Komut Pertamina Mochamad Iriawan alias Iwan Bule terungkap melaporkan Dirut PHE Sunaryanto ke Polda Metro Jaya terkait dugaan UU ITE; ia menegaskan laporan itu keputusan Dewan Komisaris, bukan masalah pribadi.",
paras=[
"Nama Komisaris Utama PT Pertamina (Persero) Mochamad Iriawan alias Iwan Bule terungkap sebagai pihak yang melaporkan Direktur Utama PT Pertamina Hulu Energi atau PHE, Sunaryanto, ke Polda Metro Jaya. Kabid Humas Polda Metro Jaya Kombes Pol Budi Hermanto membenarkan hal itu saat dikonfirmasi wartawan, Rabu (9/12/2026), menurut laporan NTV News.",
"Laporan tersebut berkaitan dengan dugaan pelanggaran Undang-Undang Informasi dan Transaksi Elektronik atau UU ITE. Polisi menyebut perkara itu menyangkut dugaan transmisi dokumen elektronik milik orang lain tanpa hak, serta perekaman, kepemilikan, dan penyebarluasan gambar yang diduga diperoleh secara melawan hukum, dengan peristiwa yang diduga terjadi di Jakarta Pusat pada November 2026.",
"Direktorat Reserse Siber Polda Metro Jaya mengamankan Sunaryanto di Bandara Internasional Soekarno-Hatta pada Rabu (2/12/2026). Setelah menjalani pemeriksaan, penyidik melakukan penahanan terhadap yang bersangkutan di Rumah Tahanan Polda Metro Jaya pada Kamis (3/12/2026), kata Budi Hermanto.",
"Iwan Bule kemudian buka suara dan menegaskan pelaporan itu merupakan keputusan bersama Dewan Komisaris Pertamina, bukan dilandasi persoalan pribadi. Menurut keterangan tertulisnya pada Rabu (9/12/2026) yang dikutip RCTI+, langkah tersebut diambil untuk menjaga kerahasiaan informasi strategis perusahaan dan menegakkan tata kelola perusahaan yang baik, setelah yang bersangkutan sebelumnya sudah diperingatkan.",
"Salah satu persoalan yang disorot Dewan Komisaris adalah dugaan pengambilan dan penyebarluasan foto serta rekaman suara dari rapat tertutup Dewan Direksi dan Dewan Komisaris Pertamina di Pertamina Club, Jakarta Selatan, pada 17 November 2026. Foto dan rekaman itu diduga dikirimkan ke grup WhatsApp bernama BoD SHU Strategic Discussions, menurut laporan yang mengutip dokumen kronologi perkara.",
"Polda Metro Jaya menyatakan penyelidikan dan penyidikan perkara ini masih berjalan. Dugaan pelanggaran yang disangkakan kepada Sunaryanto belum merupakan putusan pengadilan, sehingga proses hukumnya perlu diikuti sampai ada keputusan resmi."],
sources=[("NTV News - Terungkap! Iwan Bule yang Melaporkan Dirut PHE dalam Kasus Dugaan UU ITE","https://www.ntvnews.id/ekonomi/01129975/terungkap-iwan-bule-yang-melaporkan-dirut-phe-dalam-kasus-dugaan-uu-ite"),("RCTI+ - Iwan Bule Buka Suara soal Pelaporan Dirut PHE, Tegaskan Bukan Masalah Pribadi","https://www.rctiplus.com/news/detail/ekonomi/5534139/iwan-bule-buka-suara-soal-pelaporan-dirut-phe--tegaskan-bukan-masalah-pribadi")]),
dict(slug="menteri-ketum-parpol-diundang-pelantikan-wapres-11-desember-2026",cat="Politik",color="#7c3aed",
title="Menteri hingga Ketum Parpol Diundang di Pelantikan Wapres 11 Desember 2026",
desc="Wakil Ketua MPR Eddy Soeparno mengundang Presiden Prabowo, pejabat tinggi, menteri, dan ketum parpol ke pelantikan wapres terpilih; sidang paripurna dijadwalkan Jumat 11 Desember 2026.",
paras=[
"Majelis Permusyawaratan Rakyat atau MPR akan mengundang Presiden Prabowo Subianto, pejabat tinggi negara, para menteri, hingga ketua umum partai politik dalam Sidang Paripurna pemilihan Wakil Presiden pada Jumat (11/12/2026). Hal itu disampaikan Wakil Ketua MPR Eddy Soeparno di Kompleks Parlemen, Senayan, Jakarta, Rabu (9/12/2026), menurut laporan media.",
"Namun, MPR belum dapat memastikan jam pasti pelantikan wakil presiden terpilih. Waktu pelantikan bergantung pada skenario pemilihan yang berlangsung, apakah melalui musyawarah mufakat, pemungutan suara satu putaran, atau berlanjut hingga pemungutan suara putaran kedua dan penunjukan oleh Presiden, kata Eddy.",
"Karena itu, waktu kedatangan Presiden dan para undangan lainnya akan menyesuaikan hasil pemilihan. Presiden disebut tidak harus hadir sejak rangkaian awal Sidang Paripurna yang dijadwalkan dimulai pada pagi hari, menurut penjelasan Eddy.",
"Eddy juga menyebut MPR telah menyiapkan skenario terpanjang apabila pemilihan berlangsung dua putaran dan berakhir dengan penunjukan calon wakil presiden oleh Presiden. Dalam skenario itu, rangkaian sidang diperkirakan dapat berlangsung hingga pukul 23.30 WIB, tetapi tidak melampaui pukul 23.59 pada 11 Desember 2026.",
"Dua nama calon wakil presiden yang akan dipilih adalah Andi Amran Sulaiman dan Sugiono. Pimpinan MPR berharap rencana pertemuan Presiden Prabowo dengan para ketua umum partai politik sebelum paripurna dapat memberi titik terang mengenai arah pemilihan, menurut laporan Investor Daily.",
"Eddy memastikan ketua umum partai politik masuk daftar undangan sidang paripurna tersebut, selain Presiden, jajaran kabinet, dan pimpinan lembaga tinggi negara. Hasil resmi siapa wakil presiden terpilih tetap menunggu jalannya Sidang Paripurna MPR pada Jumat mendatang."],
sources=[("Scrollink Media - Selain Presiden, MPR Bakal Undang Ketum Parpol hingga Menteri di Sidang Paripurna Cawapres","https://m.scrollinkmedia.com/id/news/detail/22807306"),("Investor Daily - Pertemuan Prabowo dan Ketum Parpol akan Jadi Rujukan MPR saat Pemilihan Wapres","https://investor.id/national/465159/pertemuan-prabowo-dan-ketum-parpol-akan-jadi-rujukan-mpr-saat-pemilihan-wapres")]),

dict(slug="mpr-siapkan-1464-surat-suara-wapres-bambang-pacul-ketua-panitia",cat="Politik",color="#7c3aed",
title="MPR Siapkan 1.464 Surat Suara Wapres, Bambang Pacul Jadi Ketua Panitia Voting",
desc="MPR membentuk Panitia Pemungutan Suara wapres dipimpin Bambang Pacul dan menyiapkan 1.464 surat suara untuk antisipasi dua putaran pada paripurna Jumat 11 Desember 2026.",
paras=[
"Majelis Permusyawaratan Rakyat atau MPR mematangkan persiapan Sidang Paripurna pemilihan Wakil Presiden pada Jumat (11/12/2026). MPR membentuk Panitia Pemungutan Suara yang dipimpin Wakil Ketua MPR Bambang Wuryanto alias Bambang Pacul, menurut laporan media pada Rabu (9/12/2026).",
"Panitia tersebut beranggotakan sembilan orang yang mewakili delapan fraksi partai politik dan satu kelompok DPD. Mereka bertanggung jawab atas proses pemungutan hingga penghitungan suara apabila pemilihan tidak selesai melalui musyawarah mufakat, kata Bambang Pacul di Kompleks Parlemen, Senayan, Jakarta.",
"Untuk mengantisipasi pemungutan suara dua putaran, MPR menyiapkan 732 surat suara pada setiap putaran atau total sedikitnya 1.464 surat suara. Seluruhnya ditandatangani Ketua MPR Ahmad Muzani, sesuai kesepakatan rapat pimpinan, menurut penjelasan Bambang.",
"Surat suara putaran kedua disiapkan apabila dua calon wapres memperoleh jumlah suara yang sama pada pemungutan pertama. Dua nama yang tercantum adalah Andi Amran Sulaiman dengan nomor urut 01 dan Sugiono dengan nomor urut 02, menurut laporan media.",
"Secara teknis, MPR menyediakan 10 bilik pemungutan suara dan satu kotak suara transparan. Anggota MPR boleh menandai pilihan dengan centang, silang, atau lingkaran, sedangkan tanda dengan cara mencoblos dinyatakan tidak sah, kata Bambang.",
"Seluruh rangkaian pemungutan dan penghitungan suara diperkirakan memakan waktu maksimal 3,5 jam, termasuk apabila berlangsung dua putaran. Panitia khusus tersebut akan dibubarkan setelah wapres terpilih ditetapkan, menurut keterangan Bambang Pacul."],
sources=[("TV Bangsa - Antisipasi Dua Putaran, MPR Siapkan 1.464 Surat Suara Wapres","https://www.tvbangsa.id/berita/antisipasi-dua-putaran-mpr-siapkan-1464-surat-suara-wapres-cb9780f7"),("Astakom - MPR Siapkan 10 Bilik Suara, Begini Alur Voting Pemilihan Wapres","https://astakom.com/2026/12/09/mpr-siapkan-10-bilik-suara-begini-alur-voting-pemilihan-wapres")]),
dict(slug="wabup-cianjur-ramzi-host-tv-digugat-tujuh-warga-ke-mk",cat="Nasional",color="#b91c1c",
title="Wabup Cianjur Ramzi Masih Jadi Host TV, Tujuh Warga Gugat UU Pemda ke MK",
desc="Tujuh warga Cianjur menggugat UU Pemerintahan Daerah ke MK karena Wakil Bupati Ramzi Geys Thebe masih aktif menjadi host TV; perkara terdaftar nomor 456/PUU-XXIV/2026.",
paras=[
"Aktivitas Wakil Bupati Cianjur Ramzi Geys Thebe yang masih bekerja sebagai pembawa acara televisi menjadi sorotan tujuh warga Kabupaten Cianjur. Mereka membawa persoalan itu ke Mahkamah Konstitusi atau MK melalui gugatan terhadap Undang-Undang Nomor 23 Tahun 2014 tentang Pemerintahan Daerah, menurut laporan NTV News pada Rabu (9/12/2026).",
"Berdasarkan penelusuran pada situs resmi MK, permohonan tersebut terdaftar dengan nomor perkara 456/PUU-XXIV/2026. Tujuh pemohonnya adalah Dede Rian, Isma Maulana Ihsan, Asep Soleh Somadin, Abdul Muhaemin, Rizal Fadilah, Zidan Fathur Rahman, dan Mulki Putra Munggarah.",
"Para pemohon menguji Pasal 76 ayat (1) huruf c UU Pemerintahan Daerah. Mereka menilai aturan itu belum memberikan batasan tegas mengenai pekerjaan profesional atau komersial yang masih dapat dijalankan kepala daerah dan wakil kepala daerah selama menduduki jabatan, menurut laporan media.",
"Dalam permohonannya, para pemohon menyinggung Ramzi yang disebut masih aktif menjalankan kegiatan profesional dan/atau komersial pribadi sebagai pembawa acara televisi. Mereka berpendapat jabatan kepala daerah menuntut tanggung jawab penuh tanpa pembagian waktu kerja atau sif.",
"Sidang pemeriksaan pendahuluan perkara tersebut telah digelar di Gedung MK, Jakarta, pada Selasa (8/12/2026). Majelis hakim meminta para pemohon memperjelas alasan hukum dan kerugian konstitusional yang mereka alami, menurut laporan yang mengutip jalannya sidang.",
"Para pemohon diberi waktu 14 hari untuk memperbaiki permohonan, dengan batas penyerahan pada Senin (21/12/2026) pukul 12.00 WIB. Hingga kini belum ada putusan MK yang menyatakan aktivitas Ramzi sebagai host TV melanggar UU Pemerintahan Daerah, sehingga perkara ini masih berupa argumentasi hukum para pemohon."],
sources=[("NTV News - Warga Cianjur Gugat UU Pemda ke MK soal Wakil Bupati yang Masih Jadi Host TV","https://www.ntvnews.id/news/01129984/warga-cianjur-gugat-uu-pemda-ke-mk-soal-wakil-bupati-yang-masih-jadi-host-tv"),("HukumID - Ramzi Masih Jadi Host, Warga Cianjur Gugat UU Pemda ke MK","https://hukumid.co.id/ramzi-masih-jadi-host-warga-cianjur-gugat-uu-pemda-ke-mk/")]),
dict(slug="18-jembatan-aceh-tengah-putus-5034-warga-12-desa-terisolir",cat="Nasional",color="#0369a1",
title="18 Jembatan Putus Diterjang Banjir, 5.034 Warga di 12 Desa Aceh Tengah Terisolir",
desc="Banjir dan longsor memutus 18 jembatan serta merusak 12 ruas jalan di Aceh Tengah; 5.034 warga atau 1.581 KK di 12 desa terisolir, kata BPBD setempat.",
paras=[
"Sebanyak 5.034 jiwa atau 1.581 kepala keluarga di 12 desa pada enam kecamatan di Kabupaten Aceh Tengah, Aceh, terisolir akibat banjir dan tanah longsor. Akses darat menuju wilayah tersebut lumpuh karena 12 ruas jalan rusak dan 18 jembatan terputus, menurut keterangan Kepala BPBD Aceh Tengah Andalika pada Rabu (9/12/2026).",
"Andalika menyebut jalur darat menuju belasan desa itu tidak bisa dilintasi kendaraan roda dua maupun roda empat. Desa yang terisolir antara lain Jamur Konyel, Atu Payung, dan Serule di Kecamatan Bintang, serta Desa Gewat di Kecamatan Linge, menurut laporan media.",
"Putusnya akses transportasi disebabkan jembatan yang hanyut diterjang banjir, jalan amblas, hingga badan jalan tertimbun material longsor. Secara keseluruhan, banjir di Kabupaten Aceh Tengah menerjang 14 desa di enam kecamatan, kata Andalika.",
"Bupati Aceh Tengah Haili Yoga menetapkan status tanggap darurat bencana banjir bandang, banjir, dan tanah longsor selama 14 hari. Kebijakan itu tertuang dalam Keputusan Bupati Aceh Tengah Nomor 360/766/BPBD/2026 yang berlaku sejak Selasa (8/12/2026) hingga 21 Desember 2026.",
"Haili Yoga juga menemui Kepala BNPB Letjen TNI Kristomei Sianturi di Jakarta pada Rabu (9/12/2026) untuk menyampaikan kondisi terkini bencana. Ia berharap pemerintah pusat membantu membuka kembali akses transportasi, memperbaiki jembatan darurat, dan menjangkau masyarakat yang masih terisolir, menurut keterangan Prokopim Aceh Tengah.",
"Menanggapi laporan tersebut, Kepala BNPB menyampaikan rencana turun langsung ke wilayah Aceh Tengah pada Jumat (11/12/2026). Warga di daerah rawan banjir dan longsor diimbau tetap waspada mengikuti perkembangan cuaca dan arahan petugas di lapangan."],
sources=[("AFU.id - 18 Jembatan Putus dan 12 Jalan Rusak, 5.034 Warga di 12 Desa Aceh Tengah Terisolir","https://afu.id/nusantara/18-jembatan-putus-dan-12-jalan-rusak-diterjang-banjirlongsor-5034-warga-di-12-desa-aceh-tengah-terisolir"),("Prokopim Aceh Tengah - Temui Kepala BNPB, Bupati Haili Yoga Sampaikan Kondisi Terkini Bencana Aceh Tengah","https://humas.acehtengahkab.go.id/temui-kepala-bnpb-bupati-haili-yoga-sampaikan-kondisi-terkini-bencana-aceh-tengah-jumat-dijadwalkan-tiba-dengan-hercules/")]),
dict(slug="viral-kental-manis-sachet-menu-mbg-bgn-kecolongan",cat="Nasional",color="#b45309",
title="Viral Kental Manis Sachet Masuk Menu MBG, BGN Dinilai Kecolongan",
desc="Foto menu Makan Bergizi Gratis berisi kental manis sachet viral di media sosial; ahli gizi menilai BGN kecolongan karena produk itu tinggi gula dan bukan pengganti susu anak.",
paras=[
"Program Makan Bergizi Gratis atau MBG kembali menjadi sorotan setelah kental manis kemasan sachet ditemukan masuk ke menu yang dibagikan kepada anak-anak. Temuan itu viral di media sosial setelah seorang warganet membagikan foto menu MBG berisi kental manis, telur rebus, bulir jagung, parutan keju, dan susu UHT, menurut laporan CNBC Indonesia yang dikutip media pada Rabu (9/12/2026).",
"Banyak warganet mengkritik kehadiran sachet kental manis tersebut. Produk itu dinilai tidak boleh dijadikan minuman susu untuk anak karena kandungan gulanya tinggi dan nutrisinya minim, menurut laporan yang sama.",
"Ahli gizi masyarakat dr. Tan Shot Yen menilai Badan Gizi Nasional atau BGN telah kecolongan. Menurutnya, persoalan ini menunjukkan lemahnya pengawasan pelaksanaan MBG, padahal BGN memiliki perangkat pengawasan hingga tingkat wilayah dan kecamatan.",
"dr. Tan menegaskan pemberian kental manis sebagai pengganti susu untuk anak merupakan praktik yang tidak tepat. Ia menyebut produk tersebut tidak dirancang untuk memenuhi kebutuhan nutrisi anak layaknya susu, dan mendorong kasus seperti ini segera dilaporkan kepada BGN untuk ditindaklanjuti.",
"Sebagai konteks, menu MBG wajib memenuhi target energi harian serta membatasi gula, garam, dan lemak berdasarkan Peraturan BGN Nomor 5 Tahun 2026 dan Keputusan Kepala BGN Nomor 401.1 Tahun 2025, menurut laporan media. Kandungan gula pada kental manis disebut mencapai 40-50 persen mengutip laman Institut Pertanian Bogor.",
"Sebelumnya BGN juga melarang penggunaan susu kental manis, minuman rasa susu, dan minuman mengandung susu dalam menu MBG, serta merekomendasikan susu pasteurisasi, UHT, atau susu steril full cream plain tanpa tambahan gula, menurut keterangan anggota Komisi IX DPR RI Netty Prasetiyani Aher. Orang tua yang menemukan menu serupa disarankan melaporkannya melalui kanal resmi BGN."],
sources=[("Lapor.co.id - Viral Ada Kental Manis Sachet di Menu MBG, BGN Dinilai Kecolongan","https://lapor.co.id/berita/viral-ada-kental-manis-sachet-di-menu-mbg-bgn-dinilai-kecolongan"),("DPR RI - Larangan Minuman Rasa Susu dalam MBG","https://www.dpr.go.id/kegiatan-dpr/berita/Larangan-Minuman-Rasa-Susu-dalam-MBG-Legislator-Pastikan-di-Lapangan-Tak-Ada-Penyimpangan-68989")]),
dict(slug="kpk-periksa-eks-kepala-bnpb-suharyanto-mabes-tni",cat="Hukum",color="#7c2d12",
title="KPK Periksa Eks Kepala BNPB Suharyanto di Mabes TNI, Status Masih Saksi",
desc="KPK memeriksa mantan Kepala BNPB Letjen TNI Suharyanto sebagai saksi kasus dugaan korupsi Dana Siap Pakai kebencanaan; penyidik mendalami peran Bima Setiawan dan Richard Erlangga.",
paras=[
"Komisi Pemberantasan Korupsi atau KPK memeriksa mantan Kepala Badan Nasional Penanggulangan Bencana, Letjen TNI Suharyanto, sebagai saksi dalam kasus dugaan korupsi pengadaan barang dan jasa Dana Siap Pakai atau DSP kebencanaan BNPB periode 2024-2026. Pemeriksaan berlangsung di Markas Besar TNI, Cilangkap, Jakarta Timur, pada Selasa (8/12/2026), menurut keterangan Juru Bicara KPK Budi Prasetyo.",
"Ketua KPK Setyo Budiyanto menjelaskan lokasi pemeriksaan di lingkungan militer dipilih demi efisiensi dan efektivitas, hasil koordinasi dengan Pusat Polisi Militer TNI. Ia menegaskan Suharyanto diperiksa dalam kapasitas sebagai saksi, bukan tersangka, menurut pernyataannya di Jakarta pada Rabu (9/12/2026).",
"Budi Prasetyo mengatakan penyidik mengonfirmasi posisi jabatan tersangka Bima Setiawan dan Richard Erlangga. KPK ingin mengetahui alasan keduanya bisa memiliki peran dan kewenangan strategis dalam proses pengadaan barang dan jasa di BNPB, termasuk apakah mereka memiliki jabatan resmi terkait penggunaan anggaran, kata Budi.",
"Bima Setiawan adalah tenaga ahli sekaligus adik Suharyanto, sedangkan Richard Erlangga juga tenaga ahli Kepala BNPB, menurut laporan media. Pemeriksaan ini merupakan yang kedua bagi Suharyanto dalam perkara tersebut setelah pemeriksaan pertama pada Kamis (12/11/2026).",
"Dalam perkara ini KPK telah menetapkan lima tersangka dalam dua klaster. Mereka diduga menerima suap senilai Rp4,8 miliar, emas seberat 325 gram, serta uang dalam mata uang dolar Singapura dan Amerika Serikat, menurut keterangan KPK yang dikutip media.",
"Setyo menyatakan belum menerima informasi mengenai penetapan Suharyanto sebagai tersangka. Penyidikan saat ini masih berfokus pada berkas perkara lima orang yang telah ditetapkan sebagai tersangka, kata Ketua KPK tersebut."],
sources=[("Bloomberg Technoz - KPK Ungkap Isi Pemeriksaan Eks Kepala BNPB Suharyanto","https://www.bloombergtechnoz.com/detail-news/130189/kpk-ungkap-isi-pemeriksaan-eks-kepala-bnpb-suharyanto"),("Media Kompeten - Ketua KPK Jelaskan Alasan Pemeriksaan Suharyanto di Mabes TNI","https://www.mediakompeten.co.id/kpk-jelaskan-pemeriksaan-suharyanto-mabes-tni")]),
dict(slug="konser-bts-jakarta-pramono-dampak-ekonomi-rp900-miliar",cat="Hiburan",color="#6d28d9",
title="Konser BTS 3 Hari di Jakarta, Pramono Prediksi Dampak Ekonomi Rp900 Miliar",
desc="Gubernur DKI Jakarta Pramono Anung memproyeksikan konser BTS di GBK pada 26, 27, dan 29 Desember 2026 menghasilkan dampak ekonomi sekitar Rp900 miliar, dengan 15 ribu penonton asing per hari.",
paras=[
"Konser grup musik asal Korea Selatan BTS selama tiga hari di Jakarta diproyeksikan memberikan dampak ekonomi sekitar Rp900 miliar. Proyeksi itu disampaikan Gubernur DKI Jakarta Pramono Anung dalam peringatan Hari Antikorupsi Sedunia di Ancol, Jakarta Utara, pada Rabu (9/12/2026), menurut laporan media.",
"Konser BTS dijadwalkan berlangsung pada 26, 27, dan 29 Desember 2026 di Stadion Utama Gelora Bung Karno atau SUGBK, Senayan, Jakarta Pusat. Pramono memperkirakan dampak ekonomi mencapai lebih dari Rp300 miliar per hari, sehingga total tiga hari kurang lebih Rp900 miliar, kata Pramono.",
"Menurut Pramono, salah satu pendorongnya adalah kehadiran penonton dari luar negeri. Ia memperkirakan sekitar 15.000 penonton asing datang setiap hari untuk menyaksikan konser BTS di Jakarta.",
"Dampak ekonomi tersebut disebut tidak hanya berasal dari penjualan tiket, tetapi juga meningkatnya aktivitas sektor pariwisata, perhotelan, transportasi, kuliner, hingga pusat perbelanjaan, menurut penjelasan Pramono yang dikutip media. Hotel, restoran, perusahaan transportasi, dan pedagang suvenir termasuk sektor yang berpotensi menerima manfaat langsung.",
"Pramono juga mengungkapkan tingginya minat masyarakat terhadap konser tersebut. Tiket untuk tiga hari penyelenggaraan disebut telah habis terjual dalam waktu kurang dari satu jam setelah penjualan dibuka, menurut pernyataannya.",
"Pemerintah Provinsi DKI Jakarta disebut menyiapkan dukungan agar penyelenggaraan konser berjalan lancar, termasuk menghiasi sejumlah ikon ibu kota dengan nuansa ungu untuk menyambut BTS dan para penggemarnya, menurut laporan media. Angka Rp900 miliar itu masih berupa proyeksi pemerintah daerah, bukan hasil akhir setelah konser berlangsung."],
sources=[("Validnews - Konser BTS Jakarta Diprediksi Hasilkan Rp900 Miliar","https://validnews.id/kultura/2026/12/09/konser-bts-jakarta-diprediksi-hasilkan-rp900-miliar-124100424"),("Kabar Jakarta - Konser BTS Tiga Hari, Jakarta Bidik Perputaran Ekonomi Rp900 Miliar","https://www.kabarjakarta.com/ekonomi-bisnis/konser-bts-tiga-hari-jakarta-bidik-perputaran-ekonomi-rp900-miliar")]),
dict(slug="gempa-m53-pacitan-10-desember-2026-bmkg-tidak-tsunami",cat="Nasional",color="#991b1b",
title="Gempa M 5,3 Guncang Pacitan Dini Hari Ini, BMKG: Tidak Berpotensi Tsunami",
desc="Gempa magnitudo 5,3 mengguncang 87 km tenggara Pacitan, Jawa Timur, Kamis 10 Desember 2026 pukul 01.01 WIB dengan kedalaman 10 km, menurut BMKG.",
paras=[
"Gempa bumi bermagnitudo 5,3 mengguncang wilayah Pacitan, Jawa Timur, pada Kamis dini hari, 10 Desember 2026. Badan Meteorologi, Klimatologi, dan Geofisika atau BMKG mencatat gempa terjadi pukul 01.01.21 WIB, menurut informasi yang dipublikasikan melalui akun resmi BMKG.",
"Pusat gempa berada di laut, sekitar 87 kilometer tenggara Pacitan, dengan kedalaman 10 kilometer. Koordinat episenter tercatat pada 8,89 derajat Lintang Selatan dan 111,44 derajat Bujur Timur, menurut data BMKG yang dikutip media.",
"BMKG menyatakan gempa tersebut tidak berpotensi tsunami. Meski begitu, guncangannya dirasakan di sejumlah daerah, antara lain skala III MMI di Malang, II-III MMI di Pacitan dan Trenggalek, serta II MMI di Bantul, Kulonprogo, Nganjuk, Ponorogo, dan Tulungagung, menurut pembaruan data gempa dirasakan BMKG.",
"Hingga laporan awal diterbitkan, belum tersedia keterangan mengenai kerusakan bangunan maupun korban jiwa akibat peristiwa tersebut, menurut laporan media pada Kamis pagi. Warga di wilayah yang merasakan guncangan diimbau tetap tenang dan memeriksa kondisi bangunan masing-masing.",
"BMKG mengingatkan data awal gempa bersifat sementara dan dapat berubah seiring kelengkapan hasil pengolahan data yang lebih stabil. Masyarakat disarankan mengikuti informasi resmi BMKG dan tidak menyebarkan kabar yang belum terverifikasi mengenai dampak gempa."],
sources=[("BSI News - Gempa M 5,3 Guncang Pacitan Jawa Timur","https://bsinews.id/gempa-m53-guncang-pacitan-jawa-timur"),("International Media - Gempa Magnitudo 5,3 Guncang Pacitan Jawa Timur","https://internationalmedia.co.id/gempa-magnitudo-53-guncang-pacitan-jawa-timur/")]),
dict(slug="huawei-matepad-pro-12-inci-indonesia-harga-rp23999-juta",cat="Teknologi",color="#1d4ed8",
title="Huawei MatePad Pro 12 Inci Resmi di Indonesia, Harga Rp23,999 Juta",
desc="Huawei MatePad Pro 12 inci hadir di Indonesia mulai 11 Desember 2026 seharga Rp23.999.000 dengan layar OLED PaperMatte 3K 144 Hz dan fitur AI, menurut Huawei.",
paras=[
"Huawei resmi memperkenalkan tablet flagship MatePad Pro 12 inci untuk pasar Indonesia. Perangkat ini dijadwalkan hadir mulai 11 Desember 2026 dengan harga Rp23.999.000, menurut keterangan Huawei yang dikutip media teknologi.",
"Tablet ini mengusung layar Flexible OLED PaperMatte berukuran 12 inci dengan resolusi 3K atau 3.036 x 1.952 piksel, refresh rate 144 Hz, dan kecerahan puncak 1.600 nits. Rasio layar terhadap bodinya mencapai 93 persen, menurut spesifikasi yang dirilis Huawei.",
"Dari sisi desain, MatePad Pro 12 inci memiliki bodi full-metal unibody setipis 4,7 milimeter dengan bobot sekitar 454 gram. Performanya ditopang chipset Kirin T93 yang dipadukan dengan RAM 12 GB dan penyimpanan internal 512 GB, menurut laporan media.",
"Kebutuhan dayanya diserahkan pada baterai 10.400 mAh dengan pengisian daya cepat 66 watt dan reverse charging hingga 40 watt. Huawei mengklaim baterai tersebut dapat menunjang pemutaran video lokal hingga 14,7 jam berdasarkan pengujian laboratorium perusahaan.",
"Untuk fotografi, tersedia kamera belakang 50 MP dan kamera depan 12 MP. Tablet ini juga mendukung aksesori Huawei Glide Keyboard serta M-Pencil Pro, dan dilengkapi fitur AI untuk aplikasi perkantoran dan pencatatan, menurut Huawei.",
"Selama periode promosi 11 Desember 2026 hingga 10 Januari 2027, Huawei menawarkan paket keuntungan pembelian dengan nilai total hingga sekitar Rp15,5 juta, sesuai syarat dan ketentuan yang berlaku, menurut keterangan perusahaan."],
sources=[("91mobiles - Huawei MatePad Pro 12 Inci Resmi di Indonesia","https://www.91mobiles.com/id/hub/huawei-matepad-pro-12-inci-resmi-di-indonesia-punya-layar-oled-papermatte-12-inci-dan-fitur-ai/"),("Telset.id - Huawei MatePad Pro 12 Meluncur, Harga Rp23,9 Juta","https://telset.id/gizmo/huawei-matepad-pro-12-meluncur-11-desember-produktivitas-ai-rp239-juta")]),
dict(slug="gerindra-ingatkan-amran-sugiono-jangan-saingi-prabowo-2029",cat="Politik",color="#065f46",
title="Gerindra Ingatkan Amran dan Sugiono Jangan Berbalik Saingi Prabowo pada 2029",
desc="Ketua Fraksi Gerindra MPR Habiburokhman meminta dua calon wapres, Andi Amran Sulaiman dan Sugiono, tidak menjadikan jabatan wapres sebagai alat menyaingi Prabowo.",
paras=[
"Partai Gerindra mengingatkan dua calon wakil presiden yang diajukan Presiden Prabowo Subianto ke MPR agar tidak membangun ambisi politik untuk menjadi pesaingnya pada Pemilihan Presiden 2029. Peringatan itu disampaikan Ketua Fraksi Gerindra MPR RI Habiburokhman kepada wartawan pada Rabu, 9 Desember 2026, menurut laporan media.",
"Dua nama yang dimaksud adalah Menteri Pertanian Andi Amran Sulaiman dan Menteri Koordinator Bidang Pembangunan Manusia dan Kebudayaan Sugiono. Habiburokhman berharap siapa pun yang terpilih menjadi wakil presiden tetap menjaga dukungan terhadap kepemimpinan Prabowo, kata Habiburokhman.",
"Habiburokhman mengingatkan adanya pengalaman politik ketika sejumlah tokoh yang sebelumnya memperoleh dukungan penuh dari Prabowo justru beralih menjadi pesaingnya. Ia menyebut sejarah mencatat tokoh-tokoh yang mendapat dukungan penuh Prabowo tetapi di kemudian hari menjadi pesaing antagonis, menurut pernyataannya.",
"Gerindra juga meminta posisi wakil presiden tidak dimanfaatkan untuk membangun kekuatan politik yang berseberangan dengan presiden. Habiburokhman menegaskan jabatan wapres jangan dijadikan alat mengonsolidasikan kekuatan politik selain untuk mendukung kebijakan Prabowo, ujarnya.",
"Menurut Habiburokhman, loyalitas kepada Prabowo merupakan syarat penting bagi wakil presiden terpilih. Wapres mendatang diharapkan benar-benar menjadi mitra presiden dalam menjalankan pemerintahan hingga akhir masa jabatan, menurut Gerindra.",
"Adapun sidang paripurna MPR untuk memilih wakil presiden pengganti Gibran Rakabuming Raka dijadwalkan berlangsung pada Jumat, 11 Desember 2026. Hingga Rabu, 9 Desember 2026, jabatan Wakil Presiden RI masih belum terisi, menurut laporan media."],
sources=[("Holopis - Gerindra Ingatkan Amran dan Sugiono Jangan Berbalik Lawan Prabowo","https://holopis.com/2026/12/09/singgung-pengkhianatan-politik-gerindra-ingatkan-amran-dan-sugiono-jangan-berbalik-lawan-prabowo/"),("Lima Pagi - Gerindra Minta Dua Cawapres Tak Saingi Prabowo pada 2029","https://www.limapagi.id/gerindra-cawapres-prabowo-pilpres-2029")]),
dict(slug="menkum-uu-perampasan-aset-kemenangan-rakyat-18-tahun",cat="Nasional",color="#991b1b",
title="Menkum Sebut UU Perampasan Aset Kemenangan Rakyat Setelah 18 Tahun Diperjuangkan",
desc="Menteri Hukum Supratman Andi Agtas menyebut pengesahan UU Perampasan Aset pada 19 November 2026 sebagai kemenangan seluruh rakyat setelah diperjuangkan 18 tahun.",
paras=[
"Menteri Hukum Supratman Andi Agtas menyebut pengesahan Undang-Undang Perampasan Aset sebagai kemenangan bagi seluruh rakyat Indonesia. Pernyataan itu disampaikan Supratman dalam siniar Kabinetalks yang dikutip media pada Rabu (9/12/2026).",
"Menurut Supratman, regulasi tersebut merupakan hasil perjuangan panjang selama 18 tahun. Pemerintah bersama Dewan Perwakilan Rakyat akhirnya menyetujui dan mengesahkan UU Perampasan Aset dalam rapat paripurna pada 19 November 2026, menurut laporan NTV News.",
"Supratman menilai keberhasilan pengesahan itu tidak terlepas dari keberanian politik Presiden Prabowo Subianto dalam mendorong lahirnya aturan yang selama ini dinantikan masyarakat. Ia menyebut pengesahan tersebut sebagai langkah berani seorang presiden, menurut kutipan pernyataannya.",
"Supratman juga menjelaskan keberanian mengesahkan aturan perampasan aset diperlukan karena regulasi itu berpotensi menyentuh kepentingan pihak-pihak yang selama ini dapat menyembunyikan hasil kejahatan, menurut laporan media.",
"Sebelumnya, Supratman menegaskan UU ini memberi perlindungan hukum bagi korban tindak pidana, termasuk nasabah asuransi dan korban investasi. Aset sitaan yang terbukti milik korban tidak langsung dirampas untuk kas negara, melainkan dapat dikembalikan kepada korban melalui mekanisme keberatan, kata Supratman."],
sources=[("NTV News - Menkum: UU Perampasan Aset Jadi Kemenangan Rakyat","https://www.ntvnews.id/news/01129981/menkum-uu-perampasan-aset-jadi-kemenangan-rakyat-perjuangan-18-tahun-akhirnya-terwujud"),("CariFakta - Menkum Sebut Pengesahan UU Perampasan Aset sebagai Kemenangan Rakyat","https://www.carifakta.com/2026/12/menkum-sebut-pengesahan-uu-perampasan.html")]),
dict(slug="kai-pesan-8-krl-baru-china-tiba-juli-2027",cat="Layanan",color="#0369a1",
title="KAI Pesan 8 Rangkaian KRL Baru dari China, Mulai Tiba Juli 2027",
desc="PT KAI mempercepat pengadaan delapan rangkaian KRL baru dari CRRC Qingdao Sifang untuk Commuter Line Jabodetabek, dijadwalkan tiba bertahap Juli sampai September 2027.",
paras=[
"PT Kereta Api Indonesia atau KAI mempercepat pengadaan delapan rangkaian Kereta Rel Listrik atau KRL baru dari China untuk mengatasi kepadatan penumpang Commuter Line Jabodetabek. Seluruh rangkaian dijadwalkan tiba di Indonesia secara bertahap mulai Juli hingga September 2027, menurut laporan media.",
"Pengadaan dilakukan melalui kerja sama lanjutan dengan produsen kereta api asal China, CRRC Qingdao Sifang Co., Ltd., yang sebelumnya telah memasok 11 rangkaian KRL untuk Indonesia. Kesepakatan percepatan produksi dan pengiriman dicapai dalam pertemuan Direktur Utama KAI Bobby Rasyidin dengan jajaran manajemen CRRC Sifang di Qingdao, China, Selasa (8/12/2026).",
"Berdasarkan jadwal yang disepakati, dua rangkaian akan diterima pada Juli 2027, empat rangkaian pada Agustus 2027, dan dua rangkaian terakhir pada September 2027. Jadwal tersebut merupakan target kedatangan armada, sedangkan tanggal mulai beroperasi melayani penumpang belum diumumkan KAI, menurut laporan media.",
"KAI menggunakan skema pemesanan ulang atau repeat order sehingga produsen dapat melanjutkan produksi mengacu pada desain dan spesifikasi teknis pengadaan sebelumnya, tanpa mengulang pengembangan desain dari awal. Bobby Rasyidin menyampaikan skema itu dipilih untuk mempercepat pemenuhan armada dengan tetap menjaga kualitas dan standar keselamatan.",
"Delapan rangkaian tambahan ini merupakan bagian dari program pemenuhan 35 rangkaian KRL untuk memperbarui armada Commuter Line Jabodetabek, bersama 11 rangkaian dari kerja sama sebelumnya dengan CRRC dan 16 rangkaian produksi PT Industri Kereta Api atau INKA. Peremajaan dinilai penting karena rata-rata usia sarana Commuter Line Jabodetabek sekitar 41 tahun, menurut KAI."],
sources=[("Bewara - Delapan KRL Baru dari China Bakal Tiba pada 2027","https://bewara.co.id/delapan-krl-baru-dari-china-bakal-tiba-pada-2027-ini-rincian-jadwalnya"),("Pasundan Ekspres - KAI Pesan 8 Rangkaian KRL Baru dari China","http://pasundanekspres.id/nasional/kai-pesan-8-rangkaian-krl-baru-dari-china-mulai-tiba-juli-2027")]),
dict(slug="peringatan-cuaca-ekstrem-banten-10-17-desember-2026-bmkg",cat="Cuaca",color="#0369a1",
title="Peringatan Cuaca Ekstrem Sepekan di Banten, Waspada Banjir hingga Longsor",
desc="BMKG Wilayah II memperingatkan potensi hujan lebat di Banten pada 10-17 Desember 2026 yang dapat memicu genangan, banjir, longsor, banjir bandang, dan pohon tumbang.",
paras=[
"Badan Meteorologi, Klimatologi, dan Geofisika atau BMKG Wilayah II memberikan peringatan dini cuaca ekstrem untuk wilayah Banten. Dalam sepekan pada 10 sampai 17 Desember 2026, beberapa kabupaten dan kota berpotensi mengalami hujan lebat, menurut BMKG.",
"BMKG menyebut Madden-Julian Oscillation atau MJO terpantau aktif di fase 2 dan secara spasial diprediksi memasuki wilayah Provinsi Banten sehingga dapat meningkatkan potensi pertumbuhan awan hujan, menurut keterangan BMKG Wilayah II.",
"BMKG mengimbau masyarakat tetap tenang dan waspada, khususnya di wilayah rawan bencana hidrometeorologi yang dapat memicu genangan, banjir, longsor, banjir bandang, dan pohon tumbang. Imbauan itu disampaikan BMKG Wilayah II melalui akun Instagramnya pada Rabu (9/12/2026).",
"Wilayah yang berpotensi hujan lebat pada periode tersebut antara lain Kabupaten Lebak, Kabupaten Pandeglang, serta Kabupaten Tangerang bagian tengah dan selatan. Sementara itu, Kota Tangerang Selatan, Kota Serang, Kota Cilegon, Kabupaten Serang, dan Kota Tangerang berpotensi hujan sedang, menurut rincian BMKG yang dikutip media.",
"BMKG meminta masyarakat melakukan langkah antisipatif, seperti memastikan saluran air tidak tersumbat, menghindari perjalanan ke daerah rawan banjir, dan mengamankan barang-barang penting. Masyarakat juga diminta memantau informasi cuaca melalui kanal resmi BMKG agar aktivitas harian tetap aman."],
sources=[("TV Bangsa - Peringatan Cuaca Ekstrem Sepekan di Banten","https://www.tvbangsa.id/berita/peringatan-cuaca-ekstrem-sepekan-di-banten-waspada-banjir-hingga-longsor-47c0e18f"),("Lima Pagi - BMKG Peringatkan Hujan Lebat di Banten hingga 17 Desember","https://www.limapagi.id/bmkg-peringatkan-cuaca-ekstrem-banten")]),
dict(slug="21-gudang-surabaya-terbakar-12-jam-ledakan-margomulyo",cat="Nasional",color="#991b1b",
title="21 Gudang di Surabaya Terbakar Lebih dari 12 Jam, Rentetan Ledakan Terdengar",
desc="Kebakaran melahap 21 gudang di Sentral Margomulyo Permai, Surabaya, sejak Selasa malam 8 Desember 2026; api baru terkendali Rabu pagi dan tidak ada korban jiwa, menurut DPKP Surabaya.",
paras=[
"Sebanyak 21 gudang di kompleks pergudangan Sentral Margomulyo Permai, Surabaya, terbakar lebih dari 12 jam sejak Selasa (8/12/2026) malam. Dinas Pemadam Kebakaran dan Penyelamatan atau DPKP Kota Surabaya menerima laporan awal sekitar pukul 20.06 WIB melalui command center, menurut DPKP.",
"Saat petugas tiba, api sudah membakar beberapa gudang dan cepat merambat ke bangunan lain di Blok A, dari Gudang A7 hingga A28. Kepala DPKP Kota Surabaya Laksita Rini menyebut perambatan berlangsung cepat karena atap antarbangunan saling menyambung tanpa sekat, menurut laporan media.",
"Selama kebakaran, rentetan ledakan terdengar dari dalam area gudang. Saksi menyebut ledakan diduga berasal dari tabung LPG yang terbakar, sementara gudang-gudang itu menyimpan barang mudah terbakar seperti plastik, kertas, oli, bahan kimia, dan ethanol, menurut laporan media.",
"DPKP mengerahkan 30 unit mobil pemadam, lima unit rescue, dan tujuh mobil tangki untuk pasokan air, dibantu robot pemadam kebakaran. Api berhasil dikendalikan sekitar pukul 06.00 WIB Rabu (9/12/2026), lalu pembasahan dilanjutkan hingga lokasi dinyatakan kondusif, menurut DPKP.",
"Api diduga bermula dari Gudang A8 yang menyimpan plastik, tetapi penyebab pasti kebakaran masih diselidiki kepolisian. Meski kerugian material diperkirakan besar dan masih didata, tidak ada korban jiwa maupun korban luka dalam peristiwa ini, menurut DPKP Surabaya."],
sources=[("BeritaTren - Kebakaran 21 Gudang di Surabaya","https://www.beritatren.com/nasional/kebakaran-21-gudang-di-surabaya-api-berkobar-semalaman-dan-robot-pemadam-diterjunkan/"),("RTM - Kebakaran Musnahkan 21 Gudang di Surabaya","https://berita.rtm.gov.my/global/senarai-berita-global/senarai-artikel/kebakaran-musnahkan-21-gudang-di-surabaya/")]),
dict(slug="6-pesilat-mojokerto-ditangkap-korban-buta-permanen",cat="Hukum",color="#7c2d12",
title="6 Pesilat di Mojokerto Ditangkap Usai Keroyok Warga, Satu Korban Buta Permanen",
desc="Polres Mojokerto menangkap enam anggota kelompok perguruan silat terkait penganiayaan tiga warga saat konvoi; satu korban mengalami kebutaan permanen pada mata kanan, kata polisi.",
paras=[
"Polisi menangkap enam anggota kelompok perguruan silat yang terlibat penganiayaan terhadap tiga warga di Mojokerto, Jawa Timur. Aksi kekerasan saat konvoi pada Minggu (19/4/2026) dini hari itu menyebabkan satu korban mengalami kebutaan permanen pada mata kanan, menurut Polres Mojokerto.",
"Kanit Resmob Satreskrim Polres Mojokerto Iptu Sukron Makmun menjelaskan, lima tersangka ditangkap pada Jumat (4/12/2026), sedangkan satu tersangka lain lebih dahulu diamankan pada 20 April 2026. Penangkapan lima orang itu merupakan hasil pengembangan pemeriksaan terhadap tersangka pertama, kata Sukron kepada wartawan Rabu (9/12/2026).",
"Menurut Sukron, para tersangka merupakan bagian dari rombongan perguruan silat yang berkonvoi dari Mojokerto Kota menuju Mojokerto Kabupaten. Peristiwa pertama terjadi di Jalan Raya Mojosari-Pacet, Desa Sampangagung, Kecamatan Kutorejo, sekitar pukul 01.30 WIB, menurut polisi.",
"Korban yang mengalami buta permanen adalah warga Gresik yang sedang pulang dari kawasan wisata Pacet; ia dipukul menggunakan sebatang bambu hingga penglihatan mata kanannya rusak permanen, menurut keterangan polisi. Dua korban lain juga mengalami luka-luka.",
"Keenam tersangka kini ditahan di Rumah Tahanan Polres Mojokerto. Polisi menerapkan pasal pengeroyokan bagi lima tersangka, sedangkan satu tersangka dikenakan pasal penganiayaan dengan ancaman maksimal lima tahun penjara, kata Sukron."],
sources=[("LensaHukum - Polisi Tangkap Enam Pesilat Pelaku Penganiayaan di Mojokerto","https://lensahukum.co.id/polisi-tangkap-enam-pesilat-mojokerto"),("PosBali - Polisi Tangkap 6 Pesilat Usai Keroyok Warga Mojokerto","https://posbali.co.id/polisi-tangkap-pesilat-mojokerto")]),
dict(slug="hasil-liga-champions-real-madrid-hajar-arsenal-4-2-mbappe",cat="Bola",color="#166534",
title="Hasil Liga Champions: Mbappe Brace, Real Madrid Hajar Arsenal 4-2",
desc="Real Madrid menang 4-2 atas Arsenal di Emirates pada matchday keenam Liga Champions, Kamis 10 Desember 2026 dini hari WIB; Kylian Mbappe mencetak dua gol dalam enam gol babak pertama.",
paras=[
"Real Madrid menghajar Arsenal 4-2 dalam matchday keenam Liga Champions di Emirates Stadium, Kamis (10/12/2026) dini hari WIB. Kylian Mbappe mencetak brace dalam laga yang menghadirkan enam gol seluruhnya di babak pertama, menurut Reuters.",
"Madrid membuka keunggulan sangat cepat lewat Mbappe pada menit ke-2, lalu Yan Diomande menggandakan skor dua menit kemudian. Arsenal membalas melalui Martin Odegaard pada menit ke-13, tetapi Mbappe kembali mencetak gol pada menit ke-19 untuk membuat skor 3-1, menurut laporan pertandingan.",
"Arsenal memperkecil ketertinggalan lewat sundulan Viktor Gyokeres pada menit ke-38. Namun Jude Bellingham memanfaatkan bola liar di masa injury time babak pertama untuk membawa Madrid unggul 4-2 saat turun minum, menurut Reuters.",
"Di babak kedua Arsenal berusaha mengejar, tetapi Madrid mampu menjaga keunggulan hingga peluit akhir. Kemenangan ini membuat Madrid memenangi enam laga fase liga dan mengamankan tempat di babak 16 besar, menurut Reuters.",
"Mbappe menjadi bintang kemenangan Madrid dengan dua golnya, sekaligus memperpanjang catatan golnya di Liga Champions musim ini. Arsenal, yang mengoleksi 11 poin dari enam laga, kini harus berjuang untuk finis di delapan besar fase liga, menurut data Opta yang dikutip The Analyst."],
sources=[("Reuters - Mbappe Double Helps Real Madrid Beat Arsenal","https://www.reuters.com/sports/soccer/mbappe-double-helps-real-madrid-beat-arsenal-seal-last-16-place-2026-12-09/"),("The Analyst - Arsenal 2-4 Real Madrid Stats","https://theanalyst.com/articles/arsenal-vs-real-madrid-stats-champions-league-december-2026")]),
dict(slug="harbolnas-2026-dimulai-hari-ini-target-rp40-triliun",cat="Ekonomi",color="#047857",
title="Harbolnas 2026 Dimulai Hari Ini, Target Transaksi Rp40 Triliun",
desc="Hari Belanja Online Nasional atau Harbolnas 2026 berlangsung 10-16 Desember 2026 dengan target transaksi Rp40 triliun, naik 5-10 persen dari capaian 2025 sebesar Rp36,4 triliun, kata Mendag Budi Santoso.",
paras=[
"Hari Belanja Online Nasional atau Harbolnas 2026 resmi dimulai hari ini, Kamis (10/12/2026), dan berlangsung selama tujuh hari hingga 16 Desember 2026. Pemerintah menargetkan nilai transaksi mencapai Rp40 triliun, menurut Menteri Perdagangan Budi Santoso.",
"Target tersebut meningkat sekitar 5 sampai 10 persen dibandingkan realisasi Harbolnas 2025 yang mencapai Rp36,4 triliun, kata Budi. Harbolnas tahun ini merupakan hasil kolaborasi Kementerian Perdagangan dengan kementerian dan lembaga terkait serta Asosiasi E-Commerce Indonesia atau idEA, menurut laporan media.",
"Dari tujuh hari penyelenggaraan, enam hari di antaranya dikhususkan untuk promosi produk lokal dengan tagar Pilih Lokal untuk Nusantara, kata Budi saat peluncuran Harbolnas 2026 di Jakarta pada Jumat (4/12/2026). Pemerintah juga melibatkan lebih dari 1.200 pelaku usaha digital, menurut laporan media.",
"Harbolnas diharapkan menjadi salah satu pendorong konsumsi masyarakat dan pertumbuhan ekonomi nasional pada kuartal IV-2026, menurut pemerintah. Menteri Koordinator Bidang Perekonomian Airlangga Hartarto sebelumnya menyebut Harbolnas sebagai salah satu strategi mendorong pertumbuhan ekonomi akhir tahun.",
"Konsumen diimbau membandingkan harga dan membaca syarat promo sebelum bertransaksi, serta berbelanja hanya melalui platform dan tautan resmi. Waspadai tautan diskon palsu yang meminta data pribadi atau kode OTP dengan mengatasnamakan Harbolnas."],
sources=[("Kemenko Perekonomian - Harbolnas 2026 Resmi Dibuka Target Transaksi Rp40 Triliun","https://ekon.go.id/publikasi/detail/7285/dukung-daya-beli-masyarakat-dan-perluas-pasar-produk-lokal-harbolnas-2026-resmi-dibuka-dengan-target-transaksi-rp40-triliun"),("Investor Daily - Harbolnas 2026 Bidik Transaksi Rp40 Triliun","https://investor.id/business/464549/harbolnas-2026-bidik-transaksi-rp-40-triliun")]),
dict(slug="ancol-gratis-nataru-2026-syarat-reservasi-tiket",cat="Layanan",color="#be185d",
title="Ancol Gratis saat Nataru 2026, Ini Tanggal dan Syarat Reservasinya",
desc="Tiket masuk kawasan Ancol gratis pada 24, 25 Desember 2026 dan 1 Januari 2027; pengunjung wajib reservasi online paling lambat H-1 dan satu email maksimal tiga tiket, menurut pengelola Ancol.",
paras=[
"Taman Impian Jaya Ancol menyiapkan program tiket masuk kawasan gratis selama tiga hari untuk menyambut libur Natal 2026 dan Tahun Baru 2027. Program ini berlaku pada 24 dan 25 Desember 2026 serta 1 Januari 2027, menurut pengelola Ancol.",
"Meski gratis, pengunjung tidak bisa langsung datang tanpa pemesanan. Calon wisatawan wajib melakukan reservasi secara online melalui situs resmi Ancol paling lambat satu hari sebelum tanggal kunjungan, menurut ketentuan pengelola.",
"Jadwal reservasi berbeda untuk tiap tanggal kunjungan: kunjungan 24 Desember 2026 direservasi pada 22-23 Desember, kunjungan 25 Desember direservasi pada 23-24 Desember, dan kunjungan 1 Januari 2027 direservasi pada 30-31 Desember 2026, menurut pengelola Ancol.",
"Setiap alamat email hanya dapat digunakan untuk reservasi maksimal tiga tiket gratis. Tiket gratis hanya berlaku untuk akses masuk orang ke kawasan Ancol dan tidak termasuk tiket kendaraan maupun tiket unit rekreasi seperti wahana di dalamnya, menurut pengelola.",
"Program ini sejalan dengan kebijakan Pemerintah Provinsi DKI Jakarta yang menggratiskan sejumlah destinasi wisata selama libur Nataru. Gubernur DKI Jakarta Pramono Anung juga menetapkan tarif transportasi publik Jakarta sebesar Rp1 pada 24, 25, dan 31 Desember 2026 serta 1 Januari 2027, menurut laporan media."],
sources=[("Ancol - Liburan Seru Masuk Ancol Gratis","https://www.ancol.com/promo/liburan-seru-masuk-ancol-gratis"),("Investor Trust - Pramono Gratiskan Tiket Masuk Ancol hingga TMII selama Libur Nataru","https://investortrust.id/national/125039/pramono-gratiskan-tiket-masuk-ancol-hingga-tmii-selama-libur-nataru")]),
dict(slug="hasil-liga-champions-dortmund-comeback-inter-2-1-beier",cat="Bola",color="#166534",
title="Hasil Liga Champions: Gol Beier Menit Akhir, Dortmund Comeback Hajar Inter 2-1",
desc="Borussia Dortmund menang comeback 2-1 atas Inter Milan di Liga Champions, Kamis 10 Desember 2026 dini hari WIB; Maximilian Beier mencetak gol kemenangan di masa injury time.",
paras=[
"Borussia Dortmund menang dramatis 2-1 atas Inter Milan dalam matchday keenam Liga Champions di Signal Iduna Park, Kamis (10/12/2026) dini hari WIB. Gol Maximilian Beier di masa injury time memastikan comeback tuan rumah, menurut laporan pertandingan.",
"Inter lebih dulu unggul pada menit ke-44 lewat Federico Dimarco. Gol itu lahir dari umpan tumit brilian Lautaro Martinez yang diteruskan Dimarco dengan tembakan kaki kiri ke pojok gawang, menurut laporan media.",
"Dortmund menyamakan kedudukan pada menit ke-63 melalui penalti Serhou Guirassy. Penalti diberikan setelah kiper Inter Josep Martinez menerjang Beier saat keluar menyambut bola, dan Guirassy mengeksekusinya ke pojok atas gawang untuk gol kelimanya di fase liga musim ini, menurut laporan pertandingan.",
"Saat laga tampak akan berakhir imbang, Fabio Silva melepaskan umpan silang mendatar di kotak penalti pada masa injury time dan Beier yang tidak terkawal menyambarnya menjadi gol kemenangan 2-1 untuk Dortmund, menurut laporan media.",
"Kemenangan ini membuat Dortmund mengoleksi 13 poin dari enam laga dan naik ke posisi enam klasemen fase liga, sedangkan Inter tertahan dengan sembilan poin dan turun ke peringkat 13, menurut laporan pertandingan."],
sources=[("Inter.it - Dortmund 2-1 Inter","https://www.inter.it/en/news/borussia-dortmund-inter-champions-league-2026-27"),("SuperSport - Beier Late Show Helps Dortmund Sink Inter","https://supersport.com/football/news/42d3d1c2-425e-422a-9fec-c5d5627d1d9f/beier-late-show-helps-dortmund-sink-inter-in-champions-league")]),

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
    for i,a in enumerate(reversed(A)):
        rel=[x for x in reversed(A) if x is not a][:3]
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
        "Berita viral Indonesia hari ini 10 Desember 2026: Dortmund comeback hajar Inter 2-1, Ancol gratis saat Nataru, dan Harbolnas 2026 dimulai target Rp40 triliun.",home))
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
