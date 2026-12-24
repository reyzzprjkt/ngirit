```js
function parseQuery(str) {
  const o = {};
  for (const [k, v] of new URLSearchParams(str))
    o[k] = k in o ? [].concat(o[k], v) : v;
  return o;
}
```
