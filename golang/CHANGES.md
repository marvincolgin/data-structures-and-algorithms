# Changes

## 2026 update

### Fixed

Each regression test below was also run, in a copy written against the 2019
API, on the untouched 2019 files. It fails there and passes here.

- **Tree `Contains` only found the root.** It recursed into the children but
  threw the result away, so any value below the root was reported missing.
  Test: `TestContainsBelowRoot`.
- **`KthFromEnd` panicked on an empty list.** It read `head.next` without
  checking for a nil head. Test: `TestKthFromEndEmpty`.
- **`KthFromEnd(k)` with k equal to the list length returned the head.** That
  k is out of range (k=0 is the last value), so it now reports not found. The
  2019 test for this case compared the wrong variables and could never fail.
  Test: `TestKthFromEndKEqualsLength`.
- **Merging lists of different lengths lost values.** When one list was two or
  more longer than the other, its tail was cut off. Test:
  `TestMergeUnequalLengths`.
- **Merging into an empty list returned an empty list**, dropping every value
  of the other list. Test: `TestMergeIntoEmpty`.
- **Stack `Pop` panicked on values Go cannot compare**, such as a slice. Pop
  peeked at the top and then removed it by searching for an equal value.
  It now unlinks the head directly. Test: `TestPopUncomparableValue`.

### Changed

- The folder is a Go module (`go.mod`, Go 1.26) instead of a GOPATH tree. The
  packages moved from `golang/src/<pkg>` to `golang/<pkg>`.
- All four types are generic: `LinkList[T]`, `Stack[T]`, `Queue[T]` and
  `BinarySearchTree[T]` replace `interface{}`. Zero values are ready to use;
  the `Init` methods are gone.
- Results that may be missing return `(value, ok)`, in that order, instead of
  `(bool, interface{})`.
- `Queue.Dequeue()` now removes and returns the front value. In 2019 it took
  a value and removed the first match from anywhere in the queue.
- Linked list: `ToStr` is now `String`; `All` returns an iterator; `PopFront`
  is new; `InsertBefore` no longer takes an "after instead" flag (use
  `InsertAfter`); `MergeList(a, b)` is now `a.Merge(&b)`, which empties `b`.
  The unused `Get`, `toJSON` and node `prev` field are gone, and so is the
  `os.Exit` loop guard in `ToStr`.
- Tree: `tree.New[T]()` orders by `cmp.Compare`; `tree.NewFunc(compare)` takes
  a standard three-way compare function instead of a function plus
  less/greater/equal constants. `ReturnAsArr` is now `Values`; the traversal
  constants are `PreOrder`, `InOrder` and `PostOrder`. `Add` and `Contains`
  are loops instead of recursion. Adding a value already in the tree still
  does nothing.
- Tests are table-driven where that was natural, and each package has a fuzz
  test against a slice or map model.
