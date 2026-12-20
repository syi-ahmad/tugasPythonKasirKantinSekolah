from datetime import datetime

FILE_STOK = "stok_barang.txt"
FILE_RIWAYAT = "riwayat_transaksi.txt"


def input_angka(pesan, minimal=1, nilai_default=None):
    while True:
        teks = input(pesan).strip()
        if teks == "" and nilai_default is not None:
            return nilai_default
        try:
            angka = int(teks)
        except ValueError:
            print("Input harus berupa angka bulat. Coba lagi.")
            continue
        if angka < minimal:
            print(f"Angka minimal {minimal}. Coba lagi.")
            continue
        return angka


def input_ya_tidak(pesan):
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban in ("ya", "y"):
            return True
        if jawaban in ("tidak", "t"):
            return False
        print("Jawab dengan 'ya' atau 'tidak'.")


def muat_stok(nama_file):
    """Membaca data stok dari file teks."""
    data_stok = {}

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            for baris in file:
                baris = baris.strip()
                if baris == "" or baris.startswith("#"):
                    continue

                try:
                    nama, stok, harga = baris.split("|")
                    data_stok[nama.strip().title()] = {
                        "stok": int(stok),
                        "harga": int(harga),
                    }
                except ValueError:
                    print(f"Baris stok dilewati: {baris}")

    except FileNotFoundError:
        print(f"File '{nama_file}' belum ada. Data stok dimulai kosong.")
    except OSError:
        print(f"File '{nama_file}' tidak bisa dibaca.")

    return data_stok


def simpan_stok(nama_file, data_stok):
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            file.write("# Format: Nama Barang|Stok|Harga\n")
            for nama, info in data_stok.items():
                file.write(f"{nama}|{info['stok']}|{info['harga']}\n")
        return True
    except OSError:
        print("File stok gagal disimpan.")
        return False


def tampilkan_stok(data_stok):
    print("\n=== DAFTAR STOK BARANG ===")

    if not data_stok:
        print("Belum ada data stok. Isi file stok_barang.txt terlebih dahulu.")
        return

    for nomor, (nama, info) in enumerate(data_stok.items(), start=1):
        print(f"{nomor}. {nama} | stok: {info['stok']} | harga: Rp {info['harga']:,}")


def tambah_stok(data_stok):
    tampilkan_stok(data_stok)
    if not data_stok:
        return

    nama = input("\nNama barang yang ditambah stoknya: ").strip().title()
    if nama not in data_stok:
        print("Barang tidak ditemukan. Periksa daftar stok di atas.")
        return

    jumlah = input_angka("Jumlah stok tambahan: ", 1)
    data_stok[nama]["stok"] += jumlah

    if simpan_stok(FILE_STOK, data_stok):
        print(f"Stok {nama} sekarang {data_stok[nama]['stok']}.")


def hitung_diskon_member(subtotal, status_member):
    if status_member:
        return int(subtotal * 0.05)
    return 0


def hitung_diskon_promo(kode_promo, total_setelah_member):
    kode_promo = kode_promo.strip().upper()
    if kode_promo == "":
        return 0
    elif kode_promo != "HEMAT5K":
        print("Kode promo tidak valid.")
        return 0
    elif total_setelah_member < 5000:
        print("Promo HEMAT5K butuh belanja minimal Rp5.000 setelah diskon member.")
        return 0
    else:
        print("Kode promo HEMAT5K berhasil digunakan.")
        return 5000


def input_banyak_barang(data_stok):
    """Meminta daftar barang yang dibeli dan memeriksa stoknya."""
    daftar_item = []

    print("\nKetik nama barang sesuai daftar stok.")
    print("Ketik 'batal' untuk membatalkan barang terakhir.")
    print("Kosongkan nama barang lalu tekan Enter untuk selesai.")

    while True:
        nama = " ".join(input("\nNama barang: ").split()).title()

        if nama == "":
            break

        if nama.lower() == "batal":
            if daftar_item:
                item = daftar_item.pop()
                print(f"Barang '{item['nama']}' berhasil dibatalkan.")
            else:
                print("Belum ada barang yang bisa dibatalkan.")
            continue

        if nama not in data_stok:
            print("Barang tidak ada di daftar stok.")
            continue

        info = data_stok[nama]
        # Hitung barang yang sudah dipilih dalam transaksi ini
        sudah_dipilih = 0
        for item in daftar_item:
            if item["nama"] == nama:
                sudah_dipilih += item["jumlah"]

        sisa_stok = info["stok"] - sudah_dipilih
        if sisa_stok <= 0:
            print(f"Stok {nama} habis.")
            continue

        print(f"Harga {nama}: Rp {info['harga']:,} | stok tersedia: {sisa_stok}")
        jumlah = input_angka("Jumlah beli: ", 1)
        while jumlah > sisa_stok:
            print(f"Stok tidak cukup. Sisa stok {nama}: {sisa_stok}.")
            jumlah = input_angka("Jumlah beli: ", 1)

        harga = input_angka(
            f"Harga satuan (Rp) [Enter = {info['harga']:,}]: ",
            1,
            info["harga"],
        )
        daftar_item.append(
            {
                "nama": nama,
                "jumlah": jumlah,
                "harga": harga,
                "subtotal": jumlah * harga,
            }
        )
        print(f"Ditambahkan: {nama} x{jumlah} = Rp {jumlah * harga:,}")

    return daftar_item


def simpan_transaksi(nama_file, transaksi):
    try:
        with open(nama_file, "a", encoding="utf-8") as file:
            file.write(f"# Transaksi {transaksi['waktu']}\n")
            for item in transaksi["daftar_item"]:
                file.write(
                    f"{item['nama']}|{item['jumlah']}|"
                    f"{item['harga']}|{item['subtotal']}\n"
                )
            file.write(f"total={transaksi['total']}\n")
            file.write(f"diskon={transaksi['diskon']}\n")
            file.write(f"bayar={transaksi['bayar']}\n")
            file.write(f"kembalian={transaksi['kembalian']}\n\n")
        return True
    except OSError:
        print("Riwayat transaksi gagal disimpan.")
        return False


def baca_riwayat(nama_file):
    """Membaca riwayat transaksi dari file."""
    daftar_transaksi = []
    transaksi = None

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            for baris in file:
                baris = baris.strip()

                # Baris kosong menandai akhir satu transaksi
                if baris == "":
                    if transaksi is not None:
                        daftar_transaksi.append(transaksi)
                        transaksi = None
                elif baris.startswith("# Transaksi"):
                    transaksi = {
                        "waktu": baris.replace("# Transaksi", "").strip(),
                        "daftar_item": [],
                        "total": 0,
                        "diskon": 0,
                        "bayar": 0,
                        "kembalian": 0,
                    }
                elif transaksi is not None:
                    try:
                        if baris.startswith(
                            ("total=", "diskon=", "bayar=", "kembalian=")
                        ):
                            kunci, nilai = baris.split("=", 1)
                            transaksi[kunci] = int(nilai)
                        else:
                            nama, jumlah, harga, subtotal = baris.split("|")
                            transaksi["daftar_item"].append(
                                {
                                    "nama": nama,
                                    "jumlah": int(jumlah),
                                    "harga": int(harga),
                                    "subtotal": int(subtotal),
                                }
                            )
                    except ValueError:
                        print(f"Baris riwayat dilewati: {baris}")

        if transaksi is not None:
            daftar_transaksi.append(transaksi)

    except FileNotFoundError:
        pass
    except OSError:
        print("File riwayat tidak bisa dibaca.")

    return daftar_transaksi


def hitung_ringkasan(daftar_transaksi):
    """Menghitung total pendapatan, jumlah barang, dan barang terlaris."""
    total_pendapatan = 0
    total_barang = 0
    jumlah_per_barang = {}

    for transaksi in daftar_transaksi:
        total_pendapatan += transaksi["total"]
        for item in transaksi["daftar_item"]:
            total_barang += item["jumlah"]
            jumlah_per_barang[item["nama"]] = (
                jumlah_per_barang.get(item["nama"], 0) + item["jumlah"]
            )

    barang_terlaris = []
    jumlah_terbanyak = 0
    if jumlah_per_barang:
        jumlah_terbanyak = max(jumlah_per_barang.values())
        for nama, jumlah in jumlah_per_barang.items():
            if jumlah == jumlah_terbanyak:
                barang_terlaris.append(nama)

    return {
        "total_pendapatan": total_pendapatan,
        "total_barang": total_barang,
        "barang_terlaris": barang_terlaris,
        "jumlah_terbanyak": jumlah_terbanyak,
    }


def tampilkan_laporan(nama_file):
    daftar_transaksi = baca_riwayat(nama_file)

    print("\n=== LAPORAN PENDAPATAN ===")

    if not daftar_transaksi:
        print("Belum ada transaksi yang tersimpan.")
        return

    ringkasan = hitung_ringkasan(daftar_transaksi)

    print(f"Jumlah transaksi    : {len(daftar_transaksi)}")
    print(f"Total pendapatan    : Rp {ringkasan['total_pendapatan']:,}")
    print(f"Total barang terjual: {ringkasan['total_barang']} item")

    if ringkasan["barang_terlaris"]:
        print(
            f"Barang terlaris     : {', '.join(ringkasan['barang_terlaris'])} "
            f"({ringkasan['jumlah_terbanyak']} item)"
        )

    print("\n--- Riwayat Transaksi ---")
    for nomor, transaksi in enumerate(daftar_transaksi, start=1):
        print(f"{nomor}. {transaksi['waktu']}")
        for item in transaksi["daftar_item"]:
            print(f"   - {item['nama']} x{item['jumlah']} = Rp {item['subtotal']:,}")
        print(
            f"   Total: Rp {transaksi['total']:,} "
            f"| Diskon: Rp {transaksi['diskon']:,} "
            f"| Bayar: Rp {transaksi['bayar']:,} "
            f"| Kembalian: Rp {transaksi['kembalian']:,}"
        )


def proses_transaksi(data_stok, daftar_item):
    """Menghitung total, memproses pembayaran, dan menyimpan transaksi."""
    subtotal = 0
    for item in daftar_item:
        subtotal += item["subtotal"]

    print(f"\nSubtotal belanja : Rp {subtotal:,}")

    status_member = input_ya_tidak("Apakah pembeli member? (ya/tidak): ")
    diskon_member = hitung_diskon_member(subtotal, status_member)
    if diskon_member > 0:
        print(f"Diskon member 5% : Rp {diskon_member:,}")

    kode_promo = input("Kode promo (kosongkan jika tidak ada): ")
    diskon_promo = hitung_diskon_promo(kode_promo, subtotal - diskon_member)
    if diskon_promo > 0:
        print(f"Diskon promo     : Rp {diskon_promo:,}")

    total = subtotal - diskon_member - diskon_promo
    print(f"Total tagihan    : Rp {total:,}")

    bayar = input_angka("Jumlah uang dibayarkan (Rp): ", 1)
    if bayar < total:
        print(f"Uang kurang Rp {total - bayar:,}. Transaksi dibatalkan.")
        return None

    kembalian = bayar - total
    print(f"Kembalian        : Rp {kembalian:,}")

    # Stok baru dikurangi setelah pembayaran cukup
    for item in daftar_item:
        data_stok[item["nama"]]["stok"] -= item["jumlah"]

    if not simpan_stok(FILE_STOK, data_stok):
        for item in daftar_item:
            data_stok[item["nama"]]["stok"] += item["jumlah"]
        print("Transaksi dibatalkan karena stok gagal disimpan.")
        return None

    transaksi = {
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "daftar_item": daftar_item,
        "diskon": diskon_member + diskon_promo,
        "total": total,
        "bayar": bayar,
        "kembalian": kembalian,
    }

    if not simpan_transaksi(FILE_RIWAYAT, transaksi):
        # Kembalikan stok jika riwayat gagal disimpan
        for item in daftar_item:
            data_stok[item["nama"]]["stok"] += item["jumlah"]
        simpan_stok(FILE_STOK, data_stok)
        print("Transaksi dibatalkan karena riwayat gagal disimpan.")
        return None

    return transaksi


def tampilkan_ringkasan_sesi(daftar_transaksi):
    print("\n=== RINGKASAN SESI KASIR ===")

    if not daftar_transaksi:
        print("Belum ada transaksi berhasil pada sesi ini.")
        return

    ringkasan = hitung_ringkasan(daftar_transaksi)

    print(f"Transaksi berhasil  : {len(daftar_transaksi)}")
    print(f"Total pendapatan    : Rp {ringkasan['total_pendapatan']:,}")
    print(f"Total barang terjual: {ringkasan['total_barang']} item")

    if ringkasan["barang_terlaris"]:
        print(
            f"Barang terlaris     : {', '.join(ringkasan['barang_terlaris'])} "
            f"({ringkasan['jumlah_terbanyak']} item)"
        )


def main():
    """Menjalankan menu utama kasir sampai pengguna memilih keluar."""
    data_stok = muat_stok(FILE_STOK)
    transaksi_sesi = []

    print("=== PROGRAM KASIR KANTIN SEKOLAH ===")
    print("Selamat datang! Pilih menu dengan mengetik angka.")

    # Menu ditampilkan berulang sampai kasir memilih keluar
    while True:
        print("\n--- MENU UTAMA ---")
        print("1. Transaksi baru")
        print("2. Lihat stok barang")
        print("3. Tambah stok barang")
        print("4. Laporan pendapatan")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            print("\n--- TRANSAKSI BARU ---")
            tampilkan_stok(data_stok)
            daftar_item = input_banyak_barang(data_stok)

            if not daftar_item:
                print("Tidak ada barang yang dicatat. Kembali ke menu.")
                continue

            transaksi = proses_transaksi(data_stok, daftar_item)
            if transaksi is not None:
                transaksi_sesi.append(transaksi)
                print("Transaksi berhasil disimpan.")

        elif pilihan == "2":
            tampilkan_stok(data_stok)

        elif pilihan == "3":
            tambah_stok(data_stok)

        elif pilihan == "4":
            tampilkan_laporan(FILE_RIWAYAT)

        elif pilihan == "5":
            tampilkan_ringkasan_sesi(transaksi_sesi)
            print("\nKasir ditutup. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    main()
