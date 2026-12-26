/*!
 * Alih aksara Batak: mesin alih aksara Latin ⇄ surat Batak
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/batak
 */
// Alih aksara Latin ⇄ surat Batak (Unicode blok Batak, U+1BC0–U+1BFF), lima ragam:
// Toba (bawaan), Karo, Simalungun, Angkola-Mandailing, Pakpak.
// Surat Batak tidak memakai pasangan: konsonan mati ditandai pangolat (᯲) atau panongonan (᯳).
// Urutan penyimpanan mengikuti bunyi (ta + i + pa + pangolat = tip); font yang menata ulang tampilannya.
// e = pepet (Karo dan Pakpak punya tanda sendiri; ragam lain menulisnya sama dengan é), é = e taling.
// Aksara i dan u hanya untuk suku kata terbuka di awal (ina, ulu); suku kata tertutup memakai a + tanda vokal (indung).
// Batak tidak punya angka sendiri: angka tetap ditulis 0–9.
(function (root) {
  const RAGAM = {
    toba: {
      nama: 'Toba', a: 'ᯀ', mati: '᯲',
      kons: { h: 'ᯂ', k: 'ᯂ', b: 'ᯅ', p: 'ᯇ', n: 'ᯉ', w: 'ᯋ', g: 'ᯎ', j: 'ᯐ', d: 'ᯑ', r: 'ᯒ', m: 'ᯔ', t: 'ᯖ', s: 'ᯘ', y: 'ᯛ', ng: 'ᯝ', l: 'ᯞ', ny: 'ᯠ', c: 'ᯡ' },
      vokal: { i: 'ᯪ', u: 'ᯮ', o: 'ᯬ', e: 'ᯩ', 'é': 'ᯩ' },
      namaTanda: { i: 'uluwa', u: 'haborotan', o: 'siala', e: 'hatadingan', 'é': 'hatadingan', ng: 'hamisaran', h: 'tanda h', mati: 'pangolat' }
    },
    karo: {
      nama: 'Karo', a: 'ᯀ', mati: '᯳',
      kons: { h: 'ᯂ', k: 'ᯂ', b: 'ᯆ', p: 'ᯇ', n: 'ᯉ', w: 'ᯋ', g: 'ᯎ', j: 'ᯐ', d: 'ᯑ', r: 'ᯒ', m: 'ᯔ', t: 'ᯗ', s: 'ᯘ', y: 'ᯛ', ng: 'ᯝ', l: 'ᯞ', c: 'ᯡ', nd: 'ᯢ', mb: 'ᯣ' },
      vokal: { i: 'ᯫ', u: 'ᯬ', o: 'ᯭ', e: 'ᯧ', 'é': 'ᯩ' },
      namaTanda: { i: 'kelawan', u: 'sikurun', o: 'ketolongen', e: 'kebereten', 'é': 'ketelengen', ng: 'kebincaren', h: 'kejeringen', mati: 'penengen' }
    },
    simalungun: {
      nama: 'Simalungun', a: 'ᯁ', mati: '᯳',
      kons: { h: 'ᯃ', k: 'ᯃ', b: 'ᯅ', p: 'ᯈ', n: 'ᯉ', w: 'ᯌ', g: 'ᯏ', j: 'ᯐ', d: 'ᯑ', r: 'ᯓ', m: 'ᯕ', t: 'ᯖ', s: 'ᯙ', y: 'ᯜ', ng: 'ᯝ', l: 'ᯟ', ny: 'ᯠ', c: 'ᯡ' },
      vokal: { i: 'ᯪ', u: 'ᯮ', o: 'ᯬ', e: 'ᯩ', 'é': 'ᯩ', ou: 'ᯭ' },
      namaTanda: { i: 'haluan', u: 'haboritan', o: 'sihorlu', e: 'hatalingan', 'é': 'hatalingan', ou: 'hatulungan', ng: 'haminsaran', h: 'hajoringan', mati: 'panongonan' }
    },
    mandailing: {
      nama: 'Angkola-Mandailing', a: 'ᯀ', mati: '᯲',
      kons: { h: 'ᯄ', k: 'ᯄ᯦', b: 'ᯅ', p: 'ᯇ', n: 'ᯊ', w: 'ᯋ', g: 'ᯎ', j: 'ᯐ', d: 'ᯑ', r: 'ᯒ', m: 'ᯔ', t: 'ᯖ', s: 'ᯚ', c: 'ᯚ᯦', y: 'ᯛ', ng: 'ᯝ', l: 'ᯞ', ny: 'ᯠ' },
      vokal: { i: 'ᯪ', u: 'ᯮ', o: 'ᯬ', e: 'ᯩ', 'é': 'ᯩ' },
      namaTanda: { i: 'uluwa', u: 'boruta', o: 'siala ulu', e: 'talinga', 'é': 'talinga', ng: 'amisara', h: 'tanda h', mati: 'pangolat' }
    },
    pakpak: {
      nama: 'Pakpak', a: 'ᯀ', mati: '᯲',
      kons: { h: 'ᯂ', k: 'ᯂ', b: 'ᯅ', p: 'ᯇ', n: 'ᯉ', w: 'ᯍ', g: 'ᯎ', j: 'ᯐ', d: 'ᯑ', r: 'ᯒ', m: 'ᯔ', t: 'ᯗ', s: 'ᯘ', c: 'ᯡ', y: 'ᯛ', ng: 'ᯝ', l: 'ᯞ' },
      vokal: { i: 'ᯪ', u: 'ᯮ', o: 'ᯬ', e: 'ᯧ', 'é': 'ᯩ' },
      namaTanda: { i: 'tanda i', u: 'tanda u', o: 'tanda o', e: 'tanda e pepet', 'é': 'tanda é', ng: 'tanda ng', h: 'tanda h', mati: 'pangolat' }
    }
  };
  const HURUF_I = 'ᯤ', HURUF_U = 'ᯥ', NG = 'ᯰ', H = 'ᯱ', TOMPI = '᯦', SU_SIMALUNGUN = 'ᯯ';
  const NAMA_KONS = { ny: 'nya', nd: 'nda', mb: 'mba' };
  const namaKons = (x, rg) => {
    const n = NAMA_KONS[x] || `${x}a`;
    if (x === 't') return rg.kons.t === 'ᯗ' ? 'ta (bentuk utara)' : 'ta';
    if (x === 'k' && rg.kons.k.includes(TOMPI)) return 'ka (ha + tompi)';
    if (x === 'c' && rg.kons.c.includes(TOMPI)) return 'ca (sa + tompi)';
    return n;
  };

  let ragamAktif = 'toba';
  const aturRagam = r => { if (RAGAM[r]) ragamAktif = r; return ragamAktif; };

  const TOKEN = /\^|ng|ny|nd|mb|ou|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|[\s\S]/g;
  const VOKAL_DASAR = new Set(['a', 'i', 'u', 'e', 'é', 'o', 'ou']);

  function siapkan(teks) {
    return teks.normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/[èêē]/g, 'é').replace(/[ëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'b').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Pecah token gabungan yang tidak dimiliki ragam ini: ny → n y (Karo, Pakpak), nd/mb hanya Karo, ou hanya Simalungun
  function tokenRagam(t, rg) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if ((x === 'nd' || x === 'mb') && !(x in rg.kons && VOKAL_DASAR.has(lanjut))) out.push(x[0], x[1]);
      else if (x === 'ny' && !(x in rg.kons)) out.push('n', 'y');
      else if (x === 'ou' && !(x in rg.vokal)) out.push('o', 'u');
      else out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // spasi: false = tulisan tradisional tanpa spasi (spasi dibuang; konsonan mati tetap diberi pangolat)
  function analisisInti(teks, { spasi = true, ragam } = {}) {
    const rg = RAGAM[ragam] || RAGAM[ragamAktif];
    let t = tokenRagam(siapkan(teks).match(TOKEN) || [], rg);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00A0' || x === '-'));
    const isVokal = x => x in rg.vokal || x === 'a';
    const isKons = x => x in rg.kons;
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(rg.mati, '', rg.namaTanda.mati); mati = false; } };
    const tandaVokal = (x, dasar) => {                                     // su Simalungun memakai tanda u khusus
      if (x === 'u' && dasar === rg.kons.s && rg === RAGAM.simalungun) return [SU_SIMALUNGUN, 'tanda u untuk sa'];
      return [rg.vokal[x], `${rg.namaTanda[x]} (${x})`];
    };
    // suku kata ini tertutup? (vokal diikuti konsonan yang tidak berpasangan vokal)
    const tertutup = i => { const k = t[i + 1]; return isKons(k) && !isVokal(t[i + 2]); };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isVokal(x)) {
        if (mati) {                                                         // konsonan + vokal
          if (x !== 'a') { const [v, n] = tandaVokal(x, cur.dasar); tambah(v, x, n); } else tambah('', 'a', '');
          mati = false;
        } else if ((x === 'i' || x === 'u') && !tertutup(i)) {              // ina, ulu
          baru(x === 'i' ? HURUF_I : HURUF_U, x, `aksara ${x}`);
        } else {                                                            // indung → a + i, ompu → a + o
          baru(rg.a, x, x === 'a' ? 'aksara a' : `aksara a + ${rg.namaTanda[x]} (${x})`);
          if (x !== 'a') cur.a += rg.vokal[x];
        }
        sesudahVokal = true;
        continue;
      }

      if (isKons(x)) {
        const lanjutVokal = isVokal(lanjut);
        if ((x === 'ng' || x === 'h') && sesudahVokal && !lanjutVokal && cur) {   // horas → …, tondong → …ᯰ
          tambah(x === 'ng' ? NG : H, x, `${rg.namaTanda[x]} (${x})`);
          sesudahVokal = false;
          continue;
        }
        if (mati) tutup();
        if (sesudahVokal && cur && !lanjutVokal) {                         // konsonan penutup suku kata: tap = ta + pa + pangolat
          tambah(rg.kons[x], x, `${namaKons(x, rg)} mati`);
          tambah(rg.mati, '', rg.namaTanda.mati);
          sesudahVokal = false;
          continue;
        }
        baru(rg.kons[x], x, namaKons(x, rg));
        cur.dasar = rg.kons[x];
        mati = true; sesudahVokal = false;
        continue;
      }

      // Bukan huruf
      tutup();
      sesudahVokal = false;
      if (x !== "'") seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (surat Batak tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Surat Batak → Latin. Urutan penyimpanan C V C pangolat: konsonan sesudah suku kata bervokal ditunda
  // sampai jelas apakah ia penutup (diikuti pangolat) atau awal suku kata baru.
  function balik(teks, { ragam } = {}) {
    const rgNama = RAGAM[ragam] ? ragam : ragamAktif;
    const KONS = {};
    for (const rg of Object.values(RAGAM)) for (const [l, a] of Object.entries(rg.kons)) if ([...a].length === 1 && !(a in KONS)) KONS[a] = l;
    Object.assign(KONS, { 'ᯂ': rgNama === 'karo' || rgNama === 'pakpak' ? 'k' : 'h', 'ᯃ': 'h', 'ᯄ': 'h', 'ᯠ': rgNama === 'karo' ? 'c' : 'ny' });
    const VOK = { 'ᯪ': 'i', 'ᯫ': 'i', 'ᯮ': 'u', 'ᯯ': 'u', 'ᯩ': rgNama === 'karo' || rgNama === 'pakpak' ? 'é' : 'e', 'ᯧ': 'e', 'ᯨ': 'e', 'ᯬ': rgNama === 'karo' ? 'u' : 'o', 'ᯭ': rgNama === 'simalungun' ? 'ou' : 'o' };
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v + suku.f; suku = null; } };
    const lepasTunda = () => {                                     // konsonan tertunda menjadi suku kata sendiri
      if (!suku || !suku.tunda) return;
      const c = suku.tunda; delete suku.tunda; tutup(); suku = { c, v: 'a', f: '' };
    };
    for (const c of teks.normalize('NFC')) {
      if (c in KONS) {
        lepasTunda();
        if (suku && suku.v && !suku.f) { suku.tunda = KONS[c]; continue; }
        tutup(); suku = { c: KONS[c], v: 'a', f: '' };
      } else if (c === 'ᯀ' || c === 'ᯁ' || c === HURUF_I || c === HURUF_U) {
        lepasTunda(); tutup();
        suku = { c: '', v: c === HURUF_I ? 'i' : c === HURUF_U ? 'u' : 'a', f: '' };
      } else if (c === TOMPI && suku) {
        const ubah = x => (x === 'h' ? 'k' : x === 's' ? 'c' : x);
        if (suku.tunda) suku.tunda = ubah(suku.tunda); else suku.c = ubah(suku.c);
      } else if (c in VOK && suku) {
        lepasTunda(); suku.v = VOK[c];
      } else if ((c === '᯲' || c === '᯳') && suku) {
        if (suku.tunda) { suku.f += suku.tunda; delete suku.tunda; } else suku.v = '';
      } else if ((c === NG || c === H) && suku) {
        lepasTunda(); suku.f += c === NG ? 'ng' : 'h';
      } else if (/[᯼-᯿]/.test(c)) {
        lepasTunda(); tutup(); out += '.';
      } else {
        lepasTunda(); tutup(); out += c;
      }
    }
    lepasTunda(); tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Batak',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/batak',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraBatak = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; },
    alihAksara, analisis, balik, siapkan, latinRapi, aturRagam,
    get ragam() { return ragamAktif; },
    RAGAM, HURUF_I, HURUF_U, NG, H, TOMPI, TENTANG
  };
  if (typeof module !== 'undefined') module.exports = root.AksaraBatak;
})(typeof window !== 'undefined' ? window : globalThis);
