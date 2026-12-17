package tree

import (
	"cmp"
	"maps"
	"math/rand/v2"
	"slices"
	"strconv"
	"testing"
)

// helperAddLots builds a fixed tree by hand (not a valid search tree) to test
// traversal order:
//
//	     1
//	   /   \
//	  2     3
//	 /     / \
//	6     4   5
//	 \
//	  7
//	 / \
//	8   9
func helperAddLots() *BinarySearchTree[string] {
	n := func(v string, left, right *node[string]) *node[string] {
		return &node[string]{value: v, left: left, right: right}
	}
	t := New[string]()
	t.root = n("1",
		n("2", n("6", nil, n("7", n("8", nil, nil), n("9", nil, nil))), nil),
		n("3", n("4", nil, nil), n("5", nil, nil)))
	return t
}

func TestCanCreate(t *testing.T) {
	tr := New[string]()
	if got := tr.Values(InOrder); len(got) != 0 {
		t.Errorf("new tree Values() = %v, want empty", got)
	}
}

func TestTraverse(t *testing.T) {
	tests := []struct {
		name  string
		order Order
		want  []string
	}{
		{"pre", PreOrder, []string{"1", "2", "6", "7", "8", "9", "3", "4", "5"}},
		{"in", InOrder, []string{"6", "8", "7", "9", "2", "1", "4", "3", "5"}},
		{"post", PostOrder, []string{"8", "9", "7", "6", "2", "4", "5", "3", "1"}},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := helperAddLots().Values(tt.order); !slices.Equal(got, tt.want) {
				t.Errorf("Values(%v) = %v, want %v", tt.order, got, tt.want)
			}
		})
	}
}

func TestAddRoot(t *testing.T) {
	tr := New[string]()
	tr.Add("apple")
	if got := tr.root.value; got != "apple" {
		t.Errorf("root = %q, want %q", got, "apple")
	}
}

func TestAddSmaller(t *testing.T) {
	tr := New[string]()
	tr.Add("m")
	tr.Add("a")
	if tr.root.value != "m" || tr.root.left == nil || tr.root.left.value != "a" {
		t.Errorf("want root m with left child a, got %v", tr.Values(PreOrder))
	}
}

func TestAddLarger(t *testing.T) {
	tr := New[string]()
	tr.Add("m")
	tr.Add("z")
	if tr.root.value != "m" || tr.root.right == nil || tr.root.right.value != "z" {
		t.Errorf("want root m with right child z, got %v", tr.Values(PreOrder))
	}
}

func TestContains(t *testing.T) {
	tests := []struct {
		name  string
		add   []string
		value string
		want  bool
	}{
		{"root", []string{"m"}, "m", true},
		{"empty", nil, "m", false},
		{"not found", []string{"m"}, "z", false},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			tr := New[string]()
			for _, v := range tt.add {
				tr.Add(v)
			}
			if got := tr.Contains(tt.value); got != tt.want {
				t.Errorf("Contains(%q) = %v, want %v", tt.value, got, tt.want)
			}
		})
	}
}

// Regression: the 2019 Contains recursed into the children but threw the
// result away, so it only ever found the root value.
func TestContainsBelowRoot(t *testing.T) {
	tr := New[string]()
	for _, v := range []string{"m", "a", "z", "b"} {
		tr.Add(v)
	}
	for _, v := range []string{"m", "a", "z", "b"} {
		if !tr.Contains(v) {
			t.Errorf("Contains(%q) = false, want true", v)
		}
	}
	if tr.Contains("c") {
		t.Error(`Contains("c") = true, want false`)
	}
}

func TestComparisonFuncDefault(t *testing.T) {
	tr := New[string]()
	for _, v := range []string{"1", "11", "111", "2", "22", "222", "3", "33", "333"} {
		tr.Add(v)
	}
	want := []string{"1", "11", "111", "2", "22", "222", "3", "33", "333"} // string order
	if got := tr.Values(InOrder); !slices.Equal(got, want) {
		t.Errorf("Values(InOrder) = %v, want %v", got, want)
	}
}

// compareAsInts orders numeric strings by their integer value.
func compareAsInts(a, b string) int {
	x, _ := strconv.Atoi(a)
	y, _ := strconv.Atoi(b)
	return cmp.Compare(x, y)
}

func TestComparisonFuncUserDef(t *testing.T) {
	tr := NewFunc(compareAsInts)
	for _, v := range []string{"1", "11", "111", "2", "22", "222", "3", "33", "333"} {
		tr.Add(v)
	}
	want := []string{"1", "2", "3", "11", "22", "33", "111", "222", "333"}
	if got := tr.Values(InOrder); !slices.Equal(got, want) {
		t.Errorf("Values(InOrder) = %v, want %v", got, want)
	}
}

func TestAddXRandom(t *testing.T) {
	vals := rand.Perm(200)[:50] // 50 unique ints
	tr := New[int]()
	for _, v := range vals {
		tr.Add(v)
	}
	slices.Sort(vals)
	if got := tr.Values(InOrder); !slices.Equal(got, vals) {
		t.Errorf("Values(InOrder) = %v, want %v", got, vals)
	}
}

func TestAddDuplicateIgnored(t *testing.T) {
	tr := New[int]()
	for _, v := range []int{5, 3, 5, 3, 8} {
		tr.Add(v)
	}
	if got, want := tr.Values(InOrder), []int{3, 5, 8}; !slices.Equal(got, want) {
		t.Errorf("Values(InOrder) = %v, want %v", got, want)
	}
}

func FuzzTree(f *testing.F) {
	f.Add([]byte{5, 3, 8, 1, 4})
	f.Fuzz(func(t *testing.T, vals []byte) {
		tr := New[byte]()
		in := map[byte]bool{}
		for _, v := range vals {
			tr.Add(v)
			in[v] = true
		}
		want := slices.Sorted(maps.Keys(in))
		if got := tr.Values(InOrder); !slices.Equal(got, want) {
			t.Fatalf("Values(InOrder) = %v, want %v", got, want)
		}
		for b := range 256 {
			if got := tr.Contains(byte(b)); got != in[byte(b)] {
				t.Fatalf("Contains(%d) = %v, want %v (added %v)", b, got, in[byte(b)], vals)
			}
		}
	})
}
