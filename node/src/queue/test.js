import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { Queue } from './queue.js';

function HelperEnqueueLots() {
  const q = new Queue();
  q.enqueue('pao de queijo');
  q.enqueue('pappa sandwidh');
  q.enqueue('banana');
  q.enqueue('crackers');
  q.enqueue('strawberries');
  q.enqueue('chocolate chips');
  return q;
}

describe('new Queue()', () => {
  it('new Queue()', () => {
    assert.ok(new Queue() instanceof Queue);
  });

  it('Queue.enqueue()', () => {
    const q = new Queue();
    q.enqueue('pao de queijo');
    assert.equal(q.count(), 1);
  });

  it('Queue.enqueue()::LOTS', () => {
    assert.equal(HelperEnqueueLots().count(), 6);
  });

  it('Queue.dequeue()::SUCCESS', () => {
    const q = HelperEnqueueLots();
    assert.equal(q.dequeue('banana'), true);
    assert.equal(q.count(), 5);
  });

  it('Queue.dequeue()::ERROR', () => {
    const q = HelperEnqueueLots();
    assert.equal(q.dequeue('somethingyouwillnotfind'), false);
    assert.equal(q.count(), 6);
  });

  it('Queue.peek()', () => {
    assert.deepEqual(HelperEnqueueLots().peek(), { retBool: true, retVal: 'pao de queijo' });
  });

  it('Queue.peek()::EMPTY', () => {
    assert.deepEqual(new Queue().peek(), { retBool: false, retVal: null });
  });

  it('Queue.dequeue()::UNTIL EMPTY', () => {
    const q = HelperEnqueueLots();
    for (const item of q.toStr().split(',')) {
      q.dequeue(item);
    }
    assert.equal(q.count(), 0);
  });
});

describe('queue properties (seeded random, checked against an array)', () => {
  it('enqueue/dequeue(value)/peek/count match an array', () => {
    let seed = 11;
    const r = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
    for (let i = 0; i < 300; i++) {
      const model = [];
      const q = new Queue();
      for (let op = 0; op < 20; op++) {
        const v = Math.floor(r() * 5);
        if (r() < 0.6) {
          q.enqueue(v);
          model.push(v);
        } else {
          const idx = model.indexOf(v);
          assert.equal(q.dequeue(v), idx >= 0);
          if (idx >= 0) model.splice(idx, 1);
        }
        assert.equal(q.count(), model.length);
        assert.equal(q.toStr(), model.join(','));
        assert.deepEqual(
          q.peek(),
          model.length ? { retBool: true, retVal: model[0] } : { retBool: false, retVal: null },
        );
      }
    }
  });
});
