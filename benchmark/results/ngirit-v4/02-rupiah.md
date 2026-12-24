```js
const formatRupiah = (angka) =>
  "Rp" + Math.round(angka).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");
```
