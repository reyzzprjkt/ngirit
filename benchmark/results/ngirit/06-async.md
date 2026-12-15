`forEach` gak nunggu callback `async` — `console.log` jalan duluan, `hasil` masih kosong.

```js
async function ambilSemua(urls) {
  const hasil = await Promise.all(
    urls.map(async (url) => (await fetch(url)).json())
  );
  console.log('selesai', hasil);
  return hasil;
}
```

`map` + `Promise.all`: semua fetch ditunggu, urutan hasil sama kayak `urls`.
