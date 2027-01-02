# Benchmark Ngirit — hasil pertama (2026-12-16)

Agent yang sama (Muse Spark), 6 tugas coding JavaScript kecil
(`tasks.json`), sekali jalan per tugas per mode. Baseline = jawab seperti
assistant biasa. Ngirit = versi ringkas `SKILL.md` ditempel, level
`super irit`. Jawaban mentah ada di `results/baseline/` dan
`results/ngirit/`, angka di `results/metrics.json`.

| Tugas | Kata baseline | Kata Ngirit | Baris kode baseline | Baris kode Ngirit | Tes |
|---|---:|---:|---:|---:|---|
| 01-diskon | 80 | 25 | 4 | 3 | lulus / lulus |
| 02-rupiah | 46 | 16 | 3 | 1 | lulus / lulus |
| 03-debounce | 87 | 30 | 9 | 7 | lulus / lulus |
| 04-query | 110 | 36 | 16 | 7 | lulus / lulus |
| 05-dedupe | 118 | 36 | 11 | 5 | lulus / lulus |
| 06-async | 118 | 45 | 10 | 7 | lulus / lulus |
| **Total** | **559** | **188 (−66,4%)** | **53** | **30 (−43,4%)** | **6/6 / 6/6** |

Karakter total: 4.414 → 1.408 (−68,1%).

## Yang jujur harus disebut

- Ini kata/karakter, **bukan token persis** — token tergantung tokenizer
  tiap model. Arahnya sama, angkanya jangan diklaim sebagai token.
- Skill-nya sendiri 441 kata input, sekali per sesi. Di 6 tugas ini
  output hemat 371 kata, jadi **belum balik modal**: titik impasnya
  sekitar 7–8 tugas seukuran ini dalam satu sesi. Sesi pendek satu
  pertanyaan = Ngirit malah nambah. Sesi coding panjang = hemat.
- Setelah benchmark ini skill dipangkas jadi 297 kata lalu **diukur
  ulang** (mode Ngirit saja, baseline tidak diulang, jawaban mentah di
  `results/ngirit-v2/`): output **177 kata** (−68,3% dari baseline,
  v1 188), karakter 1.306 (−70,4%), baris kode tetap 30, tes 6/6.
  Hemat output 382 kata dalam 6 tugas vs skill 297 kata = sudah
  balik modal di dalam 6 tugas itu, impas di sekitar tugas ke-5.
  Selisih v1→v2 kecil dan bisa sebagian variansi antar-run.
- Skill sekarang 314 kata (+17 aturan keamanan dari 297) diukur ulang
  penuh (v3, dua mode segar, jawaban mentah di `results/baseline-v3/`
  + `results/ngirit-v3/`, ringkasan `results-v3-ringkas.md`): baseline
  649 kata → Ngirit **214 kata (−67,0%)**, karakter 5.008 → 1.503
  (−70,0%), baris kode 57 → 37, tes baseline 6/6 vs Ngirit **5/6**
  (debounce gagal: contoh pemakaian ikut blok kode, `input` tak
  terdefinisi saat tes — dihitung gagal, tidak di-rerun). Hemat 435
  kata/6 tugas vs skill 314 = impas sekitar tugas ke-5. Baseline v3
  lebih boros dari baseline lama (649 vs 559) dan Ngirit v3 lebih
  boros dari v2 (214 vs 177): variansi antar-run nyata, angka persen
  jangan dibaca sebagai konstanta.
- Sesudah v3 skill ditambah seksi gerbang keras + frasa berhenti
  natural + guard ringkasan: sekarang **461 kata** (+147 dari 314),
  diukur ulang penuh (v4, 2026-12-24, dua mode segar, jawaban mentah
  di `results/baseline-v4/` + `results/ngirit-v4/`, ringkasan
  `results-v4-ringkas.md`): baseline 226 kata → Ngirit **134 kata
  (−40,7%)**, karakter 1.808 → 966 (−46,6%), baris kode 57 → 21,
  tes baseline **5/6** (debounce gagal: contoh pemakaian ikut blok
  kode, `document` tak terdefinisi saat tes) vs Ngirit 6/6. Baseline
  v4 jauh lebih irit dari v3 (226 vs 649, tugas sama) — variansi
  antar-run gede. Hemat 92 kata/6 tugas = ±15,3/tugas vs skill 461 =
  impas sekitar **tugas ke-30**, bukan tugas ke-7 turunan v3.
- Sesudah v4: +40 kata aturan grep semua penulis state, tes
  background/queued, metadata internal, cakupan ubah, konteks
  stabil, dan identifier persis, skill **501 kata**, belum diukur
  ulang; impas turunan v4 sekitar tugas ke-33 (501/15,3 ≈ 33).
- Sekali jalan per tugas, tugasnya kecil, satu model. Variansi belum
  diukur.
- Hitungan kata skill = token dipisah whitespace (metode `run.py`,
  sama kayak `len(teks.split())` Python). `wc -w` di locale POSIX
  ngasih angka lebih kecil (307 vs 314) karena token non-ASCII yang
  berdiri sendiri (—, →, ·) gak kehitung — angka lama 291/307 di
  README itu dari `wc`, sudah dikoreksi jadi 297/314. Angka 441 kata
  v1 di atas juga hitungan `wc` saat itu dan versi file-nya sudah
  gak ada buat dihitung ulang, jadi jangan dibandingin persis.
- Pilar "baca seperlunya" belum teruji di benchmark ini — tugasnya
  tanpa baca file. Lihat `repo/README.md` buat benchmark repo-nya.
- Agent baseline tahu konteks project ini dari sesi induknya, jadi
  baseline-nya mungkin sudah lebih irit dari agent polos. Angka di atas
  cenderung konservatif, bukan dilebihkan.

## Reproduksi sendiri

⚠️ `run.py` menjalankan blok kode dari jawaban agent pakai Node, termasuk
`--score-only`. Tesnya dibatasi permission model Node (`--permission`:
baca/tulis file, child process, worker, dan addon ditolak), env kosong,
cwd folder sementara. Tapi permission model Node **tidak memblokir
jaringan**, dan Node lama tanpa `--permission` jalan tanpa pembatasan itu
(ada peringatan di stderr). Jadi jangan nilai `results/` dari sumber tak
tepercaya di mesin utama — pakai VM/container sekali pakai.

```bash
python3 run.py --cmd "claude -p"     # atau agent CLI lain, prompt via stdin
python3 run.py --cmd "codex exec -"
python3 run.py --score-only          # hitung ulang dari results/ yang ada
```

`run.py` menjalankan tes tiap tugas pakai Node terhadap blok kode fungsi
utama di jawaban, lalu melaporkan kata, karakter, baris kode, durasi,
dan lulus/gagal apa adanya — termasuk kalau Ngirit kalah.
