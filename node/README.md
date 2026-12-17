# Data structures in JavaScript (Node)

Linked list, stack, queue, binary tree and binary search tree, written for
Code Fellows 401 in 2019 and brought up to date in 2026.

| Folder | Exports |
| --- | --- |
| `src/linklist` | `LinkNode`, `LinkList` |
| `src/stack` | `Stack` |
| `src/queue` | `Queue` |
| `src/tree` | `Node`, `BinaryTree`, `BinarySearchTree`, `TraverseMethod`, `ComparisonSign` |

Plain ES modules, no runtime dependencies. Types are JSDoc comments,
checked by TypeScript.

## Run

Needs Node 22 or later. From this `node/` folder:

```sh
npm ci              # installs TypeScript, the only dev dependency
npm test            # node --test: every src/**/test.js
npm run typecheck   # tsc --checkJs over the source (not the tests)
npm run coverage    # node --test with the built-in coverage report
```

`npm test` and `npm run coverage` need nothing installed; `npm ci` is only
for the type check.

What changed from the 2019 version, and the bugs fixed, are in
[CHANGES.md](CHANGES.md).
