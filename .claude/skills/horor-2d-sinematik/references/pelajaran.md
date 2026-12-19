# Pelajaran Produksi: Kesalahan yang Sudah Pernah Terjadi

Baca berkas ini sebelum Gerbang 5 (storyboard) dan sebelum Gerbang 7 (render final). Setiap butir pernah benar-benar
terjadi di produksi kanal ini atau di mesin sejenis. **Tambahkan butir baru setiap kali user menemukan kesalahan**
(satu baris: gejala → penyebab → aturan), di bagian yang sesuai.

## Gaya visual
- Gambar AI (generator gambar) cenderung jadi 3D/lukisan realistis, bukan siluet datar referensi → user menolak.
  Visual bawaan = Kit Sinematik [12]; gambar AI hanya untuk detail khusus dan prompt wajib meminta siluet datar.
- Awan berupa bola-bola terpisah atau bulat seperti gelembung = salah. Awan referensi berbentuk kembang kol,
  badan gelap, tepi disinari. Pakai `awan()`/`langitSinematik()`, jangan `arc()` manual.
- Bloom/kabut menumpuk membuat gambar pucat berkabut. Satu `pascaSinematik()` per frame, grain ≤ .08.
- Warna jangan dipaksakan (mis. merah semua). Malam = malam, siang = siang; gayanya yang tetap.
- Lokasi ikut naskah: adegan di dalam rumah tetap interior, jangan dipindah ke luar demi pemandangan.
- Interior polos terasa kosong: minimal 3-5 `perabot()` + balok atap + satu sumber cahaya yang menerangi dinding.

## Tokoh & siluet
- Pakai preset `TOKOH` lewat `tokoh()`; merakit `boneka()` mentah membuat tokoh berubah-ubah antar adegan.
- Cahaya tepi di dua sisi / terlalu tebal terlihat seperti garis stiker. `rim` hanya di sisi sumber cahaya,
  tebal ±5 px (`rimLebar`). Garis terang di sisi lain biasanya ilusi kontras dengan langit, cek per piksel dulu.
- Tokoh duduk tanpa alas terlihat melayang: beri `perabot('kursi'|'dipan')` atau dudukkan di lantai/tikar.
- Tokoh jangan pernah diam total: ganti pose pada kata penting (`cue`), angguk saat bicara (`bicara`), napas `berdiri`.
- Tokoh klimaks tak terbaca di depan pintu gelap: beri latar terang (pintu bercahaya dingin) di belakang siluet.
- Tokoh kecil di tengah layar tidak terasa: saat momen emosi, tokoh utama ½–⅔ tinggi layar di lapisan depan.

## Komposisi & kamera
- Terlalu banyak potongan (11 dip-cut di Short 68 dtk) terasa patah. Maksimal 2-3 potongan keras; selebihnya
  kamera mengalir (dorong, geser, tarik) dan adegan berganti di dalam gerak kamera.
- Shot di bawah 1,2 dtk terasa glitch. Kunci pergantian shot dengan `cueShot()`; potret memperingatkan jarak < 1,2 dtk.
- Benda yang disebut VO harus memenuhi ≥⅓ layar saat diucapkan; benda kecil di pinggir tidak terlihat di HP.
- Strip di bawah subtitle jangan lantai/air kosong: naikkan kamera atau isi dengan rumput depan / perabot dekat.
- Satu efek "wow" (petir, sinar, awan tersibak, cahaya menyala) tiap 6-8 dtk agar retensi tidak turun.

## Teks & waktu
- Waktu yang ditebak dalam detik meleset saat VO dibuat ulang. Kunci efek/label/SFX/shot ke kata VO dengan
  `cue('kata', ke)`; `mf.py kata` memperbarui kata.js lalu semua cue ikut bergeser.
- Kata yang diucapkan dua kali: `cue('dimas', 2)` = kemunculan kedua. Kata tak ditemukan = error halaman.
- Subtitle di pagi/siang kurang kontras: pasca menambah scrim bawah; jangan hapus.
- Label/stempel jangan menutupi kata atau wajah yang sedang dibahas.

## Audio
- `dynaudnorm` membuat kata pertama tiap klip (mis. "Dimas") nyaris tak terdengar (~19 dB lebih pelan).
  Ratakan VO dengan `acompressor` + gain ke −20 LUFS (sudah di `mf.py`); jangan kembali ke dynaudnorm.
- Bisikan/dialog pelan tertutup hujan & angin: `duckDb` −10 s.d. −12 per klip di `MIX`, naikkan klip `db` +4.
- Petir terlalu keras menenggelamkan dialog: SFX petir ≤ .5, dan beri jeda hening 0,5 dtk sebelum klimaks.
- Master loudnorm sendirian berhenti di −14,6 LUFS; pakai gain linear + limiter yang diukur ulang (sudah di `mf.py`).
  Target unggah: −14 LUFS, true peak ≤ −1,5 dBTP.

## Render & unggah
- Kilat 1 frame (putih penuh lalu hilang) tidak nyaman di mata dan berisiko bagi penonton fotosensitif.
  Petir: naik 2 frame, turun pelan ±13 frame (`kilatK`); jarak antar kilat ≥ 0,4 dtk; maksimal 3 kilatan per detik.
  `mf.py render` mengecek otomatis; `mf.py kedip <mp4|proyek>` untuk cek manual.
- MP4 final > 100 MB tidak bisa di-commit (GitHub): `*.mp4` ada di .gitignore, kirim berkasnya langsung.
- Sertakan subtitle `.srt` di paket unggah (`mf.py srt <proyek> --label`): YouTube memakai teks yang benar,
  bukan teks otomatis yang salah mengeja nama lokal.
- `sleep` dilarang di lingkungan cloud; tunggu render dengan notifikasi latar belakang.

## Tokoh berwajah (v3.6.0)
- Manusia jauh berupa manekin lalu close-up berwajah = penonton mengira dua orang berbeda. Manusia selalu `berwajah()`;
  siluet jauh dibuat otomatis dari model yang sama. Hantu tetap `tokoh()`/`pocong()`.
- Kepala besar terlihat kekanak-kanakan untuk horor: proporsi dewasa ±1:7, remaja ±1:6, anak ±1:5.
- Tokoh tanpa `lampu`/`ambien` tampak "ditempel" di atas latar. Selalu samakan dengan lampu adegan.
- Geser `x` manual saat `pose: 'jalan'` membuat kaki meluncur: pakai `maju: {mulai, henti}`.
- Kabut jarak terlalu tebal membuat manusia jauh pucat seperti hantu: manusia jauh harus gelap (bawaan ≤ .26).
- Figuran dengan benih berbeda tiap shot = kerumunan berganti wajah. Pakai `benih` yang sama per lokasi.
- `rgba()` hanya menerima hex 6 digit (`#000000`), bukan `#000`.

