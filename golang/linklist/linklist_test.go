package linklist

import (
	"slices"
	"testing"
)

// fromSlice builds a list whose head-to-tail order matches vals.
func fromSlice[T comparable](vals ...T) *LinkList[T] {
	list := &LinkList[T]{}
	for _, v := range vals {
		list.Append(v)
	}
	return list
}

func helperInsertMany() *LinkList[string] {
	list := &LinkList[string]{}
	for _, v := range []string{"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"} {
		list.Insert(v)
	}
	return list
}

func helperInsertBefore() *LinkList[string] {
	list := &LinkList[string]{}
	list.Insert("1")
	list.Insert("3")
	list.Insert("2")
	return list // 2,3,1
}

func helperKthFromEnd() *LinkList[string] {
	list := &LinkList[string]{}
	list.Insert("2")
	list.Insert("8")
	list.Insert("3")
	list.Insert("1")
	return list // 1,3,8,2
}

func TestNode(t *testing.T) {
	n := node[string]{value: "test"}
	if n.value != "test" {
		t.Errorf("node.value = %q, want %q", n.value, "test")
	}
}

func TestCountEmpty(t *testing.T) {
	var list LinkList[string]
	if got := list.Count(); got != 0 {
		t.Errorf("Count() = %d, want 0", got)
	}
}

func TestAppend(t *testing.T) {
	var list LinkList[rune]
	list.Append('1')
	if list.head == nil {
		t.Fatal("head is nil")
	}
	if got := list.Count(); got != 1 {
		t.Errorf("Count() = %d, want 1", got)
	}
}

func TestAppendMany(t *testing.T) {
	want := []string{"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}
	list := fromSlice(want...)
	if got := list.Count(); got != 10 {
		t.Errorf("Count() = %d, want 10", got)
	}
	if got := slices.Collect(list.All()); !slices.Equal(got, want) {
		t.Errorf("values = %v, want %v", got, want)
	}
}

func TestInsertOne(t *testing.T) {
	var list LinkList[string]
	list.Insert("1")
	if list.head == nil {
		t.Fatal("head is nil")
	}
	if got := list.Count(); got != 1 {
		t.Errorf("Count() = %d, want 1", got)
	}
	if list.head.value != "1" {
		t.Errorf("head.value = %q, want %q", list.head.value, "1")
	}
}

func TestInsertMany(t *testing.T) {
	list := helperInsertMany()
	want := []string{"9", "8", "7", "6", "5", "4", "3", "2", "1", "0"}
	if got := list.Count(); got != 10 {
		t.Errorf("Count() = %d, want 10", got)
	}
	if got := slices.Collect(list.All()); !slices.Equal(got, want) {
		t.Errorf("values = %v, want %v", got, want)
	}
}

func TestIncludes(t *testing.T) {
	list := helperInsertMany()
	tests := []struct {
		value string
		want  bool
	}{
		{"5", true},
		{"0", true},
		{"9", true},
		{"five", false},
	}
	for _, tt := range tests {
		if got := list.Includes(tt.value); got != tt.want {
			t.Errorf("Includes(%q) = %v, want %v", tt.value, got, tt.want)
		}
	}
}

func TestRemove(t *testing.T) {
	list := helperInsertMany()
	if !list.Remove("5") {
		t.Error(`Remove("5") = false, want true`)
	}
	if got := list.Count(); got != 9 {
		t.Errorf("Count() = %d, want 9", got)
	}
	if list.Remove("five") {
		t.Error(`Remove("five") = true, want false`)
	}
}

func TestPeekHead(t *testing.T) {
	list := helperInsertMany()
	got, ok := list.Peek()
	if !ok || got != "9" {
		t.Errorf("Peek() = %q, %v; want %q, true", got, ok, "9")
	}
}

func TestPeekHeadEmpty(t *testing.T) {
	var list LinkList[string]
	got, ok := list.Peek()
	if ok || got != "" {
		t.Errorf("Peek() = %q, %v; want \"\", false", got, ok)
	}
}

func TestInsertBefore(t *testing.T) {
	tests := []struct {
		target, newVal string
		wantOK         bool
		want           string
	}{
		{"3", "4", true, "2,4,3,1"},
		{"1", "5", true, "2,3,5,1"},
		{"2", "5", true, "5,2,3,1"},
		{"4", "5", false, "2,3,1"},
	}
	for _, tt := range tests {
		list := helperInsertBefore()
		ok := list.InsertBefore(tt.target, tt.newVal)
		if ok != tt.wantOK || list.String() != tt.want {
			t.Errorf("InsertBefore(%q, %q) = %v, list %q; want %v, %q",
				tt.target, tt.newVal, ok, list.String(), tt.wantOK, tt.want)
		}
	}
}

func TestInsertAfter(t *testing.T) {
	tests := []struct {
		target, newVal string
		wantOK         bool
		want           string
	}{
		{"3", "5", true, "2,3,5,1"},
		{"2", "5", true, "2,5,3,1"},
		{"1", "5", true, "2,3,1,5"},
		{"4", "5", false, "2,3,1"},
	}
	for _, tt := range tests {
		list := helperInsertBefore()
		ok := list.InsertAfter(tt.target, tt.newVal)
		if ok != tt.wantOK || list.String() != tt.want {
			t.Errorf("InsertAfter(%q, %q) = %v, list %q; want %v, %q",
				tt.target, tt.newVal, ok, list.String(), tt.wantOK, tt.want)
		}
	}
}

func TestKthFromEnd(t *testing.T) {
	list := helperKthFromEnd() // 1,3,8,2
	tests := []struct {
		k      int
		want   string
		wantOK bool
	}{
		{0, "2", true},  // the tail
		{2, "3", true},  // "happy path", somewhere in the middle
		{3, "1", true},  // the head
		{5, "", false},  // past the head
		{-1, "", false}, // not a positive integer
	}
	for _, tt := range tests {
		got, ok := list.KthFromEnd(tt.k)
		if got != tt.want || ok != tt.wantOK {
			t.Errorf("KthFromEnd(%d) = %q, %v; want %q, %v", tt.k, got, ok, tt.want, tt.wantOK)
		}
	}
}

func TestKthFromEnd_OneLinkList(t *testing.T) {
	var list LinkList[string]
	list.Insert("blah")
	got, ok := list.KthFromEnd(0)
	if !ok || got != "blah" {
		t.Errorf("KthFromEnd(0) = %q, %v; want %q, true", got, ok, "blah")
	}
}

func TestLinkListMerge(t *testing.T) {
	var listA, listB LinkList[string]
	listA.Insert("apple")
	listA.Insert("bannana")
	listA.Insert("orange")
	listB.Insert("cheerios")
	listB.Insert("frosted flakes")
	listB.Insert("wheaties")

	listA.Merge(&listB)

	want := "orange,wheaties,bannana,frosted flakes,apple,cheerios"
	if got := listA.String(); got != want {
		t.Errorf("Merge: got %q, want %q", got, want)
	}
	if got := listB.Count(); got != 0 {
		t.Errorf("other list Count() = %d after Merge, want 0", got)
	}
}

func TestMergeEmptyCases(t *testing.T) {
	tests := []struct {
		name string
		a, b []string
		want string
	}{
		{"both empty", nil, nil, ""},
		{"other empty", []string{"1"}, nil, "1"},
		{"one each", []string{"1"}, []string{"a"}, "1,a"},
	}
	for _, tt := range tests {
		a, b := fromSlice(tt.a...), fromSlice(tt.b...)
		a.Merge(b)
		if got := a.String(); got != tt.want {
			t.Errorf("%s: got %q, want %q", tt.name, got, tt.want)
		}
	}
}

func TestPopFront(t *testing.T) {
	list := fromSlice("a", "b")
	for _, want := range []string{"a", "b"} {
		if got, ok := list.PopFront(); !ok || got != want {
			t.Errorf("PopFront() = %q, %v; want %q, true", got, ok, want)
		}
	}
	if got, ok := list.PopFront(); ok {
		t.Errorf("PopFront() on empty = %q, true; want false", got)
	}
}

// --- Regression tests for bugs in the 2019 code. See CHANGES.md. ---

// 2019: KthFromEnd dereferenced a nil head and panicked on an empty list.
func TestKthFromEndEmpty(t *testing.T) {
	var list LinkList[string]
	for _, k := range []int{0, 1, 2} {
		if got, ok := list.KthFromEnd(k); ok {
			t.Errorf("KthFromEnd(%d) on empty list = %q, true; want false", k, got)
		}
	}
}

// 2019: when k equalled the list length, KthFromEnd returned the head and true
// instead of reporting that k was out of range.
func TestKthFromEndKEqualsLength(t *testing.T) {
	one := fromSlice("blah")
	if got, ok := one.KthFromEnd(1); ok {
		t.Errorf("1-item list: KthFromEnd(1) = %q, true; want false", got)
	}
	four := helperKthFromEnd()
	if got, ok := four.KthFromEnd(4); ok {
		t.Errorf("4-item list: KthFromEnd(4) = %q, true; want false", got)
	}
}

// 2019: merging lists of different lengths dropped the tail of the longer one.
func TestMergeUnequalLengths(t *testing.T) {
	tests := []struct {
		name string
		a, b []string
		want string
	}{
		{"first longer", []string{"1", "2", "3"}, []string{"a"}, "1,a,2,3"},
		{"second longer", []string{"1"}, []string{"a", "b", "c"}, "1,a,b,c"},
		{"first longer by one", []string{"1", "2", "3"}, []string{"a", "b"}, "1,a,2,b,3"},
	}
	for _, tt := range tests {
		a, b := fromSlice(tt.a...), fromSlice(tt.b...)
		a.Merge(b)
		if got := a.String(); got != tt.want {
			t.Errorf("%s: got %q, want %q", tt.name, got, tt.want)
		}
	}
}

// 2019: merging into an empty list returned an empty list, losing the other one.
func TestMergeIntoEmpty(t *testing.T) {
	var a LinkList[string]
	b := fromSlice("a", "b")
	a.Merge(b)
	if got, want := a.String(), "a,b"; got != want {
		t.Errorf("got %q, want %q", got, want)
	}
}

// --- Fuzz tests: compare against a plain slice. ---

func FuzzKthFromEnd(f *testing.F) {
	f.Add([]byte{1, 3, 8, 2}, 0)
	f.Add([]byte{}, 0)
	f.Add([]byte{7}, 1)
	f.Fuzz(func(t *testing.T, vals []byte, k int) {
		list := fromSlice(vals...)
		got, ok := list.KthFromEnd(k)
		inRange := k >= 0 && k < len(vals)
		if ok != inRange {
			t.Fatalf("KthFromEnd(%d) on %v: ok = %v, want %v", k, vals, ok, inRange)
		}
		if inRange && got != vals[len(vals)-1-k] {
			t.Fatalf("KthFromEnd(%d) on %v = %v, want %v", k, vals, got, vals[len(vals)-1-k])
		}
	})
}

func FuzzMerge(f *testing.F) {
	f.Add([]byte{1, 2, 3}, []byte{4, 5, 6})
	f.Add([]byte{}, []byte{1})
	f.Add([]byte{1, 2, 3}, []byte{9})
	f.Fuzz(func(t *testing.T, a, b []byte) {
		var want []byte
		for i := 0; i < max(len(a), len(b)); i++ {
			if i < len(a) {
				want = append(want, a[i])
			}
			if i < len(b) {
				want = append(want, b[i])
			}
		}
		la, lb := fromSlice(a...), fromSlice(b...)
		la.Merge(lb)
		if got := slices.Collect(la.All()); !slices.Equal(got, want) {
			t.Fatalf("Merge(%v, %v) = %v, want %v", a, b, got, want)
		}
	})
}

func FuzzRemove(f *testing.F) {
	f.Add([]byte{1, 2, 3, 2}, byte(2))
	f.Fuzz(func(t *testing.T, vals []byte, target byte) {
		list := fromSlice(vals...)
		want := slices.Clone(vals)
		i := slices.Index(want, target)
		if i >= 0 {
			want = slices.Delete(want, i, i+1)
		}
		if ok := list.Remove(target); ok != (i >= 0) {
			t.Fatalf("Remove(%v) from %v = %v, want %v", target, vals, ok, i >= 0)
		}
		if got := slices.Collect(list.All()); !slices.Equal(got, want) {
			t.Fatalf("after Remove(%v) from %v: %v, want %v", target, vals, got, want)
		}
	})
}
