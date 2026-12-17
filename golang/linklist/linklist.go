// Package linklist is a singly linked list.
package linklist

import (
	"fmt"
	"iter"
	"strings"
)

type node[T comparable] struct {
	value T
	next  *node[T]
}

// LinkList is a singly linked list. The zero value is an empty list.
type LinkList[T comparable] struct {
	head *node[T]
}

// All yields the values from head to tail.
func (list *LinkList[T]) All() iter.Seq[T] {
	return func(yield func(T) bool) {
		for cur := list.head; cur != nil; cur = cur.next {
			if !yield(cur.value) {
				return
			}
		}
	}
}

// String returns the values from head to tail, separated by commas.
func (list *LinkList[T]) String() string {
	var parts []string
	for v := range list.All() {
		parts = append(parts, fmt.Sprint(v))
	}
	return strings.Join(parts, ",")
}

// Count returns the number of values in the list. O(n).
func (list *LinkList[T]) Count() int {
	c := 0
	for range list.All() {
		c++
	}
	return c
}

// Insert adds a value at the head of the list. O(1).
func (list *LinkList[T]) Insert(value T) {
	list.head = &node[T]{value: value, next: list.head}
}

// Append adds a value at the tail of the list. O(n).
func (list *LinkList[T]) Append(value T) {
	n := &node[T]{value: value}
	if list.head == nil {
		list.head = n
		return
	}
	cur := list.head
	for cur.next != nil {
		cur = cur.next
	}
	cur.next = n
}

// Includes reports whether value is in the list.
func (list *LinkList[T]) Includes(value T) bool {
	for v := range list.All() {
		if v == value {
			return true
		}
	}
	return false
}

// Remove deletes the first node holding value. It reports whether one was found.
func (list *LinkList[T]) Remove(value T) bool {
	var prev *node[T]
	for cur := list.head; cur != nil; prev, cur = cur, cur.next {
		if cur.value != value {
			continue
		}
		if prev == nil {
			list.head = cur.next
		} else {
			prev.next = cur.next
		}
		return true
	}
	return false
}

// Peek returns the value at the head without removing it.
// ok is false if the list is empty.
func (list *LinkList[T]) Peek() (value T, ok bool) {
	if list.head == nil {
		return value, false
	}
	return list.head.value, true
}

// PopFront removes and returns the value at the head. O(1).
// ok is false if the list is empty.
func (list *LinkList[T]) PopFront() (value T, ok bool) {
	if list.head == nil {
		return value, false
	}
	value = list.head.value
	list.head = list.head.next
	return value, true
}

// InsertBefore adds newVal immediately before the first node holding target.
// It reports whether target was found.
func (list *LinkList[T]) InsertBefore(target, newVal T) bool {
	var prev *node[T]
	for cur := list.head; cur != nil; prev, cur = cur, cur.next {
		if cur.value != target {
			continue
		}
		n := &node[T]{value: newVal, next: cur}
		if prev == nil {
			list.head = n
		} else {
			prev.next = n
		}
		return true
	}
	return false
}

// InsertAfter adds newVal immediately after the first node holding target.
// It reports whether target was found.
func (list *LinkList[T]) InsertAfter(target, newVal T) bool {
	for cur := list.head; cur != nil; cur = cur.next {
		if cur.value == target {
			cur.next = &node[T]{value: newVal, next: cur.next}
			return true
		}
	}
	return false
}

// KthFromEnd returns the value k places from the tail: k=0 is the last value.
// ok is false if k is negative or k >= Count().
func (list *LinkList[T]) KthFromEnd(k int) (value T, ok bool) {
	if k < 0 {
		return value, false
	}
	// Move lead k+1 nodes out, then walk both until lead falls off the end.
	lead := list.head
	for range k + 1 {
		if lead == nil {
			return value, false
		}
		lead = lead.next
	}
	trail := list.head
	for lead != nil {
		lead, trail = lead.next, trail.next
	}
	return trail.value, true
}

// Merge zips other into list, alternating nodes and starting with list's head:
// [1,2,3] merged with [a,b] gives [1,a,2,b,3]. Leftover nodes of the longer
// list stay at the end. other is left empty.
func (list *LinkList[T]) Merge(other *LinkList[T]) {
	if list == other {
		return
	}
	if list.head == nil {
		list.head = other.head
		other.head = nil
		return
	}
	a, b := list.head, other.head
	for a != nil && b != nil {
		aNext, bNext := a.next, b.next
		a.next = b
		if aNext == nil {
			break // the rest of other is already linked after b
		}
		b.next = aNext
		a, b = aNext, bNext
	}
	other.head = nil
}
