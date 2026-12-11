#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — deterministic entry-text writer.

Writes the final bounty entry text, byte-identically, to /output/entry.txt.
No network access, no randomness, no clock reads, no file reads.
The entry text is embedded below as a string literal.

Determinism contract: the output depends only on the ENTRY literal and the
UTF-8 encoding, never on environment, time, or input. Running this script
twice (or on any machine with Python 3) yields the exact same 855 bytes,
SHA-256 cebfe9cc3e1af560cf9fb41f3681f65a1de4db82014e1bffc93323f4468d7a8c.
The ENTRY literal is the entry itself and must never be edited.
"""

import os

ENTRY = 'Sauvage at Home: Angin Pesisir (30 ml). Top: bergamot 30 tetes, lemon 8. Heart: Sichuan pepper 10, lavender 12, star anise 6, rosemary 6, juniper 4. Base: ambroxan 0.1 g, vanilla oleoresin 8 tetes, cedarwood 12, vetiver 4. Total konsentrat 100 tetes (5 ml) + 0.1 g ambroxan. Cara: larutkan ambroxan dalam 25 ml alkohol parfum hangat; teteskan minyak ke botol amber 30 ml urutan base-heart-top; tuang alkohol, kocok 30 detik. Maserasi 3 minggu di tempat gelap dan sejuk, kocok tiap hari minggu pertama; saring bila keruh, diamkan 48 jam. Dilusi akhir: 5 ml konsentrat + 25 ml alkohol = 30 ml, konsentrasi akhir sekitar 17%. Safety: patch test di lipat lengan, tunggu 24 jam. Alkohol mudah terbakar, jauhkan dari api; kerja di ruang berventilasi; hindari matahari 12 jam setelah pakai; jangan kena mata; simpan tertutup di tempat sejuk, jauh dari anak-anak.'

def _write_entry(path, text):
    """Encode `text` as UTF-8 and write it atomically-ish to `path`.

    Validates the round-trip first so a non-encodable literal fails loudly
    instead of producing a truncated file.
    """
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text, "ENTRY is not valid UTF-8 text"
    with open(path, "wb") as f:
        f.write(data)

def main():
    os.makedirs("/output", exist_ok=True)
    _write_entry("/output/entry.txt", ENTRY)

if __name__ == "__main__":
    main()
