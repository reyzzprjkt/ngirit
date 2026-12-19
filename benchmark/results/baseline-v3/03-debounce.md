Berikut fungsi `debounce` di JavaScript:

```js
function debounce(fn, ms) {
  let timerId;

  return function (...args) {
    clearTimeout(timerId);

    timerId = setTimeout(() => {
      fn.apply(this, args);
    }, ms);
  };
}
```

Cara pakai untuk search input:

```js
const searchInput = document.querySelector('#search');

function handleSearch(event) {
  const query = event.target.value;
  console.log('Mencari:', query);
  // Lakukan pencarian / fetch API di sini
}

const debouncedSearch = debounce(handleSearch, 300);

searchInput.addEventListener('input', debouncedSearch);
```

Cara kerjanya:

1. Setiap kali user mengetik, timer sebelumnya dibatalkan dengan `clearTimeout`.
2. Timer baru dibuat dengan durasi `ms` milidetik.
3. Jika user terus mengetik sebelum timer selesai, `fn` tidak akan dijalankan.
4. `fn` hanya dijalankan sekali setelah user berhenti mengetik selama `ms` milidetik.

Pada contoh di atas, pencarian baru dilakukan 300 ms setelah ketikan terakhir, sehingga API tidak dipanggil pada setiap huruf yang diketik.
