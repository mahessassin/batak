# Bangun ~/alih-aksara-batak/index.html dari halaman Jawa
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def batak(*teks, spasi=True, ragam='toba'):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s,ragam:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false', json.dumps(ragam))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SALAM, JUDUL, MAULIATE, UMPASA, INA, ANAK, BINDU, SUNGKUN, GAMBAR_A, RAGAM_A) = batak(
    'Horas', 'Surat Batak', 'Mauliate', 'Umpasa', 'Ina ni surat', 'Anak ni surat', 'Bindu', 'Sungkun-sungkun', 'Gambar', 'Ragam')
C_HORAS, C_TIP, C_INDUNG, C_INA, C_TONDONG = batak('horas', 'tip', 'indung', 'ina', 'tondong')
C_MBELIN = batak('mbelin', ragam='karo')[0]
C_SUSU = batak('susu', ragam='simalungun')[0]
KA = 'ᯅ'
RAGAM_PILIH = [('toba', 'Toba'), ('karo', 'Karo'), ('simalungun', 'Simalungun'), ('mandailing', 'Angkola-Mandailing'), ('pakpak', 'Pakpak')]

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke surat Batak (aksara Batak) secara langsung: Toba, Karo, Simalungun, Angkola-Mandailing, dan Pakpak, lengkap dengan pangolat dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Batak · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Batak Online: Latin ke Surat Batak (Toba, Karo, Simalungun, Mandailing, Pakpak)</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Batak: Latin ⇄ surat Batak lima ragam')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/batak')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/batak'")
s = s.replace('aksara-jawa.png', 'aksara-batak.png')
rep('content="#efe5d6" media', 'content="#efe7df" media')
rep('content="#1e1712" media', 'content="#181414" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Batak: tulisan {JUDUL} dan pustaha laklak"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansBatak-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke surat Batak (aksara Batak) dan sebaliknya untuk lima ragam: Toba, Karo, Simalungun, Angkola-Mandailing, dan Pakpak, dengan ina ni surat, anak ni surat, pangolat dan panongonan, tanda ng dan h, uraian tiap suku kata, editor gambar untuk meletakkan aksara di atas foto, serta umpasa dan ungkapan Batak. Tampilannya berwarna kulit kayu dan merah ulos, dengan pustaha laklak bersampul kayu berukir gorga yang bergoyang dan berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Batak';src:url('fonts/NotoSansBatak-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1BC0-1BFF}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Batak','Noto Sans Batak'")
s = s.replace('"Aksara Jawa"', '"Aksara Batak"')

# Palet kulit kayu (laklak) dan merah ulos
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#efe7df,#181414);--g1:light-dark(#c9a99a,#6e4f48);--g2:light-dark(#d8bfb2,#56403b);--g3:light-dark(#e4d3c8,#3f312d);--g4:light-dark(#ebe0d8,#2b2220);\n'
       ' --aksen:light-dark(#a3242c,#f0959a);\n'
       ' --lempeng-garis:light-dark(#2b1b14,#e8d6c8);--lempeng-isi:light-dark(#efe0c8,#2c241f);--kilau:light-dark(#ffffff,#f4e4d2);--bulan:light-dark(#f5ede6,#231c1b);--aksen-ink:light-dark(#ffffff,#1a0c0d);\n'
       ' --kayu:light-dark(#5a3524,#7a5040);--tali:light-dark(#b0262c,#e0636a);\n'
       ' --bg:light-dark(#faf6f2,#131010);--card:light-dark(#fffdfa,#1c1817);--ink:light-dark(#2b1d18,#f1e8e2);\n'
       ' --soft:light-dark(#776158,#b9a69c);--line:light-dark(#eadcd2,#3a2e2a);--hover:light-dark(#f5ece5,#29201d);\n'
       ' --aks:light-dark(#2b1d18,#f5ece6);')
for a, b in [('#3a2717', '#2b1d18'), ('%233a2717', '%232b1d18'), ('#8b5a2b', '#a3242c'), ('#e0b787', '#f0959a'),
             ('#6e4520', '#2b1b14'), ('#f8f1e6', '#f7eee6')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "laklak: ['#eedcc6', '#cfae8c']")
rep("sogan: ['#5a3518', '#26140a']", "ulos: ['#6a1a20', '#2a0a0c']")
s = s.replace("['#a3242c', 'soga']", "['#a3242c', 'merah ulos']").replace("['#2b1d18', 'cokelat sogan']", "['#2b1d18', 'tinta pustaha']")

# ---------------- Hero: pustaha laklak ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 80px}\n'
    '.lempeng-svg text{font-family:\'Aksara Batak\',\'Noto Sans Batak\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di lipatan pustaha: nama Allah, nama pembuat, salam, falsafah
BARIS = batak('Allah subhanahu wa taala', 'Mahesa Muhammad Elba', 'horas jala gabe', 'Dalihan Na Tolu', spasi=False)
LIPAT_Y = [150, 262, 374, 486]          # puncak tiap lipatan; tinggi lipatan 112
def lipatan(k, y):
    geser = 10 if k % 2 else -10        # lipatan berselang miring, seperti kertas akordeon
    isi = 'var(--lempeng-isi)' if k % 2 == 0 else 'var(--g3)'
    return (f'<path d="M{122+geser},{y} L{402+geser},{y} L{402-geser},{y+112} L{122-geser},{y+112} Z" fill="{isi}" stroke="var(--lempeng-garis)" stroke-width="2" stroke-linejoin="round"/>'
            f'<text x="262" y="{y+66}" text-anchor="middle" font-size="19">{BARIS[k]}</text>')
LIPAT = ''.join(lipatan(k, y) for k, y in enumerate(LIPAT_Y))
def gorga(y):
    # Ukiran gorga di sampul kayu: sulur berpilin (merah, putih, hitam) di antara pinggiran segitiga
    sulur = ''.join(
        f'<g transform="translate({152 + i*44} {y+30})">'
        f'<path d="M-14,0 C-14,-12 4,-14 8,-4 C11,4 2,9 -3,4 C-6,1 -3,-3 0,-2" fill="none" stroke="{"var(--tali)" if i % 2 == 0 else "var(--lempeng-isi)"}" stroke-width="3.2" stroke-linecap="round"/>'
        f'<path d="M14,0 C14,12 -4,14 -8,4" fill="none" stroke="{"var(--lempeng-isi)" if i % 2 == 0 else "var(--tali)"}" stroke-width="3.2" stroke-linecap="round"/></g>'
        for i in range(6))
    gigi = ''.join(f'<path d="M{122+i*16},{y+6} l8,8 l8,-8" />' for i in range(18)) + \
           ''.join(f'<path d="M{122+i*16},{y+54} l8,-8 l8,8" />' for i in range(18))
    return (f'<rect x="112" y="{y}" width="300" height="60" rx="8" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="3"/>'
            f'<g fill="none" stroke="var(--lempeng-isi)" stroke-width="1.6" opacity=".75">{gigi}</g>{sulur}')
PUSTAHA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
      <clipPath id="lipat-klip"><rect x="100" y="150" width="324" height="448"/></clipPath>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,560 C360,546 410,574 470,560 S560,548 600,558"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Pustaha laklak: buku kulit kayu yang dilipat seperti akordeon, diapit dua sampul kayu berukir gorga, diikat tali merah.
           Tulisan surat Batak Toba: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba",
           "horas jala gabe" (selamat dan sejahtera), dan "Dalihan Na Tolu". -->
      <g id="lempeng" role="presentation">
        {gorga(86)}
        <g>{LIPAT}</g>
        <g clip-path="url(#lipat-klip)"><rect x="100" y="150" width="324" height="448" fill="url(#kilau)"/></g>
        {gorga(598)}
        <!-- Tali pengikat -->
        <path d="M412,116 C440,120 448,150 444,190 C436,260 450,330 466,380" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        <circle cx="468" cy="388" r="7" fill="var(--tali)"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAHA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: pustaha memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik pustaha: kilau menyapu lipatan dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -40 + (1 - (1 - p) ** 3) * 560;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Surat Batak';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Batak</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#umpasa">Umpasa</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="bbc-Batk">{SALAM}</span> Horas!</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Batak</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#umpasa">Umpasa</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
# Tautan ke Belajar surat Batak (bagian JAWA-SAJA untuk Belajar Jawa sudah dibuang)
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, surat Batak langsung muncul: Toba, Karo, Simalungun, Angkola-Mandailing, atau Pakpak. Bisa juga sebaliknya, dari aksara ke Latin.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Surat Batak").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Surat Batak di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
pilihan = ''.join(f'<option value="{k}">{n}</option>' for k, n in RAGAM_PILIH)
rep('''        <button type="button" id="arah-balik" aria-pressed="false">Aksara → Latin</button>
      </div>
    </div>''', f'''        <button type="button" id="arah-balik" aria-pressed="false">Aksara → Latin</button>
      </div>
      <label class="ragam-pilih" for="ragam"><span>Ragam</span><select id="ragam">{pilihan}</select></label>
    </div>''')
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Horas! Mauliate ma di hamu.
Somba marhula-hula, elek marboru, manat mardongan tubu.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Umpasa acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan surat Batak di sini. Pilih ragamnya dulu: ha dan ka, juga beberapa tanda vokal, dibaca berbeda di tiap ragam.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Surat Batak tidak memakai pasangan: konsonan mati diberi <b>pangolat</b> <span class="aks">᯲</span> (Karo dan Simalungun: <b>panongonan</b> <span class="aks">᯳</span>): <b>tip</b> → <span class="aks">{C_TIP}</span>. '
       f'Bunyi <b>ng</b> dan <b>h</b> di akhir suku kata punya tanda sendiri: <b>tondong</b> → <span class="aks">{C_TONDONG}</span>. '
       f'Vokal <b>i</b> dan <b>u</b> di awal suku kata terbuka memakai aksara i dan u: <b>ina</b> → <span class="aks">{C_INA}</span>. '
       'Huruf e dan é sama-sama ditulis dengan tanda e, kecuali di Karo dan Pakpak yang membedakan pepet (e) dan taling (é). '
       'Surat Batak tidak punya angka, jadi angka tetap ditulis 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Surat Batak</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', '<div id="hasil" class="aks" lang="bbc-Batk" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis surat Batak di aplikasi lain?</b> Pasang font surat Batak, misalnya Noto Sans Batak, agar tanda vokalnya tersusun seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Batak">Font Noto</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti di pustaha lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')

# CSS pilihan ragam; tombol murda/swara Jawa dibuang
rep('.arah-bar{grid-column:1/-1;display:flex;justify-content:center;padding:14px 16px 0}',
    '.arah-bar{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px 16px;padding:14px 16px 0}\n'
    '.ragam-pilih{display:inline-flex;align-items:center;gap:8px;font:600 14px var(--sans);color:var(--soft)}\n'
    '.ragam-pilih select{min-height:40px;padding:0 34px 0 14px;border:1px solid var(--line);border-radius:999px;background:var(--card) url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'8\'%3E%3Cpath d=\'M1 1l5 5 5-5\' fill=\'none\' stroke=\'%23a3242c\' stroke-width=\'2\'/%3E%3C/svg%3E") no-repeat right 14px center;'
    'color:var(--ink);font:600 15px var(--sans);appearance:none;-webkit-appearance:none;cursor:pointer}\n'
    '.ragam-pilih select:hover,.ragam-pilih select:focus-visible{border-color:var(--aksen)}')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Batak','Noto Sans Batak',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, RAGAM, HURUF_I, HURUF_U, NG, H } = window.AksaraBatak;\n"
    "  // Ragam: dari alamat (?ragam=karo), pilihan terakhir, atau Toba\n"
    "  try { window.AksaraBatak.aturRagam(new URLSearchParams(location.search).get('ragam') || localStorage.getItem('aksbt-ragam') || 'toba'); } catch (e) {}")
s = s.replace("'aksj-'", "'aksbt-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Batak')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Surat Batak';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Surat Batak' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'bbc-Batk' : 'bbc';\n    latin.lang = a === 'maju' ? 'bbc' : 'bbc-Batk';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Horas', 'Mauliate', 'Danau Toba', 'Samosir', 'Medan', 'Sipirok', 'Kabanjahe', 'Pematangsiantar', 'Dalihan Na Tolu'];")
# Batak biasa ditulis berspasi; pilihan tanpa spasi tetap ada
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  // Urutan ina ni surat menurut tradisi Toba: a ha ma na ra ta sa pa la ga ja da nga ba wa i ya nya u
  const URUT = ['a', 'h', 'k', 'm', 'n', 'r', 't', 's', 'c', 'p', 'l', 'g', 'j', 'd', 'ng', 'b', 'mb', 'nd', 'w', 'i', 'y', 'ny', 'u'];
  const NAMA_RAGAM = { toba: 'Toba', karo: 'Karo', simalungun: 'Simalungun', mandailing: 'Angkola-Mandailing', pakpak: 'Pakpak' };
  const bangunHuruf = () => {
    const rg = RAGAM[window.AksaraBatak.ragam], nm = rg.namaTanda;
    document.querySelectorAll('.nama-ragam').forEach(el => { el.textContent = NAMA_RAGAM[window.AksaraBatak.ragam]; });
    const ina = [];
    const sudah = new Set();
    for (const l of URUT) {
      if (l === 'a') ina.push(tile(rg.a, 'a', '', 'a'));
      else if (l === 'i') ina.push(tile(HURUF_I, 'i', '', 'i'));
      else if (l === 'u') ina.push(tile(HURUF_U, 'u', '', 'u'));
      else if (rg.kons[l]) {
        // ha dan ka memakai huruf yang sama di Toba, Karo, Simalungun, dan Pakpak
        if (sudah.has(rg.kons[l])) continue;
        sudah.add(rg.kons[l]);
        const sama = l === 'h' && rg.kons.k === rg.kons.h;
        const lat = sama ? 'ha/ka' : { ny: 'nya', nd: 'nda', mb: 'mba' }[l] || l + 'a';
        const ket = sama ? '' : rg.kons[l].includes('᯦') ? `${l === 'k' ? 'ha' : 'sa'} + tompi` : '';
        ina.push(tile(rg.kons[l], lat, ket, sama ? 'ha' : lat));
      }
    }
    $('g-wyanjana').innerHTML = ina.join('');
    const contoh = [['i', 'ki'], ['u', 'ku'], ['o', 'ko'], ['e', 'ke'], ['é', 'ké'], ['ou', 'kou']].filter(([v]) => rg.vokal[v] && !(v === 'é' && rg.vokal.é === rg.vokal.e));
    const k = rg.kons.k;
    const anak = contoh.map(([v, l]) => tile(window.AksaraBatak.alihAksara(l), l, (v === 'e' && rg.vokal.é === rg.vokal.e) ? `${nm.e} (e, é)` : nm[v]));
    if (window.AksaraBatak.ragam === 'simalungun') anak.push(tile(window.AksaraBatak.alihAksara('su'), 'su', 'tanda u untuk sa'));
    // Unicode juga punya tanda e khusus Pakpak (U+1BE8); alat ini menulis e Pakpak dengan tanda e umum, kartunya menyisipkan tanda ini apa adanya
    if (window.AksaraBatak.ragam === 'pakpak') anak.push(tile(k + '\u1BE8', 'ke', 'e Pakpak (bentuk lain)', k + '\u1BE8'));
    anak.push(tile(k + NG, 'kang', nm.ng), tile(k + H, 'kah', nm.h), tile(k + rg.mati, 'k', nm.mati));
    $('g-sandhangan').innerHTML = anak.join('');
    // Perbandingan lima ragam
    const KOLOM = ['a', 'h', 'k', 'b', 'p', 'n', 'w', 't', 's', 'r', 'm', 'y', 'l', 'c', 'ny'];
    const ki = { a: 'a', h: 'ha', k: 'ka', ny: 'nya' };
    $('g-banding').innerHTML = '<table><thead><tr><th scope="col">Ragam</th>' + KOLOM.map(l => `<th scope="col">${ki[l] || l + 'a'}</th>`).join('') + '<th scope="col">i</th><th scope="col">u</th><th scope="col">mati</th></tr></thead><tbody>'
      + Object.entries(RAGAM).map(([r, g]) => `<tr${r === window.AksaraBatak.ragam ? ' class="aktif"' : ''}><th scope="row">${NAMA_RAGAM[r]}</th>`
        + KOLOM.map(l => `<td class="aks">${l === 'a' ? g.a : g.kons[l] || '–'}</td>`).join('')
        + `<td class="aks">${g.kons.k}${g.vokal.i}</td><td class="aks">${g.kons.s}${r === 'simalungun' ? 'ᯯ' : g.vokal.u}</td><td class="aks">${g.kons.k}${g.mati}</td></tr>`).join('')
      + '</tbody></table>';
  };
  bangunHuruf();
  $('g-pada').innerHTML = [['᯼', 'bindu na metek'], ['᯽', 'bindu pinarboras'], ['᯾', 'bindu judul'], ['᯿', 'bindu pangolat']].map(([c, n]) => tile(c, '', n, '')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
  // Pilihan ragam: semua tulisan di halaman ikut berganti
  const pilihRagam = $('ragam');
  pilihRagam.value = window.AksaraBatak.ragam;
  pilihRagam.addEventListener('change', () => {
    window.AksaraBatak.aturRagam(pilihRagam.value); simpan('ragam', pilihRagam.value);
    tulis(); bangunHuruf();
    document.dispatchEvent(new CustomEvent('ragam'));
    window.editorAksara?.segarkan?.();
    window.lacak?.('ragam', { ragam: pilihRagam.value });
  });
  window.pilihRagam = r => { if (r && r !== window.AksaraBatak.ragam) { pilihRagam.value = r; pilihRagam.dispatchEvent(new Event('change')); } };
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font surat Batak agar tampil rapi, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Umpasa (pengganti paribasan) ----------------
UMPASA_DATA = [
    {'l': 'Somba marhula-hula, elek marboru, manat mardongan tubu.', 'r': 'toba',
     'a': 'Hormat kepada pihak keluarga pemberi istri (hula-hula), berlaku kasih kepada pihak keluarga penerima istri (boru), dan berhati-hati kepada saudara semarga (dongan tubu).',
     's': 'Dalihan Na Tolu, falsafah kekerabatan Batak Toba'},
    {'l': 'Hagabeon, hamoraon, hasangapon', 'r': 'toba',
     'a': 'Tiga cita-cita hidup orang Batak: punya keturunan, berkecukupan, dan dihormati.',
     's': 'Nilai hidup Batak Toba'},
    {'l': 'Sahat-sahat ni solu, sahat ma tu bontean; leleng ma hita mangolu, sahat ma tu panggabean.', 'r': 'toba',
     'a': 'Sampailah perahu ke tambatannya; panjanglah umur kita, sampai pada kebahagiaan dan keturunan yang banyak.',
     's': 'Umpasa Toba, doa penutup dalam acara adat'},
    {'l': 'Anakkon hi do hamoraon di ahu', 'r': 'toba',
     'a': 'Anakku adalah kekayaanku. Anak lebih berharga daripada harta.',
     's': 'Ungkapan Batak Toba'},
    {'l': 'Horas tondi madingin, pir tondi matogu.', 'r': 'mandailing',
     'a': 'Semoga jiwa sejuk dan tenteram, semangat teguh dan kuat.',
     's': 'Ucapan selamat Angkola-Mandailing'},
    {'l': 'Mejuah-juah kita kerina!', 'r': 'karo',
     'a': 'Semoga kita semua sehat dan sejahtera. Salam khas orang Karo.',
     's': 'Salam Karo'},
]
NAMA_RAGAM = dict(RAGAM_PILIH)
for k in UMPASA_DATA:
    k['x'] = batak(k['l'], ragam=k['r'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="bbc-Batk">{html.escape(k['x'])}</p><p class="l" lang="bbc">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])} · surat {NAMA_RAGAM[k['r']]}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(UMPASA_DATA))
UMPASA_HTML = f'''<section class="kt" id="umpasa"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{UMPASA}</span> Kearifan Batak</p>
    <h2>Umpasa dan ungkapan Batak</h2>
    <p class="isi">Umpasa adalah pantun adat yang diucapkan dalam pesta dan upacara Batak, berisi nasihat dan doa. Tiap ungkapan ditulis dengan surat dari ragam asalnya. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', UMPASA_HTML)

UMPASA_CSS = '''
/* Umpasa Batak */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:28px;line-height:1.7;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
/* Perbandingan ragam */
.banding{overflow-x:auto;margin:6px 0 8px;border:1px solid var(--line);border-radius:14px;background:var(--card)}
.banding table{border-collapse:collapse;width:100%;min-width:720px}
.banding th,.banding td{padding:8px 6px;text-align:center;border-bottom:1px solid var(--line)}
.banding tbody tr:last-child th,.banding tbody tr:last-child td{border-bottom:0}
.banding thead th{font:600 13px var(--sans);color:var(--soft)}
.banding tbody th{font:600 14px var(--sans);text-align:left;padding-left:14px;white-space:nowrap}
.banding td.aks{font-size:24px;line-height:1.5;color:var(--aks)}
.banding tr.aktif{background:var(--hover)}
.banding tr.aktif th{color:var(--aksen)}
'''
rep('/* Arah & uraian */', UMPASA_CSS + '\n/* Arah & uraian */')

UMPASA_JS = '''<script>
{
  // Umpasa Batak: tiap ungkapan ditulis dengan ragam asalnya; tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraBatak;
  const $ = id => document.getElementById(id);
  const UMPASA = %s;
  const isi = u => {
    window.pilihRagam?.(u.r);
    const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click();
    l.value = u.l; l.dispatchEvent(new Event('input', { bubbles: true }));
  };
  // Ikuti pilihan spasi di alat alih aksara
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { const u = UMPASA[f.dataset.i]; f.querySelector('.aks').textContent = alihAksara(u.l, { spasi, ragam: u.r }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const u = UMPASA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(u); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.pilihRagam?.(u.r); window.editorAksara?.muat(u.l, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Umpasa acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(UMPASA[Math.floor(Math.random() * UMPASA.length)]));
}
</script>''' % json.dumps([{'l': k['l'], 'r': k['r']} for k in UMPASA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', UMPASA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf surat Batak</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Huruf di bawah mengikuti ragam yang dipilih di alat: <b class="nama-ragam">Toba</b>. Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">6 pelajaran surat Batak</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Ina ni surat <span class="aks" aria-hidden="true">{INA}</span><small>aksara dasar, masing-masing berbunyi vokal a</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Anak ni surat <span class="aks" aria-hidden="true">{ANAK}</span><small>tanda vokal, tanda ng dan h, serta pangolat untuk mematikan vokal</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Perbedaan lima ragam <span class="aks" aria-hidden="true">{RAGAM_A}</span><small>huruf yang bentuknya berbeda antarragam; tanda – berarti huruf itu tidak ada</small></h3>
  <div class="banding" id="g-banding"></div>
  <h3>Bindu <span class="aks" aria-hidden="true">{BINDU}</span><small>tanda baca dan hiasan dalam pustaha; tulisan sehari-hari jarang memakainya</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
FAQ = [
    ('Apa itu surat Batak?',
     'Surat Batak, atau aksara Batak, adalah sistem tulisan untuk bahasa-bahasa Batak di Sumatera Utara: Toba, Karo, Simalungun, Angkola-Mandailing, dan Pakpak. Aksara ini termasuk keluarga aksara Brahmi dan berkerabat dengan aksara Kawi. Dulu surat Batak dipakai para datu untuk menulis ilmu pengobatan, ramalan, dan mantra di pustaha laklak, yaitu buku dari kulit kayu yang dilipat seperti akordeon, juga di bambu dan tulang. Hurufnya terdiri atas ina ni surat (aksara dasar) dan anak ni surat (tanda vokal dan tanda lain). Surat Batak masuk Unicode pada versi 6.0 tahun 2010.',
     'Surat Batak, atau aksara Batak, adalah sistem tulisan untuk bahasa-bahasa Batak di Sumatera Utara: Toba, Karo, Simalungun, Angkola-Mandailing, dan Pakpak. Aksara ini termasuk keluarga aksara Brahmi dan berkerabat dengan aksara <a href="../kawi/">Kawi</a>. Dulu surat Batak dipakai para datu untuk menulis ilmu pengobatan, ramalan, dan mantra di <b>pustaha laklak</b>, yaitu buku dari kulit kayu yang dilipat seperti akordeon, juga di bambu dan tulang. Hurufnya terdiri atas <a href="#huruf">ina ni surat</a> (aksara dasar) dan anak ni surat (tanda vokal dan tanda lain). Surat Batak masuk Unicode pada versi 6.0 tahun 2010.'),
    ('Apa bedanya surat Toba, Karo, Simalungun, Angkola-Mandailing, dan Pakpak?',
     'Kelima ragam memakai sistem yang sama, tetapi beberapa hurufnya berbeda bentuk. Misalnya ta dan ba di Karo dan Pakpak berbeda dengan di Toba, Simalungun punya bentuk sendiri untuk a, ha, pa, ra, sa, ma, dan la, sedangkan Angkola-Mandailing menulis ka dan ca dengan tanda tompi. Karo dan Simalungun mematikan vokal dengan panongonan, ragam lain dengan pangolat. Pilih ragam di atas kotak alih aksara; tabel perbandingan ada di bagian Huruf.',
     'Kelima ragam memakai sistem yang sama, tetapi beberapa hurufnya berbeda bentuk. Misalnya ta dan ba di Karo dan Pakpak berbeda dengan di Toba, Simalungun punya bentuk sendiri untuk a, ha, pa, ra, sa, ma, dan la, sedangkan Angkola-Mandailing menulis ka dan ca dengan tanda <b>tompi</b>. Karo dan Simalungun mematikan vokal dengan <b>panongonan</b>, ragam lain dengan <b>pangolat</b>. Pilih <b>Ragam</b> di atas <a href="#alat">kotak alih aksara</a>; tabel perbandingan ada di bagian <a href="#huruf">Huruf</a>.'),
    ('Bagaimana cara mengubah tulisan Latin ke surat Batak?',
     'Pilih ragam, lalu ketik atau tempel tulisan Latin di kotak alih aksara. Surat Batak langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya. Untuk arah sebaliknya, pilih Aksara → Latin dan pastikan ragamnya sesuai, karena ha dan ka ditulis dengan huruf yang sama di Toba.',
     f'Pilih ragam, lalu ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Surat Batak langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>ras</i> pada <i>horas</i> <span class="aks" lang="bbc-Batk">{C_HORAS}</span> = ra + sa mati + pangolat. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b> dan pastikan ragamnya sesuai, karena ha dan ka ditulis dengan huruf yang sama di Toba.'),
    ('Apa itu pangolat, tanda ng, dan tanda h?',
     'Setiap ina ni surat berbunyi vokal a. Surat Batak tidak memakai pasangan: konsonan mati ditulis dengan hurufnya lalu diberi pangolat (di Karo dan Simalungun: panongonan), sehingga tip ditulis ta + i + pa + pangolat. Bunyi ng dan h di akhir suku kata punya tanda sendiri yang ditulis di atas atau di samping huruf. Vokal i dan u di awal suku kata terbuka memakai aksara i dan u, misalnya ina; bila suku katanya tertutup, ditulis a + tanda vokal, misalnya indung.',
     f'Setiap ina ni surat berbunyi vokal a. Surat Batak tidak memakai pasangan: konsonan mati ditulis dengan hurufnya lalu diberi <b>pangolat</b> (di Karo dan Simalungun: <b>panongonan</b>), sehingga <i>tip</i> ditulis ta + i + pa + pangolat: <span class="aks" lang="bbc-Batk">{C_TIP}</span>. Bunyi <b>ng</b> dan <b>h</b> di akhir suku kata punya tanda sendiri: <i>tondong</i> <span class="aks" lang="bbc-Batk">{C_TONDONG}</span>. Vokal i dan u di awal suku kata terbuka memakai aksara i dan u: <i>ina</i> <span class="aks" lang="bbc-Batk">{C_INA}</span>; bila suku katanya tertutup, ditulis a + tanda vokal: <i>indung</i> <span class="aks" lang="bbc-Batk">{C_INDUNG}</span>.'),
    ('Kenapa angka tidak berubah menjadi aksara?',
     'Surat Batak tidak punya angka sendiri. Dalam pustaha, bilangan ditulis dengan kata. Karena itu angka di alat ini tetap ditulis 0–9. Huruf f, v, z, dan q yang tidak ada dalam surat Batak ditulis dengan pa, ba, ja, dan ka.',
     'Surat Batak tidak punya angka sendiri. Dalam pustaha, bilangan ditulis dengan kata. Karena itu angka di alat ini tetap ditulis 0–9. Huruf f, v, z, dan q yang tidak ada dalam surat Batak ditulis dengan pa, ba, ja, dan ka.'),
    ('Kenapa surat Batak tampil kotak-kotak?',
     'Perangkatmu belum punya font surat Batak. Pasang font Noto Sans Batak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Perangkatmu belum punya font surat Batak. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Batak">Noto Sans Batak</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Batak ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Batak ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, dan Bali, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, dan <a href="../bali/">Bali</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar surat Batak</h2>
    <span class="aks" aria-hidden="true">{SUNGKUN}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/batak/'; node['image'] = 'https://aksara.terus.in/batak/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/batak/#aplikasi'; node['name'] = 'Alih Aksara Batak'
        node['url'] = 'https://aksara.terus.in/batak/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/batak/og.png'
        node['featureList'] = ['Alih aksara Latin ke surat Batak', 'Alih aksara surat Batak ke Latin', 'Lima ragam: Toba, Karo, Simalungun, Angkola-Mandailing, Pakpak',
                               'Pangolat, panongonan, tanda ng dan h', 'Uraian tiap suku kata', 'Editor gambar surat Batak', 'Umpasa Batak']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/batak/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="bbc-Batk">{MAULIATE}<small>Mauliate</small></div>\n    <p class="nuhun">Terima kasih kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Surat Batak di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Batak">Noto Sans Batak</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans Batak © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20surat%20Batak%20Toba%2C%20Karo%2C%20Simalungun%2C%20Mandailing%2C%20dan%20Pakpak')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fbatak%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBatak')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Teks yang disalin ke WhatsApp atau Instagram sering tampil kotak-kotak karena fontnya tidak ada.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBatak.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Horas', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Mauliate',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Hagabeon, hamoraon,\\nhasangapon', jenis: 'dua', ukuran: 84, ukuranLatin: 30, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᯀᯂᯔᯉᯒᯖᯘᯇᯞᯎᯐᯑᯝᯅᯋᯤᯛᯠᯥ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan surat Batak di aksara.terus.in/batak';")
rep("document.fonts.load('400 100px \"Aksara Batak\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Batak\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Batak\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Batak\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')
# Ganti ragam: gambar ulang kanvas

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Batak').replace('alih aksara Jawa ini', 'alih aksara Batak ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/batak')
s = s.replace('aksara Jawa', 'surat Batak').replace('Aksara Jawa', 'Surat Batak')
# tautan antarsitus yang sengaja ke Jawa, dan nama font
s = s.replace('<a href="../jawa/" title="Alih aksara Batak">Surat Batak</a>', '<a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a>')
s = s.replace('<a class="ganti-basa" href="../jawa/">Surat Batak</a>', '<a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
s = s.replace("'Surat Batak','Noto Sans Batak'", "'Aksara Batak','Noto Sans Batak'").replace('"Surat Batak"', '"Aksara Batak"').replace("font-family:'Surat Batak'", "font-family:'Aksara Batak'")
s = s.replace('lang="jv-Java"', 'lang="bbc-Batk"')

# Pemenggalan baris di editor: suku kata bermatikan pangolat/panongonan menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /[\\u1BF2\\u1BF3]/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian umpasa */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
# Motif khas Batak untuk pola editor dan latar bagian Huruf
import motif
s = motif.pasang(s, 'batak', '#2b1d18')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
