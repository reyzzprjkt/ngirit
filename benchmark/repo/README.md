# Benchmark repo — hasil (2026-12-16)

Repo fixture "toko mini" dari `make_fixture.py`: 13 file, katalog
300 baris + changelog 300 baris sebagai pengecoh, `src/promo.js` dan
`src/shipping.js` mirip-mirip logika tugasnya. Agent yang sama
(Muse Spark), salinan repo terpisah per mode, sekali jalan.

- **Tugas A (bugfix):** diskon cuma subtotal, ongkir gratis dinilai
  setelah diskon. Tes awal 1 lulus / 2 gagal.
- **Tugas B (fitur):** `filterKategori` case-insensitive, `'semua'`
  = semua. Tes awal 0/3.

| Ukuran | A baseline | A Ngirit | B baseline | B Ngirit |
|---|---:|---:|---:|---:|
| File dibuka penuh* | 5 | 1 | 4 | 2 |
| Kata laporan akhir | 89 | 34 | 118 | 24 |
| Diff (tambah/hapus baris) | +3/−2 | +3/−3 | +7/−1 | +6/−1 |
| Tes | 3/3 | 3/3 | 3/3 | 3/3 |

Total: file dibuka **9 → 3 (−67%)**, kata laporan **207 → 58 (−72%)**,
diff praktis sama, semua tes hijau (diverifikasi ulang di luar agent).
Laporan mentah di `results/`.

\* Laporan agent sendiri, bukan telemetri. Cuplikan hasil grep tidak
dihitung sebagai file dibuka, di kedua mode.

Ukur ulang versi skill 291 kata (mode Ngirit saja, fixture segar,
laporan di `results-v2/`): file dibuka **1 + 1 = 2** (v1: 3, baseline:
9), kata laporan **31 + 24 = 55** (v1: 58, baseline: 207), diff
+9/−3, tes 3/3 dua-duanya terverifikasi ulang.

## Catatan jujur

- Agent baseline-nya sudah cukup pintar: katalog + changelog gede
  tidak dibaca penuh di mode mana pun. Efek pilar "baca seperlunya"
  di sini = lebih sedikit file dibuka (grep dulu, buka yang relevan),
  bukan penyelamatan dari membaca 600 baris sampah.
- Diff hampir identik — di tugas sekecil ini kode minimal tidak
  membedakan; yang beda cara membaca + cara melapor.
- Dua dari empat agent pertama keblokir peringatan keamanan eksekusi
  atas repo fixture-nya sendiri dan dijalanin ulang dengan
  persetujuan eksplisit di prompt (A-Ngirit dan B-baseline). Agent
  rerun mewarisi konteks sesi induk, jadi angka bacanya bisa
  terpengaruh.
- Sekali jalan, repo kecil, satu model. Belum bukti buat repo besar
  beneran — itu benchmark berikutnya kalau mau klaim lebih jauh.

## Reproduksi

```bash
python3 make_fixture.py runs/a-baseline a   # dan seterusnya per mode
# kasih tugas A/B ke agent CLI pilihanmu di tiap salinan,
# mode Ngirit = tempel skills/ngirit/SKILL.md di prompt-nya,
# lalu bandingkan: file dibuka, kata laporan, git diff, tes.
```
