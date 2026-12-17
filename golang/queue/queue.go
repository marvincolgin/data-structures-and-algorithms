// Package queue is a first-in, first-out queue built on linklist.
package queue

import "github.com/marvincolgin/data-structures-and-algorithms/golang/linklist"

// Queue is a FIFO queue. The zero value is an empty queue.
type Queue[T comparable] struct {
	data linklist.LinkList[T]
}

// Count returns the number of values in the queue.
func (q *Queue[T]) Count() int {
	return q.data.Count()
}

// String returns the values from front to back, separated by commas.
func (q *Queue[T]) String() string {
	return q.data.String()
}

// Enqueue adds a value to the back of the queue. O(n): the list keeps no tail pointer.
func (q *Queue[T]) Enqueue(value T) {
	q.data.Append(value)
}

// Dequeue removes and returns the front value. ok is false if the queue is empty.
func (q *Queue[T]) Dequeue() (value T, ok bool) {
	return q.data.PopFront()
}

// Peek returns the front value without removing it. ok is false if the queue is empty.
func (q *Queue[T]) Peek() (value T, ok bool) {
	return q.data.Peek()
}
