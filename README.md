# Kasir Kantin Sekolah

Proyek Python untuk tugas **Portfolio Semester 1 — Proyek Python Pilihanmu**.

- **Nama:** Ubaidillah Syifa Ahmad
- **Kelas:** XII B
- **Judul:** Kasir Kantin Sekolah

Program kasir berbasis teks untuk membantu petugas kantin mencatat transaksi, mengelola stok barang, menghitung diskon member dan promo, memproses pembayaran, serta menyimpan riwayat dan laporan pendapatan.

## Fitur

- Melihat daftar stok barang beserta harga.
- Transaksi baru: memilih beberapa barang, memeriksa stok, membatalkan item terakhir dengan `batal`, lalu menghitung total belanja.
- Diskon member 5% dan kode promo `HEMAT5K` dengan potongan Rp5.000.
- Pembayaran, kembalian, pengurangan stok, dan penyimpanan riwayat transaksi.
- Menambah stok barang.
- Laporan pendapatan: jumlah transaksi, total pendapatan, total barang terjual, barang terlaris, dan riwayat transaksi.
- Ringkasan sesi kasir saat program ditutup.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang. Buka terminal di folder proyek, lalu jalankan:

```bash
python3 kasir-kantin-sekolah.py
```

Ikuti petunjuk di layar dengan mengetik angka menu `1` sampai `5`.

- Saat transaksi, ketik nama barang sesuai daftar stok.
- Tekan Enter pada harga satuan untuk memakai harga default.
- Ketik `batal` untuk membatalkan barang terakhir.
- Kosongkan nama barang lalu tekan Enter untuk selesai memilih barang.

## File Penting

| File | Keterangan |
|---|---|
| [kasir-kantin-sekolah.py](kasir-kantin-sekolah.py) | Kode utama program kasir. |
| [stok_barang.txt](stok_barang.txt) | Menyimpan nama barang, stok, dan harga; berisi data stok yang dibaca dan diperbarui program. |
| [riwayat_transaksi.txt](riwayat_transaksi.txt) | Riwayat transaksi berhasil, diisi otomatis oleh program. |
| [LAPORAN_PORTFOLIO.md](LAPORAN_PORTFOLIO.md) | Laporan portfolio: identitas, deskripsi, alur program, kode, bukti pengujian, dan refleksi. |
| [PANDUAN_PRESENTASI.md](PANDUAN_PRESENTASI.md) | Naskah dan urutan demonstrasi untuk presentasi. |
| [backup_kasir-kantin-sekolah_fase2.py](backup_kasir-kantin-sekolah_fase2.py) | Arsip kode lama sebelum diperbaiki. |
| [bukti_01_menu_salah.png](bukti_01_menu_salah.png) | Screenshot bukti pengujian pilihan menu salah. |
| [bukti_02_lihat_stok.png](bukti_02_lihat_stok.png) | Screenshot bukti pengujian melihat daftar stok. |
