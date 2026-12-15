```js
const dedupeById = arr => {
  const m = new Map();
  for (const x of arr) { m.delete(x.id); m.set(x.id, x); }
  return [...m.values()];
};
```

`delete`+`set` = posisi ikut kemunculan terakhir ✓
