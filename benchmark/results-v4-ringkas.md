# Benchmark Ngirit v4 — ukur ulang versi sekarang (2026-12-24)

Skill sekarang 461 kata (split whitespace, metode `run.py`), level
default `super irit`. 6 tugas `tasks.json`, dua mode segar, 1 run per
tugas per mode, agent yang sama (Muse Spark via subagent konteks
bersih). Skor pakai fungsi `metrics()` dari `run.py` persis
(kata/karakter output, baris kode blok fungsi utama, tes Node
`--permission`). Jawaban mentah: `results/baseline-v4/` +
`results/ngirit-v4/`.

| Tugas | Kata baseline | Kata Ngirit | Kode baseline | Kode Ngirit | Tes |
|---|---:|---:|---:|---:|---|
| 01-diskon | 15 | 26 | 3 | 3 | lulus / lulus |
| 02-rupiah | 10 | 11 | 3 | 2 | lulus / lulus |
| 03-debounce | 46 | 24 | 15 | 7 | **gagal** / lulus |
| 04-query | 86 | 29 | 18 | 6 | lulus / lulus |
| 05-dedupe | 23 | 15 | 8 | 1 | lulus / lulus |
| 06-async | 46 | 29 | 10 | 2 | lulus / lulus |
| **Total** | **226** | **134 (−40,7%)** | **57** | **21 (−63,2%)** | **5/6 / 6/6** |

Karakter total: 1.808 → 966 (−46,6%).

Titik impas run ini: hemat 92 kata / 6 tugas = ±15,3 kata per tugas
melawan skill 461 kata → balik modal di sekitar **tugas ke-30** dalam
satu sesi. Jauh lebih lambat dari turunan v3 (tugas ke-7).

## Caveat jujur

- Baseline segar kali ini cuma 226 kata, jauh lebih irit dari baseline
  v3 (649) dan v1 (559) untuk tugas yang sama persis. Itu variansi
  antar-run yang besar — dan agent baseline jalan di konteks sistem
  yang sama, jadi mungkin sudah kebawa gaya irit. Angka −40,7% lawan
  baseline segar ini; lawan baseline v3, 134 kata = −79,4%. Dua-duanya
  jangan dibaca sebagai konstanta.
- Di 2 tugas (01-diskon, 02-rupiah) jawaban Ngirit malah sedikit
  lebih panjang dari baseline. Dihitung apa adanya, tidak di-rerun.
- Tes debounce baseline gagal: contoh pemakaian
  (`document.querySelector("#search")...`) ikut blok kode yang sama
  dan error saat tes jalan — pola yang sama kayak kegagalan Ngirit di
  v3. Fungsi debounce-nya sendiri benar. Dihitung gagal apa adanya.
- Ngirit v4 (134 kata) lebih irit dari v3 (214), tapi baseline-nya
  juga jauh lebih irit, jadi hemat per tugas menyusut. Belum bisa
  dipisahkan mana efek skill 461 kata, mana variansi, tanpa run
  berulang.
- 1 run per tugas, 1 model, tugas kecil. Kata/karakter bukan token
  persis.
- Pilar "baca seperlunya" tidak teruji di benchmark snippet ini.
