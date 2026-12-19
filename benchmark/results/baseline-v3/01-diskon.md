Masalahnya, `persen` bernilai `10`, tapi langsung dipakai sebagai pengali. Jadi hasilnya `100000 - 100000 * 10 = -900000`.

Persentase perlu dibagi `100` terlebih dahulu:

```js
function hitungDiskon(harga, persen) {
  return harga - harga * persen / 100;
}
```

Sekarang `hitungDiskon(100000, 10)` menghasilkan `90000`.
