```js
function debounce(fn, ms) {
  let timer;

  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), ms);
  };
}

// Contoh pakai di search input
const onSearch = debounce((query) => {
  console.log("Cari:", query);
  // fetch(`/api/search?q=${encodeURIComponent(query)}`)
}, 300);

document.querySelector("#search").addEventListener("input", (e) => {
  onSearch(e.target.value);
});
```
