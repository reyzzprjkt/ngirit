# Changelog

Semua perubahan penting Ngirit dicatat di sini. Format mengikuti
[Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/), versi
mengikuti [SemVer](https://semver.org/lang/id/).

## [Belum rilis]

### Ditambah

- Guard ringkasan output tool di 6 format: yang berubah/gagal wajib
  disebut, jangan dianggap sama kayak sebelumnya. Skill 450 → 461 kata;
  benchmark v3 tetap diukur pada 314 kata, belum diukur ulang.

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
