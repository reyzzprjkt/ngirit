Berikut fungsi `dedupeById` di JavaScript:

```js
function dedupeById(arr) {
  const map = new Map();

  for (const item of arr) {
    // Hapus entri lama supaya urutannya pindah ke kemunculan terakhir
    if (map.has(item.id)) {
      map.delete(item.id);
    }
    map.set(item.id, item);
  }

  return [...map.values()];
}
```

Contoh penggunaannya:

```js
const data = [
  { id: 1, v: 'a' },
  { id: 2, v: 'b' },
  { id: 1, v: 'c' }
];

console.log(dedupeById(data));
// Hasil: [{ id: 2, v: 'b' }, { id: 1, v: 'c' }]
```

Fungsi ini menggunakan `Map` karena `Map` menjaga urutan penyisipan. Setiap kali menemukan `id` yang sudah ada, entri lama dihapus lalu dimasukkan kembali, sehingga yang tersimpan adalah kemunculan terakhir dan urutannya mengikuti kemunculan terakhir tersebut.
