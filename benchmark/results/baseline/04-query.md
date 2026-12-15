Berikut fungsi `parseQuery(str)` di JavaScript:

```js
function parseQuery(str) {
  const result = {};
  const params = new URLSearchParams(str);

  for (const [key, value] of params) {
    if (Object.hasOwn(result, key)) {
      if (Array.isArray(result[key])) {
        result[key].push(value);
      } else {
        result[key] = [result[key], value];
      }
    } else {
      result[key] = value;
    }
  }

  return result;
}
```

Contoh penggunaan:

```js
console.log(parseQuery('a=1&b=halo%20dunia&a=2'));
// { a: ['1', '2'], b: 'halo dunia' }
```

Fungsi ini menggunakan `URLSearchParams` untuk memecah query string sekaligus melakukan URL decoding, misalnya `%20` menjadi spasi. Jika sebuah key hanya muncul sekali, nilainya disimpan sebagai string. Jika key yang sama muncul lagi, nilainya diubah menjadi array dan nilai berikutnya ditambahkan ke array tersebut.
