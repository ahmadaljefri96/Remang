# Mode Berwajah — tokoh manusia berwajah, latar tetap Horor 2D Sinematik

Blok **[13] MODE BERWAJAH** di `assets/gaya/horor-2d/scene.html`. Contoh hidup: proyek `uji-berwajah/` di root repo
(`mf.py potret uji-berwajah --t 1.5,5.5,7.5,9.5,11.6,13.7`). Lembar karakter: `uji-berwajah/lembar-karakter-berwajah.jpg`.

## 1. Kapan dipakai (aturan kanal)

| Elemen | Mode | Fungsi |
|---|---|---|
| Latar, langit, interior, cahaya, pasca | Kit Sinematik [12] (tidak berubah) | `langitSinematik`, `dindingPapan`, `pascaSinematik`, … |
| Tokoh **manusia** (dialog, close-up, keramaian) | **Berwajah**, bawaan | `berwajah()` |
| Tokoh manusia **di kejauhan** | Siluet **otomatis dari model yang sama** | `berwajah()` (tanpa `siluet`) |
| **Hantu** / makhluk | Siluet | `tokoh('kuntilanak'…)`, `pocong()`, `tokoh('sosok'…)` |
| Warga / figuran | Berwajah, acak tetap per benih | `keramaian()`, `figuran()` |

- Jangan memakai manekin `tokoh()` untuk manusia yang di shot lain tampil berwajah: penonton akan mengira itu orang lain.
- Hantu tidak pernah diberi wajah kartun. Wajah hantu cukup gelap/tertutup.
- Proporsi realistis, **bukan kepala besar**: dewasa ±1:7, remaja ±1:6, anak ±1:5.

## 2. Pemakaian dasar

```js
// x, y = titik kaki (koordinat dunia, di dalam lapis()); s 2.6 = ±1/4 tinggi layar 9:16; s 9–11 = close-up dada ke atas
berwajah(X, 540, 1800, 3.6, t, {jenis: 'ibu', hadap: 1, ekspresi: 'takut', lengan: 'dada', lihat: [1, -.2],
  lampu: [[300, 1400, 1500, '#FFA050', .9]], ambien: '#3A3652', rim: ['#FFC27A', .9]});
```

- **Selalu beri `lampu` + `ambien`** yang sesuai lampu latar (lilin, obor, bulan, jendela). Inilah yang membuat tokoh menyatu:
  sisi yang jauh dari lampu menggelap, rim tipis menyala di sisi lampu, bayangan jatuh menjauhi lampu.
- Malam: ambien biru-ungu gelap (`#2C3250`–`#3E3A56`). Senja: `#6A5A70`–`#8A7890`. Siang: `#B0A8A0`, lampu matahari putih-kuning.

## 3. Lembar karakter (`RUPA`)

| Kunci | Tokoh | Ciri tetap |
|---|---|---|
| `ibu` | Ibu | dewasa, sanggul, daster merah marun bermotif bunga, lengan siku |
| `ayah` | Ayah | dewasa, peci hitam, kumis, baju koko krem, sarung kotak biru |
| `nenek` | Nenek | tua, kerudung krem, kebaya cokelat, kain parang |
| `kakek` | Kakek | tua, peci rajut putih, jenggot & kumis putih, koko abu, sarung merah tua |
| `dimas` | Anak L | anak, rambut jabrik, kaos biru, celana pendek |
| `remaja` | Remaja L | remaja, kaos abu, celana panjang |
| `warga` | Warga P | dewasa, kerudung merah, kebaya hijau, kain |

- Tokoh baru yang berulang: tambahkan ke `RUPA` (salin yang mirip, ubah `nama`, warna, ciri). Satu cerita saja: `rupa: {…}` timpa.
- Di **Gerbang 3** petakan setiap tokoh naskah ke kunci `RUPA`; di **Gerbang 5a** tunjukkan lembar karakternya ke user.
- Kunci tersedia: `usia` dewasa|tua|remaja|anak · `gaya` sanggul|pendek|jabrik · `baju` daster|kebaya|koko|kaos · `bawah` kain|sarung|panjang|pendek ·
  `lengan` siku|panjang|pendek · `kerudung`, `peci`, `peciRajut`, `kumis`, `jenggot`, warna `kulit`, `rambut`, `warna`, `motif`, `bawahW`, `bawahM`.

## 4. Akting: ekspresi, lengan, pose, pandangan

- `ekspresi`: tenang · takut · kaget · sedih (air mata) · curiga · marah. Halus: `ubah: {senyum: -.2, naik: .4}`.
- `lengan` (`POSE_W`): diam · takut · kaget · meraih · dada · tunjuk · rangkul · pangkuan · tutup (wajah) · mulut · lentera.
  Tangan ke titik tertentu: `ikDepan: [x, y]` atau `'wajah'` (koordinat badan).
- `pose`: berdiri · jalan · lari · duduk · berlutut. `tampak: 'depan'` untuk close-up menghadap kamera, `'belakang'` untuk *over-the-shoulder*.
- `lihat: [x, y]` arah mata (−1..1). Mata melirik kecil sendiri (sakade) agar tidak kosong.
- **Jadwal transisi**: semua nilai di atas boleh `[[t, nilai], [t2, nilai2]]`, misalnya
  `pose: [[8, 'berdiri'], [9, 'duduk']]` → turun dengan antisipasi (condong dulu), bukan meloncat.
  Kunci waktu jadwal ke kata VO dengan `cue('kata')`.

## 5. Gerak natural (otomatis)

- Napas (3,8 dtk), geser berat badan, goyang kepala halus, kedip acak, lirikan mata: aktif selama `diam` tidak diisi.
  Beri `benih` berbeda per tokoh agar tidak bergerak serempak.
- Jalan/lari: siklus langkah berpose kunci (tumit menapak → tumpu → dorong → ayun) dengan **kaki terkunci di tanah**.
  Pakai `maju: {mulai, henti}` agar tubuh maju sesuai langkah (jangan geser `x` manual — kaki akan meluncur).
  Berhenti dengan `pose: [[8, 'jalan'], [9.3, 'berdiri']]` + `maju: {mulai: 8, henti: 9.3}`.
- Kain (sarung, kain, daster) dan kerudung berayun mengikuti langkah; `angin: 1` untuk tiupan angin.

## 6. Bicara (Mode Dialog)

- `siapa: 'IBU'` → mulut bergerak per suku kata dari `kata.js` (penanda `p` hasil `mf.py kata`), plus anggukan & alis naik di kata tekanan.
  Inilah pengganti gerak siluet `bicara` di `references/mode-dialog.md`.
- Tanpa kata.js: `bicara: 0..1` dihitung per frame, mis. `bicara: .35 + .45 * Math.abs(Math.sin(t * 6.5))`.
- Dialog dua tokoh: pembicara `siapa`, pendengar `lihat` ke pembicara dan ekspresi reaksi.

## 7. Jarak otomatis, kabut, bayangan

- `siluet` **dikosongkan** = otomatis menurut tinggi tokoh di layar: < ±190 px siluet penuh, 190–420 px wajah muncul pelan, > 420 px wajah penuh.
  Siluet berasal dari model yang sama (peci, sarung, lentera tetap terbaca) → penonton tahu itu orang yang sama.
- Paksa bila perlu: `siluet: 1` (tokoh di depan cahaya terang / kontra-jour) atau `siluet: 0`.
- Kabut jarak otomatis memakai `PAL.kabut` (ganti dengan `udara: '#RRGGBB'`; matikan `kabut: 0`). Manusia jauh tetap **gelap**; yang pucat hanya hantu.
- Bayangan kontak selalu; **bayangan panjang** (siluet tubuh di lantai menjauhi lampu) otomatis bila `lampu` diisi. `bayanganPanjang: 0` untuk mematikan.
- Lampu yang dibawa (`bawa: 'lentera'`) menyinari pembawanya sendiri; bayangan panjang memakai lampu berikutnya.

## 8. Keramaian

```js
keramaian(X, t, {jumlah: 26, benih: 3, x0: 40, x1: 1040, yJauh: 1090, yDekat: 1560, sJauh: .9, sDekat: 2.6,
  fokus: [540, 1000], pose: 'campur', lampu: LMP, ambien: '#3A3A58', rim: ['#FFC080', .8], kecuali: [[420, 660]]});
obor(X, 130, 1190, t, 1.5);   // pasangkan lampu [130, 1190, 1500, '#FF9A40', .85]
```

- Warga dibuat `figuran(benih)`: pria/wanita, anak–tua, kerudung/peci, sarung/celana, warna acak namun **sama untuk benih yang sama**
  → kerumunan tidak berganti wajah antar shot. Pakai `benih` yang sama untuk lokasi yang sama.
- `fokus` = titik yang ditonton (semua menoleh ke sana). `kecuali` = lorong kosong untuk tokoh utama.
- Warga belakang otomatis menjadi siluet berkabut; warga depan berwajah.
- Gambar tokoh utama di `lapis` yang lebih dekat setelah `keramaian()`.
- Render: ±1 dtk/frame untuk 25+ orang pada skala .5. Untuk Shorts 60 dtk masih wajar; kurangi `jumlah` untuk draf.
  Warga yang berjalan belum saling menghindar: atur `pose: 'berdiri'` bila kerumunan rapat.

## 9. Audit sebelum storyboard (Gerbang 5b)

- Tokoh yang sama: `jenis`/`rupa` sama di semua shot; warga: `benih` sama.
- Setiap tokoh punya `lampu`/`ambien` yang cocok dengan latarnya (tidak tampak "ditempel").
- Kaki di lantai/tanah (y kaki = garis lantai), tidak meluncur saat jalan.
- Close-up dialog: wajah ≥ 1/4 lebar layar, mulut ikut `siapa`, pendengar bereaksi.
- Hantu tetap siluet `tokoh()`/`pocong()`; manusia jauh gelap, hantu pucat.
