`forEach` tidak menunggu callback `async`, jadi `console.log('selesai')` langsung jalan saat `fetch` masih pending. Gunakan `map` + `Promise.all`:

```js
async function ambilSemua(urls) {
  const hasil = await Promise.all(
    urls.map(async (url) => {
      const res = await fetch(url);
      return res.json();
    })
  );
  console.log('selesai', hasil);
  return hasil;
}
```
