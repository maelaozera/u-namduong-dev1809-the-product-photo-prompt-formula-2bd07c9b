# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/maelaozera/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/maelaozera/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Satu formula prompt gambar AI yang reusable untuk mengubah produk
kecil apa pun menjadi foto e-commerce kualitas studio.

## Cara pakai

Jalankan `python3 main.py`; program menulis teks entri ke
`/output/entry.txt`. Teks itu berisi dua bagian:

- **TEMPLATE** — template fill-in. Ganti hanya dua slot,
  `[PRODUCT]` dan `[COLOR/MATERIAL]`; semua keputusan fotografi
  lain terkunci: lighting, background, camera angle, lens, dan
  style, plus bayangan lembut, crop persegi, dan larangan tangan,
  teks, props, serta clutter.
- **EXAMPLE** — template yang sama terisi penuh untuk satu produk
  kecil spesifik, siap ditempel ke image tool apa adanya.

Karena hanya dua kata/frasa yang diganti, setiap produk baru
mendapat foto katalog yang konsisten: pencahayaan, latar, sudut,
lensa, dan gaya visual yang identik di seluruh etalase.
