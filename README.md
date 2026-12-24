# Alih Aksara Batak

Kode sumber situs **[aksara.terus.in/batak](https://aksara.terus.in/batak/)**: alat gratis untuk menulis surat Batak (aksara Batak).

- **Alih aksara**: ubah tulisan Latin ke surat Batak dan sebaliknya, untuk lima ragam: Toba (bawaan), Karo, Simalungun, Angkola-Mandailing, dan Pakpak. Konsonan mati diberi pangolat (Karo dan Simalungun: panongonan), bunyi ng dan h di akhir suku kata memakai tandanya sendiri, dan vokal i dan u di awal suku kata terbuka memakai aksara i dan u. Angka tetap 0–9 karena surat Batak tidak punya angka.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen bersurat Batak, sisipkan gambar, lalu cetak atau simpan PDF. Ragamnya bisa dipilih per dokumen.
- **Umpasa**: umpasa dan ungkapan Batak, masing-masing dalam surat ragam asalnya.
- **Tabel huruf**: ina ni surat dan anak ni surat untuk ragam yang dipilih, tabel perbandingan lima ragam, dan bindu.

Aksara ditampilkan dengan font Noto Sans Batak.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraBatak.aturRagam('karo')` untuk mengganti ragam, atau opsi `{ ragam }` per panggilan). `index.html` dibangun oleh `_alat/buat-batak.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
