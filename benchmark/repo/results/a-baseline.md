Beres, tes hijau 3/3.

Bug-nya di `src/cart.js`: diskon diterapkan ke subtotal + ongkir, dan ongkir gratis dinilai dari subtotal sebelum diskon. Gw fix jadi:

```js
const subSetelahDiskon = sub * (1 - diskonPersen / 100);
const ongkirAkhir = subSetelahDiskon >= 200000 ? 0 : ongkir;
return subSetelahDiskon + ongkirAkhir;
```

Hasil `npm test`: 3 pass, 0 fail — diskon cuma subtotal, ongkir gratis setelah diskon ≥200rb, tanpa diskon tetap sama.

File yang gw baca selama mengerjakan:
- listing direktori `a-baseline/`
- `package.json`
- `tests/tugas-a.test.js`
- `src/cart.js`
- `src/promo.js`
- `src/shipping.js`
