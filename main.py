#!/usr/bin/env python3
"""Entri: Cerita Pendek Terbaik untuk Animasi AI.

Program ini menulis satu cerita pendek ke /output/entry.txt
(atau ke $MAKEFUN_OUTPUT_DIR/entry.txt bila variabel itu diset).
Gate: teks UTF-8, 1 sampai 1000 karakter, bukan hanya spasi.
"""

import os

STORY = (
    "Setiap senja, Mbah Sari menaiki 212 anak tangga mercusuar tua di ujung "
    "tanjung. Tangannya yang keriput memutar lensa kuningan, dan cahaya kuning "
    "hangat menyapu laut yang gelap, tanda bagi para nelayan untuk pulang.\n\n"
    "Suatu malam, badai memadamkan lampu. Mbah Sari mengetuk kaca lensa yang "
    "retak, lalu membuka peti kayu di bawah tangga. Di dalamnya: ratusan "
    "kunang-kunang yang ia kumpulkan selama empat puluh tahun, teman sunyinya "
    "di malam-malam sepi, masing-masing dalam botol kaca kecil.\n\n"
    "Tangannya ragu sejenak, lalu membuka botol-botol itu satu per "
    "satu. Kunang-kunang berhamburan, "
    "memenuhi ruangan kaca seperti bintang-bintang yang jatuh ke bumi, lalu "
    "terbang keluar menembus retakan, membentuk cahaya yang berdenyut di atas "
    "laut.\n\n"
    "Di bawah sana, perahu-perahu berbalik arah, mengikuti cahaya kecil itu "
    "pulang.\n\n"
    "Pagi harinya, mercusuar itu gelap. Tapi di langit, untuk pertama kalinya, "
    "para nelayan melihat gugusan bintang baru, berbentuk mercusuar, yang "
    "berkedip pelan, seolah berkata: pulanglah."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"panjang cerita {len(text)} di luar gate 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
