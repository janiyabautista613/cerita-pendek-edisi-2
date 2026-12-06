#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI - Edisi 2.

Writes one original Indonesian short story (at most 1000 characters)
to /output/entry.txt. Stdlib only.
"""

import os

STORY = (
    "Di ujung pasar malam, Kakek Bara menjual bayangan bekas dalam botol kaca. "
    "Ada bayangan penari, bayangan pelaut, dan bayangan ibu yang sedang menimang anak.\n\n"
    "Suatu malam, seorang gadis kecil bernama Sari datang dengan celengan ayam tanah liatnya. "
    "'Aku mau bayangan Ibu,' bisiknya. 'Ibu pergi sebelum sempat mengajariku memasak.'\n\n"
    "Kakek Bara menggeleng. 'Bayangan ibu harganya bukan uang, Nak. "
    "Harganya satu kenangan.'\n\n"
    "Sari bercerita tentang sore terakhir bersama Ibu: aroma bawang goreng, "
    "tawa di dapur kecil, dan lagu yang Ibu nyanyikan sambil mengaduk sayur.\n\n"
    "Kakek Bara tersenyum, matanya berkaca-kaca. Ia membuka botol paling berkilau. "
    "Bayangan seorang perempuan melayang keluar, lembut seperti asap, lalu menggenggam tangan Sari "
    "dan bersenandung pelan, lagu yang sama dari dapur kecil itu.\n\n"
    "Malam itu, Sari pulang dengan bayangan Ibu berjalan di sampingnya, "
    "di antara lampu-lampu pasar yang menyala lebih hangat. "
    "Untuk pertama kalinya sejak Ibu pergi, Sari tidak berjalan sendirian."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
