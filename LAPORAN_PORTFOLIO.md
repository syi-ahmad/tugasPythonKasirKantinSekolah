# Laporan Portofolio — Kasir Kantin Sekolah

## 1. Identitas

> Bagian ini sengaja dikosongkan. Isi dengan data kamu sendiri sebelum dikumpulkan.

| Keterangan | Isi |
|---|---|
| Nama Lengkap | ................................................ |
| Kelas | ................................................ |
| NIS / NIM | ................................................ |
| Nama Sekolah | ................................................ |
| Mata Pelajaran | ................................................ |
| Guru Pembimbing | ................................................ |
| Tanggal Pengumpulan | ................................................ |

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

> Bagian screenshot sengaja dikosongkan. Jalankan sendiri programnya, ambil screenshot terminal, lalu tempel di kolom yang tersedia (ganti tulisan pada kolom Screenshot). Jangan mengisi hasil yang tidak benar-benar kamu jalankan.

Saran nama file screenshot: `bukti_01_menu_salah.png`, `bukti_02_lihat_stok.png`, dan seterusnya.

| No | Skenario yang diuji | Contoh input / aksi | Hasil yang diharapkan | Screenshot |
|---|---|---|---|---|
| 1 | Pilihan menu salah | Pada menu utama ketik `9` | Muncul "Pilihan tidak valid. Masukkan angka 1 sampai 5.", lalu menu tampil lagi. | *(tempel screenshot di sini)* |
| 2 | Melihat stok | Pilih menu `2` | Daftar barang, stok, dan harga tampil. | *(tempel screenshot di sini)* |
| 3 | Menambah stok | Menu `3` → `Nasi Goreng` → `5` | Stok Nasi Goreng bertambah 5 dan tersimpan. Setelah program ditutup lalu dibuka lagi, stok tetap bertambah. | *(tempel screenshot di sini)* |
| 4 | Transaksi normal dan batal item terakhir | Menu `1` → `Nasi Goreng` → jumlah `2` → harga `12000` → `Es Teh` → jumlah `1` → harga `3000` → `batal` → `Es Teh` → jumlah `1` → harga `3000` → Enter | Es Teh pertama dibatalkan, lalu ditambahkan lagi. Subtotal Rp27.000. | *(tempel screenshot di sini)* |
| 5 | Diskon member dan promo HEMAT5K | Lanjutan nomor 4: member `ya`, promo `HEMAT5K`, bayar `30000` | Diskon member Rp1.350, diskon promo Rp5.000, total tagihan Rp20.650, kembalian Rp9.350, transaksi tersimpan. | *(tempel screenshot di sini)* |
| 6 | Jumlah melebihi stok | Menu `1` → `Nasi Goreng` → jumlah `99` | Muncul pesan stok tidak cukup dan program meminta jumlah lagi tanpa berhenti. | *(tempel screenshot di sini)* |
| 7 | Input bukan angka | Jumlah `dua`, harga `seribu`, atau uang bayar `abc` | Muncul "Input harus berupa angka bulat. Coba lagi." lalu program meminta input lagi. | *(tempel screenshot di sini)* |
| 8 | Pembayaran kurang | Beli 1 Nasi Goreng (jumlah `1`, harga Enter = Rp12.000), bayar `1000` | Muncul pesan uang kurang dan transaksi dibatalkan. Saat menu `2` dibuka, stok Nasi Goreng tidak berkurang. | *(tempel screenshot di sini)* |
| 9 | Kode promo salah | Isi kode promo `PROMO` | Muncul "Kode promo tidak valid." dan total tidak mendapat potongan promo. | *(tempel screenshot di sini)* |
| 10 | Laporan pendapatan setelah program dibuka ulang | Tutup program, jalankan lagi, pilih menu `4` | Jumlah transaksi, total pendapatan, total barang terjual, barang terlaris, dan riwayat transaksi tetap tampil. | *(tempel screenshot di sini)* |

## 6. Refleksi

> Jawab pertanyaan berikut dengan pengalamanmu sendiri setelah mengerjakan dan mencoba program ini.

1. Bagian mana dari program ini yang paling sulit kamu pahami atau kerjakan? Mengapa?
   - Jawaban:
     <br><br><br>

2. Bagaimana cara program memastikan barang yang dijual tidak melebihi stok yang tersedia?
   - Jawaban:
     <br><br><br>

3. Mengapa stok dan riwayat transaksi perlu disimpan ke file `.txt`? Apa yang terjadi jika tidak disimpan?
   - Jawaban:
     <br><br><br>

4. Di bagian mana `try-except` sangat membantu? Berikan satu contoh input salah yang berhasil ditangani program.
   - Jawaban:
     <br><br><br>

5. Apa perbedaan fungsi diskon member dan fungsi diskon promo pada program ini?
   - Jawaban:
     <br><br><br>

6. Jika kamu diberi kesempatan mengembangkan program lagi, fitur apa yang ingin kamu tambahkan? Jelaskan singkat alasannya.
   - Jawaban:
     <br><br><br>

7. Pelajaran apa yang kamu dapatkan tentang menulis program yang rapi dan mudah dibaca?
   - Jawaban:
     <br><br><br>
