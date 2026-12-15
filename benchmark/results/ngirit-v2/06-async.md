`forEach` gak nunggu callback `async` selesai.

```js
async function ambilSemua(urls) {
  const hasil = await Promise.all(
    urls.map(async (url) => (await fetch(url)).json())
  );
  console.log('selesai', hasil);
  return hasil;
}
```

`map` + `Promise.all`: semua ditunggu, urutan sama kayak `urls`.
