/**
 * @typedef {{ retBool: boolean, retVal: any }} RetObj
 * The result object the 2019 API returns: `retBool` says whether a value
 * was found, `retVal` holds it (or `null`).
 */

/** A single node in a singly linked list. */
export class LinkNode {
  /** @param {any} [value] */
  constructor(value) {
    /** @type {any} */
    this.value = value;
    /** @type {LinkNode | null} */
    this.next = null;
    /** @type {LinkNode | null} */
    this.prev = null;
  }
}

/** A singly linked list. */
export class LinkList {
  constructor() {
    /** @type {LinkNode | null} */
    this.head = null;
    /**
     * Optional equality function used by includes() and remove().
     * When null, loose equality (==) is used, as in 2019.
     * @type {((a: any, b: any) => boolean) | null}
     */
    this.comparison_func = null;
  }

  /**
   * @param {any} a
   * @param {any} b
   * @returns {boolean}
   */
  #matches(a, b) {
    return this.comparison_func != null ? Boolean(this.comparison_func(a, b)) : a == b;
  }

  /**
   * Comma-separated dump of the values, head first.
   * Throws if the list contains a cycle.
   * @returns {string}
   */
  toStr() {
    this.count(); // throws on a cycle before the loop below could run forever
    const parts = [];
    for (let ptr = this.head; ptr != null; ptr = ptr.next) {
      parts.push(String(ptr.value));
    }
    return parts.join(',');
  }

  /**
   * Number of nodes. Throws if the list contains a cycle.
   * @returns {number}
   */
  count() {
    // Floyd's tortoise and hare: a cyclic list would otherwise loop forever.
    let c = 0;
    let slow = this.head;
    let fast = this.head;
    while (fast != null) {
      c++;
      fast = fast.next;
      if (fast == null) break;
      c++;
      fast = fast.next;
      slow = /** @type {LinkNode} */ (slow).next;
      if (fast === slow) {
        throw new Error('LinkList contains a cycle');
      }
    }
    return c;
  }

  /**
   * Value at the front of the list, without removing it.
   * @returns {RetObj}
   */
  peek() {
    if (this.head == null) return { retBool: false, retVal: null };
    return { retBool: true, retVal: this.head.value };
  }

  /**
   * Add a value at the end of the list.
   * @param {any} value
   * @returns {boolean}
   */
  append(value) {
    const node = new LinkNode(value);
    if (this.head == null) {
      this.head = node;
      return true;
    }
    let cur = this.head;
    while (cur.next != null) cur = cur.next;
    cur.next = node;
    return true;
  }

  /**
   * Add a value at the front of the list.
   * @param {any} value
   * @returns {boolean}
   */
  insert(value) {
    const node = new LinkNode(value);
    node.next = this.head;
    this.head = node;
    return true;
  }

  /**
   * Whether a value is in the list (see comparison_func).
   * @param {any} value
   * @returns {boolean}
   */
  includes(value) {
    for (let cur = this.head; cur != null; cur = cur.next) {
      if (this.#matches(cur.value, value)) return true;
    }
    return false;
  }

  /**
   * Remove the first node holding the value.
   * @param {any} value
   * @returns {boolean} true if a node was removed
   */
  remove(value) {
    let prev = null;
    for (let cur = this.head; cur != null; prev = cur, cur = cur.next) {
      if (this.#matches(cur.value, value)) {
        if (prev == null) {
          this.head = cur.next;
        } else {
          prev.next = cur.next;
        }
        return true;
      }
    }
    return false;
  }

  /**
   * Insert newVal immediately before (or, with afterInstead, after) the
   * first node whose value == targetVal.
   * @param {any} targetVal
   * @param {any} newVal
   * @param {boolean} [afterInstead=false]
   * @returns {boolean} true if targetVal was found
   */
  insertBefore(targetVal, newVal, afterInstead = false) {
    let prev = null;
    let cur = this.head;
    while (cur != null && cur.value != targetVal) {
      prev = cur;
      cur = cur.next;
    }
    if (cur == null) return false;

    const node = new LinkNode(newVal);
    if (afterInstead) {
      node.next = cur.next;
      cur.next = node;
    } else {
      node.next = cur;
      if (prev == null) {
        this.head = node;
      } else {
        prev.next = node;
      }
    }
    return true;
  }

  /**
   * Insert newVal immediately after the first node whose value == targetVal.
   * @param {any} targetVal
   * @param {any} newVal
   * @returns {boolean} true if targetVal was found
   */
  insertAfter(targetVal, newVal) {
    return this.insertBefore(targetVal, newVal, true);
  }

  /**
   * Value k places from the end: k = 0 is the last node,
   * k = count() - 1 is the head. Anything outside that range fails.
   * @param {number} k
   * @returns {RetObj}
   */
  kthFromEnd(k) {
    const miss = { retBool: false, retVal: null };
    if (!Number.isInteger(k) || k < 0 || this.head == null) return miss;

    // Move the lead pointer k nodes ahead, then walk both to the end.
    let lead = this.head;
    for (let i = 0; i < k; i++) {
      if (lead.next == null) return miss;
      lead = lead.next;
    }
    let trail = this.head;
    while (lead.next != null) {
      lead = lead.next;
      trail = /** @type {LinkNode} */ (trail.next);
    }
    return { retBool: true, retVal: trail.value };
  }

  /**
   * Zip listB into listA (a1, b1, a2, b2, ...). Leftover nodes of the
   * longer list stay at the end. Relinks the nodes in place and returns listA.
   * @param {LinkList} listA
   * @param {LinkList} listB
   * @returns {LinkList}
   */
  mergeList(listA, listB) {
    if (listA.head == null) {
      listA.head = listB.head;
      return listA;
    }
    /** @type {LinkNode | null} */
    let ptrA = listA.head;
    /** @type {LinkNode | null} */
    let ptrB = listB.head;
    while (ptrA != null && ptrB != null) {
      /** @type {LinkNode | null} */
      const nextA = ptrA.next;
      /** @type {LinkNode | null} */
      const nextB = ptrB.next;
      ptrA.next = ptrB;
      // Keep the rest of A after this B node; if A has run out,
      // ptrB keeps its own tail (the rest of B).
      if (nextA != null) ptrB.next = nextA;
      ptrA = nextA;
      ptrB = nextB;
    }
    return listA;
  }
}
