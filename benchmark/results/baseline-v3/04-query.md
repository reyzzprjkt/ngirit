```js
function parseQuery(str) {
  const result = {};

  if (!str) return result;

  const query = str.startsWith('?') ? str.slice(1) : str;

  for (const pair of query.split('&')) {
    if (!pair) continue;

    const eqIndex = pair.indexOf('=');
    const rawKey = eqIndex === -1 ? pair : pair.slice(0, eqIndex);
    const rawValue = eqIndex === -1 ? '' : pair.slice(eqIndex + 1);

    const key = decodeURIComponent(rawKey.replace(/\+/g, ' '));
    const value = decodeURIComponent(rawValue.replace(/\+/g, ' '));

    if (key in result) {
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

Contoh pemakaian:

```js
parseQuery('a=1&b=halo%20dunia&a=2');
// { a: ['1', '2'], b: 'halo dunia' }

parseQuery('?nama=Budi+Santoso&umur=25');
// { nama: 'Budi Santoso', umur: '25' }

parseQuery('');
// {}
```

Key yang muncul sekali disimpan sebagai string, sedangkan key yang berulang diubah menjadi array berisi semua nilainya secara berurutan.
