# Mesin, Perintah, dan Alur Revisi

## 1. Struktur Folder Proyek

Setiap proyek yang dibuat lewat `mf.py` memiliki struktur berikut:

- `scene.html` - file utama yang kamu edit (palet, daftar dunia, animasi, naskah/timing).
- `index.html` - hasil rakit dari `scene.html` + `core.html` (jangan diedit langsung; buka di browser untuk pratinjau).
- `gaya.md` dan `naskah.md` - lembar gaya dan naskah per adegan.
- `kata.js` - timing kata hasil sinkronisasi audio VO.
- `assets/audio/` - file MP3 voiceover, musik ambient, dan SFX.
- `lembar.jpg`, `.potret/`, `.riwayat/` - hasil potret cek visual dan cadangan revisi.

## 2. Perintah Utama (`scripts/mf.py`)

Jalankan dari terminal dengan Python 3, Google Chrome, dan ffmpeg terpasang:

- Buat proyek horor baru:
  `python3 scripts/mf.py baru <proyek> --dasar horor-2d --rasio 9:16`
- Rakit ulang ke `index.html`:
  `python3 scripts/mf.py rakit <proyek>`
- Potret beberapa titik waktu ke `lembar.jpg`:
  `python3 scripts/mf.py potret <proyek> --t 0.3,1.8,4.5,7.5`
- Sinkronkan kata subtitle dari VO:
  `python3 scripts/mf.py kata <proyek>`
- Simpan cadangan sebelum revisi:
  `python3 scripts/mf.py cadangan <proyek> "catatan revisi"`
- Kembalikan versi sebelumnya:
  `python3 scripts/mf.py pulihkan <proyek>`
- Render uji 8 detik pertama:
  `python3 scripts/mf.py render <proyek> --sampai 8`
- Render penuh ke MP4:
  `python3 scripts/mf.py render <proyek>` (video panjang: tambahkan `--fps 24`; draf cepat: `--kualitas cepat --skala 0.5`)
- Cek kedip (keamanan fotosensitif):
  `python3 scripts/mf.py kedip <proyek|berkas.mp4>` — cek kilatan ≤2 frame & >3 kilatan/detik (otomatis juga di akhir `render`)
- **Subtitle unggah YouTube:**
  `python3 scripts/mf.py srt <proyek> --label` — dari `kata.js` ke `final/<proyek>.srt` (`--label` = awali dialog dengan [PEMBICARA])
- **Kunci waktu ke kata VO (di `scene.html`):** `cue('kata', ke, geser)` → detik kata diucapkan; `cueShot(...)` = penanda pergantian shot.
  Contoh: `SHOT = [[0, ...], [cueShot('jendela') - .3, ...]]`, `PETIR = [cue('menoleh', 2)]`, SFX `{at: cue('derit') - .1}`.
  `potret` mencetak daftar cue, cue HILANG = error halaman, jarak shot < 1,2 dtk diperingatkan.
- Sambung bab menjadi video panjang + daftar chapter YouTube:
  `python3 scripts/mf.py gabung bab01/bab01.mp4 bab02/bab02.mp4 --out antologi.mp4 --judul "Judul 1|Judul 2"`

## 3. Aturan Emas Mesin (Deterministik)

Mesin merender video frame demi frame dengan memanggil `SCENE.frame(t)` secara berurutan. Agar pratinjau browser dan hasil MP4 identik serta mulus:

- Hitung semua posisi, warna, hujan, kilat, dan gerak siluet murni dari parameter `t`.
- Dilarang memakai `Date`, `performance.now()`, `requestAnimationFrame`, `setTimeout`, atau `Math.random()` tanpa benih. Gunakan `rng(seed)` atau `hash(n)` yang sudah tersedia di `core.html`.
- Jangan menimpa nama global bawaan mesin: `q`, `W8`, `SUB`, `E`, `label`, `split`, `seg`, `AMAN`, `W`, `H`, `lerp`, `clamp`, `nz`, `rng`, `hash`, `mk`, `kanvas`.

Catatan: GSAP lokal (`gsap.min.js`) dipakai bila CDN tidak terjangkau; font disertakan lokal (`fonts/`, SIL OFL), tidak butuh internet. Bila halaman gagal dimuat, `mf.py` menampilkan error JavaScript-nya.

## 4. Pratinjau Cepat di Browser

Saat membuka `index.html` di browser, kamu bisa langsung menguji 4 palet waktu lewat parameter URL tanpa mengedit kode:

- `index.html?s=siang-alami`
- `index.html?s=senja-kelam`
- `index.html?s=malam-sunyi`
- `index.html?s=badai-teror`
- `index.html?s=kelir-lampu` (palet video panjang/antologi: lampu minyak, siluet pekat)

Parameter `?s=` memaksa satu palet statis (mematikan `WAKTU`). Untuk memotret/merender dengan palet tetap, ubah nilai default `SUASANA` di blok `[1]`; kosongkan untuk perpindahan waktu otomatis.
