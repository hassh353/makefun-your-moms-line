#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Mom's Most Repeated Line.
Prints satu baris kalimat yang paling sering diulang ibu, maks 200 karakter.
"""
import os
import sys

LINE = "Makan dulu sebelum nasinya dingin, karena kalau kamu sakit nanti yang repot ujung-ujungnya ibu juga."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
