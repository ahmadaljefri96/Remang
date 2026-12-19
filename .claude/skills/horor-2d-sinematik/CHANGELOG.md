# Riwayat Versi

## v3.6.0
- **Mode Berwajah** (blok [13] `scene.html`): `berwajah()` tokoh manusia berwajah kartun **proporsional** (dewasa ±1:7, remaja ±1:6, anak ±1:5)
  yang disinari peta cahaya adegan (ambien + lampu, sisi jauh gelap, rim satu sisi) sehingga menyatu dengan Kit Sinematik.
- Lembar karakter `RUPA`: ibu, ayah, nenek, kakek, dimas, remaja, warga; 6 ekspresi; 11 pose lengan + IK tangan; tampak samping/depan/belakang.
- Gerak natural: napas, geser berat badan, kedip & lirikan, jalan/lari berpose kunci dengan kaki terkunci (`maju`), transisi berjadwal dengan antisipasi
  (`pose: [[t,'berdiri'],[t2,'duduk']]`), kain & kerudung berayun.
- Dialog: `siapa: 'LABEL'` → mulut ikut `kata.js`, angguk & alis di kata tekanan.
- Jarak otomatis: tokoh kecil di layar menjadi siluet dari model yang sama + kabut jarak; bayangan panjang menjauhi lampu.
- `keramaian()` / `figuran()`: warga acak namun tetap per benih, otomatis siluet di belakang; `obor()`.
- Aturan kanal: manusia berwajah, hantu tetap siluet. Panduan `references/mode-berwajah.md`; contoh proyek `uji-berwajah/`
  + `uji-berwajah/lembar-karakter-berwajah.jpg`. SKILL.md, mode-dialog.md, gaya-horor-anime.md, pelajaran.md diperbarui.

## v3.5.0
- `mf.py kedip`: cek kilatan ≤2 frame & >3 kilatan/detik (batas aman fotosensitif); dijalankan otomatis di akhir `render`.
- `mf.py srt`: subtitle `.srt` dari `kata.js` (`--label` untuk dialog), diserahkan di Gerbang 7.
- `cue()` / `cueShot()` di template: kunci shot, efek, label & SFX ke kata VO yang diucapkan; `potret` mencetak daftar cue,
  menandai cue hilang sebagai error, dan memperingatkan jarak shot < 1,2 dtk.
- Petir bawaan (`kilatK`) kini naik 2 frame lalu turun pelan ±13 frame.
- `references/pelajaran.md`: daftar kesalahan produksi yang sudah terjadi + aturan pencegahnya; wajib dibaca di Gerbang 5 & 7 dan ditambah tiap ada temuan baru.

## v3.4.0
- **Lembar Karakter Kanal**: preset `TOKOH` + `tokoh()` — ayah, ibu, nenek, kakek, petani, remaja L/P, anak L/P, sosok tinggi, kuntilanak, pocong; gambar lembar `uji-gaya/lembar-karakter.jpg`.
- `boneka()`: tipe `remaja`, baju `sarung`/`gaun` (kelim compang-camping berkibar), `topi` peci/caping, `bawa` tongkat/cangkul/lentera (nyala di luar siluet), `bungkuk`, `melayang`, `rambutWarna` (lintasan rambut terpisah), `rig` timpa proporsi.
- `pocong()` baru: kain kafan terikat, wajah gelap, opsi `lompat`.

## v3.3.1
- Siluet `boneka` ditulis ulang ke gaya manekin referensi: ruas meruncing berujung lurus + sendi bulat, badan berpinggang, bahu membulat, telapak kaki & tangan, leher pendek, rahang; kuncir jatuh ke belakang; pose `berlutut` benar (lutut di tanah); cahaya tepi tipis tegas (`rimLebar`).
- `perabot()` baru: meja, kursi, dipan, lemari, rak (botol/toples/buku), bingkai foto, jam bandul, tempayan, balok atap, tikar, kelambu, lampu minyak.
- `tebal()` kini menyalakan tepi hanya di sisi arah cahaya (`arah`).
- `sawahTerasering` menjadi barisan rumpun padi berperspektif bergoyang angin; celah antar petak ditutup.
- Awan malam bertepi kebiruan terang, awan siang berbadan terang.
- `uji-gaya/`: kamar malam lengkap perabot + deret 9 pose (detik 10–12).

## v3.3.0
- **Standar Kualitas Referensi** (setara 3 video referensi kanal): blok baru **[12] KIT SINEMATIK** di `assets/gaya/horor-2d/scene.html` — awan bervolume kembang kol bertepi cahaya (`langitSinematik`, `awan`), siluet boneka bersendi dengan cahaya tepi lembut (`boneka`, `pose`, `siluet`), kit interior (`dindingPapan`, `anyaman`, `lantaiPapan`, `jendelaSinematik`, `tebal`, `apiLilin`, `berkasCahaya`), kit eksterior (`airKilau`, `sawahTerasering`, `rumputDepanSinematik`), dan `pascaSinematik` (jernih: kontras & saturasi, bloom ringan).
- Kit sinematik kini jalur visual **bawaan**; Gambar Berlapis menjadi opsional untuk detail khusus.
- Aturan baru: lokasi mengikuti naskah (interior tetap interior), warna mengikuti suasana.
- Proyek contoh `uji-gaya/` (5 suasana: malam-lilin, badai-pintu, pagi-kamar, senja-danau, siang-sawah).

## v3.2.1
- Generator gambar utama kanal = **ChatGPT** atau **Nano Banana 2 di Google Flow** (manual oleh user): Gerbang 5a menyajikan Paket Prompt bernomor siap salin dengan penyesuaian per tool; ElevenLabs/vidIQ menjadi opsi otomatis bila diminta.
- `mf.py gambar --hijau` kini mendeteksi warna latar dari sudut gambar (hijau buatan generator jarang #00FF00 murni); despill hanya bila latar hijau.

## v3.2.0
- **Jalur visual Gambar Berlapis** (bawaan untuk detail): skill membuat sendiri gambar detail lewat generator gambar (ElevenLabs Seedream 5.5 / vidIQ) dengan persetujuan biaya, lalu mesin menghidupkannya. Panduan baru `references/aset-gambar.md` (gaya kanal, templat prompt, langkah tool, resep gerak, pustaka).
- `core.html`: modul LAPISAN GAMBAR — `SCENE.gambar` dimuat sebelum render, `latarLayar()` (plat latar ikut kamera, Ken Burns), `lukisGambar()` (subjek berlapis: melayang, napas, goyang, ombak/riak, tint, gelap, blur, cermin), `kb()`; gambar hilang tercatat sebagai error halaman.
- `mf.py gambar`: masukkan gambar ke `assets/gambar/` (perkecil, latar hijau → transparan dengan `--hijau`).
- Gerbang 5 dipecah 5a (daftar aset + biaya, berhenti) dan 5b (storyboard dari mesin, berhenti).
- Pustaka gambar di root repo (`pustaka-gambar/`) agar aset dipakai ulang antar video.

## v3.1.0
- **Mode Dialog** (opsional, mengikuti naskah): Velora tetap narator, tiap tokoh (ibu, nenek, remaja, dst.) bersuara ElevenLabs sendiri, satu klip per baris. Panduan baru `references/mode-dialog.md`; Gerbang 3-6 di `SKILL.md` diperbarui.
- `mf.py kata`: klip VO dengan `pembicara` memberi penanda `p` pada setiap kata di `kata.js`; kata diurutkan menurut waktu.
- `core.html`: subtitle berwarna/miring per pembicara (`SCENE.sub.pembicara`), frasa terpotong saat pembicara berganti, helper `sedangBicara(t, label)`.
- `scene.html`: `tokohGerak` mendukung `bicara` (angguk kepala + gestur tangan); contoh warna `SUBV.pembicara` dan contoh klip dialog di `SCENE.audio.vo`.

## v3.0.1
- Prioritaskan `gsap.min.js` lokal di `core.html` (CDN hanya sebagai cadangan) agar pemuatan halaman instan saat offline atau jaringan lambat.
- Samakan standar zona aman kaki siluet tokoh menjadi `y = 1560` (koordinat dunia) di `SKILL.md` dan `references/gaya-horor-anime.md`.
- Rapikan penyebutan tool ElevenLabs di `SKILL.md` agar fleksibel di berbagai lingkungan agen (Claude Code, MCP, maupun Gemini).

## v3.0.0
- Render: Chrome paralel + potongan yang bisa dilanjutkan, profil kualitas (cepat/standar/tinggi), `--skala`, grain digambar di kanvas (±22% lebih cepat per frame), JPEG optimizeForSpeed, tag warna bt709.
- Audio: loudnorm -14 LUFS, ducking hanya dari VO+SFX, 7 aset audio disintesis (drone, angin, jangkrik, hujan, detak, derit, kerikil).
- Visual: palet berpindah mulus (`WAKTU`), tokoh berjalan/menoleh/terkejut, sosok tinggi, petir+hujan, kunang-kunang, kabut sapu, kamera `SHOT`, dukungan 16:9, font lokal.
- Perbaikan bug: pendar jendela/lentera ganda-transform, `kata.js` kini menimpa naskah demo, error halaman kini terbaca.
- Video panjang per bab + `mf.py gabung` (dari v2.2).
