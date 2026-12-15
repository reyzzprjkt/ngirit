Berikut fungsi `debounce` di JavaScript yang bisa kamu gunakan untuk search input:

```javascript
function debounce(fn, ms) {
  let timeoutId;

  return function (...args) {
    clearTimeout(timeoutId);

    timeoutId = setTimeout(() => {
      fn.apply(this, args);
    }, ms);
  };
}
```

Cara penggunaannya:

```javascript
const searchInput = document.querySelector('#search');

const handleSearch = debounce((event) => {
  console.log('Mencari:', event.target.value);
  // Panggil API pencarian di sini
}, 300);

searchInput.addEventListener('input', handleSearch);
```

Setiap kali user mengetik, timer sebelumnya akan dibatalkan dan timer baru dimulai. Fungsi pencarian hanya akan dijalankan sekali setelah user berhenti mengetik selama 300 milidetik.
