import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Node, BinaryTree, BinarySearchTree, TraverseMethod, ComparisonSign } from './tree.js';

function HelperTreeAddLots() {
  const [one, two, three, four, five, six, seven, eight, nine] = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(
    (v) => new Node(v),
  );
  one.left = two;
  one.right = three;
  three.left = four;
  three.right = five;
  two.left = six;
  six.right = seven;
  seven.left = eight;
  seven.right = nine;

  const tree = new BinaryTree();
  tree.root = one;
  return tree;
}

const NUMBER_STRINGS = ['1', '11', '111', '2', '22', '222', '3', '33', '333'];

describe('BinaryTree', () => {
  it('new BinaryTree()', () => {
    assert.ok(new BinaryTree() instanceof BinaryTree);
  });
  it('traverse(PRE_ORDER)', () => {
    assert.deepEqual(HelperTreeAddLots().returnAsArr(TraverseMethod.PRE_ORDER), [1, 2, 6, 7, 8, 9, 3, 4, 5]);
  });
  it('traverse(IN_ORDER)', () => {
    assert.deepEqual(HelperTreeAddLots().returnAsArr(TraverseMethod.IN_ORDER), [6, 8, 7, 9, 2, 1, 4, 3, 5]);
  });
  it('traverse(POST_ORDER)', () => {
    assert.deepEqual(HelperTreeAddLots().returnAsArr(TraverseMethod.POST_ORDER), [8, 9, 7, 6, 2, 4, 5, 3, 1]);
  });
});

describe('BinarySearchTree', () => {
  it('new BinarySearchTree()', () => {
    assert.ok(new BinarySearchTree() instanceof BinarySearchTree);
  });
  it('contains()', () => {
    const tree = new BinarySearchTree();
    tree.add(50);
    assert.equal(tree.contains(50), true);
  });
  it('add()::empty', () => {
    const tree = new BinarySearchTree();
    tree.add('apple');
    assert.equal(tree.root?.value, 'apple');
  });
  it('add()::smaller', () => {
    const tree = new BinarySearchTree();
    tree.add(50);
    tree.add(25);
    assert.equal(tree.root?.value, 50);
    assert.equal(tree.root?.left?.value, 25);
  });
  it('add()::larger', () => {
    const tree = new BinarySearchTree();
    tree.add(50);
    tree.add(75);
    assert.equal(tree.root?.value, 50);
    assert.equal(tree.root?.right?.value, 75);
  });
  it('contains()::FALSE', () => {
    const tree = new BinarySearchTree();
    tree.add(50);
    assert.equal(tree.contains(150), false);
  });
  it('comparison_func_default()', () => {
    const tree = new BinarySearchTree();
    for (const v of NUMBER_STRINGS) tree.add(v);
    // strings compare as strings
    assert.deepEqual(tree.returnAsArr(TraverseMethod.IN_ORDER), NUMBER_STRINGS);
  });
  it('comparison_func_userdef()', () => {
    /** @type {import('./tree.js').ComparisonFunc} */
    const byInt = (val1, val2, CS) => {
      if (CS === ComparisonSign.EQUAL) return parseInt(val1) === parseInt(val2);
      if (CS === ComparisonSign.LESS) return parseInt(val1) < parseInt(val2);
      if (CS === ComparisonSign.GREATER) return parseInt(val1) > parseInt(val2);
      return false;
    };
    const tree = new BinarySearchTree(byInt);
    for (const v of NUMBER_STRINGS) tree.add(v);
    assert.deepEqual(tree.returnAsArr(TraverseMethod.IN_ORDER), ['1', '2', '3', '11', '22', '33', '111', '222', '333']);
  });
  it('add_x_random()', () => {
    const vals = new Set();
    const tree = new BinarySearchTree();
    while (vals.size < 50) {
      const x = Math.random();
      if (vals.has(x)) continue;
      vals.add(x);
      tree.add(x);
    }
    assert.deepEqual(tree.returnAsArr(TraverseMethod.IN_ORDER), [...vals].sort((a, b) => a - b));
  });
});

describe('tree regressions (each fails on the 2019 code)', () => {
  it('regression: contains() finds values below the root', () => {
    // 2019 recursed without `return`, so anything not at the root gave undefined.
    const tree = new BinarySearchTree();
    for (const v of [50, 25, 75, 10]) tree.add(v);
    assert.equal(tree.contains(25), true);
    assert.equal(tree.contains(75), true);
    assert.equal(tree.contains(10), true);
    assert.equal(tree.contains(30), false);
  });

  it('regression: traversing an empty tree returns []', () => {
    // 2019 visited a null root and threw TypeError.
    const tree = new BinaryTree();
    for (const m of [TraverseMethod.PRE_ORDER, TraverseMethod.IN_ORDER, TraverseMethod.POST_ORDER]) {
      assert.deepEqual(tree.returnAsArr(m), []);
    }
  });
});

describe('tree properties (seeded random, checked against arrays)', () => {
  it('BST in-order is sorted unique values; contains matches a Set', () => {
    let seed = 3;
    const r = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    for (let i = 0; i < 300; i++) {
      const vals = Array.from({ length: Math.floor(r() * 15) }, () => Math.floor(r() * 30));
      const tree = new BinarySearchTree();
      for (const v of vals) tree.add(v);
      const set = new Set(vals);
      assert.deepEqual(tree.returnAsArr(TraverseMethod.IN_ORDER), [...set].sort((a, b) => a - b));
      for (let probe = -1; probe <= 30; probe++) {
        assert.equal(tree.contains(probe), set.has(probe), `vals=[${vals}] probe=${probe}`);
      }
    }
  });
});
