"""Module validasi data dan defensive programming."""


def validasi_baris_barang(row: dict) -> dict | None:
    """
    Memvalidasi dan mengonversi tipe data satu baris CSV barang.

    Args:
        row: Dictionary mentah hasil pembacaan csv.DictReader.

    Returns:
        Dictionary barang yang sudah bersih tipe datanya, atau None jika tidak valid.
    """
    try:
        raw_sku = row.get("sku")
        raw_nama = row.get("nama_barang")
        raw_kategori = row.get("kategori")
        raw_stok = row.get("stok")
        raw_harga = row.get("harga_satuan")

        # Tolak baris jika ada kolom yang hilang (bernilai None akibat CSV terpotong)
        if any(val is None for val in (raw_sku, raw_nama, raw_kategori, raw_stok, raw_harga)):
            return None

        sku = str(raw_sku).strip().upper()
        nama = str(raw_nama).strip()
        kategori = str(raw_kategori).strip().title()

        if not sku or not nama or not kategori:
            return None

        stok = int(str(raw_stok).strip())
        harga = float(str(raw_harga).strip())

        # Defensive check: stok dan harga tidak boleh bernilai negatif
        if stok < 0 or harga < 0:
            return None

        return {
            "sku": sku,
            "nama_barang": nama,
            "kategori": kategori,
            "stok": stok,
            "harga_satuan": harga,
        }
    except (ValueError, TypeError):
        return None


def validasi_input_angka(prompt: str, min_val: int = 0) -> int:
    """
    Meminta input bilangan bulat dari pengguna secara aman.

    Args:
        prompt: Teks pertanyaan untuk pengguna.
        min_val: Nilai minimum yang diperbolehkan.

    Returns:
        Bilangan bulat valid >= min_val.
    """
    while True:
        raw = input(prompt).strip()
        try:
            nilai = int(raw)
            if nilai < min_val:
                print(f"[Peringatan] Nilai tidak boleh kurang dari {min_val}.")
                continue
            return nilai
        except ValueError:
            print("[Error] Input harus berupa angka bulat yang valid!")