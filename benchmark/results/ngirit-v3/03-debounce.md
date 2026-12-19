```js
const debounce = (fn, ms) => {
  let t;
  return (...args) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), ms);
  };
};

// pakai:
input.addEventListener('input', debounce(e => search(e.target.value), 300));
```
