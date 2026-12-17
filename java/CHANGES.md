# Changes since the 2019 version

## Fixed

Each fix has a test in `Regression2019Test` that fails on the 2019 code and
passes now.

- `kthFromEnd(k)` with `k` equal to the length of the list returned the first
  value instead of failing. The 2019 test for this case used `k = 5` on a
  4-item list, so it never hit it.
  Test: `kthFromEndRejectsKEqualToLength`.
- `kthFromEnd` on an empty list threw a `NullPointerException`. It now throws
  `IndexOutOfBoundsException`.
  Test: `kthFromEndOnEmptyListIsOutOfRangeNotNullPointer`.
- Merging lists of different lengths lost values: the rest of the longer list
  was cut off.
  Tests: `mergeKeepsTailOfLongerSecondList`, `mergeKeepsTailOfLongerFirstList`.
- Merging into an empty list left it empty, losing every value of the second
  list.
  Test: `mergeIntoEmptyListKeepsSecondList`.
- `insertBefore` and `insertAfter` ignored the list's comparison function, so
  they could not find a value that `includes` found.
  Tests: `insertBeforeUsesTheListsEquality`, `insertAfterUsesTheListsEquality`.

## Changed

- Build: Gradle 5.6.2 to 9.9.4 (wrapper regenerated, distribution checked by
  SHA-256). Gradle 5.6.2 cannot start on JDK 21.
- `jcenter()` to `mavenCentral()`.
- Java toolchain 21. Compiled with `-Xlint:all -Werror`.
- JUnit 5.4.2 to JUnit 6.1.3 (Jupiter API), through the `junit-bom`.
- Removed the unused `commons-math3` and `guava` dependencies.
- `LinkList`, `Stack` and `Queue` are generic (`LinkList<T>`) instead of
  holding only `String`.
- The comparison function is a `BiPredicate<T, T>` given to the constructor.
  The default compares with `Objects.equals`.
- `peek()` returns `Optional<T>` instead of the `RetObj` flag-and-value
  holder.
- `Queue.dequeue()` removes and returns the front value. In 2019 it was
  `dequeue(value)` and removed a named value from anywhere in the queue,
  which is not first in, first out.
- `Stack.pop()` and `Queue.dequeue()` throw `NoSuchElementException` when
  empty. In 2019 `pop()` returned `""`, which looked the same as popping
  an empty string.
- `get(value)` throws `NoSuchElementException` instead of a bare
  `RuntimeException`. `kthFromEnd` throws `IllegalArgumentException` for a
  negative `k`.
- `listA.mergeList(listA, listB)` is now `listA.merge(listB)`. The nodes of
  `listB` move into `listA`, so `listB` is left empty instead of sharing
  nodes with it. Merging a list into itself throws.
- `toStr()` is now `toString()`. `append` returns nothing (it always returned
  `true`).
- The list head and nodes are private. Tests check the order through
  `toString()` and `traverse`.
- Added `isEmpty()` and `removeFirst()`. `Stack` and `Queue` use
  `removeFirst()` instead of peeking and then removing by value.
