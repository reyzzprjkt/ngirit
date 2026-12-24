Bug: `persen=10` dipakai langsung, harusnya `0,1`.

```js
function hitungDiskon(harga, persen) {
  return harga - harga * persen / 100;
}
```

Cek: `hitungDiskon(100000, 10)` → `90000`.
