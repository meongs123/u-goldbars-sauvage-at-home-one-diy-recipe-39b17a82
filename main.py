#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — deterministic entry-text writer.

Writes the final bounty entry text, byte-identically, to /output/entry.txt.
No network access, no randomness, no clock reads, no file reads.
The entry text is embedded below as a string literal.
"""

import os

ENTRY = 'Sauvage at Home: Angin Pesisir (30 ml). Top: bergamot 30 tetes, lemon 8. Heart: Sichuan pepper 10, lavender 12, star anise 6, rosemary 6, juniper 4. Base: ambroxan 0,1 g, vanilla oleoresin 8 tetes, cedarwood 12, vetiver 4. Total konsentrat 100 tetes (5 ml) + 0,1 g ambroxan. Cara: larutkan ambroxan dalam 25 ml alkohol parfum hangat; teteskan minyak ke botol amber 30 ml urutan base-heart-top; tuang alkohol, kocok 30 detik. Maserasi 3 minggu di tempat gelap dan sejuk, kocok tiap hari minggu pertama; saring bila keruh, diamkan 48 jam. Dilusi akhir: 5 ml konsentrat + 25 ml alkohol = 30 ml, konsentrasi akhir sekitar 17%. Safety: patch test di lipat lengan, tunggu 24 jam. Alkohol mudah terbakar, jauhkan dari api; kerja di ruang berventilasi; hindari matahari 12 jam setelah pakai; jangan kena mata; simpan tertutup di tempat sejuk, jauh dari anak-anak.'

def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)

if __name__ == "__main__":
    main()
