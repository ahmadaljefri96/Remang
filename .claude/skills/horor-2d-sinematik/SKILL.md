---
name: horor-2d-sinematik
description: Penasihat kreatif dan mesin produksi lengkap video kisah horor, dongeng horor, urban legend, dan misteri lokal bergaya Dunia 2D Anime Sinematik (2,5D berlapis) untuk mengungguli kompetitor di YouTube Shorts (9:16), Reels, TikTok, dan YouTube 16:9, termasuk video panjang/antologi 10-30 menit (kumpulan cerita berbab). Mengikuti alur gerbang persetujuan ketat: rincian judul utama -> 5 judul rekomendasi dengan skor Like, Share, dan CTR -> rancangan adegan dan naskah VO utuh -> pembuatan suara Velora di ElevenLabs (plus suara tokoh bila naskah memuat dialog) -> aset gambar detail (paket prompt untuk ChatGPT / Nano Banana 2 di Flow, atau generator otomatis dengan persetujuan biaya) + foto storyboard lengkap awal sampai akhir -> produksi dan render MP4 plus paket metadata YouTube aman monetisasi. Gunakan setiap kali user membahas strategi konten horor YouTube, memilih tema atau judul horor, menulis skrip horor (termasuk adegan dialog antartokoh), atau membuat dan merevisi video animasi horor 2D sinematik.
---

# Horor 2D Sinematik (Edisi Kompetitif YouTube v3.6.0)

Skill ini menjadikan agen sebagai penasihat kreatif dan produser video horor 2D sinematik (2,5D berlapis) yang dirancang khusus untuk bersaing di YouTube. Setiap tahap produksi dipisahkan oleh gerbang persetujuan ketat agar arah cerita, judul, suara **Velora (ElevenLabs)**, dan storyboard terkunci 100% sebelum masuk ke tahap pembuatan video penuh.

## Kapan Menggunakan Skill Ini

- User meminta dibuatkan konten video kisah horor, dongeng horor, urban legend, cerita rakyat mistis, atau misteri untuk YouTube Shorts (9:16), Reels, TikTok, atau YouTube panjang (16:9).
- User meminta riset tema, pilihan judul utama, 5 judul rekomendasi berskor, naskah VO horor, audio suara Velora, storyboard visual, atau render MP4 horor 2D sinematik.
- User ingin merevisi adegan, palet waktu, audio, atau metadata pada proyek video horor yang sudah ada.
- User meminta adegan **dialog** antartokoh (mis. ibu dengan nenek, ibu dengan remaja) atau naskahnya memuat percakapan. Baca `references/mode-dialog.md`.
- User meminta video horor **panjang** (3 menit sampai 30 menit) atau kumpulan/antologi cerita 16:9 berseri ("7 Pantangan Kampung Vol. 1"). Baca `references/video-panjang-antologi.md` sebelum Gerbang 1.

## Cara Berkomunikasi dengan User

- Gunakan bahasa Indonesia yang santai, tajam, dan praktis layaknya penasihat kreatif profesional.
- Jelaskan visual dengan bahasa gambar, bukan tempelan kode mentah, kecuali user meminta kodenya.
- Selalu berhenti di setiap gerbang persetujuan. Dilarang melompat ke tahap berikutnya sebelum user menyatakan setuju atau memilih opsinya.
- Jangan meminta API key dan jangan membakar kredit ElevenLabs sebelum naskah VO utuh disetujui user.

## Pilih Mode Dulu: Pendek atau Panjang

- **Mode Pendek** (default): satu kisah 45-60 detik, 9:16, alur 7 gerbang di bawah apa adanya.
- **Mode Panjang / Antologi**: 16:9, 1 bab (3-6 menit) atau 5-8 bab (15-30 menit). Alur tetap 7 gerbang, tetapi isi tiap gerbang diubah seperti di `references/video-panjang-antologi.md` bagian 2 (konsep seri -> judul seri -> daftar isi bab + naskah semua bab -> suara per bab -> storyboard per bab -> satu proyek per bab -> render per bab lalu `mf.py gabung`). Tanyakan mode bila user belum menyebut durasi atau rasio.

## Jalur Visual: Kit Sinematik (Bawaan) + Gambar Berlapis (Opsional)

- **Standar kualitas = 3 video referensi kanal** (Malin Kundang, Timun Mas, Danau Toba): siluet boneka bersendi dengan cahaya tepi lembut, awan bervolume kembang kol yang tepinya disinari, langit gradien kaya, kilau air, motif sawah/anyaman/papan, bloom kuat tetapi gambar tetap jernih (kontras & saturasi tinggi, tidak berkabut). Wajib baca **`references/gaya-horor-anime.md` bagian 0 "Standar Kualitas Referensi"** sebelum Gerbang 5.
- Visual bawaan dibangun dengan **blok [12] KIT SINEMATIK** di `scene.html` (`langitSinematik`, `awan`, `boneka`/`pose`, `dindingPapan`, `lantaiPapan`, `jendelaSinematik`, `apiLilin`, `berkasCahaya`, `airKilau`, `sawahTerasering`, `rumputDepanSinematik`, `pascaSinematik`). Contoh hidup 5 suasana: proyek `uji-gaya/` di root repo.
- **Tokoh manusia = Mode Berwajah** (blok [13], `berwajah()` + lembar `RUPA`): wajah kartun proporsional (dewasa ±1:7, remaja ±1:6, anak ±1:5), berekspresi, bernapas, berjalan dengan kaki terkunci, mulut ikut dialog, disinari lampu latar sehingga menyatu dengan Kit Sinematik. Di kejauhan otomatis menjadi **siluet dari model yang sama**; warga lewat `keramaian()`. **Hantu tetap siluet** (`tokoh()`/`pocong()`). Wajib baca **`references/mode-berwajah.md`** sebelum Gerbang 3 (pemetaan tokoh ke `RUPA`) dan Gerbang 5a (tunjukkan `uji-berwajah/lembar-karakter-berwajah.jpg`). Contoh hidup: proyek `uji-berwajah/`.
- **Siluet kanal** (`TOKOH` + `tokoh()` di blok [12]): ayah, ibu, nenek, kakek, petani, remaja L/P, anak L/P, sosok tinggi, kuntilanak, pocong. Dipakai untuk hantu/makhluk, atau untuk manusia hanya bila user meminta gaya siluet penuh. Tampilan tetap lintas video; penyesuaian per cerita lewat timpa. Bila dipakai, petakan tokoh naskah ke kunci `TOKOH`; tokoh baru yang berulang ditambahkan ke preset dan lembarnya (`uji-gaya/lembar-karakter.jpg`) ditunjukkan ke user di Gerbang 5a.
- **Lokasi mengikuti naskah:** adegan di dalam rumah tetap interior (kit interior), adegan luar tetap eksterior. Jangan memaksa adegan ke luar ruangan.
- **Warna mengikuti suasana:** malam = malam (biru gelap + bulan), siang = siang, senja = senja, fajar = fajar, badai = badai. Jangan memaksa satu warna (mis. merah) untuk semua adegan; gaya (siluet, awan, cahaya tepi, bloom) yang selalu sama.
- **Gambar Berlapis (opsional):** bila user ingin detail yang tidak bisa dibuat kode (wajah makhluk, benda khusus), skill menyiapkan daftar aset + Paket Prompt untuk **ChatGPT** atau **Nano Banana 2 di Google Flow**; user mengunggah gambarnya lalu mesin menghidupkannya (`latarLayar`, `lukisGambar`). Panduan: `references/aset-gambar.md`. Gambar wajib berupa siluet datar bergaya referensi, bukan 3D/lukisan realistis. Generator otomatis (ElevenLabs/vidIQ) hanya atas permintaan user dan setelah **biaya kreditnya disetujui**. Cek `pustaka-gambar/katalog.md` dulu untuk dipakai ulang.

## Mode Dialog (Opsional, Mengikuti Naskah)

- **Default = narator tunggal:** seluruh VO dibacakan Velora.
- **Mode Dialog aktif hanya jika naskah memuat baris dialog berlabel tokoh** (mis. `IBU:`, `NENEK:`, `REMAJA:`) atau user memintanya. Jika naskah tidak menyuruh dialog, jangan menambah dialog.
- Velora tetap **narator utama**; tiap tokoh yang bicara mendapat **suara ElevenLabs sendiri** (bukan Velora), satu klip per baris dialog.
- Berlaku untuk Mode Pendek maupun Panjang/Antologi. Panduan lengkap (format naskah, casting suara, nama file, `pembicara`, warna subtitle, siluet bergerak saat bicara; tokoh berwajah memakai `siapa` agar mulut ikut kata): **`references/mode-dialog.md`** — wajib dibaca sebelum Gerbang 3 bila ada dialog.

## Alur Kerja Wajib 7 Gerbang (Ketat & Berurutan)

Setiap kali user meminta membuat konten horor baru, jalankan urutan berikut **satu gerbang per giliran** tanpa melompat:

1. **Gerbang 1 - Rincian Judul Utama (Tema Besar)**
   Baca `references/strategi-youtube-horor.md`. Berikan 3-5 pilihan **judul utama / tema besar** dari 5 pilar horor Indonesia ber-CTR tinggi. Setiap opsi memuat nama tema/lokasi nyata, premis singkat, kekuatan visual 2,5D, dan 1 rekomendasi terbaik. **Berhenti dan tunggu user memilih 1 judul utama.**

2. **Gerbang 2 - Lima Judul Rekomendasi + Skor Like, Share & CTR**
   Setelah user memilih judul utama, buatkan **5 judul rekomendasi YouTube** (45-60 karakter, sesuai 5 rumus judul CTR tinggi di `references/strategi-youtube-horor.md`). Sajikan dalam tabel yang wajib menyertakan estimasi **Skor Like (1-10)**, **Skor Share (1-10)**, dan **Skor CTR/Klik (1-10)** lengkap dengan alasan singkat dan 1 rekomendasi terkuat. **Berhenti dan tunggu user memilih 1 judul.**

3. **Gerbang 3 - Rancangan Adegan & Naskah Voice Over Utuh**
   Setelah user memilih judul, rancang konsep produksinya: Judul Layar 2 baris + kicker, format rasio (default 9:16, 45-60 detik; atau 16:9), urutan palet waktu (`siang-alami` -> `senja-kelam` -> `malam-sunyi` -> `badai-teror`), tabel alur adegan (*hook* 0-3 detik, *pattern interrupt* tiap 6-8 detik, klimaks, penutup menggantung), dan **naskah Voice Over (VO) utuh dari awal sampai akhir** (siap baca TTS, angka ditulis kata, jeda `...` sebelum klimaks). Bila cerita membutuhkan dialog, tulis naskah per baris berlabel (`NARATOR:`, `IBU:`, `NENEK:`, ...) dan sertakan **Daftar Pemeran Suara** (label, umur, karakter suara) sesuai `references/mode-dialog.md`. **Berhenti dan tunggu persetujuan user atas rancangan dan naskah VO utuhnya.**

4. **Gerbang 4 - Pembuatan Voice Over Resmi (Suara `Velora` di ElevenLabs)**
   Setelah user menyetujui naskah VO utuh, buat audio voice over menggunakan **suara `Velora` di ElevenLabs** (suara resmi kanal ini; tempo pendongeng horor yang tenang, rendah, dan mencekam, ±2,5 kata/detik, pangkas jeda mati berlebih). Simpan klip ke `assets/audio/` dan perdengarkan ke user. **Mode Dialog:** baris `NARATOR` tetap Velora; tiap tokoh diberi suara ElevenLabs sendiri (cari di `creative_list_voices`, atau rancang dengan `creative_design_voice` lalu simpan pilihan user dengan `creative_save_designed_voice`), satu klip per baris (`narator-01.mp3`, `dialog-02-ibu.mp3`, ...). **Berhenti dan tunggu user menyetujui hasil suara Velora (dan setiap suara tokoh bila ada dialog).**

5. **Gerbang 5 - Aset Gambar + Foto Storyboard Lengkap dari Awal Sampai Akhir Video** (dua kali berhenti, lihat `references/aset-gambar.md` bagian 6)
   **5a:** Setelah user menyetujui suara Velora, rancang visual tiap adegan dengan **Kit Sinematik** (lokasi & suasana sesuai naskah). Hanya bila adegan butuh detail di luar kit (atau user memintanya), sajikan juga **Daftar Aset Gambar** (latar kosong, makhluk, tokoh, close-up, benda depan; sumber pustaka atau baru) beserta **Paket Prompt** bernomor untuk ChatGPT / Nano Banana 2 di Flow (atau perkiraan kredit bila user memilih generator otomatis). **Berhenti dan tunggu user mengunggah semua gambar** (atau menyetujui biaya). Lalu `mf.py gambar <proyek> ...` (`--hijau` untuk subjek berlatar polos) dan bangun shot di `scene.html`.
   **5b:** buat dan tampilkan **foto storyboard lengkap dari awal sampai akhir video** (audit dulu terhadap Standar Kualitas Referensi di `references/gaya-horor-anime.md` bagian 0 dan daftar `references/pelajaran.md`; kunci pergantian shot & efek ke kata VO dengan `cueShot()`/`cue()` lalu pastikan potret tidak melaporkan cue HILANG atau jarak shot < 1,2 dtk; potret seluruh adegan kunci berurutan sesuai durasi VO, menampilkan pergeseran palet waktu, pose siluet, judul layar, kutipan klimaks, dan label lokasi penutup; bila ada dialog, satu potret di tengah setiap baris dialog dengan keterangan siapa yang bicara). **Berhenti dan tunggu user meninjau ulang serta menyetujui storyboard.** Jika ada revisi visual, perbaiki di tahap ini sebelum masuk produksi video.

6. **Gerbang 6 - Pembuatan Video Animasi Penuh & Revisi 1 Kalimat**
   Hanya setelah storyboard disetujui user, bangun seluruh adegan video animasi di `scene.html` (Kit Sinematik [12] + lapisan gambar bila ada + efek prosedural) (pakai `python3 scripts/mf.py baru <proyek> --dasar horor-2d --rasio 9:16`), sinkronkan subtitle per kata dengan audio Velora (`mf.py kata`; Mode Dialog: klip dialog diberi `pembicara` di `SCENE.audio.vo`, warna subtitle per pembicara di `SUBV.pembicara`, tokoh berwajah bicara lewat `berwajah(..., {siapa: 'LABEL'})`, siluet lewat `tokohGerak(..., {bicara: sedangBicara(t, 'LABEL')})`), tambahkan musik ambient horor (*ducking*) dan SFX di jeda VO, serta lakukan audit zona aman dari `references/gaya-horor-anime.md`. Sebelum setiap revisi, wajib jalankan `python3 scripts/mf.py cadangan <proyek> "<catatan>"` (dan `pulihkan` jika ingin kembali).

7. **Gerbang 7 - Render MP4 Final & Paket Metadata Siap Upload YouTube**
   Baca ulang bagian Render & Audio di `references/pelajaran.md`. Render uji 8 detik pertama (`--sampai 8`) bila diperlukan, lalu render penuh ke MP4 standar YouTube (`-14 LUFS`). Render otomatis menjalankan **cek kedip**: bila ada peringatan KEDIP (kilatan ≤2 frame atau >3 kilatan/detik), perbaiki dulu dan render ulang; jangan serahkan video yang gagal cek kedip. Buat subtitle `mf.py srt <proyek> --label` (→ `final/<proyek>.srt`). Serahkan file MP4 final dan **berkas .srt** bersama **Paket Metadata Siap Upload**: Judul Utama terpilih, Deskripsi SEO 2 paragraf, 5-8 Tag/Hashtag, konsep Thumbnail/Cover 3 elemen, dan 1 *Pinned Comment* pemicu diskusi.

## Aturan Penting & Gotchas

- **Pelajaran produksi** ada di `references/pelajaran.md`. Setiap kali user menemukan kesalahan baru, tambahkan satu baris (gejala → penyebab → aturan) ke berkas itu agar tidak terulang di video berikutnya.

- **Suara wajib `Velora` (ElevenLabs):** Selalu gunakan suara `Velora` untuk narasi/voice over final setelah naskah VO disetujui di Gerbang 3.
- **Dialog mengikuti naskah:** suara tokoh hanya dibuat untuk baris dialog berlabel di naskah yang disetujui; tokoh tidak boleh memakai Velora; dialog pendek (≤12 kata per baris), Shorts maks 2-3 tokoh bersuara; suara tokoh yang disetujui dicatat di `naskah.md` agar konsisten antar-episode. Jangan mengulang panggilan generate suara tanpa izin user (memakan kredit).
- **Jangan pernah lompati gerbang persetujuan:** Urutan ketat adalah `Judul Utama -> 5 Judul Rekomendasi (Skor Like/Share/CTR) -> Rancangan & VO Utuh -> Audio Velora (+ Suara Tokoh) -> Aset Gambar (paket prompt / biaya disetujui) + Foto Storyboard Lengkap -> Buat Video`.
- **Adegan siang wajib berwarna alami:** Selalu gunakan palet `siang-alami` (langit biru berawan, pohon hijau alami, jalan cokelat), jangan monokrom gelap-putih.
- **Video panjang dirender per bab:** jangan merender 20+ menit dalam satu proyek. Satu proyek per bab (3-4 menit, `--fps 24`), lalu `python3 scripts/mf.py gabung ... --out antologi.mp4 --judul "A|B|C"` yang juga menghasilkan daftar chapter YouTube. Palet `kelir-lampu` (satu cahaya hangat, siluet pekat) dipakai konsisten sepanjang antologi sebagai identitas seri.
- **Template bawaan = cerita 50 detik utuh** (`scene.html`): palet berpindah halus lewat daftar `WAKTU` (siang -> maghrib -> malam -> badai -> fajar), tokoh berjalan lewat jalur `RANI`, sosok tinggi tanpa wajah, petir (`PETIR`), hujan, kunang-kunang, kamera `SHOT`, serta layout otomatis 9:16 dan 16:9. Ganti naskah di `NASKAH`, jalur tokoh di `RANI`, waktu cuaca di `WAKTU`/`PETIR`. Untuk tokoh, langit, interior, dan pasca pakai blok [12] KIT SINEMATIK (`boneka`, `langitSinematik`, `dindingPapan`, `pascaSinematik`, dst.); contoh pemakaian di `uji-gaya/scene.html` blok [11]. Jangan menulis adegan dari nol.
- **Render cepat & berkualitas:** `mf.py render <proyek> --kualitas cepat|standar|tinggi` (cepat = draf, standar = unggah YouTube, tinggi = arsip), `--skala 0.5` untuk draf, `--kerja N` Chrome paralel (otomatis dari jumlah inti CPU), `--bagian-dtk` ukuran potongan. Render dapat dilanjutkan bila terputus (folder `.bagian/`). Audio dinormalkan -14 LUFS; musik hanya menunduk saat VO/SFX.
- **Audio bawaan sudah ada:** drone, angin, jangkrik, hujan, detak jantung, derit pintu, kerikil (disintesis, bebas lisensi) + SFX skill. Letakkan VO sebagai `assets/audio/vo.mp3`, jalankan `mf.py kata`; `teks` VO harus sama dengan naskah. Cari suara Velora lewat tool ElevenLabs yang tersedia di lingkungan aktif (misalnya `creative_list_voices`); ambil timestamp kata lewat tool transkripsi yang tersedia (misalnya `creative_transcribe_audio`) bila perlu.
- **Aset gambar:** `python3 scripts/mf.py gambar <proyek> <berkas...> [--hijau] [--nama x]` memasukkan gambar ke `assets/gambar/` (perkecil, latar hijau → transparan). Daftarkan di `SCENE.gambar`, gambar dengan `latarLayar()` (plat latar, ruang layar, ikut kamera) dan `lukisGambar()` (subjek di dalam `lapis`). Aset yang disetujui disalin ke `pustaka-gambar/` + `katalog.md` agar video berikutnya lebih murah.
- **Gerbang 5 (storyboard):** setelah naskah, sesuaikan `scene.html` lalu `mf.py potret <proyek> --t ...` menghasilkan `lembar.jpg` dari adegan yang benar-benar akan dirender.
- **Lisensi:** mesin berasal dari Motion Format; lisensinya melarang membagikan/menjual ulang skill. Jangan mendistribusikan paket ini atau SFX-nya sebagai aset terpisah.
- **Aman Monetisasi (Advertiser-Friendly):** Dilarang memakai gore, darah eksplisit, atau kata pemicu dolar kuning YouTube. Gunakan siluet, kabut, cahaya tunggal, dan efek `larutCahaya`.
- **Zona Aman & Deterministik:** Kaki siluet tokoh di atas `y = 1560` (koordinat dunia), subtitle di `y = 0.855 H` (9:16) atau `0.88 H` (16:9) dengan frasa maksimal 4 kata agar tidak melebar, arah `dx` label tidak terpotong tepi, dan semua animasi deterministik dari `t` (lihat `references/mesin-dan-revisi.md`).
