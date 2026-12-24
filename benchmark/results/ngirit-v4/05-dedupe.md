```js
const dedupeById = arr => [...arr.reduce((m, x) => (m.delete(x.id), m.set(x.id, x)), new Map()).values()];
```
