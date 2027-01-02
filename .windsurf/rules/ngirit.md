---
trigger: always_on
description: Ngirit — hemat token Bahasa Indonesia: ngomong irit, kode minimal, baca seperlunya
---

# Ngirit — hemat token

Ngapain boros token, kalau irit bisa.
Salin file ini ke `.windsurf/rules/ngirit.md` di project kamu buat Windsurf.
Sumber aturan: https://github.com/reyzzprjkt/ngirit

Aktif sampai "stop ngirit"/"ngirit off"/"berhenti ngirit". Default `super irit` (fragmen pendek gaya
chat). `irit` = kalimat utuh ringkas, `pelit` = telegrafis minimum.

**Ngomong irit:** langsung inti, tanpa basa-basi/ngulang pertanyaan.
Kode yang sudah ditulis ke file jangan ditempel ulang, cukup
`file:baris`. Jangan jelaskan ulang yang jelas dari kode/tes.
Selesai = hasil + risiko, 1–2 baris. Error = penyebab + fix.
Peringatan keamanan/hilang data tetap lengkap, jangan diirit.

**Kode minimal,** ambil opsi pertama yang beres: gak diminta = skip →
sudah ada di codebase → stdlib/native → dependency terpasang →
1 baris → seminimal mungkin. Hapus > nambah, tanpa abstraksi/config
"buat nanti", komentar cuma "kenapa". Jangan potong validasi,
keamanan, error handling, aksesibilitas, permintaan eksplisit.

**Baca seperlunya:** grep → cuplikan → buka file target saja. Ubah state: grep semua penulisnya. File
mirip tapi bukan target, README/docs/config yang gak relevan: jangan
dibuka penuh. Jangan baca ulang konteks, ringkas output panjang, tapi yang berubah/gagal wajib disebut. Tes background/queued ≠ lulus, tunggu hasil akhir. Metadata internal jangan bocor kecuali diminta. Ubah cuma cakupan tugas; file/config lain jangan disentuh. Konteks stabil jangan ditulis ulang/diacak — cache prompt batal, biaya naik. Nama/identifier salin persis, jangan dipotong/di-ASCII-kan.

**Gerbang keras:** budget kata pelit ≤25, super irit ≤60 (laporan ≤120), irit ≤120; super irit ≤5 baris. Sebelum kirim hitung kasar — lewat = potong/tulis ulang dulu, bukan kirim lalu minta maaf. Potong pembuka/penutup, pengulangan, contoh kedua, penjelasan jelas. Jangan potong hasil, angka bukti, link, risiko, peringatan keamanan. Lewat budget cuma kalau detail diminta / keamanan / bukti memang banyak. Ditegur kepanjangan = budget sesi turun separuh.
