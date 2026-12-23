# Editor tema QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Terjemahan mesin. Lihat naskah asli bahasa Mandarin.

Format tema v1 untuk QDeck 5.36.9 ke atas. Editor berjalan secara mandiri dan dapat ditutup setelah selesai.

![editor tema](../../../preview.png)

## Pembuatan pertama kali

1. Jalankan QDeckThemeEditor.exe dan pilih "Dapatkan Warna dari Gambar" atau klik serangkaian preset. Tersedia dalam format PNG, JPG, BMP, hingga 32 juta piksel. Gambar hanya diwarnai secara lokal, dan gambar asli tidak akan ditulis sesuai tema.
2. Alihkan pratinjau terang dan gelap. Memilih warna utama akan menghasilkan dua set warna yang serasi. Disarankan untuk menentukan warna utama terlebih dahulu, lalu menyesuaikan warna secara terpisah. Kedua mode diperbarui bersamaan saat Anda menyesuaikan spasi, judul, sudut membulat, dan efek dinamis.
3. "Ikon dan Jendela Pop-up" dapat menggantikan satu PNG dan menyesuaikan latar belakang, batas, dan sudut membulat dari jendela pop-up. "Selesai" kembali ke editor. Menyetel ulang akan menghapus semua substitusi dalam draf, harap ekspor versi yang ingin Anda simpan terlebih dahulu.
4. Setelah mengganti nama, klik "Ekspor Tema" dan simpan sebagai .theme.json. Buka di Pengaturan QDeck → Pencocokan Tema dan Warna → Impor Tema. File dapat diimpor ulang ke editor di masa mendatang untuk melanjutkan modifikasi. Silakan ekspor sebelum menutup editor, draf tidak akan disimpan secara otomatis.
5. Klik tombol terang ke gelap di bagian atas QDeck untuk melihat dua versi karya yang sama. Pilih warna terang bawaan, warna gelap atau ikuti sistem untuk keluar dari tema. Jika perintah penggantian dengan nama yang sama atau kontras rendah muncul selama impor, harap periksa pratinjau terlebih dahulu.

## Contoh dan berbagi

"Tema Saya" adalah template dasar. "Hutan Pinus" menggunakan pernapasan, "Iris" menggunakan cahaya mengambang, dan sisanya statis secara default. Saat menerbitkan karya Anda, disarankan untuk melampirkan dua tangkapan layar, dangkal dan gelap, versi yang berlaku, deskripsi efek dinamis, penulis, sumber materi, dan lisensi. Harap hanya membagikan ikon yang Anda punya izin untuk menggunakannya. Pengguna hanya membutuhkan file tema JSON.

## Membuat antarmuka v1

Batas file UTF-8 JSON adalah 256 KiB. Bidang yang wajib diisi adalah versi (bilangan bulat 1), nama (1 hingga 24 karakter yang dapat dicetak), terang, gelap, gaya, dan ikon. Bidang atau skrip yang tidak diketahui tidak akan dimuat. Dapat digunakan secara langsung[Templat dasar](../../../../templates/我的主题.theme.json)。

Angka 0, 1, dan 2 sudut, kepadatan, jenis, dan gaya popup sesuai dengan tiga roda gigi dari kecil hingga besar. Gerakan menggunakan 0 untuk mewakili statis, 1 untuk mewakili pernapasan ikon navigasi yang dipilih, dan 2 untuk mewakili cahaya yang mengambang. Animasi diperbarui setiap 50 milidetik, siklusnya kira-kira 3,2 detik. Animasi akan dijeda saat menarik kembali baki atau menutup antarmuka. Tema tidak mendukung skrip, video, dan referensi sumber eksternal.

Terang dan gelap masing-masing berisi warna di bawah ini dengan format #RRGGBB. Jendela pop-up mengacu pada jendela pop-up dan bilah prompt yang dibuat sendiri oleh QDeck. Jendela sistem Windows dikelola oleh sistem.

| Bidang | Tujuan |
|---|---|
| popup_bg | Latar belakang pop-up |
| popup_line | Batas jendela pop-up |
| bg | Halaman |
| card | kartu |
| soft | Kontrol |
| line | pembagi |
| text | Teks |
| muted | Teks bantu |
| accent | warna aksen |
| on_accent | teks tombol |
| selection | Pilih latar belakang |
| warning | peringatan |
| cpu | kurva CPU |
| gpu | GPU dan memori video |
| ram | memori fisik |
| pagefile | memori maya |
| ram_track | Slot bawah memori |
| pagefile_track | palung maya |
| gpu_track | Slot bawah memori |

## Ikon tombol opsional

ikon bisa menjadi objek kosong. Masing-masing item berikut dapat diganti secara terpisah. Ikon yang tidak ditentukan menggunakan gaya default. Disarankan menggunakan PNG persegi dengan background transparan serta lebar dan tinggi maksimal 4096 piksel. Ikon diskalakan dan dipusatkan serta diekspor sebagai string Base64 baris demi baris 48 × 48 piksel mentah RGBA8888. Ikon bersama terang dan gelap, disarankan untuk memeriksa visibilitas di kedua latar belakang.

| Bidang | lokasi |
|---|---|
| layout-dashboard | Ikhtisar |
| fan | kipas angin |
| keyboard | periferal |
| chart-no-axes-combined | sejarah |
| settings | pengaturan |
| circle-question-mark | Deskripsi |
| search | Cari |
| sun | beralih ke warna terang |
| moon | beralih ke gelap |
| fullscreen | layar penuh |
| compact | jendela kecil |
| model | Detail perangkat |
| ec | diagnosis EC |
| disclosure | Solusi kipas |
| touchpad | papan sentuh |
| camera | kamera |

## Membangun mandiri

Menggunakan Python 3.13, PySide6, dan PyInstaller 6 di Windows x64. Jalankan perintah berikut.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Dist/QDeckThemeEditor.exe yang dihasilkan dapat dijalankan secara mandiri. Kode sumber dilisensikan di bawah lisensi MIT yang menyertainya. Harap perhatikan juga lisensi untuk Qt, PySide6, dan komponen pihak ketiga lainnya saat mendistribusikan produk jadi.
