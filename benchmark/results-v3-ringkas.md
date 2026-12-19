# Benchmark Ngirit v3 — ukur ulang lokal (2026-12-20)

Skill sekarang 314 kata (split whitespace), level default `super irit`.
6 tugas `tasks.json`, dua mode segar, 1 run per tugas per mode, agent yang
sama (Muse Spark via subagent konteks bersih). Skor pakai fungsi
`metrics()` dari `run.py` persis (kata/karakter output, baris kode blok
fungsi utama, tes Node `--permission`). Jawaban mentah:
`results/baseline-v3/` + `results/ngirit-v3/`. Belum dipush, README
publik belum diubah.

| Tugas | Kata baseline | Kata Ngirit | Kode baseline | Kode Ngirit | Tes |
|---|---:|---:|---:|---:|---|
| 01-diskon | 44 | 28 | 3 | 3 | lulus / lulus |
| 02-rupiah | 46 | 10 | 3 | 1 | lulus / lulus |
| 03-debounce | 130 | 31 | 9 | 9 | lulus / **gagal** |
| 04-query | 142 | 64 | 23 | 12 | lulus / lulus |
| 05-dedupe | 108 | 33 | 9 | 5 | lulus / lulus |
| 06-async | 179 | 48 | 10 | 7 | lulus / lulus |
| **Total** | **649** | **214 (−67,0%)** | **57** | **37 (−35,1%)** | **6/6 / 5/6** |

Karakter total: 5.008 → 1.503 (−70,0%).

Titik impas: hemat 435 kata / 6 tugas = ±72,5 kata per tugas melawan
skill 314 kata → balik modal di sekitar **tugas ke-5** dalam satu sesi.

## Caveat jujur

- Tes debounce mode Ngirit gagal bukan karena fungsi debounce-nya salah,
  tapi contoh pemakaian (`input.addEventListener...`) ikut di blok kode
  yang sama dan `input` tidak terdefinisi saat tes jalan. Tetap dihitung
  gagal apa adanya, tidak di-rerun — rerun buat hasil bagus = cherry-pick.
- Baseline segar kali ini 649 kata, lebih boros dari baseline lama
  (559). Itu variansi antar-run, bukan Ngirit yang berubah: lawan baseline
  lama, 214 kata = −61,7%. Angka −67,0% di atas lawan baseline segar.
- Ngirit v3 (214 kata) lebih boros dari v2 (177 kata, skill 297 kata).
  Selisihnya sebagian variansi 1 run/tugas, sebagian mungkin aturan
  keamanan tambahan memang bikin jawaban sedikit lebih panjang.
  Belum bisa dipisahkan tanpa run berulang.
- 1 run per tugas, 1 model, tugas kecil. Kata/karakter bukan token persis.
- Pilar "baca seperlunya" tidak teruji di benchmark snippet ini.
