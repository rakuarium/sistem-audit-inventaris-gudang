"""Module operasi pembacaan CSV dan penulisan laporan JSON."""

import csv
import json
from pathlib import Path
from .validator import validasi_baris_barang


def baca_data_csv(filepath: str) -> tuple[list[dict], int]:
    """
    Membaca file CSV inventaris dan memfilter baris yang tidak valid.

    Args:
        filepath: Lokasi path file CSV input.

    Returns:
        Tuple berisi (list dictionary barang valid, jumlah baris dilewati).

    Raises:
        FileNotFoundError: Jika file CSV tidak ditemukan.
        ValueError: Jika header CSV tidak sesuai format.
    """
    path = Path(filepath)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"File input tidak ditemukan di: {filepath}")

    kolom_wajib = {"sku", "nama_barang", "kategori", "stok", "harga_satuan"}
    data_valid: list[dict] = []
    baris_invalid = 0

    with path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not kolom_wajib.issubset(set(reader.fieldnames)):
            raise ValueError(
                f"Format kolom CSV tidak valid. Wajib memuat: {', '.join(kolom_wajib)}"
            )

        for row in reader:
            item_bersih = validasi_baris_barang(row)
            if item_bersih is not None:
                data_valid.append(item_bersih)
            else:
                baris_invalid += 1

    return data_valid, baris_invalid


def simpan_laporan_json(filepath: str, laporan: dict) -> str:
    """
    Menyimpan hasil analisis inventaris ke dalam file JSON.

    Args:
        filepath: Lokasi path file JSON tujuan.
        laporan: Dictionary hasil rekapitulasi dan analisis.

    Returns:
        String path absolut tempat file disimpan.
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open(mode="w", encoding="utf-8") as file:
        json.dump(laporan, file, indent=4, ensure_ascii=False)

    return str(path.resolve())