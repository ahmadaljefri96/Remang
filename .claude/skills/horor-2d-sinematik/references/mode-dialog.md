# Mode Dialog — Velora Narator + Suara Tokoh

Mode Dialog **tidak dinyalakan otomatis**. Dialog dengan suara tokoh hanya dibuat jika **naskah yang disetujui user di Gerbang 3 memuat baris dialog berlabel tokoh** (atau user memintanya). Tanpa itu, video tetap mode narator tunggal (semua dibacakan Velora). Mode Dialog berlaku untuk Mode Pendek maupun Mode Panjang/Antologi.

## 1. Prinsip

- **Velora tetap narator utama** dan pemegang porsi terbesar VO (±60-80%). Dialog adalah bumbu, bukan pengganti narasi.
- Dialog = **baris pendek dan tajam** (maks ±12 kata per baris, idealnya 3-8 kata). Horor menang di kalimat pendek: "Jangan menoleh, Nduk." lebih seram dari penjelasan panjang.
- **Shorts 45-60 detik:** maks 2-3 tokoh bersuara dan 3-6 baris dialog. **Video panjang per bab:** maks 4 tokoh bersuara per bab.
- Tokoh manusia memakai **Mode Berwajah** (`references/mode-berwajah.md`): `berwajah(..., {siapa: 'IBU'})` menggerakkan mulut per suku kata dari `kata.js`, plus anggukan dan alis di kata tekanan; pendengar diberi `lihat` ke pembicara dan ekspresi reaksi. Tokoh siluet (hantu, atau bila user meminta siluet penuh) memakai gerak siluet (`bicara`). Penanda siapa yang bicara tetap: mulut/gerak, warna subtitle per pembicara, posisi & arah hadap.
- Sosok gaib boleh "bersuara" (bisikan, panggilan) tetapi tetap aman monetisasi: tanpa jeritan kekerasan, tanpa kata kasar/gore.

## 2. Format Naskah di Gerbang 3

Tulis naskah sebagai daftar baris berlabel, **satu baris = satu klip audio**:

```
NARATOR: Malam itu, Bu Sari menjemput anaknya di rumah nenek.
IBU: Dimas, ayo pulang. Sudah maghrib.
REMAJA: Bentar, Bu... ada yang manggil dari sumur.
NENEK: Jangan dijawab. Itu bukan suara orang.
NARATOR: Tapi Dimas sudah menoleh...
```

Wajib di Gerbang 3 (bersama tabel adegan):
- **Daftar Pemeran Suara (casting):** label tokoh (`IBU`, `NENEK`, `REMAJA`, `BAPAK`, `ANAK`, `SOSOK`, atau nama tokoh seperti `RANI`), umur kira-kira, karakter suara (mis. "nenek Jawa 70-an, serak, pelan, berwibawa"; "ibu 30-an, cemas, logat Jawa halus"; "remaja laki-laki 15 tahun, santai lalu panik").
- Tandai di tabel adegan baris mana yang dialog dan siapa yang bicara.
- Label `NARATOR` = Velora. Baris tanpa label dianggap narator.

## 3. Gerbang 4 — Membuat Suara Tokoh di ElevenLabs

1. **Narator:** semua baris `NARATOR` memakai suara **Velora** (cari `voice_id`-nya lewat `creative_list_voices`; jangan menebak).
2. **Tokoh:** untuk tiap label tokoh, pilih suara yang cocok:
   - Cari dulu di `creative_list_voices` (suara yang sudah tersimpan di akun user, termasuk suara tokoh dari video sebelumnya).
   - Jika tidak ada yang pas, rancang suara baru dengan `creative_design_voice` (deskripsi casting + satu baris dialog tokoh itu, bahasa Indonesia), perdengarkan pratinjaunya, lalu simpan pilihan user dengan `creative_save_designed_voice` dengan nama jelas, mis. `Horor - Nenek Jawa`.
   - **Jangan pernah memakai Velora untuk suara tokoh** (agar narator dan tokoh terdengar beda) kecuali user memintanya.
3. Hasilkan **satu klip per baris** dengan `creative_generate_speech` (satu take per baris; jangan mengulang panggilan generate untuk "mencoba lagi" tanpa izin user — tiap panggilan memakan kredit).
4. Simpan dengan nama berurutan di `assets/audio/` proyek:
   `narator-01.mp3`, `dialog-02-ibu.mp3`, `dialog-03-remaja.mp3`, `dialog-04-nenek.mp3`, `narator-05.mp3`, ...
   (nomor = urutan baris di naskah). Pangkas hening awal/akhir tiap klip (`silenceremove`).
5. Perdengarkan ke user: daftar suara tokoh yang dipakai (nama + voice) dan klip-klipnya. **Berhenti dan tunggu persetujuan** atas suara Velora **dan** setiap suara tokoh. Jika user mengganti suara satu tokoh, buat ulang hanya klip tokoh itu.
6. Catat suara tokoh yang disetujui (nama voice ElevenLabs per label) di `naskah.md` proyek agar tokoh yang sama di episode/bab berikutnya memakai suara yang sama (konsistensi seri).

## 4. Tempo & Jeda Dialog

- Jeda antar giliran bicara 0,25-0,5 detik (dialog terasa hidup); jeda narator -> dialog 0,4-0,6 detik.
- Hening 0,4-0,6 detik sebelum baris dialog klimaks (mis. bisikan sosok) tetap berlaku.
- Jangan menumpuk dua suara bersamaan kecuali disengaja (mis. bisikan sosok samar di bawah teriakan) dan disetujui di storyboard.
- Tokoh bisa lebih cepat dari narator (±2,8-3 kata/detik saat panik); narator Velora tetap ±2,5 kata/detik.

## 5. Gerbang 5 — Storyboard Dialog

Potret storyboard (`mf.py potret`) wajib mencakup **setiap baris dialog** (detik tengah baris), menampilkan: siapa bicara (subtitle berwarna), posisi & pose siluet pembicara, dan pendengarnya. Sebutkan di keterangan storyboard: `[detik] IBU: "Dimas, ayo pulang."`.

## 6. Gerbang 6 — Teknis di `scene.html`

### a. Klip audio (blok [11] SCENE)

```js
audio: {
  vo: [
    {src: 'assets/audio/narator-01.mp3',     at: .3,  teks: 'Malam itu, Bu Sari menjemput anaknya di rumah nenek.'},
    {src: 'assets/audio/dialog-02-ibu.mp3',  at: 4.1, teks: 'Dimas, ayo pulang. Sudah maghrib.',            pembicara: 'IBU'},
    {src: 'assets/audio/dialog-03-remaja.mp3', at: 6.9, teks: 'Bentar, Bu... ada yang manggil dari sumur.', pembicara: 'REMAJA'},
    {src: 'assets/audio/dialog-04-nenek.mp3', at: 10.2, teks: 'Jangan dijawab. Itu bukan suara orang.',     pembicara: 'NENEK'},
    {src: 'assets/audio/narator-05.mp3',     at: 13.4, teks: 'Tapi Dimas sudah menoleh...'}
  ],
  ...
}
```

- `teks` harus sama persis dengan isi klip. `at` = detik layar klip mulai (atur agar tidak bertumpuk; cek durasi klip dengan `ffprobe`).
- `pembicara` = label tokoh (huruf besar). Klip tanpa `pembicara` = narator Velora.
- Jalankan `python3 scripts/mf.py kata <proyek>`: setiap kata di `kata.js` mendapat penanda `p` (pembicara) dan diurutkan menurut waktu. Musik otomatis menunduk (*ducking*) untuk semua klip VO, narator maupun dialog.

### b. Warna subtitle per pembicara (blok [10] TEKS, `SUBV.pembicara`)

```js
pembicara: {IBU: {warna: '#FFD9A8', miring: true}, NENEK: {warna: '#C9D6FF', miring: true}, REMAJA: {warna: '#BFF0D0', miring: true}}
```

- Narator = putih tegak; dialog = warna pastel lembut + miring (italic) agar penonton langsung tahu itu ucapan tokoh.
- Frasa subtitle otomatis terpotong saat pembicara berganti (tidak pernah mencampur dua pembicara dalam satu frasa).
- Kata kunci (`kunci`) tetap berwarna aksen di atas warna pembicara.
- Pilih warna yang kontras di palet malam; jangan merah darah (aman monetisasi & keterbacaan).

### c. Siluet bergerak saat bicara

`tokohGerak` menerima opsi `bicara` (0..1): kepala mengangguk halus dan tangan bergestur. Isi dari audio dengan helper mesin `sedangBicara(t, 'LABEL')`:

```js
const r = stateIbu(t);
if (r) tokohGerak(c, r.x, r.y, r.s, t, Object.assign(r, {bicara: sedangBicara(t, 'IBU')}));
```

- Buat satu jalur kunci per tokoh (salin pola `RANI`/`stateRani` menjadi mis. `IBU`/`stateIbu`, `NENEK`/`stateNenek`).
- Tokoh yang berdialog sebaiknya **saling berhadapan** (`hadap: 1` dan `hadap: -1`) dalam satu bingkai, berjarak 160-320 px, kaki tetap di atas `y = 1560`.
- Untuk tokoh pendukung statis yang lebih sederhana, `orang(c, x, y, s, t, {pose, hadap})` boleh dipakai (tanpa gestur bicara).
- Kamera: geser fokus (`SHOT`) pelan ke pembicara bila jarak tokoh lebar; jangan memotong kamera tiap baris (terasa patah).

### d. Audit Dialog sebelum render

- Setiap baris dialog punya klip, `pembicara`, dan warna subtitle; tidak ada dua klip bertumpuk tanpa sengaja.
- `mf.py potret` di tengah tiap baris dialog: subtitle berwarna benar, pembicara bergerak, pendengar diam.
- Teks subtitle tidak menimpa tokoh (zona aman `references/gaya-horor-anime.md`).

## 7. Gerbang 7 — Metadata

Sebutkan di deskripsi bila relevan "diperankan suara narator Velora dan pengisi suara AI". Jangan menyebut nama orang nyata sebagai pengisi suara.
