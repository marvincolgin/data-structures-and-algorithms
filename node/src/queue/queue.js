import { LinkList } from '../linklist/linklist.js';

/** @typedef {import('../linklist/linklist.js').RetObj} RetObj */

/** Queue backed by a LinkList: enqueue at the back, peek at the front. */
export class Queue {
  constructor() {
    /** @type {LinkList} */
    this._data = new LinkList();
  }

  /** @returns {number} */
  count() {
    return this._data.count();
  }

  /** @returns {string} */
  toStr() {
    return this._data.toStr();
  }

  /**
   * Add a value at the back of the queue.
   * @param {any} val
   * @returns {boolean}
   */
  enqueue(val) {
    return this._data.append(val);
  }

  /**
   * Remove the first entry equal to val (the 2019 API removes by value,
   * not from the front).
   * @param {any} val
   * @returns {boolean} true if an entry was removed
   */
  dequeue(val) {
    return this._data.remove(val);
  }

  /**
   * Value at the front of the queue, without removing it.
   * @returns {RetObj}
   */
  peek() {
    return this._data.peek();
  }
}
