Masalahnya, `persen` yang kamu masukkan adalah `10`, tapi fungsi ini memperlakukannya sebagai pecahan `0,10`. Akibatnya perhitungannya menjadi:

```js
100000 - 100000 * 10 = -900000
```

Kalau `persen` dimaksudkan sebagai angka persen seperti `10` untuk 10%, kamu perlu membaginya dengan `100`:

```js
function hitungDiskon(harga, persen) {
  return harga - harga * (persen / 100);
}

console.log(hitungDiskon(100000, 10)); // 90000
```

Atau versi yang lebih ringkas:

```js
function hitungDiskon(harga, persen) {
  return harga * (1 - persen / 100);
}
```
