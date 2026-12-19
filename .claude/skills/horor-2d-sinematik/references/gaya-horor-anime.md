# Resep Visual & Audio: Horor 2D Anime Sinematik (v3.3)

Gaya visual ini terinspirasi dari animasi cerita rakyat 2,5D berlapis: latar dilukis ulang setiap frame di Canvas 2D dengan minimal 6 lapisan kedalaman, awan bergumpal lembut, perspektif udara yang kuat, siluet tokoh tanpa wajah yang bergerak aktif, dan pergeseran cuaca/waktu yang mulus dalam satu video.

## 0. Standar Kualitas Referensi (WAJIB, v3.3)

Acuan: 3 video referensi kanal (Malin Kundang, Timun Mas, Danau Toba). Semua video harus setara kualitas visualnya. Gunakan blok **[12] KIT SINEMATIK** di `scene.html`; contoh lengkap 5 suasana ada di proyek `uji-gaya/` (`mf.py potret uji-gaya --t 1,3,5,7,9`).

| Unsur | Standar referensi | Cara di kit |
|---|---|---|
| Siluet tokoh | Manekin kayu bersegi: tiap ruas anggota badan meruncing dengan ujung lurus dan sendi bulat kecil, badan pinggul → pinggang ramping → dada → bahu membulat, kaki bertelapak, telapak tangan seperti sarung tangan, leher pendek, kepala oval berahang + rambut (sanggul/kuncir/pendek/panjang), kain bersisi lurus mengembang. Isi gelap hangat (bukan hitam mati; siang sedikit lebih terang), **cahaya tepi tipis tegas (±5 px)** hanya di sisi sumber cahaya, pendar halus. Tokoh utama besar di depan (setinggi 1/2–2/3 layar) saat momen emosi. | `boneka(c, x, y, s, t, {tipe, pose: pose('jalan'/'lari'/'duduk'/'berlutut'/'terkejut'/'meraih'/'memanggil'/'tunduk'), baju, rambut, rim: [warna, dx, dy, kuat]})`. `rim` [warna, ax, ay, kuat]: ax/ay = arah DATANG cahaya (ax −1 = dari kiri, +1 = dari kanan); `rimLebar` (bawaan 5). Tokoh duduk wajib diberi alas (`perabot('kursi'/'dipan')`) atau duduk di lantai. `tipe: 'sosok'` = makhluk terlalu tinggi, jari panjang. |
| Awan | Kumulus bervolume berbentuk kembang kol, badan gelap, **tepi disinari** (atas saat siang/malam, bawah saat senja). Besar dan dramatis, memenuhi 1/3 atas layar. | `langitSinematik(c, t, {surya, awan: [{x, y, w, h, sd, bawah}], pita: [y, tinggi]})`. Awan senja `bawah: 1`. |
| Langit & cahaya | Gradien palet kaya, matahari/bulan dengan bloom lebar, pita awan tipis di cakrawala, jalur kilau di air. | `langitSinematik`, `airKilau`, `pascaSinematik` (kontras 1.14, saturasi 1.18, bloom ringan). |
| Perabot | Ruang terasa dihuni: minimal 3-5 perabot per ruangan + balok atap. | `perabot(c, jenis, x, y, s, {warna, tepi, arah, t, nyala, kain})`, jenis: meja, kursi, dipan, lemari, rak, bingkai, jam (bandul berayun), tempayan, balok, tikar, kelambu, lampuMinyak. Benda bertebal kertas, tepi menyala hanya di sisi `arah` cahaya. |
| Interior | Ruang tetap ruang bila naskah di dalam: dinding papan bervariasi + serat, lantai papan berperspektif, jendela berisi langit sungguhan dan tirai tembus cahaya, perabot berketebalan (efek kertas berlapis) dengan tepi bercahaya, kolam cahaya lilin/lampu di dinding & lantai, sinar volumetrik + debu. | `dindingPapan`, `anyaman`, `lantaiPapan`, `jendelaSinematik`, `tebal`, `apiLilin`, `berkasCahaya`, `cahaya`. |
| Tekstur bermotif | Sawah: petak bertingkat berisi barisan rumpun padi berperspektif (kecil-rapat di jauh, besar-jarang di dekat) yang bergoyang angin; papan kayu, anyaman bambu, kilau air bergaris. | `sawahTerasering`, `anyaman`, `dindingPapan`, `airKilau`. |
| Bingkai depan | Rumput/ilalang buram gelap di bawah layar memberi kedalaman. | `rumputDepanSinematik`. |
| Kejernihan | Gambar jernih dan kontras; **jangan** menumpuk kabut/bloom sampai pucat. | Satu `pascaSinematik` per frame, `grainOpacity` ≤ .08. |
| Warna | Mengikuti suasana adegan (malam, siang, senja, fajar, badai), bukan satu warna dipaksakan. | `WAKTU` + palet. Interior memakai warna dinding sesuai sumber cahaya (lilin = jingga hangat, bulan = biru, pagi = lembayung terang). |
| Kamera & ritme | Kamera mengalir; maksimal 2–3 potongan keras per Short, pergantian adegan lewat gerak kamera/transisi. Satu efek "wow" (petir, sinar, tersibak awan, kilau, cahaya menyala) tiap 6–8 detik. | `SHOT`, `tutup`, `kilat`, `berkasCahaya`. |
| Penutup | Kalimat moral/penutup muncul di langit atau di tengah layar di akhir video. | Teks `wIn` di `build()`. |
| Subtitle | Serif besar ±66 px (1080 lebar), kata kunci berwarna emas. | `SUBV.font`, `sub.kunci`. |

### Lembar Karakter Kanal (`TOKOH` + `tokoh()`)

> Sejak v3.6.0 tokoh **manusia** memakai Mode Berwajah (`berwajah()` + `RUPA`, `references/mode-berwajah.md`); preset siluet di bawah dipakai untuk **hantu/makhluk** dan bila user meminta gaya siluet penuh.

Tokoh kanal memakai **preset tetap** agar tampil sama di semua adegan dan semua video. Jangan merakit tokoh dengan `boneka()` mentah bila presetnya ada. Gambar lembarnya: `uji-gaya/lembar-karakter.jpg` (`mf.py potret uji-gaya --t 13`).

| Kunci | Tokoh | Ciri tetap |
|---|---|---|
| `ayah` | Ayah | dewasa bahu lebar, sarung, peci |
| `ibu` | Ibu | dewasa, daster, sanggul |
| `nenek` | Nenek | kebaya, sanggul, sedikit bungkuk |
| `kakek` | Kakek | sarung, peci, tongkat, bungkuk |
| `petani` | Petani | celana, caping, cangkul |
| `remaja` / `remajaP` | Remaja L / P | tubuh remaja; rambut pendek / kuncir + daster |
| `anakL` / `anakP` | Anak L / P | tubuh anak; rambut pendek / kuncir + daster |
| `sosok` | Sosok Tinggi | ±1,3× tinggi dewasa, rambut panjang, jari runcing |
| `kuntilanak` | Kuntilanak | gaun pucat compang-camping, rambut hitam menutup wajah, melayang |
| `pocong` | Pocong | kain kafan pucat terikat kepala-leher-kaki, wajah gelap; `lompat: 1` untuk melompat |

Pemakaian: `tokoh(X, 'ibu', x, y, t, {s: 2.6, pose: pose('memanggil', t), hadap: -1, bicara: sedangBicara(t, 'IBU'), rim: [PAL.rim, -1, -.4, 1]})`.
- `s` = skala dunia (bawaan 2,6 ≈ ⅓ tinggi layar 9:16); tinggi relatif antar tokoh dijaga oleh preset.
- Ubah per cerita lewat **timpa** di argumen (mis. `{baju: 'kebaya'}` untuk Ibu yang berkebaya), jangan mengubah preset. Tokoh baru yang akan sering muncul ditambahkan ke `TOKOH` lalu lembarnya dicetak ulang.
- Opsi tambahan `boneka`: `topi` (`peci`/`caping`), `bawa` (`tongkat`/`cangkul`/`lentera` + `nyala`), `bungkuk` (0..1), `melayang` (px), `rambutWarna` (rambut beda warna dari badan), baju `sarung`/`gaun`, tipe `remaja`.
- Mode Dialog: label pembicara di naskah (`IBU:`, `NENEK:`) dipetakan ke kunci `TOKOH` yang sama.

Audit di Gerbang 5b dan 6: bandingkan lembar potret dengan standar di atas. Bila siluet tampak tipis/stik, awan berupa bola-bola terpisah, atau gambar pucat berkabut, perbaiki dulu sebelum lanjut.

## 1. Empat Palet Waktu Siap Pakai (`PALET`)

Satu kisah horor sering berpindah waktu (awal kejadian di siang hari, kejanggalan di waktu maghrib/senja, lalu teror di malam badai). Mesin `horor-2d` menyediakan palet yang dicampur halus otomatis: isi daftar `WAKTU = [[detik,'palet'],...]` dan `aturPalet(t)` memanggil `campurPalet` tiap frame. Variabel turunan `GN` (gelap 0..1), `SIANG`, `MALAM`, `BADAIK`, `sg(siang,malam)`, `nyalaK()` dipakai objek agar lampu/kunang/kabut ikut berubah mulus:

| Kunci Palet | Kapan Dipakai | Nuansa Warna | Cahaya & Efek |
|---|---|---|---|
| `siang-alami` | Pembuka normal, latar desa/gunung sebelum teror | Langit biru cerah berawan putih (`#3B7CC4` -> `#A3CEF1` -> `#EAF4FA`), pohon hijau alami (`#3D6B4F`, `#284B37`), jalan tanah cokelat (`#C4A984`) | Matahari tinggi lembut, kabut tipis di lembah, vinyet sangat tipis. Wajib berwarna alami (bukan monokrom). |
| `senja-kelam` | Waktu maghrib/sandekala, tanda awal kejanggalan *(Default)* | Langit ungu gelap (`#1E1633`) -> merah bata (`#8F3438`) -> jingga kelam (`#DF8454`), kabut ungu-hangat (`#B57D7A`), bukit gelap (`#362842`) | Matahari rendah redup, rim cahaya jingga, lentera/jendela rumah mulai menyala hangat (`#FFC857`). |
| `malam-sunyi` | Tengah malam, suasana mencekam sebelum puncak | Langit biru malam pekat (`#060A18` -> `#1B2648`), bulan pucat (`#E8EFF5`), bintang tipis, kabut abu-biru (`#5E7391`) | Satu cahaya hangat fokus (`#FFC86B`) dari lentera/jendela, vinyet kuat, butiran film halus. |
| `badai-teror` | Klimaks teror, penampakan, bencana mistis | Langit badai sangat gelap (`#04060E` -> `#161E2E`), awan badai tebal gelap (`#222B3D`), siluet pekat (`#090C14`) | Hujan miring 2 lapis (`hujanBadai`), kilat petir (`kilat`), guncang kamera halus `nz()`, sorot dingin (`#8FD6FF`). |

**Palet kelima, `kelir-lampu`** (khusus video panjang/antologi): satu cahaya hangat (lampu minyak/lilin) dengan langit cokelat-jingga temaram dan siluet hitam pekat ala wayang kelir. Dipakai tunggal sepanjang antologi sebagai identitas seri. Detail di `references/video-panjang-antologi.md`.

## 2. Ciri Wajib Visual & Zona Aman (Hasil Audit Produksi)

- **Kamera 2,5D tidak pernah diam:** Setiap lapisan memakai faktor paralaks `p` (langit `0.03` -> bukit jauh `0.12` -> tengah `0.35` -> subjek `0.65` -> tokoh `0.85` -> rumput depan `1.15`). Gerak dasarnya dolly-in pelan + goyang lembut `nz()`.
- **Hook 2 detik pertama:** Lapisan kabut atau awan pembuka tersibak sambil kamera turun/maju, memperlihatkan latar utama dan judul layar 2 baris masuk per kata.
- **Tipografi & kontras aman:** Judul layar memakai serif tebal (90-100 px di 1080x1920) dengan bayangan gelap. Kicker di atas judul wajib memakai stroke gelap tipis agar tetap tajam walau berada di atas awan siang yang putih.
- **Aturan anti-tabrakan tokoh & subtitle:** Tempatkan subtitle per kata di `y = 0.855 H` dengan scrim gradien lembut tanpa tepi kotak yang terpotong, dan jaga posisi kaki siluet tokoh di atas `y = 1560 px (koordinat dunia 1080x1920)` agar tubuh tokoh tidak pernah tertimpa teks.
- **Auto-fit subtitle:** Jika satu frasa melebihi 26 karakter, turunkan ukuran font subtitle secara otomatis (misalnya dari 52 px ke 44 px) agar tidak menyentuh tepi kiri/kanan layar HP.
- **Zona aman label titik-garis (`label()`):** Atur arah garis siku (`dx`) sesuai posisi objek (arah ke kanan untuk objek di kiri/tengah, arah ke kiri untuk objek di kanan) agar teks label tidak pernah terpotong tepi layar.

## 3. Sistem Siluet Tokoh Bersendi (`tokohGerak`)

Gunakan `tokohGerak(c, x, y, s, t, opts)` agar tokoh terasa hidup:

- `pose: 'berjalan'` - kaki dan tangan mengayun deterministik dari `sin(t * 4.8)`, badan sedikit memantul.
- `pose: 'berdiri'` - napas halus, rambut/selendang berkibar pelan dari `sin(t * 2.5)`.
- `pose: 'menoleh'` - kepala sedikit condong dan tangan agak terangkat waspada.
- `pose: 'terkejut'` - badan condong mundur, kedua tangan terangkat defensif.
- `pose: 'menunjuk'` - satu lengan terulur ke arah objek/sosok di depan.
- `prop: 'lentera'` - lentera berayun di tangan plus pendar cahaya hangat yang menembus gelap.

## 4. Objek & Efek Horor Bawaan (`assets/gaya/horor-2d/scene.html`)

- `rumahTua(c, x, y, s, t, {jendelaNyala})` - rumah kayu/kolonial tua dengan jendela menyala atau berkedip.
- `jalanSetapak(c, x0, y0, x1, y1, w0, w1)` - jalan tanah berkelok untuk menarik fokus mata ke objek utama.
- `hujanBadai(c, t, kuat)` - hujan miring 2 lapis (jauh tipis, dekat cepat).
- `kilat(c, t, jadwal)` - kilatan petir singkat (0,18-0,24 detik) pada detik klimaks.
- `larutCahaya(c, x, y, t, t0, warna)` - partikel cahaya/kabut naik memencar saat sosok mistis menghilang (bebas gore).

## 5. Kerangka Adegan Horor 45-60 Detik (Retensi Tinggi)

1. **0-3 detik (Hook & Judul Layar):** Kabut tersibak, kalimat peringatan/aturan aneh langsung diucapkan, judul layar 2 baris muncul singkat lalu bersih.
2. **3-14 detik (Latar Normal - `siang-alami`):** Lokasi terasa normal dan tenang, tokoh berjalan menuju tempat kejadian, daun berwarna melayang.
3. **14-28 detik (Kejanggalan - `senja-kelam`):** Langit bergeser ke ungu-merah maghrib, kabut menebal, tokoh menyalakan lentera dan berhenti menoleh waspada.
4. **28-42 detik (Penampakan & Klimaks - `malam-sunyi` -> `badai-teror`):** Cahaya misterius atau bangunan/lapak muncul di balik kabut; jeda hening 0,5 detik; badai petir menyambar, kutipan dialog besar muncul di langit, tokoh terkejut, lalu objek mistis larut menjadi cahaya.
5. **42-55 detik (Penutup Menggantung & Label Lokasi):** Kabut menyapu layar lalu terbuka ke lokasi yang sepi kosong; muncul label titik-garis nama tempat dan kalimat penutup pemicu rasa penasaran.

## 6. Standar Audio Mixing YouTube (-14 LUFS)

- **VO Narator Resmi:** Wajib menggunakan suara **Velora di ElevenLabs** dengan intonasi rendah-tenang seperti pendongeng kisah nyata (±2,5 kata/detik). Pangkas jeda sunyi berlebih di awal/akhir klip (`silenceremove`) agar tempo tetap ketat (jeda antar adegan maksimal 0,6-0,85 detik).
- **Musik Latar Ambient:** Drone minor gelap, cello rendah, atau angin gunung di level -20 s.d. -24 dB di bawah VO (*ducking* otomatis).
- **SFX di Jeda & Silence Before Scare:** Letakkan SFX (`whoosh-berat`, `reverse-swell`, `riser-panjang`, `impact-sinematik`, `drop-sub`) di transisi atau jeda kalimat. Sisipkan 0,4-0,6 detik hening tepat sebelum momen klimaks.
