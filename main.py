"""Kalimat ibu yang paling sering terucap di rumah.

Program kecil ini hanya melakukan satu hal: menampilkan satu baris
kalimat entry untuk bounty Your Mom's Most Repeated Line, lalu
menyimpannya ke sebuah berkas supaya bisa dibaca lagi nanti.
"""

import os
import sys

# Kalimat entry-nya. Satu baris, tidak boleh dipecah jadi dua.
KALIMAT_IBU = "Makan dulu sebelum nasinya dingin, karena kalau kamu sakit nanti yang repot ujung-ujungnya ibu juga."

# Batas panjang yang ditetapkan bounty: maksimal 200 karakter.
BATAS_KARAKTER = 200

# Lokasi berkas keluaran.
JALUR_KELUARAN = "/output/entry.txt"


def hitung_panjang(teks):
    """Menghitung berapa karakter yang ada di dalam sebuah teks."""
    return len(teks)


def simpan_ke_berkas(teks, jalur):
    """Menulis teks ke berkas, membuat foldernya dulu bila belum ada."""
    folder = os.path.dirname(jalur)
    os.makedirs(folder, exist_ok=True)
    with open(jalur, "w", encoding="utf-8") as berkas:
        berkas.write(teks + "\n")


def utama():
    """Memeriksa panjang kalimat, mencetaknya, lalu menyimpannya."""
    panjang = hitung_panjang(KALIMAT_IBU)
    # Dicek dulu sebelum dicetak: kalau kalimatnya kepanjangan,
    # tidak ada yang boleh keluar ke layar maupun ke berkas.
    if panjang > BATAS_KARAKTER:
        print(
            f"Kalimat terlalu panjang ({panjang} karakter, batas {BATAS_KARAKTER}).",
            file=sys.stderr,
        )
        sys.exit(1)

    print(KALIMAT_IBU)

    try:
        simpan_ke_berkas(KALIMAT_IBU, JALUR_KELUARAN)
    except OSError:
        # Folder /output tidak selalu bisa dibuat di semua mesin;
        # mencetak ke layar tetap yang utama, jadi kegagalan ini
        # tidak perlu menghentikan program.
        pass


if __name__ == "__main__":
    utama()
