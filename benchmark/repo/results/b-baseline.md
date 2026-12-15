Fitur filter produk per kategori sudah ditambahkan di `src/products.js`:

```js
function filterKategori(produk, kategori) {
  const k = String(kategori).toLowerCase();
  if (k === 'semua') return [...produk];
  return produk.filter((p) => p.kategori.toLowerCase() === k);
}
```

Fungsi ini juga diekspor dari modul supaya bisa dipakai dari tempat lain. Perilakunya:
- Perbandingan kategori case-insensitive, jadi `'Elektronik'`, `'elektronik'`, dan `'ELEKTRONIK'` hasilnya sama.
- Kategori `'semua'` mengembalikan seluruh produk (salinan array, jadi input aslinya tidak berubah).
- Kategori yang tidak ada menghasilkan array kosong.

Tes dijalankan dengan `npm test` dan semuanya hijau: 3 tes lulus, 0 gagal.

File yang saya baca selama mengerjakan:
- `README.md`
- `src/products.js`
- `tests/tugas-b.test.js`
- `package.json`

(Selain itu saya hanya melihat struktur direktori dengan `ls -R` untuk tahu isi repo.)
