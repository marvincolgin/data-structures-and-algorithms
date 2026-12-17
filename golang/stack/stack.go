// Package stack is a last-in, first-out stack built on linklist.
package stack

import "github.com/marvincolgin/data-structures-and-algorithms/golang/linklist"

// Stack is a LIFO stack. The zero value is an empty stack.
type Stack[T comparable] struct {
	data linklist.LinkList[T]
}

// Count returns the number of values on the stack.
func (s *Stack[T]) Count() int {
	return s.data.Count()
}

// Push adds a value to the top of the stack.
func (s *Stack[T]) Push(value T) {
	s.data.Insert(value)
}

// Pop removes and returns the top value. ok is false if the stack is empty.
func (s *Stack[T]) Pop() (value T, ok bool) {
	return s.data.PopFront()
}

// Peek returns the top value without removing it. ok is false if the stack is empty.
func (s *Stack[T]) Peek() (value T, ok bool) {
	return s.data.Peek()
}
