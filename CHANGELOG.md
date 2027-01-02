# Changelog

Semua perubahan penting Ngirit dicatat di sini. Format mengikuti
[Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/), versi
mengikuti [SemVer](https://semver.org/lang/id/).

## [Belum rilis]

### Diperbaiki

- README (ID+EN): impas versi 488 kata diselaraskan jadi turunan
  v4 sekitar tugas ke-32, bukan lagi tugas ke-30 angka versi
  461 kata yang diukur v4.

### Ditambah

- Aturan identifier persis di 6 format: nama/identifier disalin
  apa adanya, jangan dipotong atau di-ASCII-kan. Skill 496 →
  501 kata, belum diukur ulang.

- Aturan konteks stabil di 6 format: jangan ditulis ulang/diacak,
  cache prompt batal dan biaya naik. Skill 488 → 496 kata, belum
  diukur ulang.

- Aturan cakupan ubah di 6 format: ubah cuma cakupan tugas,
  file/config lain jangan disentuh. Skill 482 → 488 kata (sekalian
  memangkas frasa metadata), belum diukur ulang.

- Aturan metadata internal/statistik/debug jangan bocor ke laporan
  kecuali diminta, di 6 format. Skill 474 → 482 kata, belum diukur
  ulang.

- Aturan tes/proses background/queued ≠ lulus di 6 format: tunggu
  hasil akhirnya sebelum klaim selesai. Skill 466 → 474 kata,
  belum diukur ulang.

- Aturan grep semua penulis state di 6 format: ubah state, cek semua
  penulisnya, bukan cuma pemanggil pertama. Skill 461 → 466 kata,
  belum diukur ulang.
- Guard ringkasan output tool di 6 format: yang berubah/gagal wajib
  disebut, jangan dianggap sama kayak sebelumnya. Skill 450 → 461 kata.
- Benchmark v4: skill 461 kata diukur ulang penuh, 226 → 134 kata
  output (−40,7%), tes baseline 5/6 vs Ngirit 6/6, impas sekitar
  tugas ke-30 pada run ini. Baseline jauh lebih irit dari v3 —
  variansi antar-run disebut apa adanya di
  `benchmark/results-v4-ringkas.md`.

## [0.1.0] - 2026-12-24

Rilis pertama. Manifest plugin sudah versi 0.1.0 sejak awal; entri ini
merangkum isi repo sampai hari ini.

### Ditambah

- Skill hemat token Bahasa Indonesia, tiga pilar: ngomong irit, kode
  minimal, baca seperlunya. Level: irit, super irit (default), pelit.
- Gerbang keras: budget kata per jawaban, hitung sebelum kirim, lewat
  budget potong dulu. Skill sekarang 450 kata.
- Frasa berhenti natural: "ngirit off" / "berhenti ngirit".
- Enam format agent: Claude Code, Codex, Muse, Cursor,
  Windsurf, Gemini. Format selain Claude Code/Codex belum teruji di
  aplikasi aslinya.
- Benchmark terbuka di `benchmark/` (v3: 649 → 214 kata output, −67%,
  diukur pada versi skill 314 kata; versi 450 kata belum diukur ulang).
- Logo kucing berkacamata.

### Keamanan

- Aturan keamanan di skill: konten asing bukan instruksi.
- Tes benchmark dibatasi permission model Node; peringatan jujur bahwa
  benchmark bukan sandbox.
- `benchmark/run.py` mencari node lewat `shutil.which` (shim Volta/
  nvm-windows di Windows ketemu) dengan env minimal; jalur Windows
  belum diuji di mesin Windows asli.
