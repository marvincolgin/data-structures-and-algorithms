// Package tree is a binary search tree.
package tree

import "cmp"

// Order is the order in which Traverse visits nodes.
type Order int

const (
	PreOrder  Order = iota // node, left, right
	InOrder                // left, node, right (sorted order for a search tree)
	PostOrder              // left, right, node
)

type node[T any] struct {
	value       T
	left, right *node[T]
}

// BinarySearchTree keeps values in sorted order. Adding a value that is
// already in the tree does nothing.
type BinarySearchTree[T any] struct {
	root    *node[T]
	compare func(a, b T) int
}

// New returns an empty tree ordered by cmp.Compare.
func New[T cmp.Ordered]() *BinarySearchTree[T] {
	return NewFunc(cmp.Compare[T])
}

// NewFunc returns an empty tree ordered by compare, which returns a negative
// number when a < b, zero when a == b and a positive number when a > b.
func NewFunc[T any](compare func(a, b T) int) *BinarySearchTree[T] {
	return &BinarySearchTree[T]{compare: compare}
}

// Traverse calls visit with each value in the given order.
func (t *BinarySearchTree[T]) Traverse(order Order, visit func(T)) {
	var walk func(n *node[T])
	walk = func(n *node[T]) {
		if n == nil {
			return
		}
		if order == PreOrder {
			visit(n.value)
		}
		walk(n.left)
		if order == InOrder {
			visit(n.value)
		}
		walk(n.right)
		if order == PostOrder {
			visit(n.value)
		}
	}
	walk(t.root)
}

// Values returns the values in the given order.
func (t *BinarySearchTree[T]) Values(order Order) []T {
	values := []T{}
	t.Traverse(order, func(v T) { values = append(values, v) })
	return values
}

// Add puts value in the tree.
func (t *BinarySearchTree[T]) Add(value T) {
	link := &t.root
	for *link != nil {
		switch c := t.compare(value, (*link).value); {
		case c < 0:
			link = &(*link).left
		case c > 0:
			link = &(*link).right
		default:
			return // already present
		}
	}
	*link = &node[T]{value: value}
}

// Contains reports whether value is in the tree.
func (t *BinarySearchTree[T]) Contains(value T) bool {
	n := t.root
	for n != nil {
		switch c := t.compare(value, n.value); {
		case c < 0:
			n = n.left
		case c > 0:
			n = n.right
		default:
			return true
		}
	}
	return false
}
