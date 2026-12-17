package queue

import "testing"

var lots = []string{"pao de queijo", "pappa sandwidh", "banana", "crackers", "strawberries", "chocolate chips"}

func helperQueueLots() *Queue[string] {
	q := &Queue[string]{}
	for _, v := range lots {
		q.Enqueue(v)
	}
	return q
}

func TestCanCreate(t *testing.T) {
	var q Queue[string] // the zero value is ready to use
	if n := q.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
}

func TestEnqueue(t *testing.T) {
	var q Queue[string]
	q.Enqueue("pao de queijo")
	if n := q.Count(); n != 1 {
		t.Errorf("Count() = %d, want 1", n)
	}
}

func TestEnqueueLots(t *testing.T) {
	if n := helperQueueLots().Count(); n != 6 {
		t.Errorf("Count() = %d, want 6", n)
	}
}

func TestDequeueSuccess(t *testing.T) {
	q := helperQueueLots()
	got, ok := q.Dequeue()
	if !ok || got != "pao de queijo" {
		t.Errorf("Dequeue() = %q, %v; want %q, true", got, ok, "pao de queijo")
	}
	if n := q.Count(); n != 5 {
		t.Errorf("Count() = %d, want 5", n)
	}
}

func TestDequeueError(t *testing.T) {
	var q Queue[string]
	if got, ok := q.Dequeue(); ok || got != "" {
		t.Errorf("Dequeue() on empty = %q, %v; want \"\", false", got, ok)
	}
	if n := q.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
}

func TestQueuePeek(t *testing.T) {
	q := helperQueueLots()
	got, ok := q.Peek()
	if !ok || got != "pao de queijo" {
		t.Errorf("Peek() = %q, %v; want %q, true", got, ok, "pao de queijo")
	}
	if n := q.Count(); n != 6 {
		t.Errorf("Count() after Peek = %d, want 6", n)
	}
}

func TestQueuePeekEmpty(t *testing.T) {
	var q Queue[string]
	if got, ok := q.Peek(); ok || got != "" {
		t.Errorf("Peek() on empty = %q, %v; want \"\", false", got, ok)
	}
}

func TestQueueDequeueUntilEmpty(t *testing.T) {
	q := helperQueueLots()
	for _, want := range lots { // first in, first out
		if got, ok := q.Dequeue(); !ok || got != want {
			t.Errorf("Dequeue() = %q, %v; want %q, true", got, ok, want)
		}
	}
	if n := q.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
}

func FuzzQueue(f *testing.F) {
	f.Add([]byte{1, 2, 3}, []byte{0, 0, 1, 0, 1, 1, 1})
	f.Fuzz(func(t *testing.T, vals []byte, ops []byte) {
		var q Queue[byte]
		var model []byte
		for i, op := range ops {
			if op%2 == 0 && i < len(vals) {
				q.Enqueue(vals[i])
				model = append(model, vals[i])
				continue
			}
			got, ok := q.Dequeue()
			if len(model) == 0 {
				if ok {
					t.Fatalf("Dequeue() on empty = %v, true", got)
				}
				continue
			}
			want := model[0]
			model = model[1:]
			if !ok || got != want {
				t.Fatalf("Dequeue() = %v, %v; want %v, true", got, ok, want)
			}
		}
		if q.Count() != len(model) {
			t.Fatalf("Count() = %d, want %d", q.Count(), len(model))
		}
	})
}
