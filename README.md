# Sistem Audit & Manajemen Inventaris Gudang (CLI)

Aplikasi berbasis Command Line Interface (CLI) menggunakan Python untuk melakukan audit, validasi, pembersihan duplikat data stok gudang dari file CSV, deteksi barang stok menipis, serta ekspor laporan valuasi aset ke format JSON.

## Struktur Program
- `main.py`: Antarmuka interaktif CLI dan pengendali alur program.
- `inventaris_pkg/`: Package utama pengolah inventaris:
  - `validator.py`: Validasi baris CSV dan input pengguna (*defensive programming*).
  - `file_handler.py`: Pembacaan file CSV dan penulisan laporan JSON.
  - `processor.py`: Pembersihan duplikat (`set`), filtering stok kritis (*list comprehension*), dan rekapitulasi valuasi (*dict/set comprehension*).
- `data/stok_gudang.csv`: Dataset input pengujian (normal & *edge case*).
- `output/laporan_audit.json`: Hasil keluaran laporan audit.

## Persyaratan & Dependency
- **Bahasa:** Python 3.10 atau lebih baru.
- **Library:** 100% Python Standard Library (`csv`, `json`, `pathlib`) — tidak memerlukan instalasi library eksternal.

## Cara Menjalankan Aplikasi
1. Buka terminal di direktori utama proyek (`uts_inventaris_cli/`).
2. Jalankan perintah:
   ```bash
   python main.py