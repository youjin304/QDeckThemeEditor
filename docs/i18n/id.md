# Editor tema QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Terjemahan mesin. Lihat naskah asli bahasa Mandarin.


Pilih bahasa antarmuka di sudut kanan atas. Silakan gunakan QDeck 5.37 dan yang lebih baru untuk tata letak, kontrol, dan ikon status.

Versi kode sumber saat ini adalah **Editor Tema 1.1.0**。[Tipografi, ikon dan emotikon status v3](id/docs/Theme-v3.md) · [Panduan Pembuatan dan Kompatibilitas Tema Lapisan](id/docs/Theme-v2.md) · Versi pada halaman download tunduk pada tanda Rilis.

untuk [QDeck](https://github.com/youjin304/QDeck) Buat tema untuk versi 5.36.9 ke atas. Editor berjalan mandiri dan mendukung Windows x64. Gambar hanya diwarnai secara lokal.

[Unduh editor](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Unduh enam set templat](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Membuat Tutorial dan Daftar Ikon](id/docs/README.md) · [Versi dan checksum](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Pratinjau ringan tema Hutan Pinus](../preview.png)

## [Templat presentasi Natal Aiyin · v3](id/templates/anon-christmas/README.md)

Unduh versi standar, versi pernapasan, atau versi ikon murni, lalu impor ke tata letak kartu pengalaman, penggantian ikon karakter, ekspresi status, dan titik kontrol kepingan salju. Diperlukan editor dan program utama yang mendukung v3. Contohnya adalah karya penggemar tidak resmi, dan seni karakter tidak berlaku untuk lisensi kode sumber MIT repositori.

## Buatlah tema pertama Anda

1. Buka QDeckThemeEditor.exe, klik "Pilih Warna dari Gambar" atau pilih preset.
2. Alihkan pratinjau terang dan gelap. Anda dapat memodifikasi 19 warna setiap mode, mengganti ikon PNG di 16 posisi, dan mengatur jendela pop-up, sudut membulat, spasi, judul, dan animasi navigasi.
3. Isi nama tema, klik "Ekspor Tema" dan simpan sebagai .theme.json. Setelah editor ditutup, file yang diekspor dapat dibuka kembali untuk dimodifikasi.
4. Pilih file di "Pengaturan → Tema dan Warna → Impor Tema" di QDeck. Saat berbagi, kirimkan saja file ini.

## Pilih templat

| [Templat](../../templates) | Efek navigasi |
|---|---|
| topik saya | Warna default dan ikon statis |
| hutan pinus | Bernafas |
| bunga iris | melayang ringan |
| Sore Sakura, Bay, Karamel | statis |

Format topik v1 hingga v3 hanya berisi data. Efek dinamis dimainkan oleh QDeck dan tema tidak dapat memuat skrip atau mengakses perangkat keras. Matikan animasi antarmuka QDeck untuk menjeda.

## Jalankan dari sumber

Menggunakan Windows x64 dan Python 3.13, jalankan perintah berikut di root repositori.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

File yang dapat dieksekusi dihasilkan di `dist/QDeckThemeEditor.exe`. Selamat berbagi template melalui Pull Request. Harap lampirkan pratinjau yang dangkal dan gelap, versi yang berlaku, dan instruksi otorisasi materi.

## lisensi

Kode sumber proyek diadopsi [MIT](../../LICENSE). ikon tes ikuti [Lisensi Lucide](../../data/icons/lucide/LICENSE.txt)。[Deskripsi komponen pihak ketiga](id/THIRD_PARTY.md)。
