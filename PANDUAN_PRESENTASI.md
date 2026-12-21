# Panduan Presentasi Video — Kasir Kantin Sekolah

Durasi target: **sekitar 3 menit**.

Sebelum merekam:

- Buka terminal di folder proyek, lalu jalankan `python3 kasir-kantin-sekolah.py`.
- Perbesar ukuran huruf terminal agar mudah dibaca di video.
- Tutup notifikasi atau aplikasi lain yang bisa mengganggu rekaman.
- Sebelum mencoba demonstrasi, salin dulu file `stok_barang.txt` dan `riwayat_transaksi.txt` ke folder cadangan. Setelah selesai merekam atau mencoba, kembalikan salinan cadangan tersebut agar data asli tidak berubah.

## Naskah Presentasi (Sekitar 3 Menit)

### Pembukaan (0:00–0:20)

"Selamat pagi, Bapak/Ibu guru dan teman-teman. Nama saya Ubaidillah Syifa Ahmad, dari kelas XII B. Pada video ini saya akan memperkenalkan dan mendemonstrasikan program Python sederhana yang saya buat, yaitu **Kasir Kantin Sekolah**."

### Tujuan Program (0:20–0:40)

"Program ini dibuat untuk membantu petugas kantin mencatat penjualan dengan lebih cepat dan rapi. Program akan menghitung total belanja, diskon, pembayaran, dan kembalian. Selain itu, program juga menyimpan data stok dan riwayat transaksi, sehingga laporan pendapatan bisa dilihat kembali kapan saja tanpa harus menghitung manual."

### Fitur Utama (0:40–1:15)

"Di menu utama ada lima pilihan. Fitur utamanya adalah transaksi. Kasir memasukkan nama barang, jumlah, dan harga satuan sesuai daftar stok. Harga satuan bisa diketik manual, atau langsung tekan Enter untuk memakai harga default. Kalau ada salah input, barang terakhir bisa dibatalkan dengan mengetik `batal`. Program juga menyediakan diskon member lima persen dan kode promo `HEMAT5K` dengan potongan lima ribu rupiah. Setelah itu, program menampilkan total tagihan, meminta jumlah uang yang dibayarkan, lalu menghitung kembalian. Transaksi yang berhasil akan langsung disimpan ke riwayat."

### Fitur Tambahan 1: Manajemen Stok (1:15–1:45)

"Fitur tambahan yang pertama adalah manajemen stok. Setiap barang memiliki stok dan harga yang tersimpan di file `stok_barang.txt`. Lewat menu dua, kasir bisa melihat daftar stok. Lewat menu tiga, kasir bisa menambah stok barang. Program akan menolak jumlah pembelian yang melebihi stok, dan stok baru berkurang setelah pembayaran berhasil. Jadi, kalau transaksi dibatalkan, stok tidak ikut berkurang."

### Fitur Tambahan 2: Laporan Pendapatan (1:45–2:10)

"Fitur tambahan yang kedua adalah laporan pendapatan. Lewat menu empat, program membaca riwayat transaksi, lalu menampilkan jumlah transaksi, total pendapatan, total barang terjual, barang terlaris, dan daftar riwayat transaksi. Karena datanya tersimpan di file, laporan ini tetap tersedia walaupun program ditutup lalu dijalankan kembali."

### Penjelasan Penyimpanan Data (2:10–2:25)

"Program ini menggunakan dua file teks. File pertama, `stok_barang.txt`, menyimpan nama barang, stok, dan harga. File kedua, `riwayat_transaksi.txt`, menyimpan setiap transaksi yang berhasil. Program membaca dan menulis file tersebut dengan bantuan `try-except`, sehingga jika ada input salah atau file bermasalah, program tetap memberi pesan dan tidak langsung berhenti."

### Penutup (2:25–2:55)

"Program ini dibangun menggunakan materi Python dasar, yaitu perulangan `while`, percabangan `if`, `elif`, dan `else`, fungsi dengan docstring, list dan dictionary, pengolahan file teks, serta `try-except`. Program ini masih sederhana dan bisa dikembangkan lagi, misalnya dengan fitur menambah barang baru, mencetak struk, atau mencatat barang hilang dan kerugian stok. Terima kasih sudah menonton. Wassalamualaikum warahmatullahi wabarakatuh."

## Urutan Demonstrasi Program

Lakukan demonstrasi sambil membaca naskah di atas. Jika waktu hampir habis, pilih 2–3 contoh input salah saja.

1. **Jalankan program** dengan perintah `python3 kasir-kantin-sekolah.py`.
2. **Menu `2` — Lihat stok.** Tunjukkan daftar barang, stok, dan harga.
3. **Menu `1` — Transaksi baru.** Ikuti contoh input benar berikut:
   - `Nasi Goreng` → jumlah `2` → harga satuan langsung Enter (memakai default Rp12.000)
   - `Es Teh` → jumlah `1` → harga satuan langsung Enter (memakai default Rp3.000)
   - `batal` → tunjukkan bahwa Es Teh terakhir dibatalkan
   - `Es Teh` → jumlah `1` → harga satuan langsung Enter
   - Tekan Enter pada nama barang untuk selesai
   - Member: `ya` → diskon 5%
   - Kode promo: `HEMAT5K` → diskon Rp5.000
   - Uang dibayarkan: `30000`
4. **Tunjukkan hasil perhitungan:** subtotal Rp27.000, diskon member Rp1.350, diskon promo Rp5.000, total tagihan Rp20.650, dan kembalian Rp9.350.
5. **Demonstrasi input salah (pilih 2–3 saja):**
   - Menu utama: ketik `7` → muncul pesan pilihan tidak valid.
   - Saat transaksi: jumlah `dua` → muncul pesan harus angka bulat.
   - Jumlah `99` → muncul pesan stok tidak cukup.
   - Harga satuan `seribu` → muncul pesan harus angka bulat.
   - Member dijawab `mungkin` → program meminta jawaban `ya` atau `tidak`.
   - Kode promo `PROMO` → muncul pesan kode promo tidak valid.
   - Uang bayar `abc` → muncul pesan harus angka bulat.
   - Uang bayar `1000` → transaksi dibatalkan karena uang kurang.

   Urutan lengkap untuk mendemonstrasikan input salah: menu `1` → `Nasi Goreng` → jumlah `99` (ditolak) → jumlah `1` → harga `seribu` (ditolak) → harga langsung Enter → Enter pada nama barang → member `mungkin` (ditolak) → `tidak` → promo `PROMO` (ditolak) → uang bayar `1000` (transaksi dibatalkan).

6. **Menu `2` lagi.** Tunjukkan stok Nasi Goreng tetap 18 setelah transaksi pertama dan tidak berkurang karena transaksi yang gagal.
7. **Menu `3` — Tambah stok.** Tambahkan stok `Nasi Goreng` sebanyak `5`, lalu tunjukkan stoknya menjadi 23.
8. **Menu `4` — Laporan pendapatan.** Tunjukkan jumlah transaksi, total pendapatan, total barang terjual, barang terlaris, dan riwayat transaksi.
9. **Menu `5` — Keluar.** Tunjukkan ringkasan sesi kasir.
10. **Opsional jika waktu cukup:** jalankan ulang program, lalu pilih menu `2` dan menu `4` untuk membuktikan bahwa stok dan riwayat transaksi tetap tersimpan.

## Contoh Input yang Benar

| Bagian | Input yang diketik | Hasil |
|---|---|---|
| Menu utama | `2` | Daftar stok dan harga tampil. |
| Nama barang | `Nasi Goreng` | Harga default dan stok tersedia tampil. |
| Jumlah beli | `2` | Nasi Goreng x2 ditambahkan. |
| Harga satuan | `12000` atau langsung Enter | Harga satuan memakai Rp12.000; subtotal Rp24.000. |
| Nama barang | `Es Teh` | Harga default dan stok tersedia tampil. |
| Jumlah beli | `1` | Es Teh x1 ditambahkan. |
| Harga satuan | `3000` atau langsung Enter | Harga satuan memakai Rp3.000; subtotal Rp3.000. |
| Nama barang | `batal` | Es Teh terakhir dibatalkan. |
| Nama barang | `Es Teh` → jumlah `1` → harga Enter | Es Teh ditambahkan lagi. |
| Nama barang | Langsung tekan Enter | Input barang selesai, lanjut ke pembayaran. |
| Status member | `ya` | Diskon member 5% = Rp1.350. |
| Kode promo | `HEMAT5K` | Diskon promo = Rp5.000. |
| Uang dibayarkan | `30000` | Total tagihan Rp20.650, kembalian Rp9.350. |
| Tambah stok | `3` → `Nasi Goreng` → `5` | Stok Nasi Goreng bertambah 5. |

## Contoh Input yang Salah dan Respons Program

| Bagian | Input salah | Respons program |
|---|---|---|
| Menu utama | `7` | Pilihan tidak valid. Masukkan angka 1 sampai 5. |
| Nama barang | `Pizza` | Barang tidak ada di daftar stok. |
| Jumlah beli | `dua` | Input harus berupa angka bulat. Coba lagi. |
| Jumlah beli | `99` (melebihi stok) | Stok tidak cukup. Sisa stok Nasi Goreng: 18. |
| Harga satuan | `seribu` | Input harus berupa angka bulat. Coba lagi. |
| Jawaban member | `mungkin` | Jawab dengan 'ya' atau 'tidak'. |
| Kode promo | `PROMO` | Kode promo tidak valid. |
| Kode promo | `HEMAT5K` saat belanja di bawah Rp5.000 | Promo HEMAT5K butuh belanja minimal Rp5.000 setelah diskon member. |
| Uang dibayarkan | `abc` | Input harus berupa angka bulat. Coba lagi. |
| Uang dibayarkan | `1000` (kurang dari total) | Uang kurang Rp11.000. Transaksi dibatalkan. |
| Tambah stok | Nama barang yang tidak ada | Barang tidak ditemukan. Periksa daftar stok di atas. |

## Penjelasan Penyimpanan Data (Bahan Jika Ditanya)

- **`stok_barang.txt`** dibaca saat program pertama kali dijalankan. Isinya berupa baris `Nama Barang|Stok|Harga`. Harga di file ini menjadi harga default saat transaksi; kasir tetap bisa mengetik harga lain jika diperlukan. Setelah transaksi berhasil atau stok ditambah, file ini ditulis ulang dengan data stok terbaru.
- **`riwayat_transaksi.txt`** diisi otomatis setiap ada transaksi berhasil. Satu transaksi berisi waktu, daftar barang, total, diskon, bayar, dan kembalian. Menu laporan membaca file ini untuk menghitung total pendapatan, jumlah transaksi, dan total barang terjual.
- Transaksi yang dibatalkan karena uang kurang atau stok tidak cukup **tidak** mengubah stok dan **tidak** ditulis ke riwayat.
- Jika ingin menambah jenis barang baru, tambahkan satu baris di `stok_barang.txt` dengan format `Nama Barang|Stok|Harga`, lalu jalankan program.

## Tips Saat Merekam

- Bicaralah perlahan dan tidak perlu terburu-buru. Jeda saat mengetik input adalah hal yang wajar.
- Tunjukkan layar terminal dengan jelas saat hasil perhitungan dan laporan muncul.
- Jika ada input salah yang tidak sengaja terjadi saat rekaman, tidak perlu panik: jelaskan saja bahwa program memang dirancang mengulang input dan tidak berhenti.
- Akhiri video dengan menampilkan ringkasan sesi kasir atau laporan pendapatan.
