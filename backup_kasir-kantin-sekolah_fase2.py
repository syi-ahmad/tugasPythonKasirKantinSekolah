
def input_angka_positif(pesan):
    while True:
        try:
            angka = float(input(pesan))
            if angka <= 0:
                print("Angka harus lebih dari 0!")
                continue
            return angka
        except ValueError:
            print("Input harus berupa angka!")


def hitung_diskon(total_belanja, status_member):
    if status_member.strip().lower() == "ya":
        return total_belanja * 0.05
    return 0


def input_banyak_barang():
    daftar_item = []

    while True:
        nama_mentah = input(
            "\nNama barang (kosongkan & Enter untuk selesai): "
        )
        nama_barang = " ".join(nama_mentah.split()).title()

        if nama_barang.lower() == "batal":
            if daftar_item:
                barang_batal = daftar_item.pop()
                print(
                    f"Barang '{barang_batal[0]}' berhasil dibatalkan."
                )
            else:
                print("Belum ada barang yang bisa dibatalkan.")
            continue

        if nama_barang == "":
            break

        qty = input_angka_positif("Jumlah          : ")
        harga = input_angka_positif("Harga Satuan (Rp): ")

        subtotal = qty * harga
        daftar_item.append([nama_barang, qty, harga, subtotal])

        print(
            f"-> Ditambahkan: {nama_barang} x{qty:.0f} "
            f"= Rp {subtotal:,.0f}"
        )

    return daftar_item


def simpan_riwayat(nama_file, daftar_item, total_akhir):
    with open(nama_file, "a", encoding="utf-8") as file:
        file.write("=== Transaksi ===\n")

        for nama, qty, harga, subtotal in daftar_item:
            file.write(
                f"{nama} x{qty:.0f} @ Rp {harga:,.0f} "
                f"= Rp {subtotal:,.0f}\n"
            )

        file.write(f"Total Akhir: Rp {total_akhir:,.0f}\n\n")


def tampilkan_ringkasan_harian(nama_file):
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            isi_file = file.read()

        jumlah_transaksi = isi_file.count("Transaksi")
        print(
            f"Hari ini ada {jumlah_transaksi} transaksi. "
            "Terima kasih!"
        )
def input_angka_positif(pesan):
    while True:
        try:
            angka = float(input(pesan))
            if angka <= 0:
                print("Angka harus lebih dari 0!")
                continue
            return angka
        except ValueError:
            print("Input harus berupa angka!")


def hitung_diskon(total_belanja, status_member):
    if status_member.strip().lower() == "ya":
        return total_belanja * 0.05
    return 0


def input_banyak_barang():
    daftar_item = []

    while True:
        nama_mentah = input(
            "\nNama barang (kosongkan & Enter untuk selesai): "
        )
        nama_barang = " ".join(nama_mentah.split()).title()

        if nama_barang.lower() == "batal":
            if daftar_item:
                barang_batal = daftar_item.pop()
                print(
                    f"Barang '{barang_batal[0]}' berhasil dibatalkan."
                )
            else:
                print("Belum ada barang yang bisa dibatalkan.")
            continue

        if nama_barang == "":
            break

        qty = input_angka_positif("Jumlah          : ")
        harga = input_angka_positif("Harga Satuan (Rp): ")

        subtotal = qty * harga
        daftar_item.append([nama_barang, qty, harga, subtotal])

        print(
            f"-> Ditambahkan: {nama_barang} x{qty:.0f} "
            f"= Rp {subtotal:,.0f}"
        )

    return daftar_item


def simpan_riwayat(nama_file, daftar_item, total_akhir):
    with open(nama_file, "a", encoding="utf-8") as file:
        file.write("=== Transaksi ===\n")

        for nama, qty, harga, subtotal in daftar_item:
            file.write(
                f"{nama} x{qty:.0f} @ Rp {harga:,.0f} "
                f"= Rp {subtotal:,.0f}\n"
            )

        file.write(f"Total Akhir: Rp {total_akhir:,.0f}\n\n")


def tampilkan_ringkasan_harian(nama_file):
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            isi_file = file.read()

        jumlah_transaksi = isi_file.count("Transaksi")
        print(
            f"Hari ini ada {jumlah_transaksi} transaksi. "
            "Terima kasih!"
        )

    except FileNotFoundError:
        print("Belum ada riwayat transaksi hari ini.")


def main():
    NAMA_FILE_RIWAYAT = "riwayat_transaksi.txt"
    semua_barang_terjual = []

    print("=== PROGRAM KASIR KANTIN SEKOLAH (FASE 2) ===")

    while True:
        print("\n--- Pembeli Baru ---")
        daftar_item = input_banyak_barang()

        if not daftar_item:
            print("Tidak ada barang dicatat untuk pembeli ini.")
        else:
            subtotal_total = 0

            for item in daftar_item:
                subtotal_total += item[3]

            status_member = input(
                "Apakah santri/member? (ya/tidak): "
            ).strip().lower()
            
            # Kode promo hemat5k
            kode_promo = input(
                "Masukkan kode promo (kosongkan jika tidak ada): "
            ).strip().lower()
            
            diskon_promo = 0
            if kode_promo == "hemat5k":
                diskon_promo = 5000
                print("✓ Kode promo 'hemat5k' berhasil digunakan!")
            elif kode_promo != "":
                print("✗ Kode promo tidak valid.")
            
            total_akhir = subtotal_total - diskon_promo

            print(f"\nTotal Belanja : Rp {subtotal_total:,.0f}")
            if diskon_promo > 0:
                print(f"Diskon Promo  : Rp {diskon_promo:,.0f}")
            print(f"Total Tagihan : Rp {total_akhir:,.0f}")

            bayar = input_angka_positif(
                "Jumlah Uang Dibayarkan (Rp): "
            )

            if bayar >= total_akhir:
                kembalian = bayar - total_akhir
                print(f"Kembalian: Rp {kembalian:,.0f}")

                simpan_riwayat(
                    NAMA_FILE_RIWAYAT,
                    daftar_item,
                    total_akhir
                )

                for item in daftar_item:
                    semua_barang_terjual.append(item[0])

                print(
                    f"Transaksi tersimpan di "
                    f"'{NAMA_FILE_RIWAYAT}'."
                )
            else:
                print(
                    "Transaksi dibatalkan "
                    "(pembayaran kurang/tidak valid)."
                )

        lagi = input(
            "\nLayani pembeli lagi? (ya/tidak): "
        ).strip().lower()

        if lagi != "ya":
            print("\n=== RINGKASAN AKHIR HARI ===")

            tampilkan_ringkasan_harian(
                NAMA_FILE_RIWAYAT
            )

            if semua_barang_terjual:
                nama_barang_unik = list(
                    dict.fromkeys(semua_barang_terjual)
                )

                jumlah_terjual = [
                    semua_barang_terjual.count(nama)
                    for nama in nama_barang_unik
                ]

                jumlah_maksimum = max(jumlah_terjual)

                barang_terlaris = [
                    nama_barang_unik[i]
                    for i in range(len(nama_barang_unik))
                    if jumlah_terjual[i] == jumlah_maksimum
                ]

                print(
                    f"Barang paling sering dibeli: "
                    f"{', '.join(barang_terlaris)} "
                    f"({jumlah_maksimum} kali)"
                )
            else:
                print("Belum ada barang yang berhasil terjual.")

            print(
                "\nKasir ditutup. "
                "Syukron wa Jazaakumullahu Khairan!"
            )
            break


if __name__ == "__main__":
    main()


    except FileNotFoundError:
        print("Belum ada riwayat transaksi hari ini.")


def main():
    NAMA_FILE_RIWAYAT = "riwayat_transaksi.txt"
    semua_barang_terjual = []

    print("=== PROGRAM KASIR KANTIN SEKOLAH (FASE 2) ===")

    while True:
        print("\n--- Pembeli Baru ---")
        daftar_item = input_banyak_barang()

        if not daftar_item:
            print("Tidak ada barang dicatat untuk pembeli ini.")
        else:
            subtotal_total = 0

            for item in daftar_item:
                subtotal_total += item[3]

            status_member = input(
                "Apakah santri/member? (ya/tidak): "
            ).strip().lower()
            
            # Kode promo hemat5k
            kode_promo = input(
                "Masukkan kode promo (kosongkan jika tidak ada): "
            ).strip().lower()
            
            diskon_promo = 0
            if kode_promo == "hemat5k":
                diskon_promo = 5000
                print("✓ Kode promo 'hemat5k' berhasil digunakan!")
            elif kode_promo != "":
                print("✗ Kode promo tidak valid.")
            
            total_akhir = subtotal_total - diskon_promo

            print(f"\nTotal Belanja : Rp {subtotal_total:,.0f}")
            if diskon_promo > 0:
                print(f"Diskon Promo  : Rp {diskon_promo:,.0f}")
            print(f"Total Tagihan : Rp {total_akhir:,.0f}")

            bayar = input_angka_positif(
                "Jumlah Uang Dibayarkan (Rp): "
            )

            if bayar >= total_akhir:
                kembalian = bayar - total_akhir
                print(f"Kembalian: Rp {kembalian:,.0f}")

                simpan_riwayat(
                    NAMA_FILE_RIWAYAT,
                    daftar_item,
                    total_akhir
                )

                for item in daftar_item:
                    semua_barang_terjual.append(item[0])

                print(
                    f"Transaksi tersimpan di "
                    f"'{NAMA_FILE_RIWAYAT}'."
                )
            else:
                print(
                    "Transaksi dibatalkan "
                    "(pembayaran kurang/tidak valid)."
                )

        lagi = input(
            "\nLayani pembeli lagi? (ya/tidak): "
        ).strip().lower()

        if lagi != "ya":
            print("\n=== RINGKASAN AKHIR HARI ===")

            tampilkan_ringkasan_harian(
                NAMA_FILE_RIWAYAT
            )

            if semua_barang_terjual:
                nama_barang_unik = list(
                    dict.fromkeys(semua_barang_terjual)
                )

                jumlah_terjual = [
                    semua_barang_terjual.count(nama)
                    for nama in nama_barang_unik
                ]

                jumlah_maksimum = max(jumlah_terjual)

                barang_terlaris = [
                    nama_barang_unik[i]
                    for i in range(len(nama_barang_unik))
                    if jumlah_terjual[i] == jumlah_maksimum
                ]

                print(
                    f"Barang paling sering dibeli: "
                    f"{', '.join(barang_terlaris)} "
                    f"({jumlah_maksimum} kali)"
                )
            else:
                print("Belum ada barang yang berhasil terjual.")

            print(
                "\nKasir ditutup. "
                "Syukron wa Jazaakumullahu Khairan!"
            )
            break


if __name__ == "__main__":
    main()
