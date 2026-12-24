`forEach` gak nunggu callback `async`, jadi `selesai` jalan duluan.
```js
async function ambilSemua(urls) { const hasil = await Promise.all(urls.map(async u => (await fetch(u)).json()));
console.log('selesai', hasil); return hasil; }
```
