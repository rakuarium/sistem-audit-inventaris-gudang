"""Module pemrosesan data inventaris menggunakan list, dict, set, dan comprehension."""


def hapus_duplikat_sku(daftar_barang: list[dict]) -> tuple[list[dict], int]:
    """
    Menghapus item duplikat berdasarkan SKU menggunakan struktur data set.

    Args:
        daftar_barang: List dictionary barang.

    Returns:
        Tuple berisi (list barang unik, jumlah duplikat yang dihapus).
    """
    sku_tercatat: set[str] = set()
    hasil_unik: list[dict] = []
    jumlah_duplikat = 0

    for item in daftar_barang:
        sku = item["sku"]
        if sku not in sku_tercatat:
            sku_tercatat.add(sku)
            hasil_unik.append(item)
        else:
            jumlah_duplikat += 1

    return hasil_unik, jumlah_duplikat


def filter_stok_kritis(daftar_barang: list[dict], batas_aman: int = 10) -> list[dict]:
    """
    Memfilter barang dengan stok di bawah batas aman menggunakan list comprehension.

    Args:
        daftar_barang: List dictionary barang unik.
        batas_aman: Ambang batas minimum stok aman.

    Returns:
        List barang yang perlu segera di-restock beserta label statusnya.
    """
    return [
        {
            **item,
            "status_stok": "HABIS" if item["stok"] == 0 else "KRITIS",
        }
        for item in daftar_barang
        if item["stok"] < batas_aman
    ]


def cari_by_kategori(daftar_barang: list[dict], kategori: str) -> list[dict]:
    """
    Mencari barang berdasarkan nama kategori (case-insensitive).

    Args:
        daftar_barang: List dictionary barang.
        kategori: Nama kategori yang dicari.

    Returns:
        List barang yang cocok dengan kategori tersebut.
    """
    target = kategori.strip().lower()
    return [item for item in daftar_barang if item["kategori"].lower() == target]


def rekapitulasi_inventaris(daftar_barang: list[dict], batas_aman: int = 10) -> dict:
    """
    Menghitung ringkasan valuasi aset dan pengelompokan kategori.

    Args:
        daftar_barang: List dictionary barang unik.
        batas_aman: Batas stok kritis untuk laporan.

    Returns:
        Dictionary lengkap berisi metrik rekapitulasi gudang.
    """
    # Set comprehension untuk mengekstrak daftar kategori unik
    kategori_unik: set[str] = {item["kategori"] for item in daftar_barang}

    # Dictionary comprehension untuk menghitung total valuasi aset per kategori
    valuasi_per_kategori: dict[str, float] = {
        kat: sum(
            item["stok"] * item["harga_satuan"]
            for item in daftar_barang
            if item["kategori"] == kat
        )
        for kat in sorted(kategori_unik)
    }

    total_unit = sum(item["stok"] for item in daftar_barang)
    total_valuasi = sum(valuasi_per_kategori.values())
    daftar_kritis = filter_stok_kritis(daftar_barang, batas_aman)

    return {
        "ringkasan": {
            "total_jenis_sku": len(daftar_barang),
            "total_fisik_unit": total_unit,
            "total_valuasi_aset": total_valuasi,
            "jumlah_kategori": len(kategori_unik),
            "jumlah_item_kritis": len(daftar_kritis),
        },
        "valuasi_per_kategori": valuasi_per_kategori,
        "daftar_restock_kritis": daftar_kritis,
        "data_bersih": daftar_barang,
    }