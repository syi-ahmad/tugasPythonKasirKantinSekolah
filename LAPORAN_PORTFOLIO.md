# Laporan Portofolio — Kasir Kantin Sekolah

## 1. Identitas

| Keterangan | Isi |
|---|---|
| Nama Lengkap | Ubaidillah Syifa Ahmad |
| Kelas | XII B |
| Judul Proyek | Kasir Kantin Sekolah |
| Tanggal Pengumpulan | 20 Desember 2026 |

## 2. Deskripsi Program

Kasir Kantin Sekolah adalah program Python sederhana berbasis teks untuk membantu petugas kantin mencatat barang yang dibeli, menghitung total belanja beserta diskon member 5% dan promo HEMAT5K, lalu memproses pembayaran dan kembalian. Program ini juga mengelola stok barang dan mencatat setiap transaksi berhasil ke file teks, sehingga laporan pendapatan tetap tersedia ketika program dijalankan kembali. Seluruh proses dibuat menggunakan materi Python dasar seperti perulangan, percabangan, fungsi, list, dictionary, file handling, dan try-except.

## 3. Flowchart / Alur Program

```mermaid
flowchart TD
    A([Mulai]) --> B[Baca data stok dari stok_barang.txt]
    B --> C[Tampilkan menu utama]
    C --> D{Pilih menu}
    D -->|1| E[Tampilkan stok dan input barang]
    E --> E1{Nama barang?}
    E1 -->|batal| E2[Batalkan item terakhir] --> E1
    E1 -->|kosong| F{Sudah ada item?}
    E1 -->|nama barang| E3{Barang ada dan stok cukup?}
    E3 -->|Tidak| E4[Tampilkan pesan] --> E1
    E3 -->|Ya| E5[Tambah ke daftar item] --> E1
    F -->|Tidak| C
    F -->|Ya| G[Hitung subtotal, diskon member 5%, dan promo HEMAT5K]
    G --> H[Input uang dibayarkan]
    H --> I{Uang cukup?}
    I -->|Tidak| J[Batalkan transaksi] --> C
    I -->|Ya| K[Kurangi stok, simpan stok dan riwayat transaksi] --> C
    D -->|2| L[Tampilkan daftar stok] --> C
    D -->|3| M[Tambah stok lalu simpan ke file] --> C
    D -->|4| N[Baca riwayat lalu tampilkan laporan pendapatan] --> C
    D -->|5| O[Tampilkan ringkasan sesi] --> P([Selesai])
```

Keterangan alur:

- Program selalu membaca `stok_barang.txt` terlebih dahulu, kemudian menampilkan menu utama di dalam perulangan `while`.
- Menu 1 menjalankan transaksi: input barang (bisa diulang atau dibatalkan dengan kata `batal`), cek stok, hitung diskon, lalu pembayaran.
- Jika pembayaran kurang, transaksi dibatalkan dan stok tidak berubah. Jika pembayaran cukup, stok dikurangi lalu data disimpan ke file.
- Menu 2 dan 3 digunakan untuk melihat dan menambah stok. Menu 4 membaca `riwayat_transaksi.txt` untuk menampilkan laporan.
- Menu 5 menampilkan ringkasan sesi kasir lalu menghentikan program.

## 4. Kode Program

Kode utama ada di file **`kasir-kantin-sekolah.py`**. Salinan kode lama sebelum diperbaiki disimpan di `backup_kasir-kantin-sekolah_fase2.py`.

Cara menjalankan program (jalankan dari folder proyek):

```bash
python3 kasir-kantin-sekolah.py
```

File pendukung:

| File | Fungsi |
|---|---|
| `kasir-kantin-sekolah.py` | Kode utama program kasir. |
| `stok_barang.txt` | Menyimpan nama barang, stok, dan harga. |
| `riwayat_transaksi.txt` | Menyimpan riwayat setiap transaksi yang berhasil. |
| `backup_kasir-kantin-sekolah_fase2.py` | Salinan kode lama sebelum dikembangkan. |

Daftar fungsi utama di dalam kode:

| Fungsi | Tugas |
|---|---|
| `input_angka` | Meminta input angka bulat dan mengulang jika input salah; bisa memakai nilai default dari harga stok. |
| `input_ya_tidak` | Meminta jawaban ya/tidak dan mengulang jika jawaban lain. |
| `muat_stok` | Membaca file stok menjadi dictionary. |
| `simpan_stok` | Menyimpan isi dictionary stok ke file teks. |
| `tampilkan_stok` | Menampilkan daftar stok dan harga. |
| `tambah_stok` | Menambah stok satu barang lalu menyimpannya. |
| `hitung_diskon_member` | Menghitung diskon member 5%. |
| `hitung_diskon_promo` | Menghitung diskon promo HEMAT5K. |
| `input_banyak_barang` | Meminta daftar barang yang dibeli, memeriksa stok, dan menangani `batal`. |
| `simpan_transaksi` | Menambahkan satu transaksi berhasil ke file riwayat. |
| `baca_riwayat` | Membaca file riwayat menjadi daftar transaksi. |
| `hitung_ringkasan` | Menghitung total pendapatan, jumlah barang terjual, dan barang terlaris dari daftar transaksi. |
| `tampilkan_laporan` | Menampilkan total pendapatan, jumlah transaksi, barang terjual, dan riwayat. |
| `proses_transaksi` | Menghitung diskon, memproses pembayaran, mengurangi stok, dan menyimpan transaksi. |
| `tampilkan_ringkasan_sesi` | Menampilkan ringkasan transaksi dan barang terlaris pada sesi kasir. |
| `main` | Menjalankan menu utama dengan perulangan `while`. |

Format file data:

- `stok_barang.txt` berisi baris `Nama Barang|Stok|Harga`, misalnya `Nasi Goreng|20|12000`. Untuk menambah jenis barang baru, tambahkan satu baris dengan format tersebut, lalu jalankan program.
- `riwayat_transaksi.txt` berisi blok transaksi: waktu transaksi, daftar barang, total, diskon, bayar, dan kembalian. File ini diisi otomatis oleh program.

### Pemenuhan syarat wajib

| Syarat | Pemenuhan di program |
|---|---|
| Perulangan `while` untuk menu/alur | Menu utama di `main()`, input angka, input barang, dan pembayaran. |
| `if`, `elif`, `else` | Percabangan menu di `main()`, validasi input, dan perhitungan diskon. |
| Minimal 3 fungsi ber-docstring | Ada 16 fungsi; docstring ditulis pada 6 fungsi: `muat_stok`, `input_banyak_barang`, `baca_riwayat`, `hitung_ringkasan`, `proses_transaksi`, dan `main`. |
| List, dict, atau tuple | `data_stok` (dict), `daftar_item` (list of dict), `transaksi_sesi` (list), `ringkasan` (dict), serta tuple `("ya", "y")` dan `("tidak", "t")`. |
| Membaca/menyimpan file `.txt` | `muat_stok`, `simpan_stok`, `simpan_transaksi`, dan `baca_riwayat`. |
| `try-except` | Di `input_angka`, `muat_stok`, `simpan_stok`, `simpan_transaksi`, dan `baca_riwayat`. |
| Variabel mudah dipahami | Nama seperti `daftar_item`, `data_stok`, `total`, `diskon_member`, `kembalian`. |
| Menghindari kode berulang | Input, simpan/baca file, dan perhitungan ringkasan laporan/sesi dibungkus fungsi; perhitungan ringkasan memakai `hitung_ringkasan`. |
| Input salah tidak membuat program berhenti | Semua input divalidasi dan diulang; file rusak/hilang ditangani dengan pesan. |

### Perubahan dari Fase 2

- File lama terduplikasi dan memiliki `except` tanpa `try`, sehingga tidak bisa dijalankan. Kode ditulis ulang dengan rapi dan salinan lama tetap disimpan sebagai backup.
- Input nama barang, jumlah, dan harga satuan tetap ada. Harga satuan bisa diketik manual, atau tekan Enter untuk memakai harga default dari `stok_barang.txt`.
- Fungsi diskon member yang sebelumnya sudah ada sekarang benar-benar dipakai: diskon 5% dihitung dari subtotal.
- Promo `HEMAT5K` memberi potongan Rp5.000 dan tidak bisa membuat total tagihan menjadi negatif.
- Barang yang dijual harus ada di daftar stok, jumlahnya tidak boleh melebihi stok, dan stok baru berkurang setelah pembayaran berhasil.
- Laporan pendapatan membaca file riwayat, sehingga data tetap ada setelah program ditutup dan dibuka lagi.

## 5. Bukti Pengujian

> Skenario 1–4 sudah memakai screenshot asli dari pengujian program. Skenario 5–12 masih berupa placeholder; jalankan sendiri skenario tersebut, ambil screenshot terminal, lalu ganti tulisan placeholder dengan gambar bukti yang sesuai. Jangan mengisi hasil yang tidak benar-benar dijalankan.

Screenshot bukti yang sudah tersedia: `bukti_01_menu_salah.png`, `bukti_02_lihat_stok.png`, `bukti_03_transaksi_berhasil.png`, dan `bukti_04_stok_setelah_restart.png`. Untuk skenario berikutnya, gunakan nama seperti `bukti_05_tambah_stok.png` dan seterusnya.

**Jumlah bukti screenshot asli:** 4 bukti. Laporan ini sudah memenuhi syarat minimal 3 bukti pengujian dari tugas.

| No | Skenario yang diuji | Contoh input / aksi | Hasil yang diharapkan | Screenshot |
|---|---|---|---|---|
| 1 | Pilihan menu salah | Pada menu utama ketik `7` | Muncul "Pilihan tidak valid. Masukkan angka 1 sampai 5.", lalu menu tampil lagi. | ![Bukti pilihan menu salah](bukti_01_menu_salah.png) |
| 2 | Melihat stok | Pilih menu `2` | Daftar barang, stok, dan harga tampil. | ![Bukti daftar stok](bukti_02_lihat_stok.png) |
| 3 | Transaksi berhasil (tanpa diskon) | Menu `1` → `es teh` → jumlah `1` → harga satuan langsung Enter (default Rp3.000) → Enter pada nama barang → member `tidak` → promo dikosongkan → bayar `5000` | Subtotal dan total tagihan Rp3.000, kembalian Rp2.000, lalu muncul pesan "Transaksi berhasil disimpan." | ![Bukti transaksi berhasil](bukti_03_transaksi_berhasil.png) |
| 4 | Stok tersimpan setelah program dijalankan ulang | Setelah transaksi Es Teh x1, keluar dari program lalu jalankan lagi `python3 kasir-kantin-sekolah.py` dan pilih menu `2` | Daftar stok menampilkan Es Teh tersisa 19 (sebelumnya 20), jadi pengurangan stok tersimpan ke `stok_barang.txt` dan tetap ada setelah restart. Ringkasan sesi sebelumnya juga menampilkan barang terlaris Es Teh (1 item). | ![Bukti stok setelah restart](bukti_04_stok_setelah_restart.png) |
| 5 | Menambah stok | Menu `3` → `Nasi Goreng` → `5` | Stok Nasi Goreng bertambah 5 dan tersimpan. Setelah program ditutup lalu dibuka lagi, stok tetap bertambah. | *(tempel screenshot di sini)* |
| 6 | Transaksi normal dan batal item terakhir | Menu `1` → `Nasi Goreng` → jumlah `2` → harga `12000` → `Es Teh` → jumlah `1` → harga `3000` → `batal` → `Es Teh` → jumlah `1` → harga `3000` → Enter | Es Teh pertama dibatalkan, lalu ditambahkan lagi. Subtotal Rp27.000. | *(tempel screenshot di sini)* |
| 7 | Diskon member dan promo HEMAT5K | Lanjutan nomor 6: member `ya`, promo `HEMAT5K`, bayar `30000` | Diskon member Rp1.350, diskon promo Rp5.000, total tagihan Rp20.650, kembalian Rp9.350, transaksi tersimpan. | *(tempel screenshot di sini)* |
| 8 | Jumlah melebihi stok | Menu `1` → `Nasi Goreng` → jumlah `99` | Muncul pesan stok tidak cukup dan program meminta jumlah lagi tanpa berhenti. | *(tempel screenshot di sini)* |
| 9 | Input bukan angka | Jumlah `dua`, harga `seribu`, atau uang bayar `abc` | Muncul "Input harus berupa angka bulat. Coba lagi." lalu program meminta input lagi. | *(tempel screenshot di sini)* |
| 10 | Pembayaran kurang | Beli 1 Nasi Goreng (jumlah `1`, harga Enter = Rp12.000), bayar `1000` | Muncul pesan uang kurang dan transaksi dibatalkan. Saat menu `2` dibuka, stok Nasi Goreng tidak berkurang. | *(tempel screenshot di sini)* |
| 11 | Kode promo salah | Isi kode promo `PROMO` | Muncul "Kode promo tidak valid." dan total tidak mendapat potongan promo. | *(tempel screenshot di sini)* |
| 12 | Laporan pendapatan setelah program dibuka ulang | Tutup program, jalankan lagi, pilih menu `4` | Jumlah transaksi, total pendapatan, total barang terjual, barang terlaris, dan riwayat transaksi tetap tampil. | *(tempel screenshot di sini)* |

## 6. Refleksi

1. Bagian mana dari program ini yang paling sulit kamu pahami atau kerjakan? Mengapa?
   - Jawaban: Bagian yang paling sulit adalah mencari letak error saat program dijalankan, karena pesan error belum tentu langsung menunjuk bagian kode yang bermasalah. Saya mengatasinya dengan membaca pesan error untuk mengetahui penyebabnya, lalu memeriksa kode yang berhubungan dengan error tersebut dan mencoba menjalankan program lagi.

2. Bagaimana cara program memastikan barang yang dijual tidak melebihi stok yang tersedia?
   - Jawaban: Program memeriksa apakah nama barang ada di `data_stok`. Untuk barang yang sama dalam satu transaksi, jumlah yang sudah dipilih dijumlahkan lalu dikurangkan dari stok. Jika sisa stok habis atau jumlah beli melebihi sisa stok, program menolak dan meminta jumlah lain. Stok baru dikurangi setelah pembayaran cukup, jadi transaksi yang dibatalkan tidak mengubah stok.

3. Mengapa stok dan riwayat transaksi perlu disimpan ke file `.txt`? Apa yang terjadi jika tidak disimpan?
   - Jawaban: Agar data stok dan riwayat transaksi tidak hilang saat program ditutup. Jika tidak disimpan ke file `.txt`, perubahan stok akan hilang dan laporan pendapatan tidak dapat membaca transaksi dari sesi sebelumnya.

4. Di bagian mana `try-except` sangat membantu? Berikan satu contoh input salah yang berhasil ditangani program.
   - Jawaban: `try-except` sangat membantu saat input bukan angka dan saat membaca atau menulis file. Contohnya, ketika jumlah beli diketik `dua`, program gagal mengubahnya menjadi bilangan bulat, menangkap error tersebut, lalu menampilkan "Input harus berupa angka bulat. Coba lagi." tanpa berhenti.

5. Apa perbedaan fungsi diskon member dan fungsi diskon promo pada program ini?
   - Jawaban: Diskon member diberikan jika pembeli member dan besarnya 5% dari subtotal. Diskon promo memakai kode `HEMAT5K`, nilainya tetap Rp5.000, dan hanya berlaku jika belanja setelah diskon member minimal Rp5.000. Jika kode promo salah atau syaratnya tidak terpenuhi, promo tidak diberikan.

6. Jika kamu diberi kesempatan mengembangkan program lagi, fitur apa yang ingin kamu tambahkan? Jelaskan singkat alasannya.
   - Jawaban: Saya ingin menambahkan fitur cetak struk dan pencatatan barang hilang atau kerugian stok. Struk berguna sebagai bukti belanja pembeli, sedangkan pencatatan barang hilang atau rusak membantu kasir mengetahui kerugian dan menjaga data stok tetap sesuai.

7. Pelajaran apa yang kamu dapatkan tentang menulis program yang rapi dan mudah dibaca?
   - Jawaban: Saya belajar bahwa nama variabel yang jelas, fungsi untuk tugas yang berulang, komentar secukupnya, dan docstring membuat program lebih mudah dibaca. Perulangan `while` paling bermanfaat karena dipakai untuk menjalankan menu dan meminta ulang input sampai benar.
