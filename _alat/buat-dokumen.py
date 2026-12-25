# Bangun ~/alih-aksara-batak/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

RAGAM = [('toba', 'Toba'), ('karo', 'Karo'), ('simalungun', 'Simalungun'), ('mandailing', 'Angkola-Mandailing'), ('pakpak', 'Pakpak')]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Surat Batak: Tulis dalam Latin, Jadi Surat Batak, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam surat Batak (Toba, Karo, Simalungun, Angkola-Mandailing, atau Pakpak) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan pangolat. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#efe7df" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#181414" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSansBatak-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Batak';src:url('../fonts/NotoSansBatak-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1BC0-1BFF}")
# Palet kulit kayu dan merah ulos dari halaman alih aksara Batak
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#efe7df,#181414);--g1:light-dark(#c9a99a,#6e4f48);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#a3242c,#f0959a);--aksen-ink:light-dark(#ffffff,#1a0c0d);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#faf6f2,#131010);--card:light-dark(#fffdfa,#1c1817);--ink:light-dark(#2b1d18,#f1e8e2);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#776158,#b9a69c);--line:light-dark(#eadcd2,#3a2e2a);--hover:light-dark(#f5ece5,#29201d);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2b1d18,#f5ece6);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ebe2db,#0d0a09);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2b1d18').replace('#c98a66', '#cf7b80').replace('#d9bba8', '#e3c4c0').replace('#f6ede6', '#f5ece5').replace('#55443a', '#5a463e')

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᯅ</span><h1>Dokumen surat Batak</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti di pustaha lama: kata disambung tanpa spasi"')
pilihan = ''.join(f'<option value="{k}">{n}</option>' for k, n in RAGAM)
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       f'      <label class="ragam-pilih" for="atur-ragam"><span>Ragam</span><select id="atur-ragam">{pilihan}</select></label>\n'
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (taling)" aria-label="Sisipkan é">é</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Konsonan mati diberi <b>pangolat</b> otomatis. <b>é</b> dibedakan dari <b>e</b> hanya di Karo dan Pakpak. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n'
    '.ragam-pilih{display:inline-flex;align-items:center;gap:8px;font:600 13px var(--sans);color:var(--soft)}\n'
    '.ragam-pilih select{min-height:36px;padding:0 30px 0 12px;border:1px solid var(--line);border-radius:999px;background:var(--card) url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'8\'%3E%3Cpath d=\'M1 1l5 5 5-5\' fill=\'none\' stroke=\'%23a3242c\' stroke-width=\'2\'/%3E%3C/svg%3E") no-repeat right 12px center;'
    'color:var(--ink);font:600 14px var(--sans);appearance:none;-webkit-appearance:none;cursor:pointer}')
# Glif Noto Sans Batak pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:1.95;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:1.95;')]:
    rep(a, b)
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Danau Toba"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Pilih <b>Ragam</b> (Toba, Karo, Simalungun, Angkola-Mandailing, atau Pakpak), lalu ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam surat Batak di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Konsonan mati diberi <b>pangolat</b> (di Karo dan Simalungun: panongonan) secara otomatis: <i>horas</i> → <span class="aks" data-aks="horas"></span>. Bunyi ng dan h di akhir suku kata memakai tandanya sendiri: <i>tondong</i> → <span class="aks" data-aks="tondong"></span>.</li>
      <li>Vokal i dan u di awal suku kata terbuka memakai aksara i dan u: <i>ina</i> → <span class="aks" data-aks="ina"></span>, <i>ulu</i> → <span class="aks" data-aks="ulu"></span>.</li>
      <li>Huruf <b>e</b> dan <b>é</b> ditulis sama, kecuali di Karo dan Pakpak yang membedakan pepet dan taling. Huruf f, v, z, dan q ditulis dengan pa, ba, ja, dan ka.</li>
      <li>Surat Batak tidak punya angka, jadi angka tetap ditulis 0–9. Tanda baca juga tetap seperti huruf Latin.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti di pustaha lama.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam surat Batak (Unicode). Agar tanda vokal dan pangolatnya tersusun benar di Word, pakai font surat Batak seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Batak" target="_blank" rel="noopener">Noto Sans Batak</a>. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena surat Batak tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraBatak;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan konsonan mati (huruf + pangolat/panongonan) dari suku kata di depannya
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo}(?!\\u1BE6?[\\u1BF2\\u1BF3]))/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };",
    "  const ragamAwal = (() => { try { return localStorage.getItem('aksbt-ragam') || 'toba'; } catch (e) { return 'toba'; } })();\n"
    "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false, ragam: ragamAwal };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi, ragam: dok.setelan.ragam }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });",
    "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi, ragam: dok.setelan.ragam });")
rep("    $('atur-latin').checked = !!s.latin;\n  };",
    "    $('atur-latin').checked = !!s.latin;\n    $('atur-ragam').value = s.ragam || 'toba';\n  };")
rep("  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });",
    "  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });\n"
    "  $('atur-ragam').addEventListener('change', e => { dok.setelan.ragam = e.target.value; try { localStorage.setItem('aksbt-ragam', e.target.value); } catch (x) {} gambarKertas(); daftar.querySelectorAll('textarea').forEach(cuplik); simpan(); lacak('dokumen_ragam', { ragam: e.target.value }); });")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Horas' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Somba marhula-hula, elek marboru, manat mardongan tubu.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam surat Batak. Tulis dengan huruf Latin, aksaranya langsung muncul. Pilih ragam Toba, Karo, Simalungun, Angkola-Mandailing, atau Pakpak.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Batak agar tampil benar.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraBatak;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks, { ragam: 'toba' }); el.lang = 'bbc-Batk';")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Batak','Noto Sans Batak'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('Dokumen aksara Kawi', 'Dokumen surat Batak').replace('dokumen aksara Kawi', 'dokumen surat Batak')
s = s.replace('beraksara Kawi', 'bersurat Batak')
s = s.replace('Alih aksara Kawi', 'Alih aksara Batak').replace('aksara Kawi', 'surat Batak').replace('Aksara Kawi', 'Surat Batak')
s = s.replace('/kawi/', '/batak/').replace('aksara-kawi', 'aksara-batak').replace('dokumen-kawi', 'dokumen-batak')
s = s.replace('kaw-Kawi', 'bbc-Batk').replace('kaw-Latn', 'bbc-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "bbc"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
