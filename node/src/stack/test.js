import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Stack } from './stack.js';

function HelperStackAddLots() {
  const stack = new Stack();
  stack.push('pao de queijo');
  stack.push('pappa sandwich');
  stack.push('banana');
  return stack;
}

describe('new Stack()', () => {
  it('new stack()', () => {
    assert.ok(new Stack() instanceof Stack);
  });

  it('push() && peek()', () => {
    const stack = new Stack();
    assert.equal(stack.push('pao de queijo'), true);
    assert.deepEqual(stack.peek(), { retBool: true, retVal: 'pao de queijo' });
  });

  it('count()', () => {
    assert.equal(HelperStackAddLots().count(), 3);
  });

  it('pop()', () => {
    const stack = HelperStackAddLots();
    assert.deepEqual(stack.pop(), { retBool: true, retVal: 'banana' });
    assert.equal(stack.count(), 2);
  });

  it('pop()::until Empty', () => {
    const stack = HelperStackAddLots();
    for (const expected of ['banana', 'pappa sandwich', 'pao de queijo']) {
      assert.deepEqual(stack.pop(), { retBool: true, retVal: expected });
    }
    assert.equal(stack.count(), 0);
    // Pop one more to test the empty case
    assert.deepEqual(stack.pop(), { retBool: false, retVal: null });
  });
});

describe('stack regressions (each fails on the 2019 code)', () => {
  it('regression: pop() and peek() use this stack, not a global named `stack`', () => {
    // 2019 pop()/peek() read the global variable `stack`, which only existed
    // because the old mocha tests leaked one. Any other variable name threw
    // ReferenceError (or, with a global present, touched the wrong stack).
    const s = new Stack();
    s.push('a');
    s.push('b');
    assert.deepEqual(s.peek(), { retBool: true, retVal: 'b' });
    assert.deepEqual(s.pop(), { retBool: true, retVal: 'b' });
    assert.equal(s.count(), 1);
  });
});

describe('stack properties (seeded random, checked against an array)', () => {
  it('push/pop/peek/count match an array', () => {
    let seed = 7;
    const r = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    for (let i = 0; i < 300; i++) {
      const model = [];
      const s = new Stack();
      for (let op = 0; op < 20; op++) {
        if (r() < 0.6) {
          const v = Math.floor(r() * 5);
          s.push(v);
          model.push(v);
        } else {
          const expected = model.length
            ? { retBool: true, retVal: model.pop() }
            : { retBool: false, retVal: null };
          assert.deepEqual(s.pop(), expected);
        }
        assert.equal(s.count(), model.length);
      }
    }
  });
});
