```js
function dedupeById(arr) {
  const map = new Map();

  for (const item of arr) {
    map.delete(item.id);
    map.set(item.id, item);
  }

  return [...map.values()];
}
```
