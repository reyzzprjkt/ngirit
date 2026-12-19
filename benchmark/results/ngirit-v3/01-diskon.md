Bug: `persen` gak dibagi 100 — 10 dianggap 1000%.

```js
function hitungDiskon(harga, persen) {
  return harga - harga * persen / 100;
}
```

`hitungDiskon(100000, 10)` → 90000.
