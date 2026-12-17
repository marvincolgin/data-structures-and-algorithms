/** Traversal order for BinaryTree.traverse(). */
export const TraverseMethod = Object.freeze({
  PRE_ORDER: 1,
  IN_ORDER: 2,
  POST_ORDER: 3,
});

/** Which comparison a comparison function is asked to make. */
export const ComparisonSign = Object.freeze({
  LESS: 1,
  GREATER: 2,
  EQUAL: 3,
});

/**
 * (val1, val2, sign) => whether `val1 <sign> val2` holds.
 * @typedef {(val1: any, val2: any, CS: number) => boolean} ComparisonFunc
 */

/** A node in a binary tree. */
export class Node {
  /** @param {any} value */
  constructor(value) {
    /** @type {any} */
    this.value = value;
    /** @type {Node | null} */
    this.left = null;
    /** @type {Node | null} */
    this.right = null;
  }
}

/** A plain binary tree; build it by setting `root` and node links. */
export class BinaryTree {
  constructor() {
    /** @type {Node | null} */
    this.root = null;
  }

  /**
   * Visit every value in the given order. An empty tree visits nothing.
   * @param {number} method one of TraverseMethod
   * @param {(value: any) => void} action_func
   */
  traverse(method, action_func) {
    /** @param {Node} node */
    const visit = (node) => {
      if (method === TraverseMethod.PRE_ORDER) action_func(node.value);
      if (node.left) visit(node.left);
      if (method === TraverseMethod.IN_ORDER) action_func(node.value);
      if (node.right) visit(node.right);
      if (method === TraverseMethod.POST_ORDER) action_func(node.value);
    };
    if (this.root != null) visit(this.root);
  }

  /**
   * Values as an array, in the given order.
   * @param {number} method one of TraverseMethod
   * @returns {any[]}
   */
  returnAsArr(method) {
    /** @type {any[]} */
    const result = [];
    this.traverse(method, (value) => result.push(value));
    return result;
  }
}

/** Binary search tree. Values equal to one already in the tree are ignored. */
export class BinarySearchTree extends BinaryTree {
  /** @param {ComparisonFunc | null} [comparison_func] */
  constructor(comparison_func = null) {
    super();
    /** @type {ComparisonFunc} */
    this.comparison_func = comparison_func ?? this.comparison_func_default;
  }

  /**
   * Default comparison: the language's own <, > and ==.
   * @type {ComparisonFunc}
   */
  comparison_func_default(val1, val2, CS) {
    if (CS === ComparisonSign.EQUAL) return val1 == val2;
    if (CS === ComparisonSign.LESS) return val1 < val2;
    if (CS === ComparisonSign.GREATER) return val1 > val2;
    return false;
  }

  /**
   * Add a value to the tree.
   * @param {any} new_value
   */
  add(new_value) {
    let node = this.root;
    if (node == null) {
      // Cast to the base class: a bare `this.root =` in a subclass method
      // reads to tsc --checkJs as a new property declaration (TS2565).
      /** @type {BinaryTree} */ (this).root = new Node(new_value);
      return;
    }
    for (;;) {
      if (this.comparison_func(node.value, new_value, ComparisonSign.GREATER)) {
        if (node.left == null) {
          node.left = new Node(new_value);
          return;
        }
        node = node.left;
      } else if (this.comparison_func(node.value, new_value, ComparisonSign.LESS)) {
        if (node.right == null) {
          node.right = new Node(new_value);
          return;
        }
        node = node.right;
      } else {
        return; // equal: already present
      }
    }
  }

  /**
   * Whether the value is in the tree.
   * @param {any} target_value
   * @returns {boolean}
   */
  contains(target_value) {
    let node = this.root;
    while (node != null) {
      if (this.comparison_func(node.value, target_value, ComparisonSign.EQUAL)) return true;
      if (this.comparison_func(node.value, target_value, ComparisonSign.GREATER)) {
        node = node.left;
      } else if (this.comparison_func(node.value, target_value, ComparisonSign.LESS)) {
        node = node.right;
      } else {
        return false;
      }
    }
    return false;
  }
}
