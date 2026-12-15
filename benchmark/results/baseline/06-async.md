Masalahnya ada pada penggunaan `forEach` dengan callback `async`.

`forEach` tidak menunggu callback asynchronous selesai. Ketika callback mencapai `await fetch(url)`, fungsi `ambilSemua` tetap melanjutkan eksekusi ke baris berikutnya, sehingga `console.log('selesai', hasil)` dijalankan sebelum proses fetch selesai dan sebelum data dimasukkan ke array `hasil`.

Untuk memperbaikinya, gunakan `Promise.all` bersama `map`. Berbeda dengan `forEach`, `map` akan menghasilkan array berisi Promise, lalu `Promise.all` menunggu semua Promise tersebut selesai.

```javascript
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

Dengan kode di atas, semua URL akan diambil secara paralel, dan baris `console.log('selesai', hasil)` hanya akan dijalankan setelah seluruh proses fetch dan parsing JSON selesai.
