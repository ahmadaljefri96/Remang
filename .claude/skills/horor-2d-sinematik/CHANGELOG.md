# Riwayat Versi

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
