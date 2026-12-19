```js
function parseQuery(str) {
  const out = {};
  for (const part of str.split('&')) {
    if (!part) continue;
    const i = part.indexOf('=');
    const k = decodeURIComponent((i < 0 ? part : part.slice(0, i)).replace(/\+/g, ' '));
    const v = decodeURIComponent((i < 0 ? '' : part.slice(i + 1)).replace(/\+/g, ' '));
    if (Object.hasOwn(out, k)) out[k] = [].concat(out[k], v);
    else out[k] = v;
  }
  return out;
}
```
