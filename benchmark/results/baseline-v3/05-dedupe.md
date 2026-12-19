```js
function dedupeById(arr) {
  const map = new Map();

  for (const item of arr) {
    // Hapus dulu supaya posisi id ini pindah ke kemunculan terakhirnya
    map.delete(item.id);
    map.set(item.id, item);
  }

  return [...map.values()];
}
```

Contoh pemakaian:

```js
const data = [
  { id: 1, v: 'a' },
  { id: 2, v: 'b' },
  { id: 1, v: 'c' },
];

console.log(dedupeById(data));
// [{ id: 2, v: 'b' }, { id: 1, v: 'c' }]
```

Cara kerjanya: `Map` menjaga urutan penyisipan. Setiap kali `id` yang sama muncul lagi, entri lama dihapus lalu dimasukkan ulang, jadi yang tersimpan adalah kemunculan terakhir dan posisinya mengikuti kemunculan terakhir tersebut. Kompleksitasnya O(n).
