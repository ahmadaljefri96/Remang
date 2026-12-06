# Aset Gambar — Detail Visual Setara Kompetitor

Mesin kode (`scene.html`) kuat untuk **gerak, cahaya, cuaca, kamera, subtitle, dan audio**, tetapi lemah untuk **detail gambar** (ruangan, wajah takut, makhluk, benda). Karena itu jalur visual bawaan skill ini adalah **Gambar Berlapis**:

> Skill **merancang semua gambar** (daftar aset + prompt siap pakai), gambar dibuat di generator, lalu mesin **menghidupkannya**: paralaks, gerak kamera, makhluk melayang, rambut/gaun beriak, cahaya lilin berkedip, kabut, hujan, petir, subtitle.

## 0. Generator yang Dipakai (urutan prioritas kanal ini)

1. **UTAMA — generator milik user: ChatGPT atau Nano Banana 2 di Google Flow** (bagian 5A). Skill memberi **Paket Prompt** bernomor; user membuat gambar di sana lalu mengunggahnya ke percakapan; skill memproses dengan `mf.py gambar`. Tidak memakai kredit ElevenLabs/vidIQ (kredit ElevenLabs disimpan untuk suara Velora & suara tokoh).
2. **Opsional — otomatis dari sesi ini: ElevenLabs atau vidIQ** (bagian 5B/5C), hanya bila user memintanya (mis. "buatkan saja gambarnya otomatis") dan menyetujui biayanya.
3. **Cadangan — kode murni** (siluet prosedural) bila user tidak bisa membuat gambar.

Jangan pernah menganggap user lupa mengunggah: tunggu sampai semua gambar di Paket Prompt diunggah (atau user bilang sebagian dilewati), lalu lanjutkan.

## 1. Aturan Biaya & Persetujuan (WAJIB untuk generator otomatis)

- Membuat gambar **memakai kredit user**. Jangan pernah membuat gambar sebelum user menyetujui **daftar aset + perkiraan biaya** di Gerbang 5 (bagian 6).
- Hitung biaya dulu: ElevenLabs `creative_generate_image` / `creative_run_flow_nodes` dengan `estimate_only: true`; vidIQ: sebutkan biaya maksimum per gambar dari deskripsi tool. Tulis total di tabel aset.
- Satu gambar per aset (`generations_count: 1`) kecuali user meminta variasi. **Jangan mengulang panggilan generate untuk "mencoba lagi"** — setiap panggilan ditagih. Bila hasil jelek, tunjukkan ke user dan minta izin membuat ulang aset itu saja.
- **Cek pustaka dulu** (`pustaka-gambar/katalog.md` di root repo): aset yang sudah ada dan cocok dipakai ulang gratis.

## 2. Kunci Gaya Kanal (prefiks semua prompt)

Semua prompt gambar diawali **GAYA KANAL** yang sama agar seluruh video dan seri seragam:

```
2D anime background painting, painterly cinematic illustration, layered depth, soft volumetric fog,
single warm light source against deep cool shadows, muted earthy palette, Indonesian rural setting,
atmospheric horror mood, high detail
```

Akhiri setiap prompt dengan larangan: `no text, no watermark, no blood, no gore`. Prompt ditulis dalam bahasa Inggris (hasil lebih baik); nama makhluk Indonesia (kuntilanak, pocong, genderuwo, tuyul, wewe gombel) tetap ditulis apa adanya + deskripsi visualnya.

Jika user sudah menyetujui gaya dari gambar sebelumnya, simpan gambar itu sebagai **referensi gaya** di pustaka dan sertakan sebagai gambar referensi pada generasi berikutnya (lihat bagian 4).

## 3. Jenis Aset & Templat Prompt

Pecah setiap shot menjadi **lapisan terpisah** agar bisa digerakkan. Jangan membuat satu gambar berisi latar + tokoh + makhluk sekaligus (tidak bisa dianimasikan).

| Jenis | Isi | Latar gambar | Dipakai dengan |
|---|---|---|---|
| `latar-*` | ruangan/lokasi **kosong** tanpa orang & makhluk | opak, rasio video (9:16 / 16:9) | `latarLayar()` |
| `makhluk-*` | satu makhluk seluruh badan | **transparan** (atau hijau polos `#00FF00`) | `lukisGambar()` + `melayang`/`ombak` |
| `tokoh-*` | tokoh manusia seluruh badan / setengah badan | transparan | `lukisGambar()` |
| `dekat-*` | close-up: mata di celah pintu, tangan gemetar memegang lilin, wajah takut, kaki melayang | opak, rasio video | `latarLayar()` + zoom pelan (Ken Burns) |
| `benda-*` | benda depan: lilin, lentera, kelambu, ranting, pagar | transparan | `lukisGambar()` di lapis depan (`p` > 1) |

Templat (ganti isi kurung siku):

- **Latar:** `[GAYA KANAL]. [lokasi spesifik Indonesia], [jam & cuaca], [1 sumber cahaya hangat], [3-4 detail khas: kelambu, jam dinding, foto tua, sumur, pos ronda, beringin]. Empty scene, no people, no creatures. Vertical 9:16 composition with the lower third kept clear and dark for subtitles. [larangan]`
- **Makhluk:** `[GAYA KANAL], character illustration, full body. [makhluk + deskripsi visual: postur, pakaian, rambut, cahaya pinggir dingin], eerie and unsettling but not gory. Single subject only, isolated, transparent background, no ground, no shadow. [larangan]`
- **Tokoh:** `[GAYA KANAL], character illustration, full body. [umur, pakaian khas desa, ekspresi/pose: menoleh takut, memegang lentera], seen [from behind / three-quarter], soft warm rim light. Single subject only, isolated, transparent background. [larangan]`
- **Close-up:** `[GAYA KANAL], extreme close-up, vertical 9:16. [detail: trembling hand holding a candle, eye peeking through a gap in wooden door], shallow depth of field, cinematic. [larangan]`

Aturan komposisi 9:16: **sepertiga bawah gelap/tenang** (subtitle di `y = 0.855 H`), subjek utama di tengah-atas, ruang kepala cukup untuk judul pembuka.

## 4. Konsistensi Tokoh & Makhluk

- Tokoh yang muncul berulang (Rani, Bu Sari, Nenek) dibuat **sekali** sebagai `tokoh-<nama>` dan dipakai di semua shot (gambar yang sama, posisi/pose diubah oleh mesin: cermin, skala, gerak).
- Bila butuh pose lain, buat dengan **gambar referensi**: ElevenLabs `creative_generate_image` dengan `connect_from` ke node gambar tokoh (model penahan karakter, mis. `gemini-3-pro-image`), atau vidIQ `vidiq_image_generate` dengan `referenceImages: [imageUrl tokoh]`. Sebut nama & ciri tokoh sama persis di tiap prompt.

## 5. Langkah Teknis Membuat Gambar

**A. UTAMA — ChatGPT / Nano Banana 2 di Flow (manual oleh user):**

1. Di Gerbang 5a, susun **Paket Prompt**: satu blok per gambar, bernomor dan bernama berkas (mis. `03 · makhluk-kuntilanak`), berisi: tool yang disarankan, rasio, prompt lengkap (dalam blok kode agar mudah disalin), dan catatan (referensi yang harus dilampirkan, latar hijau atau tidak). Kelompokkan: dulu **gaya & tokoh/makhluk** (jadi referensi), lalu latar, lalu close-up & benda.
2. Penyesuaian per tool:
   - **ChatGPT (pembuat gambar GPT):** tulis prompt sebagai paragraf deskriptif natural. Sebut rasio di prompt ("tall vertical 9:16 portrait image" / "wide 16:9 image"); ChatGPT bisa memberi rasio mendekati (mis. 2:3) — tidak masalah, mesin memotong otomatis, tetapi minta subjek utama di tengah. Untuk subjek terpisah minta **"transparent background, PNG"**; bila hasilnya tidak transparan, pakai latar hijau polos. Buat semua gambar satu video **dalam satu percakapan ChatGPT** dan minta "same art style as the previous images" agar seragam; untuk tokoh berulang, unggah gambar tokoh yang sudah jadi sebagai referensi.
   - **Nano Banana 2 di Flow:** atur rasio di pengaturan Flow (potret 9:16 / lanskap 16:9), prompt natural yang ringkas dan spesifik. Untuk subjek terpisah pakai **latar hijau polos** ("isolated on a plain solid pure green background, flat, no shadows, no gradient") karena latar transparan tidak dijamin. Untuk konsistensi tokoh/makhluk/gaya, lampirkan gambar yang sudah disetujui sebagai **gambar referensi** (ingredient) saat membuat shot berikutnya — Nano Banana kuat menjaga karakter yang sama.
3. User mengunggah hasilnya ke percakapan (urutan atau nama sesuai nomor). Cocokkan tiap unggahan dengan nomor di Paket Prompt; bila ragu, tanyakan.
4. Proses: `python3 scripts/mf.py gambar <proyek> <unggahan> --nama <nama-aset>` (tambahkan `--hijau` untuk subjek berlatar hijau/polos — warna latar dideteksi otomatis dari sudut gambar). Periksa hasilnya dengan `mf.py potret`; bila tepi hijau masih terlihat, ulangi dengan `--toleransi 0.35`.

**B. Opsional otomatis — ElevenLabs (Seedream 5.5, mendukung 9:16 dan latar transparan):**

1. `creative_create_flow` (satu flow per video, nama = judul video) → `flow_id`.
2. Per aset: `creative_generate_image` dengan `flow_id`, `model_id: "bytedance-seedream-5.5"`, `generations_count: 1`, **`estimate_only: true`** → mendapat `node_id` + biaya. Jumlahkan biaya semua aset untuk tabel Gerbang 5.
3. Atur parameter tiap node (`creative_get_model_schema` dulu bila ragu): `creative_update_node` dengan `model_parameters: {"aspect_ratio": "9:16", "resolution": "2K", "background": "opaque"}` untuk latar/close-up, atau `"background": "transparent"` untuk makhluk/tokoh/benda. 16:9 untuk video panjang.
4. **Setelah user menyetujui biaya:** `creative_run_flow_nodes` dengan semua `node_ids` dan `generations_count: 1`.
5. Tunggu: `creative_get_flow_run_status` (jeda `poll_after_seconds`) sampai `all_completed`.
6. `creative_get_generations` → `full_res_url` tiap gambar; lihat pratinjaunya untuk cek kualitas.
7. Unduh: `curl -L -o /tmp/.../makhluk-kuntilanak.png "<full_res_url>"`.

**C. Opsional otomatis — vidIQ:** `vidiq_image_generate` dengan `aspectRatio: "9:16"`, banyak aset sekaligus dalam `images` (maks 8, `setKind: "story"`), `background: "transparent"` untuk subjek tunggal; poll `vidiq_job_poll` → `imageUrl`, lalu unduh dengan `curl`. Jangan memilih `model` kecuali user menyebutnya.

**D. Masukkan ke proyek (semua sumber):**

```
python3 scripts/mf.py gambar <proyek> latar-kamar.png makhluk-kuntilanak.png
python3 scripts/mf.py gambar <proyek> hantu-hijau.png --nama makhluk-pocong --hijau   # latar hijau -> transparan
```

Gambar diperkecil otomatis (tinggi maks 2400 px), PNG tetap transparan, latar hijau dihapus dengan `--hijau`.

## 6. Gerbang 5 dengan Aset Gambar (dua kali berhenti)

1. **5a — Daftar Aset + Paket Prompt:** tabel `# | nama aset | jenis | dipakai di detik/adegan | sumber (pustaka/baru)`, lalu **Paket Prompt** untuk ChatGPT / Nano Banana 2 (bagian 5A). Bila user memilih generator otomatis, ganti Paket Prompt dengan perkiraan kredit per aset + total. **Berhenti, tunggu user mengunggah semua gambar (atau menyetujui biaya otomatis).**
2. Proses gambar (`mf.py gambar`), bangun shot di `scene.html`, lalu `mf.py potret` → `lembar.jpg`.
3. **5b — Foto Storyboard:** tampilkan `lembar.jpg` (dari mesin, bukan gambar mentah) + daftar gambar yang dibuat. **Berhenti, tunggu persetujuan storyboard.** Revisi gambar = buat ulang aset itu saja (dengan izin biaya).

## 7. Menghidupkan Gambar di `scene.html`

Daftarkan aset di SCENE, mesin memuat semuanya sebelum render:

```js
SCENE.gambar = {kamar: 'assets/gambar/latar-kamar.png', kunti: 'assets/gambar/makhluk-kuntilanak.png', tangan: 'assets/gambar/dekat-tangan-lilin.jpg'};
```

Di `SCENE.frame(t)` (urut belakang → depan):

```js
latarLayar(X, 'kamar', {t, p: .25, zoom: kb(t, 0, 8, 1, 1.12), fokus: [.5, .45]});      // plat latar ikut kamera + Ken Burns
lapis(X, .5, () => lukisGambar(X, 'kunti', {t, x: 330, y: 1500, tinggi: 820,
  a: sstep(6, 8, t), melayang: 12, napas: .01, ombak: {amp: 14, frek: 2.5, laju: 2.2, mulai: .35},
  tint: '#7FA0FF', tintA: .18}));                                                           // makhluk: muncul, melayang, gaun/rambut beriak
lapis(X, .6, () => pendar(X, 742, 1250, 240 * (.85 + .15 * Math.sin(t * 13)), '#FFB45A', .7));  // lilin berkedip di atas gambar
kabut(X, 1500, 160, '#3A4A7A', t, 3, .6);                                                    // kabut prosedural di depan
```

Opsi `latarLayar(c, nama, o)`: `p` paralaks, `zoom`, `fokus [fx, fy]` titik gambar di tengah layar, `geser [dx, dy]`, `lebih` (cadangan tepi, bawaan 1,12), `goyangKamera` px, `a`, `gelap`, `tint`/`tintA`, `blur`, `ombak`.

Opsi `lukisGambar(c, nama, o)` (dalam `lapis`): `x, y` (titik jangkar di dunia), `tinggi` atau `lebar`, `jangkar [ax, ay]` (bawaan bawah-tengah), `a`, `melayang` px, `napas`, `goyang` rad, `ombak {amp, frek, laju, mulai, irisan}`, `cermin`, `gelap`, `tint`/`tintA`, `blur` (kedalaman), `laju`, `sd`.

Resep gerak yang terbukti:

- **Plat latar:** selalu ada gerak (`zoom` 1 → 1,1-1,2 per shot 4-8 dtk, atau `geser` pelan). Satu shot = satu `latar-*`; ganti latar = potong adegan (pakai `kabutSapu`, kilat, atau kedip gelap 0,2 dtk).
- **Makhluk:** muncul lewat `a: sstep(...)`, `melayang` 8-14, `ombak` di gaun/rambut/kafan, `tint` dingin agar menyatu dengan palet. Hilang lewat `larutCahaya` atau padam mendadak saat petir.
- **Tokoh:** `napas: .008` saat diam; terkejut = `goyang` kecil + kilat. Tokoh berjalan jauh tetap boleh siluet prosedural `tokohGerak` (lebih hidup untuk gerak kaki).
- **Close-up:** `latarLayar` + `zoom` lambat + `pendar` berkedip; 2-4 dtk saja, untuk kejutan.
- **Selaras warna:** gambar terlalu terang/beda palet → `gelap: .2-.4` dan `tint` warna palet; tambahkan `vinyet` + `gambarPendar` di akhir frame.
- Efek prosedural tetap dipakai di atas gambar: `kabut`, `hujanBadai`, `kilat`, `kunang`, `kabutSapu`, `larutCahaya`, `pendar`, butiran film.

## 8. Pustaka Gambar (hemat biaya video berikutnya)

Setiap aset yang disetujui user disalin ke `pustaka-gambar/<jenis>/<nama>.<png|jpg>` di root repo dan dicatat di `pustaka-gambar/katalog.md` (nama, jenis, rasio, prompt lengkap, model, tanggal, dipakai di video apa). Video berikutnya **memakai ulang** latar/makhluk/tokoh dari pustaka bila cocok, sehingga biaya gambar turun dari video ke video dan identitas visual seri konsisten. Gambar proyek tidak ikut `mf.py cadangan`; jangan menimpa berkas gambar — beri nama baru (`-v2`) bila membuat ulang.

## 9. Perkiraan Jumlah Aset

- **Shorts 45-60 dtk:** 4-7 `latar`/`dekat` (satu per shot 6-10 dtk) + 1-2 `makhluk` + 0-2 `tokoh` + 0-2 `benda` ≈ 6-12 gambar (sebagian dari pustaka).
- **Bab 3-4 menit:** 15-25 latar/close-up + makhluk & tokoh bab itu (antologi memakai ulang tokoh/latar antar bab bila ceritanya satu kampung).
