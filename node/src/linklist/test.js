import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { LinkNode, LinkList } from './linklist.js';

/** @param {string[]} values inserted at the front, one by one */
function listOfInserts(values) {
  const list = new LinkList();
  for (const v of values) list.insert(v);
  return list;
}

/** @param {any[]} values appended in order */
function listOf(values) {
  const list = new LinkList();
  for (const v of values) list.append(v);
  return list;
}

const HelperInsertMany = () => listOfInserts(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']);
const HelperInsertBefore = () => listOfInserts(['1', '3', '2']); // 2,3,1
const HelperKthFromEnd = () => listOfInserts(['2', '8', '3', '1']); // 1,3,8,2

/** Small seeded PRNG (mulberry32) so property tests are repeatable. */
function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const randInt = (r, n) => Math.floor(r() * n);
const randArr = (r, max) => Array.from({ length: randInt(r, max + 1) }, () => randInt(r, 10));

describe('new linknode()', () => {
  it('Can Create', () => {
    assert.ok(new LinkNode() instanceof LinkNode);
  });
});

describe('new linklist()', () => {
  it('Can Create', () => {
    assert.ok(new LinkList() instanceof LinkList);
  });

  it('count()==0', () => {
    assert.equal(new LinkList().count(), 0);
  });

  it('peek()', () => {
    assert.deepEqual(HelperInsertMany().peek(), { retBool: true, retVal: '9' });
  });

  it('peek()::empty', () => {
    assert.deepEqual(new LinkList().peek(), { retBool: false, retVal: null });
  });

  it('append()', () => {
    const list = new LinkList();
    list.append('1');
    assert.notEqual(list.head, null);
    assert.equal(list.count(), 1);
  });

  it('append()::many', () => {
    const digits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'];
    const list = listOf(digits);
    assert.equal(list.count(), 10);
    let node = list.head;
    for (const d of digits) {
      assert.equal(node?.value, d);
      node = node?.next ?? null;
    }
  });

  it('insert()', () => {
    const list = new LinkList();
    list.insert('1');
    assert.notEqual(list.head, null);
    assert.equal(list.count(), 1);
    assert.equal(list.head?.value, '1');
  });

  it('insert()::many', () => {
    const list = HelperInsertMany();
    assert.equal(list.count(), 10);
    let node = list.head;
    for (const d of ['9', '8', '7', '6', '5', '4', '3', '2', '1', '0']) {
      assert.equal(node?.value, d);
      node = node?.next ?? null;
    }
  });

  it('toStr()::many', () => {
    assert.equal(HelperInsertMany().toStr(), '9,8,7,6,5,4,3,2,1,0');
  });

  it('includes()==true', () => {
    assert.equal(HelperInsertMany().includes('5'), true);
  });

  it('includes()==false', () => {
    assert.equal(HelperInsertMany().includes('five'), false);
  });

  it('remove()', () => {
    const list = HelperInsertMany();
    assert.equal(list.remove('5'), true);
    assert.equal(list.count(), 9);
  });

  it('insertBefore()', () => {
    let list = HelperInsertBefore();
    list.insertBefore('3', '4', false);
    assert.equal(list.toStr(), '2,4,3,1');

    list = HelperInsertBefore();
    list.insertBefore('1', '5', false);
    assert.equal(list.toStr(), '2,3,5,1');

    list = HelperInsertBefore();
    list.insertBefore('2', '5', false);
    assert.equal(list.toStr(), '5,2,3,1');

    list = HelperInsertBefore();
    assert.equal(list.insertBefore('4', '5', false), false);
  });

  it('insertAfter()', () => {
    let list = HelperInsertBefore();
    list.insertAfter('3', '5');
    assert.equal(list.toStr(), '2,3,5,1');

    list = HelperInsertBefore();
    list.insertAfter('2', '5');
    assert.equal(list.toStr(), '2,5,3,1');

    list = HelperInsertBefore();
    assert.equal(list.insertAfter('4', '5'), false);
  });

  it('kthFromEnd()', () => {
    const list = HelperKthFromEnd();
    assert.deepEqual(list.kthFromEnd(0), { retBool: true, retVal: '2' });
    // 'Happy Path' where k is somewhere in the middle of the list
    assert.deepEqual(list.kthFromEnd(2), { retBool: true, retVal: '3' });
    // k past the end of the list
    assert.equal(list.kthFromEnd(5).retBool, false);
    // k not a positive integer
    assert.equal(list.kthFromEnd(-1).retBool, false);
  });

  it('kthFromEnd()::OneValueInLinkList', () => {
    const list = new LinkList();
    list.insert('blah');
    assert.deepEqual(list.kthFromEnd(0), { retBool: true, retVal: 'blah' });
  });

  it('listMerge()', () => {
    const listA = listOfInserts(['apple', 'bannana', 'orange']);
    const listB = listOfInserts(['cheerios', 'frosted flakes', 'wheaties']);
    listA.mergeList(listA, listB);
    assert.equal(listA.toStr(), 'orange,wheaties,bannana,frosted flakes,apple,cheerios');
  });
});

describe('linklist regressions (each fails on the 2019 code)', () => {
  it('regression: remove() with a comparison_func removes the match', () => {
    // 2019: `found = True` (Python spelling) threw ReferenceError.
    const list = listOf([1, 2, 3]);
    list.comparison_func = (a, b) => a === b;
    assert.equal(list.remove(2), true);
    assert.equal(list.toStr(), '1,3');
  });

  it('regression: kthFromEnd(k) with k == length fails instead of returning the head', () => {
    // 2019 returned { retBool: true, retVal: head } for k == count().
    const list = HelperKthFromEnd(); // 1,3,8,2
    assert.deepEqual(list.kthFromEnd(3), { retBool: true, retVal: '1' });
    assert.deepEqual(list.kthFromEnd(4), { retBool: false, retVal: null });
  });

  it('regression: kthFromEnd() on an empty list returns retBool false', () => {
    // 2019 threw TypeError reading `.next` of null.
    assert.deepEqual(new LinkList().kthFromEnd(0), { retBool: false, retVal: null });
  });

  it('regression: mergeList() keeps the tail of the longer list', () => {
    // 2019 dropped every node past the shorter list's length.
    const a = listOf(['a1', 'a2', 'a3']);
    a.mergeList(a, listOf(['b1']));
    assert.equal(a.toStr(), 'a1,b1,a2,a3');

    const c = listOf(['a1']);
    c.mergeList(c, listOf(['b1', 'b2', 'b3']));
    assert.equal(c.toStr(), 'a1,b1,b2,b3');
  });

  it('regression: mergeList() into an empty listA returns listB\'s values', () => {
    // 2019 returned the (still empty) listA.
    const a = new LinkList();
    a.mergeList(a, listOf(['b1', 'b2']));
    assert.equal(a.toStr(), 'b1,b2');
  });

  it('regression: count() and toStr() terminate on a cyclic list', () => {
    // 2019 toStr() had a forever-loop guard, but it called count() first,
    // and count() itself looped forever on a cycle. Run in a child process
    // so a hang shows up as a timeout instead of hanging the suite.
    const url = new URL('./linklist.js', import.meta.url).href;
    const script = `
      const { LinkList } = await import(${JSON.stringify(url)});
      const l = new LinkList();
      l.append(1); l.append(2); l.append(3);
      l.head.next.next.next = l.head.next;
      let threw = 0;
      try { l.count(); } catch { threw++; }
      try { l.toStr(); } catch { threw++; }
      console.log('threw=' + threw);
    `;
    const r = spawnSync(process.execPath, ['--input-type=module', '-e', script], {
      timeout: 5000,
      encoding: 'utf8',
    });
    assert.equal(r.error, undefined, 'child process timed out (infinite loop)');
    assert.equal(r.stdout.trim(), 'threw=2');
  });
});

describe('linklist properties (seeded random, checked against arrays)', () => {
  const RUNS = 300;

  it('append/insert/count/toStr/peek match an array', () => {
    const r = rng(1);
    for (let i = 0; i < RUNS; i++) {
      const model = [];
      const list = new LinkList();
      for (const v of randArr(r, 12)) {
        if (r() < 0.5) {
          list.append(v);
          model.push(v);
        } else {
          list.insert(v);
          model.unshift(v);
        }
      }
      assert.equal(list.count(), model.length);
      assert.equal(list.toStr(), model.join(','));
      assert.deepEqual(
        list.peek(),
        model.length ? { retBool: true, retVal: model[0] } : { retBool: false, retVal: null },
      );
    }
  });

  it('includes/remove match an array', () => {
    const r = rng(2);
    for (let i = 0; i < RUNS; i++) {
      const model = randArr(r, 12);
      const list = listOf(model);
      const target = randInt(r, 12);
      assert.equal(list.includes(target), model.includes(target));
      const idx = model.indexOf(target);
      assert.equal(list.remove(target), idx >= 0);
      if (idx >= 0) model.splice(idx, 1);
      assert.equal(list.toStr(), model.join(','));
    }
  });

  it('insertBefore/insertAfter match an array', () => {
    const r = rng(3);
    for (let i = 0; i < RUNS; i++) {
      const model = randArr(r, 10);
      const list = listOf(model);
      const target = randInt(r, 12);
      const after = r() < 0.5;
      const idx = model.indexOf(target);
      assert.equal(after ? list.insertAfter(target, 99) : list.insertBefore(target, 99), idx >= 0);
      if (idx >= 0) model.splice(after ? idx + 1 : idx, 0, 99);
      assert.equal(list.toStr(), model.join(','));
    }
  });

  it('kthFromEnd matches an array for every k', () => {
    const r = rng(4);
    for (let i = 0; i < RUNS; i++) {
      const model = randArr(r, 10);
      const list = listOf(model);
      for (let k = -1; k <= model.length + 1; k++) {
        const expected =
          k >= 0 && k < model.length
            ? { retBool: true, retVal: model[model.length - 1 - k] }
            : { retBool: false, retVal: null };
        assert.deepEqual(list.kthFromEnd(k), expected, `list=[${model}] k=${k}`);
      }
    }
  });

  it('mergeList matches a zip of two arrays', () => {
    const r = rng(5);
    for (let i = 0; i < RUNS; i++) {
      const a = randArr(r, 6);
      const b = randArr(r, 6);
      const expected = [];
      for (let j = 0; j < Math.max(a.length, b.length); j++) {
        if (j < a.length) expected.push(a[j]);
        if (j < b.length) expected.push(b[j]);
      }
      const listA = listOf(a);
      listA.mergeList(listA, listOf(b));
      assert.equal(listA.toStr(), expected.join(','), `a=[${a}] b=[${b}]`);
    }
  });
});
