package stack

import (
	"slices"
	"testing"
)

func helperStackAddLots() *Stack[string] {
	s := &Stack[string]{}
	s.Push("pao de queijo")
	s.Push("pappa sandwich")
	s.Push("banana")
	return s
}

func TestCanCreate(t *testing.T) {
	var s Stack[string] // the zero value is ready to use
	if n := s.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
}

func TestPushAndPeek(t *testing.T) {
	var s Stack[string]
	s.Push("pao de queijo")
	got, ok := s.Peek()
	if !ok || got != "pao de queijo" {
		t.Errorf("Peek() = %q, %v; want %q, true", got, ok, "pao de queijo")
	}
	if n := s.Count(); n != 1 {
		t.Errorf("Count() after Peek = %d, want 1", n)
	}
}

func TestCount(t *testing.T) {
	if got := helperStackAddLots().Count(); got != 3 {
		t.Errorf("Count() = %d, want 3", got)
	}
}

func TestPop(t *testing.T) {
	s := helperStackAddLots()
	got, ok := s.Pop()
	if !ok || got != "banana" {
		t.Errorf("Pop() = %q, %v; want %q, true", got, ok, "banana")
	}
	if n := s.Count(); n != 2 {
		t.Errorf("Count() = %d, want 2", n)
	}
}

func TestPopEmpty(t *testing.T) {
	s := helperStackAddLots()
	for _, want := range []string{"banana", "pappa sandwich", "pao de queijo"} {
		if got, ok := s.Pop(); !ok || got != want {
			t.Errorf("Pop() = %q, %v; want %q, true", got, ok, want)
		}
	}
	if n := s.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
	if got, ok := s.Pop(); ok || got != "" {
		t.Errorf("Pop() on empty = %q, %v; want \"\", false", got, ok)
	}
}

// Regression: 2019 Pop found the top value and then removed it by comparing
// values with ==, which panics when the stack holds an uncomparable value
// such as a slice.
func TestPopUncomparableValue(t *testing.T) {
	var s Stack[any]
	s.Push([]int{1, 2})
	got, ok := s.Pop()
	if !ok || !slices.Equal(got.([]int), []int{1, 2}) {
		t.Errorf("Pop() = %v, %v; want [1 2], true", got, ok)
	}
	if n := s.Count(); n != 0 {
		t.Errorf("Count() = %d, want 0", n)
	}
}

func FuzzStack(f *testing.F) {
	f.Add([]byte{1, 2, 3}, []byte{0, 1, 0})
	f.Fuzz(func(t *testing.T, vals []byte, ops []byte) {
		var s Stack[byte]
		var model []byte
		for i, op := range ops {
			if op%2 == 0 && i < len(vals) {
				s.Push(vals[i])
				model = append(model, vals[i])
				continue
			}
			got, ok := s.Pop()
			if len(model) == 0 {
				if ok {
					t.Fatalf("Pop() on empty = %v, true", got)
				}
				continue
			}
			want := model[len(model)-1]
			model = model[:len(model)-1]
			if !ok || got != want {
				t.Fatalf("Pop() = %v, %v; want %v, true", got, ok, want)
			}
		}
		if s.Count() != len(model) {
			t.Fatalf("Count() = %d, want %d", s.Count(), len(model))
		}
	})
}
