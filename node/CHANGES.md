# Changes

The 2019 version is the `node/` folder at commit `HEAD` before this change.

## Fixed

Each fix has a regression test that fails on the 2019 code and passes now.

- **LinkList.remove() threw whenever `comparison_func` was set.** It wrote
  `found = True` (Python spelling), a ReferenceError.
  Test: `regression: remove() with a comparison_func removes the match`.
- **LinkList.kthFromEnd(k) with k equal to the list length returned the
  head** instead of failing. Valid k is 0 to count() - 1.
  Test: `regression: kthFromEnd(k) with k == length fails instead of returning the head`.
- **LinkList.kthFromEnd() threw TypeError on an empty list.**
  Test: `regression: kthFromEnd() on an empty list returns retBool false`.
- **LinkList.mergeList() lost nodes when the lists differed in length.**
  Everything past the shorter list's length was dropped.
  Test: `regression: mergeList() keeps the tail of the longer list`.
- **LinkList.mergeList() into an empty listA returned an empty list**
  instead of listB's values.
  Test: `regression: mergeList() into an empty listA returns listB's values`.
- **LinkList.count() and toStr() hung forever on a cyclic list.** toStr()
  had a guard for this, but it called count() first, which never returned.
  Both now throw `Error('LinkList contains a cycle')`.
  Test: `regression: count() and toStr() terminate on a cyclic list`.
- **Stack.pop() and Stack.peek() used a global variable named `stack`**
  instead of `this`. They only worked because the old tests leaked a global
  of that name; any other caller got a ReferenceError, or the wrong stack.
  Test: `regression: pop() and peek() use this stack, not a global named \`stack\``.
- **BinarySearchTree.contains() returned `undefined` for any value below the
  root.** The recursive calls did not return their result.
  Test: `regression: contains() finds values below the root`.
- **BinaryTree.traverse() and returnAsArr() threw TypeError on an empty
  tree.** They now visit nothing and return `[]`.
  Test: `regression: traversing an empty tree returns []`.

## Changed

- ES modules (`"type": "module"`, `import`/`export`) instead of CommonJS.
- Tests use the built-in `node:test` runner and `node:assert/strict`
  instead of mocha, chai and nyc. Coverage is `node --test
  --experimental-test-coverage`. All 2019 tests are ported with the same
  names and intent.
- Seeded property tests check each structure against plain arrays.
- JSDoc types, checked with `tsc --checkJs` (TypeScript is the only dev
  dependency). `src/typings.json` (a 2017 `typings` tool file) is removed.
- `"engines": { "node": ">=22" }`; fresh lockfile (v3), `npm audit` reports 0.
  The 2019 lockfile reported 31 (2 low, 10 moderate, 12 high, 7 critical).
- package.json: name `dsa-node`, license MIT (matching the repo LICENSE),
  a description, `private: true`.
- toStr() no longer calls `process.exit(1)` on a cycle; it throws.
- BinarySearchTree.add() and contains() are loops instead of recursion,
  so a degenerate (list-shaped) tree cannot overflow the call stack.
- Stack.pop() unlinks the head directly instead of removing by value.
- `TraverseMethod` and `ComparisonSign` are frozen.
- `src/README.md` (which said to run mocha) is replaced by `README.md`.

## Unchanged on purpose

- `Queue.dequeue(val)` still removes the first entry equal to `val`, not
  the front of the queue. The 2019 tests rely on it.
- `includes()`, `remove()` and `insertBefore()` still use loose equality
  (`==`) by default, and `insertBefore()` still ignores `comparison_func`.
- A BinarySearchTree ignores a value equal to one already in it.
