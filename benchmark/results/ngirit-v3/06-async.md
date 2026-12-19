`forEach` gak nunggu callback `async` — langsung lanjut, `hasil` masih kosong pas `console.log`.

Fix: `map` + `Promise.all`:

```js
async function ambilSemua(urls) {
  const hasil = await Promise.all(
    urls.map(async (url) => (await fetch(url)).json())
  );
  console.log('selesai', hasil);
  return hasil;
}
```

Bonus: urutan hasil ikut urutan `urls`, fetch jalan paralel.
