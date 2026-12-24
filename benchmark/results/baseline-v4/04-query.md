```javascript
function parseQuery(str) {
  const result = {};
  if (!str) return result;

  for (const pair of str.split('&')) {
    if (!pair) continue;
    const eq = pair.indexOf('=');
    const rawKey = eq === -1 ? pair : pair.slice(0, eq);
    const rawVal = eq === -1 ? '' : pair.slice(eq + 1);
    const key = decodeURIComponent(rawKey.replace(/\+/g, ' '));
    const val = decodeURIComponent(rawVal.replace(/\+/g, ' '));

    if (key in result) {
      result[key] = Array.isArray(result[key]) ? [...result[key], val] : [result[key], val];
    } else {
      result[key] = val;
    }
  }
  return result;
}
```
