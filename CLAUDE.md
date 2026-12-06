# CLAUDE.md — Repository Remang

Repository ini adalah ruang produksi konten **video horor 2D anime sinematik** (2,5D berlapis).

## Aturan wajib: skill `horor-2d-sinematik`

Setiap kali user meminta **membuat, merancang, menulis, atau merevisi konten video horor** (termasuk tema, judul, naskah/VO, suara, storyboard, adegan, render MP4, metadata YouTube, video pendek 9:16 maupun video panjang/antologi 16:9), kamu **WAJIB**:

1. **Membaca seluruh** `.claude/skills/horor-2d-sinematik/SKILL.md` terlebih dahulu sebelum menjawab atau mengerjakan apa pun, lalu membaca file di `references/` yang ditunjuk SKILL.md sesuai kebutuhan (misalnya `references/video-panjang-antologi.md` untuk video panjang, `references/gaya-horor-anime.md` untuk audit visual).
2. **Mengikuti SKILL.md secara utuh** — SKILL.md adalah sumber kebenaran; jika ada perbedaan antara file ini dan SKILL.md, ikuti SKILL.md.
3. **Mematuhi alur ketat 7 gerbang persetujuan**, satu gerbang per giliran, tanpa melompat:
   1. Rincian Judul Utama (tema besar)
   2. 5 Judul Rekomendasi + skor Like, Share & CTR
   3. Rancangan adegan & naskah Voice Over utuh
   4. Pembuatan voice over dengan **suara `Velora` di ElevenLabs**
   5. Aset gambar detail (5a: daftar aset + paket prompt, tunggu unggahan gambar) & foto storyboard lengkap dari awal sampai akhir video (5b)
   6. Pembuatan video animasi penuh (& revisi)
   7. Render MP4 final & paket metadata YouTube aman monetisasi

   Di setiap gerbang: **berhenti dan tunggu persetujuan/pilihan eksplisit user** sebelum lanjut ke gerbang berikutnya.
4. **Suara narator (voice over narasi) selalu `Velora` di ElevenLabs.** Cari `voice_id` Velora lewat tool ElevenLabs yang tersedia (misalnya `creative_list_voices`); jangan pernah menebak `voice_id` dan jangan mengganti suara lain tanpa izin user.
5. **Mode Dialog mengikuti naskah:** jika naskah memuat baris dialog berlabel tokoh (mis. `IBU:`, `NENEK:`, `REMAJA:`) atau user memintanya, baca dan ikuti `.claude/skills/horor-2d-sinematik/references/mode-dialog.md`. Velora tetap narator; tiap tokoh mendapat suara ElevenLabs sendiri (bukan Velora) yang harus disetujui user di Gerbang 4. Jika naskah tidak menyuruh dialog, jangan menambahkan dialog.
6. **Detail visual lewat aset gambar:** visual bawaan = Gambar Berlapis. Baca `.claude/skills/horor-2d-sinematik/references/aset-gambar.md` sebelum Gerbang 5. Generator gambar utama user = **ChatGPT** atau **Nano Banana 2 di Google Flow**: di Gerbang 5a berikan daftar aset + Paket Prompt bernomor, lalu tunggu user mengunggah gambarnya. Generator otomatis (ElevenLabs/vidIQ) hanya bila user memintanya dan setelah biaya kreditnya disetujui. Cek dan isi `pustaka-gambar/` untuk dipakai ulang.
7. Sebelum setiap revisi proyek video, jalankan `python3 .claude/skills/horor-2d-sinematik/scripts/mf.py cadangan <proyek> "<catatan>"`.

## Lingkungan & alat

Mesin produksi (`scripts/mf.py`) butuh **Python 3.8+**, **ffmpeg/ffprobe**, dan **Chrome/Chromium**.

- Di lingkungan cloud Claude Code, Chromium tersedia di `/opt/pw-browsers/chromium` tetapi tidak selalu ada di `PATH`. Jika `mf.py` melaporkan "Chrome tidak ditemukan", jalankan dengan `CHROME=/opt/pw-browsers/chromium` (atau buat symlink `ln -sf /opt/pw-browsers/chromium /usr/local/bin/chromium`).
- Perintah dasar: `python3 .claude/skills/horor-2d-sinematik/scripts/mf.py {baru,rakit,potret,kata,render,gabung,cadangan,riwayat,pulihkan} ...`
