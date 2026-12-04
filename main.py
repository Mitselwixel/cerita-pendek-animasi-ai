#!/usr/bin/env python3
"""Entry: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (Bahasa Indonesia) to /output/entry.txt.
Story is 1-1000 UTF-8 characters, complete: character, conflict, twist/ending.
"""
import os

STORY = (
    "Di pasar terapung Banjarmasin, Nara menjual payung kertas yang ia lukis sendiri. "
    "Setiap payung menyimpan satu kenangan: payung biru untuk hujan pertama bersama ayahnya, "
    "payung kuning untuk tawa ibunya. Suatu pagi, seorang anak kecil datang membawa payung robek "
    "\u2014 payung terakhir ayahnya yang sudah tiada. Nara memperbaikinya semalaman, melukis di atasnya "
    "langit yang sama seperti di foto lama anak itu. Jarum dan benang ia ganti dengan cat; "
    "setiap sapuan kuas adalah doa agar langit di foto itu tidak pernah padam. "
    "Keesokan harinya, anak itu membuka payung di tengah hujan. Hujan turun deras, mengetuk "
    "kertas payung seperti jari-jari kecil mengetuk pintu. "
    "Di balik kertas basah, lukisan langit itu bergerak: awan-awan kecil berenang, dan di antaranya, "
    "bayangan ayahnya melambaikan tangan. Anak itu tersenyum, untuk pertama kalinya sejak pemakaman. "
    "Nara menatap payung-payungnya yang tersisa dan sadar: ia tidak menjual payung. "
    "Ia menjual cara untuk pulang."
)

def main():
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(STORY) <= 1000, f"story length {len(STORY)} out of range"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(STORY)} characters")

if __name__ == "__main__":
    main()
