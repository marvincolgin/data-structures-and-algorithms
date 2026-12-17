# Go data structures

A singly linked list, a stack, a queue and a binary search tree, written for
Code Fellows in 2019 and brought up to date in 2026. All four are generic.

| Package    | What it is                                                     |
|------------|----------------------------------------------------------------|
| `linklist` | Singly linked list: insert, append, remove, k-th from end, merge |
| `stack`    | LIFO stack on `linklist`                                       |
| `queue`    | FIFO queue on `linklist`                                       |
| `tree`     | Binary search tree with pre-, in- and post-order traversal      |

Needs Go 1.26 or later. Run everything from this `golang/` folder:

```sh
go vet ./...
go test -race ./...
```

Each package has a fuzz test that checks it against a plain slice or map.
To run one for a while:

```sh
go test ./linklist -run '^$' -fuzz '^FuzzMerge$' -fuzztime 30s
```

What changed since 2019, and the bugs that were fixed, are in
[CHANGES.md](CHANGES.md).
