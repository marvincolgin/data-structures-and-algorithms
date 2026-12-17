import { LinkList } from '../linklist/linklist.js';

/** @typedef {import('../linklist/linklist.js').RetObj} RetObj */

/** LIFO stack backed by a LinkList. */
export class Stack {
  constructor() {
    /** @type {LinkList} */
    this._data = new LinkList();
  }

  /**
   * Number of items on the stack.
   * @returns {number}
   */
  count() {
    return this._data.count();
  }

  /**
   * Remove and return the top item.
   * @returns {RetObj}
   */
  pop() {
    const retObj = this._data.peek();
    if (retObj.retBool && this._data.head != null) {
      this._data.head = this._data.head.next;
    }
    return retObj;
  }

  /**
   * Push an item on top of the stack.
   * @param {any} val
   * @returns {boolean}
   */
  push(val) {
    return this._data.insert(val);
  }

  /**
   * Top item, without removing it.
   * @returns {RetObj}
   */
  peek() {
    return this._data.peek();
  }
}
