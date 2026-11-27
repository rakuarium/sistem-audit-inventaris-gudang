"""Entry point aplikasi CLI Sistem Audit & Manajemen Inventaris Gudang."""

from inventaris_pkg import (
    baca_data_csv,
    simpan_laporan_json,
    hapus_duplikat_sku,
    filter_stok_kritis,
    rekapitulasi_inventaris,
    cari_by_kategori,
    validasi_input_angka,
)

DEFAULT_INPUT = "data/stok_gudang.csv"
DEFAULT_OUTPUT = "output/laporan_audit.json"


def tampilkan_tabel(daftar: list[dict], tampilkan_status: bool = False) -> None:
    """Mencetak daftar barang dalam format tabel rapi di CLI."""
    if not daftar:
        print("  (Tidak ada data yang ditampilkan)")
        return

    lebar = 90 if tampilkan_status else 78
    print("-" * lebar)
    header = f"{'SKU':<10} | {'Nama Barang':<25} | {'Kategori':<13} | {'Stok':>5} | {'Harga':>12}"
    if tampilkan_status:
        header += f" | {'Status':<8}"
    print(header)
    print("-" * lebar)

    for b in daftar:
        baris = (
            f"{b['sku']:<10} | {b['nama_barang'][:25]:<25} | "
            f"{b['kategori']:<13} | {b['stok']:>5} | Rp{b['harga_satuan']:>10,.0f}"
        )
        if tampilkan_status:
            baris += f" | {b.get('status_stok', '-'):<8}"
        print(baris)
    print("-" * lebar)


def main() -> None:
    """Fungsi utama alur interaktif CLI."""
    print("=== SISTEM AUDIT & MANAJEMEN INVENTARIS GUDANG ===")
    path_csv = input(f"Masukkan path file CSV [Enter untuk '{DEFAULT_INPUT}']: ").strip()
    if not path_csv:
        path_csv = DEFAULT_INPUT

    try:
        data_mentah, baris_rusak = baca_data_csv(path_csv)
    except (FileNotFoundError, ValueError) as err:
        print(f"\n[FATAL ERROR] {err}")
        return

    data_bersih, jumlah_duplikat = hapus_duplikat_sku(data_mentah)
    print(f"\n[INFO] Berhasil memuat {len(data_bersih)} SKU unik.")
    print(f"[INFO] Duplikat dihapus: {jumlah_duplikat} | Baris korup dilewati: {baris_rusak}")

    while True:
        print("\nMenu Operasi:")
        print("1. Tampilkan Semua Inventaris Bersih")
        print("2. Cek Barang Stok Kritis (Restock Alert)")
        print("3. Cari Barang Berdasarkan Kategori")
        print("4. Rekapitulasi & Ekspor Laporan ke JSON")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-4): ").strip()

        if pilihan == "1":
            tampilkan_tabel(data_bersih)

        elif pilihan == "2":
            batas = validasi_input_angka("Masukkan batas minimum stok aman (misal 10): ", min_val=1)
            kritis = filter_stok_kritis(data_bersih, batas)
            print(f"\nDitemukan {len(kritis)} barang dengan stok di bawah {batas}:")
            tampilkan_tabel(kritis, tampilkan_status=True)

        elif pilihan == "3":
            kategori = input("Masukkan nama kategori: ").strip()
            hasil_cari = cari_by_kategori(data_bersih, kategori)
            print(f"\nHasil pencarian kategori '{kategori}':")
            tampilkan_tabel(hasil_cari)

        elif pilihan == "4":
            batas = validasi_input_angka("Masukkan batas stok kritis untuk laporan (misal 10): ", min_val=1)
            laporan = rekapitulasi_inventaris(data_bersih, batas)
            lokasi = simpan_laporan_json(DEFAULT_OUTPUT, laporan)

            ringkasan = laporan["ringkasan"]
            print("\n=== RINGKASAN VALUASI GUDANG ===")
            print(f"Total Jenis SKU   : {ringkasan['total_jenis_sku']}")
            print(f"Total Fisik Unit  : {ringkasan['total_fisik_unit']} unit")
            print(f"Total Valuasi Aset: Rp{ringkasan['total_valuasi_aset']:,.0f}")
            print(f"Laporan JSON disimpan di: {lokasi}")

        elif pilihan == "0":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("[Peringatan] Pilihan menu tidak valid. Masukkan angka 0-4.")


if __name__ == "__main__":
    main()