<p align="center">
  <img src="assets/icon.png" alt="Ngirit — kucing berkacamata lagi ngetik" width="180">
</p>

<h1 align="center">Ngirit 🪙</h1>

<p align="center"><strong>Ngapain boros token, kalau irit bisa.</strong></p>

Skill hemat token Bahasa Indonesia buat AI coding agent. Agent lu
ngomong seperlunya, nulis kode seminimal mungkin, dan baca file
seperlunya — bukan basa-basi, bukan file 600 baris dibuka semua.

## Angka jujurnya

Benchmark terbuka di repo ini (`benchmark/`), agent yang sama,
dengan vs tanpa Ngirit, semua jawaban mentah + skripnya ikut:

| Ukuran | Tanpa Ngirit | Pakai Ngirit |
|---|---:|---:|
| Kata output, 6 tugas coding | 649 | **214 (−67%)** |
| File dibuka penuh, 2 tugas repo | 9 | **2 (−78%)** |
| Kata laporan akhir, tugas repo | 207 | **55 (−73%)** |
| Tes lulus | 6/6 + 3/3 | 5/6 + 3/3 |

Yang biasanya gak diceritain skill lain, di sini diceritain:

- Skill-nya sendiri **461 kata** input, sekali per sesi (benchmark v3
  di atas diukur pada versi 314 kata; +147 kata gerbang keras +
  frasa berhenti + guard ringkasan, belum diukur ulang). Dengan hemat ±72 kata/tugas
  dari v3, versi sekarang balik modal di sekitar **tugas ke-7**. Satu pertanyaan
  pendek doang? Ngirit malah nambah. Sesi coding panjang? Hemat.
- Satu tes Ngirit gagal di v3 (5/6): fungsi debounce-nya bener, tapi
  contoh pemakaian ikut satu blok kode dan error pas tes jalan.
  Dihitung gagal apa adanya, gak di-rerun. Run sebelumnya 6/6 —
  angkanya memang goyang antar-run, makanya jawaban mentahnya dibuka.
- Angkanya kata/karakter, **bukan token persis** — token tergantung
  tokenizer tiap model.
- Sekali jalan per tugas, satu model, tugasnya kecil. Skripnya di
  repo, silakan reproduksi dan bantah pakai angka lu sendiri.

## Tiga pilar

1. **Ngomong irit** — langsung inti. Kode yang sudah ditulis ke file
   gak ditempel ulang di laporan, cukup `file:baris`.
2. **Kode minimal** — yang gak diminta di-skip, pakai yang sudah ada
   dulu (codebase → stdlib/native → dependency terpasang), baru
   tulis seminimal mungkin.
3. **Baca seperlunya** — grep → cuplikan → buka file target saja.
   File mirip tapi bukan target jangan dibuka penuh.

Level: `irit` (kalimat utuh ringkas) · `super irit` (default,
fragmen pendek gaya chat) · `pelit` (telegrafis, minimum mutlak).

Contohnya:

> **Boros:** "Tentu! Saya akan membantu Anda memperbaiki bug
> tersebut. Pertama-tama, mari kita lihat penyebabnya..."
>
> **Ngirit:** "Bug di `validasi.ts:42` — nilai kosong gak dicek.
> Fix: tambah guard. Tes 12/12."

## Kenapa teks doang

Ngirit cuma file teks: tanpa hooks, proxy, daemon, atau dependency
runtime (Node/Python gak wajib buat skill-nya). Jadi gak ada proses
latar yang makan RAM, error hook tiap sesi, atau sisa config pas
uninstall. Trade-off jujurnya: Ngirit gak memampatkan output tool
kayak proxy — hematnya dari jawaban, kode, dan bacaan agent saja.
Hapus = hapus file-nya, beres.

## Install

**Claude Code** (plugin):

```
/plugin marketplace add reyzzprjkt/ngirit
/plugin install ngirit@ngirit
```

**Agent apa pun** — tempel isi [`AGENTS.md`](AGENTS.md) ke
`AGENTS.md` / `MUSE.md` / system prompt agent lu. Beres.

**Manual skill** — salin `skills/ngirit/` ke folder skills agent lu
(mis. `~/.claude/skills/` atau `.agents/skills/` di project).
Manifest plugin Codex juga disertakan (`.codex-plugin/`).

**Muse** — salin [`.github/muse-instructions.md`](.github/muse-instructions.md)
ke `.github/` di repo lu.
**Cursor** — salin [`.cursor/rules/ngirit.mdc`](.cursor/rules/ngirit.mdc)
ke `.cursor/rules/` di project lu.
**Windsurf** — salin [`.windsurf/rules/ngirit.md`](.windsurf/rules/ngirit.md)
ke `.windsurf/rules/` di project lu.
**Gemini CLI** — salin [`GEMINI.md`](GEMINI.md) ke project lu.

**skills.sh** — satu perintah buat agent apa pun yang didukung:

```
npx skills add reyzzprjkt/ngirit
```

Pakai: bilang **"ngirit"**, atau ketik `/ngirit:ngirit pelit`
(install plugin) / `/ngirit pelit` (install manual) buat mode ekstrem.
Berhenti: **"stop ngirit"** / **"ngirit off"** / **"berhenti ngirit"**.

## Benchmark

```bash
cd benchmark
python3 run.py --cmd "claude -p"    # atau agent CLI lain, prompt via stdin
python3 run.py --score-only         # hitung ulang dari hasil yang ada
```

Detail metode, hasil mentah, dan catatan jujurnya:
[`benchmark/README.md`](benchmark/README.md) dan
[`benchmark/repo/README.md`](benchmark/repo/README.md).

Riwayat perubahan: [`CHANGELOG.md`](CHANGELOG.md).

## Lisensi

MIT. Pakai, fork, ubah sesukamu. Kalau hemat token beneran,
kasih star ⭐ — gratis, gak makan token.

---

## English (short)

**Ngirit** — *"Why waste tokens when you can be frugal?"* An
Indonesian-language token-saving skill for AI coding agents: terse
replies, minimal code, read only what you need. Open benchmark in
this repo: −67% output words, −78% files opened, break-even around
task 7 at current size (the skill is now 461 words; the benchmark
above measured the 314-word version, hard-gate section added since,
not yet re-measured; one of six tests failed on a usage example bundled into the code
block — counted as-is, no rerun). Install
via Claude Code plugin marketplace (`reyzzprjkt/ngirit`), copy
`skills/ngirit/`, or paste `AGENTS.md` into any agent. MIT.
