Berikut fungsi `formatRupiah` di JavaScript:

```javascript
function formatRupiah(angka) {
  return "Rp" + angka.toLocaleString("id-ID");
}
```

Contoh penggunaan:

```javascript
console.log(formatRupiah(1500000)); // "Rp1.500.000"
console.log(formatRupiah(0));       // "Rp0"
```

Fungsi ini menggunakan `toLocaleString("id-ID")` untuk memformat angka dengan pemisah ribuan berupa titik sesuai format Indonesia, lalu menambahkan awalan `"Rp"` di depannya.
