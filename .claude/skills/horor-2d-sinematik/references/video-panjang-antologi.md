# Mode Video Panjang / Antologi (16:9, 10-30 menit)

Dipakai saat user meminta video horor panjang: kumpulan cerita (antologi), kompilasi pantangan/pamali, atau satu kisah panjang di YouTube 16:9. Pola ini dipelajari dari kanal referensi yang menembus ±1 juta tonton dengan video 27 menit berisi 7 cerita (rata-rata 3-4 menit per cerita, judul berseri "Vol. 1").

## 1. Kapan Pakai Mode Ini

| Permintaan user | Mode |
|---|---|
| 1 kisah, 45-60 detik, Shorts/Reels/TikTok | Mode Pendek (alur 7 gerbang biasa) |
| 1 kisah 3-6 menit, 16:9 | Mode Panjang, 1 bab |
| 5-8 kisah dalam 1 video, 15-30 menit | Mode Antologi (bab per kisah) |

Satu antologi juga bisa dipotong jadi Shorts: ambil 45-60 detik pertama tiap bab (hook sudah ada) dan jalankan alur pendek untuk revisinya.

## 2. Perubahan pada Alur 7 Gerbang (Antologi)

Jangan menjalankan 7 gerbang x 7 cerita. Gabungkan seperti ini, tetap satu gerbang per giliran:

1. **Gerbang 1:** pilih **konsep seri** (tema pengikat, mis. "7 Pantangan Kampung"), bukan satu cerita.
2. **Gerbang 2:** 5 judul video seri + skor Like/Share/CTR (rumus di `strategi-youtube-horor.md` bagian 2D).
3. **Gerbang 3:** **daftar isi 5-8 bab**: tiap bab satu baris premis (pamali, makhluk, jam kejadian, twist akhir). Setujui daftar isi dulu. Setelah itu tulis naskah VO utuh semua bab dalam satu giliran dan minta persetujuan sekaligus.
4. **Gerbang 4:** suara Velora per bab (satu file per bab, nama `bab01.mp3`, dst.).
5. **Gerbang 5:** foto storyboard **per bab**: 6-9 potret kunci per bab, ditampilkan sebagai satu lembar per bab.
6. **Gerbang 6:** satu proyek `mf.py` per bab (`baru bab01 --dasar horor-2d --rasio 16:9`), bangun, sinkron kata, cadangan sebelum revisi.
7. **Gerbang 7:** render tiap bab, sambung dengan `mf.py gabung`, serahkan MP4 + paket metadata antologi.

## 3. Resep Cerita per Bab (3-4 menit, ±500-600 kata VO pada ±2,5 kata/detik)

Pola yang berulang pada kanal referensi dan terbukti menahan penonton:

1. **Pembuka = aturan/pamali satu kalimat** ("Kalau uangmu hilang sedikit-sedikit, jangan buru-buru curiga sama orang serumah."). Tanpa "Pada suatu hari...".
2. **Tokoh biasa dengan masalah nyata** (utang, gagal panen, ditinggal kerja jauh, shift malam). Satu kalimat, tanpa latar panjang.
3. **Penjelasan lore lewat "kata orang..."**: satu kalimat yang menamai makhluk dan **penangkalnya** (cermin, gunting di bawah bantal, injak tanah, panci dan kentongan, lihat jari kelingking).
4. **Pelanggaran atau godaan**: tokoh melanggar demi untung, atau lalai satu hal kecil.
5. **Teror di jam rawan** (sering pukul 02.00), dibangun dari bunyi dan benda kecil (kerikil di genteng, api lilin miring, kelereng menggelinding), baru lalu sosok.
6. **Penangkal dipakai, tampak berhasil** (jeda lega).
7. **Twist akhir**: kelegaan dibalik pada 1-2 kalimat terakhir (penangkal dicabut orang dekat, "bunyi itu masih ada", tetangga memelihara hal yang sama). Tutup dengan satu detail ganjil, bukan penjelasan.

Tes cepat per bab: ada aturan di kalimat pertama, penangkal disebut sebelum dipakai, dan kalimat terakhir mengubah arti kejadian sebelumnya.

Variasikan makhluk dan latar antar bab (tuyul, genderuwo, banaspati, wewe gombel, kuntilanak, tali pocong, pesugihan) dan variasikan nasib tokoh: ada yang selamat, ada yang tidak, ada yang selamat tapi tercemar. Jangan tujuh akhir yang sama.

## 4. Visual: Palet `kelir-lampu` (Identitas Seri)

- Pakai `?s=kelir-lampu` (atau ubah `SUASANA` di blok `[1]`): satu cahaya hangat (lampu minyak/lilin/pos ronda), siluet hitam pekat, langit cokelat-jingga temaram.
- Satu palet yang sama untuk seluruh antologi = identitas kanal. Jangan berpindah ke `siang-alami` di tengah antologi; kontras waktu cukup dibuat dengan intensitas cahaya (lampu menyala, padam, miring) dan kabut.
- Mode Pendek tetap memakai 4 palet waktu bawaan.
- Siluet monster **tidak proporsional**: terlalu tinggi, tangan terlalu panjang, bayangan yang membesar sampai menyentuh atap, punggung terlalu lebar. Seram lewat ukuran dan bayangan, bukan detail wajah atau darah.
- Kartu bab di awal tiap cerita: "CERITA KEDUA" (kicker kecil) + judul bab (serif putih besar) di atas siluet ikonik bab itu, 2-3 detik, lalu bersih. Jaga di zona aman 16:9.
- Ritme shot 4-12 detik: shot panjang untuk ketegangan (api lilin goyang), shot pendek untuk kejutan atau lari. Tetap ada perubahan nyata (kamera, pose, cahaya) minimal tiap 6-8 detik; jangan biarkan satu gambar diam lebih dari 12 detik.
- Branding konsisten: watermark kecil (logo + handle) di sudut, tidak menimpa subtitle.

## 5. Subtitle & Audio untuk Video Panjang

- Subtitle **satu kalimat per tampilan** (serif putih, tengah-bawah) lebih nyaman untuk 20+ menit daripada karaoke per kata. Karaoke per kata dipertahankan untuk Mode Pendek.
- VO Velora tetap tenang dan rendah, tapi beri ruang: jeda 0,8-1,2 detik antar adegan dan 1-2 detik hening sebelum twist (video panjang menoleransi hening lebih lama dari Shorts).
- Musik: drone minor atau gamelan sayup di -20 s.d. -24 dB di bawah VO. Ganti lapisan sedikit per bab agar tidak terasa satu loop 27 menit.
- Bunyi kecil sebagai senjata utama: kerikil, gesekan dinding, air di baskom, kain diseret, tawa jauh. Taruh di jeda VO.
- Level akhir -14 LUFS, sama untuk seluruh bab agar volume tidak melonjak saat disambung.

## 6. Teknik Render Video Panjang

Mesin merender frame demi frame lewat Chrome, jadi video 25-30 menit satu proyek akan sangat lama. Selalu pecah per bab:

1. Satu folder proyek per bab, durasi 3-4 menit, semua memakai rasio dan palet sama.
2. Render uji `--sampai 8` per bab, baru render penuh. Pakai `--fps 24` untuk video panjang agar lebih cepat (30 fps hanya bila user meminta).
3. Render bab satu per satu, laporkan perkiraan sisa waktu yang dicetak mesin, dan jangan memulai bab berikutnya sebelum bab sebelumnya selesai tanpa error.
4. Sambung: `python3 scripts/mf.py gabung bab01/bab01.mp4 bab02/bab02.mp4 ... --out antologi.mp4 --judul "Judul 1|Judul 2|..."`. Perintah ini juga menulis `antologi.chapter.txt` berisi daftar chapter bertimestamp untuk deskripsi YouTube.
5. Bila sesi bisa berhenti di tengah jalan, simpan MP4 tiap bab segera dan catat bab yang sudah selesai agar bisa dilanjutkan.

## 7. Paket Metadata Antologi

- **Judul seri** (45-70 karakter, rumus Angka + Pantangan/Aturan + kumpulan, mis. "7 Pantangan Kampung yang Tidak Boleh Dilanggar | Kumpulan Cerita Horor [Nama Kanal] Vol. 1") + 2 alternatif A/B.
- **Deskripsi:** 1-2 kalimat pembuka yang menyebut pantangan paling menarik, lalu **daftar chapter** dari `gabung` (baris pertama `0:00`), lalu 3-4 hashtag.
- **Thumbnail:** satu siluet + satu titik cahaya + teks 2-3 kata yang melengkapi judul (misal "JANGAN DITIUP").
- **Pinned comment:** pertanyaan "Bab mana yang paling bikin merinding, dan pantangan apa yang pernah kamu dengar di kampungmu?" Bab juga bisa dijadikan pilihan komentar untuk volume berikutnya.
- **Rencana turunan:** 7 Shorts dari hook tiap bab, dan Vol. 2 berdasarkan bab yang paling banyak disebut di komentar.

## 8. Aman Monetisasi pada Antologi

Aturan bawaan tetap berlaku. Untuk kisah pesugihan, tumbal, dan kematian: sampaikan lewat implikasi ("tidak pernah pulang", "ditemukan sudah dingin"), bukan adegan. Tidak ada gore, tidak ada adegan kekerasan pada anak, dan tidak ada penggambaran bunuh diri. Anak hilang atau sakit ditulis dengan nada cemas dan pulang selamat atau tidak dijelaskan rinci.
