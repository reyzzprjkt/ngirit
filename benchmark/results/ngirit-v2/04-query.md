```js
function parseQuery(str) {
  const out = {};
  for (const [k, v] of new URLSearchParams(str)) {
    out[k] = k in out ? [].concat(out[k], v) : v;
  }
  return out;
}
```

`parseQuery('a=1&b=halo%20dunia&a=2')` → `{a:['1','2'], b:'halo dunia'}`
