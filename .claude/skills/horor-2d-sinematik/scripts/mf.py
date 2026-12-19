#!/usr/bin/env python3
"""Motion Format · alat kerja proyek video (satu file, tanpa Node, tanpa pip).

Butuh: Python 3.8+, Google Chrome (atau Edge/Chromium/Brave), dan ffmpeg (untuk lembar cek & MP4).

  python3 mf.py baru <proyek> [--rasio 9:16|16:9|1:1] [--dasar 2d|3d|<id-gaya>] [--judul "..."]
  python3 mf.py rakit <proyek>                    scene.html + mesin -> index.html
  python3 mf.py potret <proyek> [--t 0.3,1.5,4] [--n 9] [--q v=noir]   foto beberapa detik + lembar.jpg + cek error
  python3 mf.py kata <proyek>                     waktu tiap kata VO -> kata.js (untuk subtitle)
  python3 mf.py gambar <proyek> <berkas...> [--hijau] [--nama x]   gambar hasil generator -> assets/gambar/ (latar hijau -> transparan)
  python3 mf.py render <proyek> [--sampai 8] [--fps 30] [--kualitas cepat|standar|tinggi] [--kerja N] [--skala 0.5] [--tanpa-audio] [--out nama.mp4]
  python3 mf.py gabung <bab1.mp4> <bab2.mp4> ... --out video.mp4 [--judul "A|B|C"]   sambung bab + daftar chapter
  python3 mf.py cadangan <proyek> ["catatan"]     simpan versi sekarang ke .riwayat/
  python3 mf.py riwayat <proyek>                  daftar versi tersimpan
  python3 mf.py pulihkan <proyek> [nomor]         kembalikan versi (default: versi sebelum terakhir)

Env opsional: CHROME=/path/chrome, FFMPEG=/path/ffmpeg, MF_PORT=9333.
"""
import argparse, base64, datetime, json, math, os, pathlib, platform, re, shutil, socket, struct, subprocess, sys, tempfile, time, urllib.request

SKILL = pathlib.Path(__file__).resolve().parent.parent
MESIN = SKILL / 'assets' / 'mesin'
GAYA = SKILL / 'assets' / 'gaya'
RASIO = {'9:16': (1080, 1920), '16:9': (1920, 1080), '1:1': (1080, 1080), '4:5': (1080, 1350)}
PORT = int(os.environ.get('MF_PORT', '9333'))


# ---------------------------------------------------------------- alat bantu
def cari_chrome():
    env = os.environ.get('CHROME')
    if env and os.path.exists(env):
        return env
    s = platform.system()
    cands = []
    if s == 'Darwin':
        cands = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                 '/Applications/Chromium.app/Contents/MacOS/Chromium',
                 '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
                 '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser']
    elif s == 'Windows':
        for base in [os.environ.get('PROGRAMFILES', r'C:\Program Files'), os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                     os.environ.get('LOCALAPPDATA', '')]:
            cands += [os.path.join(base, r'Google\Chrome\Application\chrome.exe'),
                      os.path.join(base, r'Microsoft\Edge\Application\msedge.exe')]
    for c in cands:
        if c and os.path.exists(c):
            return c
    for n in ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge']:
        p = shutil.which(n)
        if p:
            return p
    sys.exit('Chrome tidak ditemukan. Pasang Google Chrome, atau set env CHROME=/path/ke/chrome.')


def cari_ffmpeg(wajib=True):
    env = os.environ.get('FFMPEG')
    if env and os.path.exists(env):
        return env
    for p in [shutil.which('ffmpeg'), '/opt/homebrew/bin/ffmpeg', '/usr/local/bin/ffmpeg']:
        if p and os.path.exists(p):
            return p
    if wajib:
        sys.exit('ffmpeg tidak ditemukan. Mac: "brew install ffmpeg" · Windows: "winget install Gyan.FFmpeg" · lalu ulangi.')
    return None


def proyek_dari(arg):
    p = pathlib.Path(arg).expanduser().resolve()
    if not p.is_dir():
        sys.exit(f'Folder proyek tidak ada: {p}')
    return p


# ---------------------------------------------------------------- websocket CDP minimal
class WS:
    def __init__(self, url):
        host, rest = url[len('ws://'):].split('/', 1)
        h, p = host.split(':')
        self.s = socket.create_connection((h, int(p)))
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f'GET /{rest} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        buf = b''
        while b'\r\n\r\n' not in buf:
            buf += self.s.recv(4096)
        self.buf = buf.split(b'\r\n\r\n', 1)[1]
        self.id = 0

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.s.recv(1 << 20)
            if not chunk:
                raise ConnectionError('koneksi ke Chrome terputus')
            self.buf += chunk
        d, self.buf = self.buf[:n], self.buf[n:]
        return d

    def send(self, text):
        data = text.encode()
        hdr = bytearray([0x81])
        n = len(data)
        if n < 126:
            hdr.append(0x80 | n)
        elif n < 65536:
            hdr.append(0x80 | 126); hdr += struct.pack('>H', n)
        else:
            hdr.append(0x80 | 127); hdr += struct.pack('>Q', n)
        mask = os.urandom(4)
        self.s.sendall(bytes(hdr) + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def recv(self):
        msg = b''
        while True:
            b1, b2 = self._read(2)
            n = b2 & 0x7f
            if n == 126:
                n = struct.unpack('>H', self._read(2))[0]
            elif n == 127:
                n = struct.unpack('>Q', self._read(8))[0]
            payload = self._read(n)
            if (b1 & 0x0f) in (0x0, 0x1, 0x2):
                msg += payload
                if b1 & 0x80:
                    return msg.decode()

    def call(self, method, **params):
        self.id += 1
        mid = self.id
        self.send(json.dumps({'id': mid, 'method': method, 'params': params}))
        while True:
            m = json.loads(self.recv())
            if m.get('id') == mid:
                if 'error' in m:
                    raise RuntimeError(m['error'])
                return m.get('result', {})


class Halaman:
    """Satu sesi Chrome headless yang membuka index.html proyek."""

    def __init__(self, html, kueri='', port=None, skala=1.0):
        self.port = port or PORT
        self.skala = skala
        self.prof = tempfile.mkdtemp(prefix='mf-chrome-')
        bendera = [cari_chrome(), '--headless=new', f'--remote-debugging-port={self.port}', f'--user-data-dir={self.prof}',
                   '--hide-scrollbars', '--force-device-scale-factor=1', '--allow-file-access-from-files',
                   '--autoplay-policy=no-user-gesture-required', '--mute-audio', '--enable-webgl',
                   '--ignore-gpu-blocklist', '--use-angle=default', '--disable-background-timer-throttling',
                   '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--no-first-run']
        if hasattr(os, 'geteuid') and os.geteuid() == 0:
            bendera.append('--no-sandbox')                  # Chrome menolak jalan sebagai root tanpa ini
        self.proc = subprocess.Popen(bendera + ['about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            page = None
            for _ in range(150):
                try:
                    tabs = json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json'))
                    page = next(t for t in tabs if t.get('type') == 'page')
                    break
                except Exception:
                    time.sleep(.2)
            if not page:
                raise SystemExit(f'Chrome tidak merespons di port {self.port}. Tutup proses Chrome headless lain, atau set MF_PORT=9444.')
            self.ws = WS(page['webSocketDebuggerUrl'])
            self.ws.call('Page.enable')
            self.ws.call('Runtime.enable')
            self.ws.call('Emulation.setDeviceMetricsOverride', width=1080, height=1920, deviceScaleFactor=1, mobile=False)
            self.ws.call('Page.navigate', url=pathlib.Path(html).resolve().as_uri() + '?clean=1' + ('&' + kueri if kueri else ''))
            for n_ in range(900):
                if n_ > 40 and n_ % 10 == 0 and self.js('(window.__errs||[]).length'):
                    break                                   # ada error JS: jangan menunggu 90 dtk
                if self.js('!!((window.MF||window.OPENER) && (window.MF||window.OPENER).ready && (!(window.MF||window.OPENER).clipsReady || (window.MF||window.OPENER).clipsReady()))'):
                    break
                time.sleep(.1)
            else:
                errs = self.js('JSON.stringify(window.__errs||[])') or '[]'
                raise SystemExit('Halaman tidak pernah siap (window.MF.ready). Error di halaman: ' + errs)
            if not self.js('!!((window.MF||window.OPENER) && (window.MF||window.OPENER).ready)'):
                raise SystemExit('Halaman gagal dimuat. Error di halaman: ' + (self.js('JSON.stringify(window.__errs||[])') or '[]'))
            self.js('window.__O = window.MF || window.OPENER; document.fonts.ready.then(()=>1)')
            self.info = json.loads(self.js('JSON.stringify({d:__O.DURATION,w:__O.W||1920,h:__O.H||1080,a:window.AUDIO_PLAN||null})'))
            self.W, self.H = int(self.info['w']), int(self.info['h'])
            self.ws.call('Emulation.setDeviceMetricsOverride', width=self.W, height=self.H, deviceScaleFactor=1, mobile=False)
            time.sleep(.5)
        except BaseException:
            self.tutup()
            raise

    def js(self, expr):
        r = self.ws.call('Runtime.evaluate', expression=expr, awaitPromise=True, returnByValue=True)
        if r.get('exceptionDetails'):
            raise RuntimeError('error di halaman: ' + json.dumps(r['exceptionDetails'])[:500])
        return r.get('result', {}).get('value')

    def ke(self, t):
        self.js('(async()=>{const O=window.__O;await (O.seekFrame?O.seekFrame(%.5f):O.seek(%.5f));await new Promise(r=>requestAnimationFrame(r));return 1})()' % (t, t))

    def foto(self, kualitas=92):
        shot = self.ws.call('Page.captureScreenshot', format='jpeg', quality=kualitas, optimizeForSpeed=True,
                            clip={'x': 0, 'y': 0, 'width': self.W, 'height': self.H, 'scale': self.skala})
        return base64.b64decode(shot['data'])

    def errors(self):
        return json.loads(self.js('JSON.stringify(window.__errs||[])') or '[]')

    def tutup(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=5)
        except Exception:
            pass
        shutil.rmtree(self.prof, ignore_errors=True)


# ---------------------------------------------------------------- baru & rakit
def cmd_baru(a):
    p = pathlib.Path(a.proyek).expanduser().resolve()
    if (p / 'scene.html').exists():
        sys.exit(f'{p}/scene.html sudah ada. Pakai folder lain, atau hapus dulu bila memang mau mulai ulang.')
    dasar = a.dasar
    src = GAYA / dasar / 'scene.html' if (GAYA / dasar / 'scene.html').exists() else MESIN / f'contoh-{dasar}.html'
    if not src.exists():
        ada = sorted([d.name for d in GAYA.iterdir() if (d / 'scene.html').exists()]) if GAYA.exists() else []
        sys.exit(f'Dasar "{dasar}" tidak ada. Pilihan: 2d, 3d, {", ".join(ada)}')
    (p / 'assets' / 'audio').mkdir(parents=True, exist_ok=True)
    (p / 'assets' / 'gambar').mkdir(parents=True, exist_ok=True)
    s = src.read_text(encoding='utf-8')
    s = re.sub(r'<!--@RASIO [^>]*-->', f'<!--@RASIO {a.rasio}-->', s) if '<!--@RASIO' in s else f'<!--@RASIO {a.rasio}-->\n' + s
    if a.judul:
        s = re.sub(r'<!--@TITLE .*?-->', f'<!--@TITLE {a.judul}-->', s)
    (p / 'scene.html').write_text(s, encoding='utf-8')
    if src.parent != MESIN:                      # file pendamping gaya (mis. data peta) ikut disalin
        for f in src.parent.iterdir():
            if f.is_file() and f.name != 'scene.html' and not f.name.startswith('.'):
                shutil.copy2(f, p / f.name)
            elif f.is_dir() and f.name == 'audio':            # musik & ambient bawaan gaya + SFX skill -> assets/audio/
                shutil.copytree(f, p / 'assets' / 'audio', dirs_exist_ok=True)
                for sfx in (SKILL / 'assets' / 'sfx').glob('*.mp3'):
                    shutil.copy2(sfx, p / 'assets' / 'audio' / sfx.name)
            elif f.is_dir() and not f.name.startswith('.'):   # mis. fonts/ -> ikut disalin apa adanya
                shutil.copytree(f, p / f.name, dirs_exist_ok=True)
    if not (p / 'naskah.md').exists():
        (p / 'naskah.md').write_text('# Naskah\n\n| # | Adegan (yang terlihat) | Kalimat VO | Durasi |\n|---|---|---|---|\n| 1 |  |  |  |\n',
                                     encoding='utf-8')
    rakit(p)
    print(f'proyek dibuat: {p}\n  scene.html dari {src.relative_to(SKILL)} · rasio {a.rasio}\n  buka index.html di browser untuk melihat.')


def rakit(p):
    if not (p / 'scene.html').exists():
        if (p / 'index.html').exists():
            return p / 'index.html'          # proyek tanpa scene.html (mis. Paket Template): pakai index.html apa adanya
        sys.exit(f'Tidak ada scene.html atau index.html di {p}')
    src = (p / 'scene.html').read_text(encoding='utf-8')
    for tanda in ['<!--@HEAD-->', '<!--@BODY-->', '<!--@SCRIPT-->']:
        if tanda not in src:
            sys.exit(f'scene.html tidak punya penanda {tanda}.')
    m = re.search(r'<!--@TITLE (.*?)-->', src)
    judul = m.group(1) if m else p.name
    m = re.search(r'<!--@RASIO\s*([0-9]+:[0-9]+)\s*-->', src)
    rasio = m.group(1) if m else '9:16'
    if rasio not in RASIO:
        sys.exit(f'Rasio {rasio} tidak dikenal. Pilihan: {", ".join(RASIO)}')
    w, h = RASIO[rasio]
    # potong di kemunculan PERTAMA tiap penanda, berurutan (penanda yang tertulis di dalam komentar kemudian tidak memotong)
    i_h = src.index('<!--@HEAD-->'); i_b = src.index('<!--@BODY-->', i_h); i_s = src.index('<!--@SCRIPT-->', i_b)
    head = src[i_h + len('<!--@HEAD-->'):i_b].strip()
    body = src[i_b + len('<!--@BODY-->'):i_s].strip()
    script = src[i_s + len('<!--@SCRIPT-->'):].strip()
    core = (MESIN / 'core.html').read_text(encoding='utf-8')
    out = (core.replace('{{TITLE}}', judul).replace('{{RASIO}}', rasio).replace('{{W}}', str(w)).replace('{{H}}', str(h))
           .replace('{{HEAD}}', head).replace('{{BODY}}', body).replace('{{SCRIPT}}', script))
    (p / 'index.html').write_text(out, encoding='utf-8')
    if (MESIN / 'gsap.min.js').exists():          # cadangan lokal bila CDN tidak terjangkau (offline / jaringan dibatasi)
        shutil.copy2(MESIN / 'gsap.min.js', p / 'gsap.min.js')
    return p / 'index.html'


def cmd_rakit(a):
    p = proyek_dari(a.proyek)
    print('dirakit ->', rakit(p))


# ---------------------------------------------------------------- potret & lembar cek
def cmd_potret(a):
    p = proyek_dari(a.proyek)
    html = rakit(p)
    hal = Halaman(html, a.q)
    try:
        dur = float(hal.info['d'])
        if a.t:
            ts = [float(x) for x in a.t.split(',') if x.strip()]
        else:
            n = max(2, a.n)
            ts = sorted(set([0.3, 1.5] + [round(dur * (i + .5) / n, 2) for i in range(n)]))
        ts = [min(max(0, t), dur - .01) for t in ts]
        out = p / '.potret'
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir()
        files = []
        for i, t in enumerate(ts):
            hal.ke(t)
            f = out / f'{i:02d}.jpg'   # urutan = daftar "detik" yang dicetak di bawah
            f.write_bytes(hal.foto())
            files.append(f)
        errs = hal.errors()
        cues = json.loads(hal.js('JSON.stringify(window.__cues||[])') or '[]')
    finally:
        hal.tutup()
    ff = cari_ffmpeg(wajib=False)
    lembar = p / 'lembar.jpg'
    if ff:
        kol = 4 if hal.H > hal.W else 3
        bar = -(-len(files) // kol)
        lw = 270 if hal.H > hal.W else 480
        lembar.unlink(missing_ok=True)
        subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', '1', '-i', str(out / '%02d.jpg'),
                        '-vf', f'scale={lw}:-2,tile={kol}x{bar}:padding=6:color=0x222222', '-frames:v', '1', str(lembar)], check=False)
    print(f'durasi {dur:.2f} dtk · {hal.W}×{hal.H} · {len(files)} potret di {out}')
    print('detik:', ', '.join(f'{t:g}' for t in ts))
    if lembar.exists():
        print('lembar cek ->', lembar)
    if cues:
        print('cue (kata VO -> detik):', ' · '.join(f"{c['k']}#{c['n']}={c['t']:.2f}" if c['t'] is not None else f"{c['k']}#{c['n']}=HILANG" for c in cues))
        sh = sorted(c['t'] for c in cues if c.get('shot') and c['t'] is not None)
        pendek = [round(b - a_, 2) for a_, b in zip(sh, sh[1:]) if 0 < b - a_ < 1.2]
        if pendek:
            print('  ! jarak shot < 1,2 dtk (terasa glitch):', pendek)
    print('error halaman:', 'tidak ada' if not errs else '\n  ' + '\n  '.join(errs))
    if errs:
        sys.exit(1)


# ---------------------------------------------------------------- waktu kata (subtitle)
def durasi_audio(ff, path):
    r = subprocess.run([ff, '-i', str(path), '-f', 'null', '-'], capture_output=True, text=True)
    m = re.findall(r'time=(\d+):(\d+):([\d.]+)', r.stderr)
    if not m:
        return 0.0
    h, mi, s = m[-1]
    return int(h) * 3600 + int(mi) * 60 + float(s)


def bagian_bicara(ff, path, total):
    """Rentang [mulai, akhir] berisi suara (membuang hening di awal/akhir) + daftar jeda di tengah."""
    r = subprocess.run([ff, '-i', str(path), '-af', 'silencedetect=n=-38dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True)
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    hening = list(zip(st, en + [total] * (len(st) - len(en))))
    mulai, akhir = 0.0, total
    tengah = []
    for a, b in hening:
        if a <= 0.05:
            mulai = b
        elif b >= total - 0.05:
            akhir = a
        else:
            tengah.append((a, b))
    return mulai, akhir, tengah


def bobot(w):
    inti = re.sub(r'[^\wÀ-ÿ]', '', w)
    suku = max(1, len(re.findall(r'[aiueoAIUEO]+', inti)))
    if re.search(r'\d', inti):
        suku = max(suku, len(inti) * 1.6)
    return suku + (0.6 if re.search(r'[.,!?;:…]$', w) else 0)


def cmd_kata(a):
    p = proyek_dari(a.proyek)
    ff = cari_ffmpeg()
    html = rakit(p)
    hal = Halaman(html)
    try:
        plan = hal.info.get('a') or {}
    finally:
        hal.tutup()
    vo = plan.get('vo') or []
    if not vo:
        sys.exit('AUDIO_PLAN.vo kosong. Isi SCENE.audio.vo dengan {src, at, teks} dulu.')
    semua = []
    for v in vo:
        teks = (v.get('teks') or '').strip()
        if not teks:
            print(f'  ! {v["src"]} tidak punya "teks", dilewati (subtitle butuh teks VO).')
            continue
        f = p / v['src']
        tot = durasi_audio(ff, f)
        mulai, akhir, jeda = bagian_bicara(ff, f, tot)
        kata = teks.split()
        at = float(v.get('at', 0))
        # segmen bicara (dipisah jeda di tengah klip)
        segmen, cur = [], mulai
        for a0, b0 in jeda:
            segmen.append((cur, a0)); cur = b0
        segmen.append((cur, akhir))
        bt = [bobot(w) for w in kata]
        tot_b = sum(bt)
        # tiap jeda dipasangkan ke batas kata terdekat (utamakan setelah tanda baca)
        kum = [sum(bt[:i + 1]) / tot_b for i in range(len(kata))]
        bicara = sum(b - a for a, b in segmen)
        batas, pakai, f = [], -1, 0.0
        for a0, b0 in segmen[:-1]:
            f += (b0 - a0) / bicara
            calon = [i for i in range(pakai + 1, len(kata) - 1)]
            if not calon:
                break
            skor = lambda i: abs(kum[i] - f) - (0.08 if re.search(r'[.,!?;:…]$', kata[i]) else 0)
            i = min(calon, key=skor)
            batas.append(i); pakai = i
        grup, mulai_i = [], 0
        for i in batas:
            grup.append(list(range(mulai_i, i + 1))); mulai_i = i + 1
        grup.append(list(range(mulai_i, len(kata))))
        if len(grup) < len(segmen):        # kata lebih sedikit dari segmen: gabung segmen sisa ke yang terakhir
            segmen = segmen[:len(grup) - 1] + [(segmen[len(grup) - 1][0], segmen[-1][1])]
        for g, (a0, b0) in zip(grup, segmen):
            jb = sum(bt[i] for i in g) or 1
            acc = 0.0
            for i in g:
                t0 = a0 + acc / jb * (b0 - a0)
                acc += bt[i]
                t1 = a0 + acc / jb * (b0 - a0)
                k = {'w': kata[i], 't0': round(at + t0, 3), 't1': round(at + t1 - 0.001, 3)}
                if v.get('pembicara'):       # Mode Dialog: tandai pembicara (subtitle berwarna & tokoh bergerak saat bicara)
                    k['p'] = v['pembicara']
                semua.append(k)
    semua.sort(key=lambda k: k['t0'])
    (p / 'kata.js').write_text('/* dibuat mf.py kata: perkiraan waktu kata VO (±0,15 dtk). Boleh dikoreksi manual. */\nwindow.KATA=' +
                               json.dumps(semua, ensure_ascii=False) + ';\n', encoding='utf-8')
    print(f'{len(semua)} kata -> {p / "kata.js"}  (perkiraan dari durasi & jeda suara; cek dengan potret di detik kata kunci)')
    kal, cur = [], []
    for k in semua:
        cur.append(k)
        if re.search(r'[.!?…]$', k['w']):
            kal.append(cur); cur = []
    if cur:
        kal.append(cur)
    print('\nPeta waktu kalimat (pakai untuk mengatur WAKTU palet, SHOT kamera, dan SFX di scene.html):')
    for g in kal:
        print(f'  {g[0]["t0"]:6.2f} - {g[-1]["t1"]:6.2f}  {" ".join(x["w"] for x in g)[:70]}')
    akhir = semua[-1]['t1'] if semua else 0
    print(f'\nVO selesai di {akhir:.2f} dtk. Atur `dur` di SCENE ke ±{akhir + 1.5:.1f} (beri napas penutup 1-2 dtk).')


# ---------------------------------------------------------------- render MP4
def ukur_lufs(ff, path):
    """Loudness terintegrasi (LUFS) & true peak (dBTP) sebuah berkas audio."""
    r = subprocess.run([ff, '-hide_banner', '-i', str(path), '-af', 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    j = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    return j


def ratakan_vo(ff, src, tmp, db=0.0, target=-20.0):
    """Ratakan satu klip VO: kompresor ringan seketika (bisikan & kalimat keras dalam satu klip jadi setara;
    JANGAN dynaudnorm: penguatannya naik pelan dari awal klip sehingga kata pertama, mis. "Dimas...", tenggelam), lalu gain
    ke `target` LUFS + `db` (penguat khusus per klip, mis. +4 untuk bisikan). Hasil: WAV sementara."""
    lev = tmp / (src.stem + '.lev.wav')
    subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(src), '-af',
                    'aresample=44100,aformat=channel_layouts=stereo,acompressor=threshold=0.06:ratio=3:attack=4:release=180:knee=4:makeup=2',
                    '-c:a', 'pcm_s16le', str(lev)], check=True)
    L = float(ukur_lufs(ff, lev)['input_i'])
    gain = (target - L) + db if L > -70 else db
    return lev, 10 ** (gain / 20), L


def campur_audio(p, plan, dur, out_m4a, ff, lufs=-14.0, tp=-1.5):
    """Campur VO + SFX + musik + ambient jadi satu M4A, siap speaker HP.
    1. Tiap klip VO diratakan (kompresor ringan + gain ke -20 LUFS) lalu diberi `db` per klip (SCENE.audio.vo[i].db),
       bus VO diberi kompresor ringan → narator, dialog, bisikan, teriakan terdengar setara.
    2. Musik & ambient (hujan, angin, jangkrik) menunduk TEPAT di setiap klip VO (amplop dari waktu klip):
       bawaan -11 dB (`plan.duckDb`), per klip bisa lebih dalam (`duckDb` di klip VO, mis. -12 untuk bisikan).
       Loop bisa dikecualikan dengan `duck: false`. SFX tidak ditekan.
    3. Master: loudnorm dua lintasan (linear) ke `lufs` dengan true peak ≤ `tp` dBTP, diverifikasi setelah AAC."""
    inputs, filters = [], []
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='campur-'))

    def add(path, at, vol, extra='', loop=False):
        path = pathlib.Path(path)
        if not path.exists():
            print(f'   ! audio tidak ada, dilewati: {path.name}')
            return None
        k = len(filters)
        if loop:
            inputs.extend(['-stream_loop', '-1'])
        inputs.extend(['-i', str(path)])
        ms = int(round(max(0.0, float(at)) * 1000))
        filters.append(f'[{k}:a]aresample=44100,aformat=channel_layouts=stereo{extra},volume={vol:.5f},adelay={ms}|{ms}[a{k}]')
        return f'[a{k}]'

    vo, jendela = [], []                                   # jendela = [(mulai, akhir, faktor_duck)]
    duck_db = float(plan.get('duckDb', -11))
    for v in plan.get('vo') or []:
        at = float(v.get('at', 0))
        f = p / v['src']
        if at >= dur or not f.exists():
            continue
        lev, g, L = ratakan_vo(ff, f, tmp, float(v.get('db', 0)))
        g *= float(v.get('vol', 1))
        print(f'   VO {f.name:28s} {L:6.1f} LUFS → gain {20 * math.log10(g):+5.1f} dB' + (f'  (khusus {float(v["db"]):+g} dB)' if v.get('db') else ''))
        vo.append(add(lev, at, g))
        jendela.append((at, at + durasi_audio(ff, lev), 10 ** (float(v.get('duckDb', duck_db)) / 20)))
    vo = [x for x in vo if x]
    sfx = [add(p / x['src'], x.get('at', 0), x.get('vol', .5)) for x in plan.get('sfx') or [] if float(x.get('at', 0)) < dur]
    sfx = [x for x in sfx if x]

    # amplop ducking halus: turun 0,15 dtk sebelum klip, naik lagi 0,45 dtk sesudahnya
    if jendela:
        bag = []
        for a, b, fk in jendela:
            s = f'min(max((t-{a - .15:.3f})/0.15,0),1)*min(max(({b + .45:.3f}-t)/0.45,0),1)'
            bag.append(f'(1-{1 - fk:.4f}*{s})')
        amplop = ',volume=eval=frame:volume=\'' + 'min(' * (len(bag) - 1) + bag[0] + ''.join(f',{x})' for x in bag[1:]) + '\''
    else:
        amplop = ''
    m = plan.get('music')
    musik = add(p / m['src'], m.get('at', 0), m.get('vol', .15),
                f',atrim=0:{dur:.2f},afade=t=out:st={max(0, dur - 2):.2f}:d=1.8' + (amplop if m.get('duck', True) else ''), loop=True) if m else None
    ambient = []
    for lp in plan.get('loops') or []:
        a0, b0 = float(lp.get('a', lp.get('from', 0))), min(float(lp.get('b', lp.get('to', dur))), dur)
        if b0 > a0:
            ambient.append(add(p / lp['src'], 0, lp.get('vol', .12),
                               f',atrim=0:{b0 - a0:.2f},asetpts=N/SR/TB,afade=t=in:d=0.5,afade=t=out:st={max(0, b0 - a0 - .7):.2f}:d=0.7,'
                               f'adelay={int(a0 * 1000)}|{int(a0 * 1000)},apad=whole_dur={dur:.2f}' + (amplop if lp.get('duck', True) else ''), loop=True))
    ambient = [x for x in ambient if x]
    if not (vo or sfx or musik or ambient):
        return False
    rantai, akhir = [], []
    if vo:
        rantai.append(''.join(vo) + (f'amix=inputs={len(vo)}:normalize=0:dropout_transition=0,' if len(vo) > 1 else '')
                      + 'acompressor=threshold=0.1:ratio=2.5:attack=8:release=160:makeup=1.4[vobus]')
        akhir.append('[vobus]')
    akhir += sfx + ([musik] if musik else []) + ambient
    tutup = f'apad=whole_dur={dur:.2f},atrim=0:{dur:.2f}[mix]'
    rantai.append((f'{akhir[0]}{tutup}' if len(akhir) == 1 else ''.join(akhir) + f'amix=inputs={len(akhir)}:normalize=0:dropout_transition=0,{tutup}'))
    fc = ';'.join(filters + rantai)
    raw = tmp / 'mix.wav'
    subprocess.run([ff, '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc, '-map', '[mix]', '-c:a', 'pcm_s24le', str(raw)], check=True)
    # master: penguatan linear ke target + limiter true-peak, diukur ulang setelah AAC sampai pas (±0,3 LU, TP ≤ tp)
    j = ukur_lufs(ff, raw); gain, batas = lufs - float(j['input_i']), tp - .6
    for _ in range(5):
        subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(raw), '-af',
                        f'volume={gain:.2f}dB,aresample=176400,alimiter=limit={10 ** (batas / 20):.4f}:attack=1.5:release=80:level=false,aresample=44100',
                        '-c:a', 'aac', '-b:a', '192k', str(out_m4a)], check=True)
        h = ukur_lufs(ff, out_m4a)
        I, T = float(h['input_i']), float(h['input_tp'])
        print(f'   master: {I:.1f} LUFS · true peak {T:.1f} dBTP (target {lufs:g} / ≤{tp:g})')
        if T <= tp and abs(I - lufs) <= .3:
            break
        gain += lufs - I
        if T > tp:
            batas -= T - tp + .1
    shutil.rmtree(tmp, ignore_errors=True)
    return True


KUALITAS = {   # nama: (crf, preset x264, kualitas JPEG antara, bitrate puncak Mbps per 1080p)
    'cepat':   (24, 'veryfast', 80, 8),
    'standar': (20, 'veryfast', 90, 12),
    'tinggi':  (17, 'medium', 95, 20),
}


def _enc_cmd(ff, fps, W, H, skala, kual, threads, out):
    crf, preset, _, mbps = KUALITAS[kual]
    ow, oh = int(W * skala) // 2 * 2, int(H * skala) // 2 * 2
    puncak = max(2, round(mbps * (ow * oh) / (1920 * 1080)))
    vf = f'scale={ow}:{oh}:flags=lanczos,' if (ow, oh) != (W, H) else ''
    vf += 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
    return [ff, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
            '-vf', vf, '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-maxrate', f'{puncak}M', '-bufsize', f'{puncak}M',
            '-g', str(fps * 2), '-threads', str(threads), '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
            '-movflags', '+faststart', str(out)]


def _jumlah_kerja(minta):
    if minta and minta > 0:
        return minta
    n = os.cpu_count() or 2
    return max(1, min(4, n // 2))


def render_frame_paralel(p, html, a, ff, dur, W, H):
    """Render semua frame jadi video tanpa suara. Dipecah per bagian (±8 dtk) yang dikerjakan paralel dan
    disimpan di .bagian/ — bila terputus, jalankan perintah yang sama lagi: bagian yang sudah jadi dilewati."""
    import concurrent.futures as cf, hashlib, threading
    fps, kual, skala = a.fps, a.kualitas, a.skala
    n = int(round(dur * fps))
    per = max(fps, int(round(a.bagian_dtk * fps)))
    bagian = [(i, k, min(n, k + per)) for i, k in enumerate(range(0, n, per))]
    kerja = min(_jumlah_kerja(a.kerja), len(bagian))
    sig = hashlib.sha1((pathlib.Path(html).read_text(encoding='utf-8', errors='ignore') + f'|{fps}|{kual}|{skala}|{a.q}|{dur:.3f}|{W}x{H}').encode()).hexdigest()[:16]
    for f in (p / 'kata.js', ):                       # perubahan sinkron kata juga membatalkan bagian lama
        if f.exists():
            sig += hashlib.sha1(f.read_bytes()).hexdigest()[:6]
    dir_b = p / '.bagian'
    if (dir_b / 'sig').exists() and (dir_b / 'sig').read_text() != sig:
        shutil.rmtree(dir_b, ignore_errors=True)
    dir_b.mkdir(exist_ok=True)
    (dir_b / 'sig').write_text(sig)
    jq = KUALITAS[kual][2]
    sisa = [b for b in bagian if not (dir_b / f'b{b[0]:04d}.ok').exists()]
    print(f'[1/3] render {n} frame · {W}×{H}' + (f' (skala {skala:g})' if skala != 1 else '') + f' · {fps} fps · {dur:.1f} dtk · '
          f'{len(bagian)} bagian ({len(bagian) - len(sisa)} sudah jadi) · {kerja} pekerja · kualitas {kual}')
    if sisa:
        antri, kunci, selesai, t0 = list(sisa), threading.Lock(), [0], time.time()
        frame_sisa = sum(b[2] - b[1] for b in sisa)
        errs_all = []
        threads_ff = max(1, (os.cpu_count() or 2) // kerja)

        def pekerja(k):
            hal = Halaman(html, a.q, port=PORT + k, skala=skala)
            try:
                while True:
                    with kunci:
                        if not antri:
                            return
                        i, f0, f1 = antri.pop(0)
                    out = dir_b / f'b{i:04d}.mp4'
                    enc = subprocess.Popen(_enc_cmd(ff, fps, W, H, skala, kual, threads_ff, out), stdin=subprocess.PIPE)
                    for fr in range(f0, f1):
                        hal.ke(fr / fps)
                        enc.stdin.write(hal.foto(jq))
                    enc.stdin.close()
                    if enc.wait() != 0:
                        raise RuntimeError(f'ffmpeg gagal pada bagian {i}')
                    (dir_b / f'b{i:04d}.ok').write_text('1')
                    with kunci:
                        selesai[0] += f1 - f0
                        el = time.time() - t0
                        print(f'   bagian {i + 1}/{len(bagian)} jadi · {selesai[0]}/{frame_sisa} frame · '
                              f'{selesai[0] / el:.1f} fps · sisa ± {el / selesai[0] * (frame_sisa - selesai[0]):.0f} dtk', flush=True)
                errs_all.extend(hal.errors())
            finally:
                hal.tutup()
        with cf.ThreadPoolExecutor(kerja) as ex:
            for fut in [ex.submit(pekerja, k) for k in range(kerja)]:
                fut.result()
        if errs_all:
            print('   ! error halaman selama render:', '; '.join(sorted(set(errs_all))[:5]))
    daftar = dir_b / 'daftar.txt'
    daftar.write_text(''.join(f"file '{(dir_b / f'b{i:04d}.mp4').as_posix()}'\n" for i, _, _ in bagian), encoding='utf-8')
    sunyi = p / '.video-sunyi.mp4'
    subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(daftar), '-c', 'copy',
                    '-movflags', '+faststart', str(sunyi)], check=True)
    return sunyi


def cmd_render(a):
    p = proyek_dari(a.proyek)
    ff = cari_ffmpeg()
    html = rakit(p)
    nama = a.out or (p.name + ('-cek' if a.sampai else '') + '.mp4')
    out = pathlib.Path(nama) if os.path.isabs(nama) else p / nama
    mix = p / '.mix.m4a'
    hal = Halaman(html, a.q)
    try:
        dur = float(hal.info['d'])
        W, H = hal.W, hal.H
        plan = hal.info.get('a')
    finally:
        hal.tutup()
    if a.sampai:
        dur = min(dur, a.sampai)
    sunyi = render_frame_paralel(p, html, a, ff, dur, W, H)
    print('[2/3] campur audio')
    ada = bool(plan) and not a.tanpa_audio and campur_audio(p, plan, dur, mix, ff, a.lufs)
    if not ada:
        print('   (tanpa audio)')
    print('[3/3] gabung')
    if ada:
        subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(sunyi), '-i', str(mix), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'copy', '-shortest', '-movflags', '+faststart', str(out)], check=True)
        mix.unlink()
        sunyi.unlink()
    else:
        shutil.move(str(sunyi), str(out))
    if not a.simpan_bagian:
        shutil.rmtree(p / '.bagian', ignore_errors=True)
    mb = out.stat().st_size / 1e6
    print(f'selesai -> {out} · {dur:.1f} dtk · {mb:.1f} MB')
    kil, rapat = periksa_kedip(ff, out, a.fps)
    if kil or rapat:
        print('   ! KEDIP: kilatan ≤2 frame di', ', '.join(f'{t:g}s' for t in kil[:12]) or '-', '· >3 kilatan/detik di detik', ', '.join(map(str, rapat)) or '-')
        print('     perbaiki sebelum unggah (lihat references/pelajaran.md bagian Render).')
    else:
        print('   cek kedip: aman')


# ---------------------------------------------------------------- gabung bab -> video panjang
def _dur_file(path):
    fp = shutil.which('ffprobe')
    if not fp:
        sys.exit('ffprobe tidak ditemukan (ikut paket ffmpeg).')
    r = subprocess.run([fp, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def _stempel(sec):
    sec = int(round(sec))
    return f'{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}' if sec >= 3600 else f'{sec // 60}:{sec % 60:02d}'


def cmd_gabung(a):
    """Sambung beberapa MP4 bab (hasil `render` tiap proyek) jadi satu video panjang + daftar chapter YouTube."""
    ff = cari_ffmpeg()
    files = [pathlib.Path(x).expanduser().resolve() for x in a.bab]
    for f in files:
        if not f.exists():
            sys.exit(f'File bab tidak ada: {f}')
    judul = [t.strip() for t in a.judul.split('|')] if a.judul else []
    out = pathlib.Path(a.out).expanduser().resolve()
    lst = out.with_suffix('.daftar.txt')
    lst.write_text(''.join("file '" + str(f).replace("'", "'\\''") + "'\n" for f in files), encoding='utf-8')
    try:
        r = subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy',
                            '-movflags', '+faststart', str(out)])
        if r.returncode != 0:                       # parameter bab beda -> encode ulang agar seragam
            print('   (parameter bab berbeda, encode ulang)')
            ins = sum([['-i', str(f)] for f in files], [])
            n = len(files)
            fc = ''.join(f'[{i}:v][{i}:a]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
            subprocess.run([ff, '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                            '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', str(out)], check=True)
    finally:
        lst.unlink(missing_ok=True)
    t, baris = 0.0, []
    for i, f in enumerate(files):
        baris.append(f'{_stempel(t)} {judul[i] if i < len(judul) else f.stem}')
        t += _dur_file(f)
    chap = out.with_suffix('.chapter.txt')
    chap.write_text('\n'.join(baris) + '\n', encoding='utf-8')
    print(f'selesai -> {out} · total {_stempel(t)}')
    print('chapter YouTube (tempel ke deskripsi; baris pertama harus 0:00, minimal 3 chapter):')
    print('\n'.join('  ' + b for b in baris))


# ---------------------------------------------------------------- cadangan / riwayat / pulihkan
SIMPAN = ['scene.html', 'naskah.md', 'kata.js', 'gaya.md']


def _versi(p):
    r = p / '.riwayat'
    return sorted([d for d in r.iterdir() if d.is_dir()]) if r.exists() else []


def cmd_cadangan(a):
    p = proyek_dari(a.proyek)
    vs = _versi(p)
    nomor = (int(vs[-1].name.split('_')[0]) + 1) if vs else 1
    d = p / '.riwayat' / f'{nomor:03d}_{datetime.datetime.now():%Y%m%d-%H%M%S}'
    d.mkdir(parents=True)
    for f in SIMPAN:
        if (p / f).exists():
            shutil.copy2(p / f, d / f)
    if (p / 'assets' / 'audio').exists():   # audio kecil ikut disimpan (ganti suara = bisa dibatalkan)
        shutil.copytree(p / 'assets' / 'audio', d / 'audio')
    (d / 'catatan.txt').write_text(a.catatan or '', encoding='utf-8')
    print(f'versi {nomor} disimpan · {a.catatan or "(tanpa catatan)"}')


def cmd_riwayat(a):
    p = proyek_dari(a.proyek)
    vs = _versi(p)
    if not vs:
        print('belum ada versi tersimpan.')
    for d in vs:
        no, wkt = d.name.split('_', 1)
        cat = (d / 'catatan.txt').read_text(encoding='utf-8') if (d / 'catatan.txt').exists() else ''
        print(f'{int(no):>3}  {wkt}  {cat}')


def cmd_pulihkan(a):
    p = proyek_dari(a.proyek)
    vs = _versi(p)
    if not vs:
        sys.exit('belum ada versi tersimpan.')
    if a.nomor:
        pilih = next((d for d in vs if int(d.name.split('_')[0]) == a.nomor), None)
        if not pilih:
            sys.exit(f'versi {a.nomor} tidak ada.')
    else:
        pilih = vs[-2] if len(vs) >= 2 else vs[-1]
    cmd_cadangan(argparse.Namespace(proyek=str(p), catatan=f'otomatis sebelum pulihkan ke versi {int(pilih.name.split("_")[0])}'))
    for f in SIMPAN:
        if (pilih / f).exists():
            shutil.copy2(pilih / f, p / f)
    if (pilih / 'audio').exists():
        shutil.rmtree(p / 'assets' / 'audio', ignore_errors=True)
        shutil.copytree(pilih / 'audio', p / 'assets' / 'audio')
    rakit(p)
    print(f'dipulihkan ke versi {int(pilih.name.split("_")[0])}.')



# ---------------------------------------------------------------- gambar (aset bitmap dari generator gambar)
def cmd_gambar(a):
    """Masukkan gambar ke assets/gambar/ proyek: perkecil, opsional hapus latar hijau (#00FF00) jadi transparan."""
    p = proyek_dari(a.proyek)
    ff = cari_ffmpeg()
    tuju = p / 'assets' / 'gambar'
    tuju.mkdir(parents=True, exist_ok=True)
    if a.nama and len(a.berkas) > 1:
        sys.exit('--nama hanya untuk satu berkas.')
    for b in a.berkas:
        src = pathlib.Path(b).expanduser()
        if not src.exists():
            sys.exit(f'tidak ada: {src}')
        nama = re.sub(r'[^a-z0-9-]+', '-', (a.nama or src.stem).lower()).strip('-')
        transparan = a.hijau or src.suffix.lower() == '.png'
        out = tuju / (nama + ('.png' if transparan else '.jpg'))
        vf = [f"scale='if(gt(ih,{a.maks}),-2,iw)':'if(gt(ih,{a.maks}),{a.maks},ih)':flags=lanczos"]
        if a.hijau:                       # warna latar diambil dari sudut kiri-atas (generator jarang memberi #00FF00 murni)
            r = subprocess.run([ff, '-loglevel', 'error', '-i', str(src), '-vf', 'crop=16:16:4:4,scale=1:1', '-frames:v', '1',
                                '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout[:3]
            warna = '0x%02X%02X%02X' % tuple(r) if len(r) == 3 else '0x00FF00'
            hijau = len(r) == 3 and r[1] > r[0] + 40 and r[1] > r[2] + 40
            vf = [f'colorkey={warna}:{a.toleransi}:0.08'] + (['despill=type=green'] if hijau else []) + vf + ['format=rgba']
            print(f'  warna latar terdeteksi {warna}')
        cmd = [ff, '-y', '-loglevel', 'error', '-i', str(src), '-vf', ','.join(vf), '-frames:v', '1']
        if not transparan:
            cmd += ['-q:v', '2']
        subprocess.run(cmd + [str(out)], check=True)
        print(f'  {src.name} -> {out.relative_to(p)}' + ('  (latar hijau dihapus)' if a.hijau else ''))
    print("Pakai di scene.html: SCENE.gambar = {nama: 'assets/gambar/<berkas>'} lalu latarLayar()/lukisGambar().")

# ---------------------------------------------------------------- main
# ---------------------------------------------------------------- cek kedip (kilatan 1 frame & kedip terlalu cepat)
def kecerahan_frame(ff, video):
    """Rata-rata kecerahan (0..1) tiap frame, dari video yang diperkecil ke 32x18 abu-abu."""
    pr = subprocess.run([ff, '-v', 'error', '-i', str(video), '-vf', 'scale=32:18,format=gray', '-f', 'rawvideo', '-'],
                        capture_output=True, check=True)
    n = 32 * 18
    d = pr.stdout
    return [sum(d[i:i + n]) / (n * 255.0) for i in range(0, len(d) - n + 1, n)]


def periksa_kedip(ff, video, fps=30, ambang=0.2):
    """Kembalikan (kilatan, rapat). kilatan = frame yang melonjak terang lalu langsung turun dalam ≤2 frame
    (kilat 1 frame: tidak nyaman di mata). rapat = detik yang memuat >3 kilatan besar
    (batas aman kedip WCAG/Harding: maksimal 3 kilatan per detik)."""
    L = kecerahan_frame(ff, video)
    kil = []
    for i in range(1, len(L) - 1):
        for w in (1, 2):                       # lonjakan selebar 1 atau 2 frame
            if i + w >= len(L):
                continue
            puncak = min(L[i:i + w])
            if puncak - L[i - 1] > ambang and puncak - L[i + w] > ambang:
                kil.append(i)
                break
    naik = [i for i in range(1, len(L)) if L[i] - L[i - 1] > ambang]
    rapat = sorted({i // fps for i in naik if sum(1 for j in naik if i <= j < i + fps) > 3})
    return [round(i / fps, 2) for i in kil], rapat


def cmd_kedip(a):
    ff = cari_ffmpeg()
    target = pathlib.Path(a.target)
    if target.is_dir():
        c = sorted(list(target.glob('*.mp4')) + list((target / 'final').glob('*.mp4')), key=lambda f: f.stat().st_mtime)
        if not c:
            sys.exit('tidak ada MP4 di ' + str(target))
        target = c[-1]
    kil, rapat = periksa_kedip(ff, target, a.fps, a.ambang)
    print(f'cek kedip: {target.name}')
    print('  kilatan ≤2 frame :', 'tidak ada' if not kil else ', '.join(f'{t:g}s' for t in kil))
    print('  >3 kilatan/detik :', 'tidak ada' if not rapat else ', '.join(f'detik {t}' for t in rapat))
    if kil or rapat:
        print('  perbaiki: petir naik cepat (2-3 frame) lalu turun pelan (8-15 frame); beri jarak ≥0,4 dtk antar kilat.')
        sys.exit(1)


# ---------------------------------------------------------------- SRT dari kata.js (untuk unggah subtitle YouTube)
def baca_kata(p):
    f = p / 'kata.js'
    if not f.exists():
        sys.exit('kata.js belum ada. Jalankan `mf.py kata <proyek>` dulu.')
    t = f.read_text(encoding='utf-8')
    return json.loads(t[t.index('['):t.rindex(']') + 1])


def _waktu_srt(x):
    ms = int(round(x * 1000))
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def cmd_srt(a):
    p = proyek_dari(a.proyek)
    kata = sorted(baca_kata(p), key=lambda k: k['t0'])
    baris, cur = [], []
    for k in kata:
        if cur:
            prev = cur[-1]
            putus = (len(cur) >= a.maks or (k.get('p') or '') != (prev.get('p') or '') or re.search(r'[.!?…]["”]?$', prev['w'])
                     or (re.search(r'[,;:]$', prev['w']) and len(cur) >= 3) or k['t0'] - prev['t1'] > .45 or k['t1'] - cur[0]['t0'] > a.dtk)
            if putus:
                baris.append(cur)
                cur = []
        cur.append(k)
    if cur:
        baris.append(cur)
    out_dir = p / 'final'
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f'{p.name}.srt'
    teks = []
    for n, b in enumerate(baris, 1):
        t0, t1 = b[0]['t0'], b[-1]['t1'] + .15
        if n < len(baris):
            t1 = min(t1, baris[n][0]['t0'] - .02)
        isi = ' '.join(k['w'] for k in b).replace('“', '"').replace('”', '"')
        if a.label and b[0].get('p'):
            isi = f"[{b[0]['p']}] " + isi
        teks.append(f'{n}\n{_waktu_srt(t0)} --> {_waktu_srt(max(t1, t0 + .4))}\n{isi}\n')
    out.write_text('\n'.join(teks), encoding='utf-8')
    print(f'srt -> {out} · {len(baris)} baris · {kata[-1]["t1"]:.1f} dtk')


def main():
    ap = argparse.ArgumentParser(description='Motion Format · alat kerja proyek video')
    sp = ap.add_subparsers(dest='cmd', required=True)
    b = sp.add_parser('baru'); b.add_argument('proyek'); b.add_argument('--rasio', default='9:16', choices=list(RASIO))
    b.add_argument('--dasar', default='horor-2d'); b.add_argument('--judul', default=''); b.set_defaults(f=cmd_baru)
    r = sp.add_parser('rakit'); r.add_argument('proyek'); r.set_defaults(f=cmd_rakit)
    po = sp.add_parser('potret'); po.add_argument('proyek'); po.add_argument('--t', default=''); po.add_argument('--n', type=int, default=9)
    po.add_argument('--q', default='', help='tambahan alamat, mis. v=noir')
    po.set_defaults(f=cmd_potret)
    k = sp.add_parser('kata'); k.add_argument('proyek'); k.set_defaults(f=cmd_kata)
    re_ = sp.add_parser('render'); re_.add_argument('proyek'); re_.add_argument('--fps', type=int, default=30)
    re_.add_argument('--sampai', type=float, default=0); re_.add_argument('--out', default=''); re_.add_argument('--tanpa-audio', action='store_true'); re_.add_argument('--q', default='')
    re_.add_argument('--kualitas', choices=list(KUALITAS), default='standar', help='cepat = draf, standar = unggah YouTube, tinggi = arsip')
    re_.add_argument('--kerja', type=int, default=0, help='jumlah Chrome paralel (0 = otomatis dari jumlah inti CPU)')
    re_.add_argument('--skala', type=float, default=1.0, help='0.5 = draf setengah ukuran, jauh lebih cepat')
    re_.add_argument('--lufs', type=float, default=-14.0, help='target loudness (YouTube: -14)')
    re_.add_argument('--bagian-dtk', type=float, default=8.0, help='panjang tiap bagian render (detik)')
    re_.add_argument('--simpan-bagian', action='store_true', help='jangan hapus .bagian/ setelah selesai')
    re_.set_defaults(f=cmd_render)
    g = sp.add_parser('gabung'); g.add_argument('bab', nargs='+', help='MP4 tiap bab, urut'); g.add_argument('--out', required=True)
    g.add_argument('--judul', default='', help='judul tiap bab dipisah |, untuk chapter'); g.set_defaults(f=cmd_gabung)
    gm = sp.add_parser('gambar', help='masukkan gambar (hasil generator) ke assets/gambar/ proyek')
    gm.add_argument('proyek'); gm.add_argument('berkas', nargs='+'); gm.add_argument('--nama', default='')
    gm.add_argument('--hijau', action='store_true', help='hapus latar polos (warna diambil dari sudut gambar, biasanya hijau) jadi transparan')
    gm.add_argument('--toleransi', type=float, default=0.28); gm.add_argument('--maks', type=int, default=2400, help='tinggi maksimum px')
    gm.set_defaults(f=cmd_gambar)
    c = sp.add_parser('cadangan'); c.add_argument('proyek'); c.add_argument('catatan', nargs='?', default=''); c.set_defaults(f=cmd_cadangan)
    kd = sp.add_parser('kedip', help='cek kilatan 1-2 frame & >3 kilatan/detik pada MP4 (atau MP4 terbaru proyek)')
    kd.add_argument('target'); kd.add_argument('--fps', type=int, default=30); kd.add_argument('--ambang', type=float, default=0.2); kd.set_defaults(f=cmd_kedip)
    sr = sp.add_parser('srt', help='buat subtitle .srt dari kata.js -> final/<proyek>.srt')
    sr.add_argument('proyek'); sr.add_argument('--maks', type=int, default=8, help='kata maksimum per baris')
    sr.add_argument('--dtk', type=float, default=3.5, help='durasi maksimum per baris'); sr.add_argument('--label', action='store_true', help='awali dialog dengan [PEMBICARA]')
    sr.set_defaults(f=cmd_srt)
    rw = sp.add_parser('riwayat'); rw.add_argument('proyek'); rw.set_defaults(f=cmd_riwayat)
    pu = sp.add_parser('pulihkan'); pu.add_argument('proyek'); pu.add_argument('nomor', nargs='?', type=int, default=0); pu.set_defaults(f=cmd_pulihkan)
    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
