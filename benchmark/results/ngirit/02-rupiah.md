```js
const formatRupiah = (angka) => 'Rp' + angka.toLocaleString('id-ID');
```

`formatRupiah(1500000)` → `"Rp1.500.000"`, `formatRupiah(0)` → `"Rp0"`.
