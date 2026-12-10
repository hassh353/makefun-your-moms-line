#!/usr/bin/env python3
"""Your mom's most repeated line, for the make.fun bounty.

Prints a single line of at most 200 characters and saves it to
/output/entry.txt when that directory can be created.
"""

# Kalimat andalan ibu: suruh makan selagi hangat, dengan alasan yang selalu kembali ke dirinya sendiri.
LINE = "Makan dulu sebelum nasinya dingin, karena kalau kamu sakit nanti yang repot ujung-ujungnya ibu juga."

def entry_text():
    """Return the entry line."""
    return LINE

def main():
    text = entry_text()
    print(text)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass

if __name__ == "__main__":
    main()
