Karena `forEach` tidak menunggu callback `async`. Ia memanggil callback untuk tiap `url`, callback itu langsung berhenti di `await fetch(url)` dan mengembalikan Promise yang diabaikan `forEach`. Jadi eksekusi langsung lanjut ke `console.log('selesai', hasil)` saat `hasil` masih kosong, baru belakangan fetch-nya selesai dan `push` terjadi — tapi fungsi sudah terlanjur `return`.

Fix-nya pakai `map` + `Promise.all` supaya semua fetch jalan paralel dan ditunggu:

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

`map` mengumpulkan Promise dari tiap callback, lalu `await Promise.all(...)` menunggu semuanya selesai. Urutan `hasil` tetap sesuai urutan `urls`, bukan urutan selesainya fetch.

Kalau memang maunya satu-satu berurutan (misalnya untuk menghindari rate limit), pakai `for...of`:

```js
async function ambilSemua(urls) {
  const hasil = [];
  for (const url of urls) {
    const res = await fetch(url);
    hasil.push(await res.json());
  }
  console.log('selesai', hasil);
  return hasil;
}
```

Catatan: dengan `Promise.all`, satu fetch gagal saja akan membuat seluruh fungsi reject. Kalau mau yang gagal dilewati saja, pakai `Promise.allSettled` lalu saring yang `status === 'fulfilled'`.
