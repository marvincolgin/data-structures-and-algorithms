package datastructs;

import java.util.NoSuchElementException;
import java.util.Objects;
import java.util.Optional;
import java.util.StringJoiner;
import java.util.function.BiPredicate;
import java.util.function.Consumer;

/**
 * A singly linked list.
 *
 * <p>Values are compared with {@link Objects#equals} unless the list is
 * built with its own equality test, for example a case-insensitive one.
 * Every lookup ({@code includes}, {@code get}, {@code remove},
 * {@code insertBefore}, {@code insertAfter}) uses that same test.
 */
public class LinkList<T> {

   private static final class Node<T> {
      final T value;
      Node<T> next;

      Node(T value, Node<T> next) {
         this.value = value;
         this.next = next;
      }
   }

   private final BiPredicate<? super T, ? super T> equality;
   private Node<T> head;

   public LinkList() {
      this(Objects::equals);
   }

   public LinkList(BiPredicate<? super T, ? super T> equality) {
      this.equality = Objects.requireNonNull(equality, "equality");
   }

   /** Adds a value at the front. O(1) */
   public void insert(T value) {
      head = new Node<>(value, head);
   }

   /** Adds a value at the end. O(n) */
   public void append(T value) {
      Node<T> node = new Node<>(value, null);
      if (head == null) {
         head = node;
         return;
      }
      Node<T> cur = head;
      while (cur.next != null) {
         cur = cur.next;
      }
      cur.next = node;
   }

   public int count() {
      int count = 0;
      for (Node<T> cur = head; cur != null; cur = cur.next) {
         count++;
      }
      return count;
   }

   public boolean isEmpty() {
      return head == null;
   }

   public boolean includes(T value) {
      return find(value) != null;
   }

   /** The first value, or empty when the list is empty. */
   public Optional<T> peek() {
      return head == null ? Optional.empty() : Optional.ofNullable(head.value);
   }

   /** Returns the stored value that matches, which can differ from the argument under a custom equality. */
   public T get(T value) {
      Node<T> node = find(value);
      if (node == null) {
         throw new NoSuchElementException("Not found: " + value);
      }
      return node.value;
   }

   /** Removes the first node that matches. Returns false when nothing matched. O(n) */
   public boolean remove(T value) {
      Node<T> prev = null;
      for (Node<T> cur = head; cur != null; prev = cur, cur = cur.next) {
         if (equality.test(cur.value, value)) {
            if (prev == null) {
               head = cur.next;
            } else {
               prev.next = cur.next;
            }
            return true;
         }
      }
      return false;
   }

   /** Removes and returns the first value. */
   public T removeFirst() {
      if (head == null) {
         throw new NoSuchElementException("List is empty");
      }
      T value = head.value;
      head = head.next;
      return value;
   }

   /** Adds newValue right before the first node matching target. O(n) */
   public boolean insertBefore(T target, T newValue) {
      Node<T> prev = null;
      for (Node<T> cur = head; cur != null; prev = cur, cur = cur.next) {
         if (equality.test(cur.value, target)) {
            Node<T> node = new Node<>(newValue, cur);
            if (prev == null) {
               head = node;
            } else {
               prev.next = node;
            }
            return true;
         }
      }
      return false;
   }

   /** Adds newValue right after the first node matching target. O(n) */
   public boolean insertAfter(T target, T newValue) {
      Node<T> node = find(target);
      if (node == null) {
         return false;
      }
      node.next = new Node<>(newValue, node.next);
      return true;
   }

   /** Calls action with each value, front to back. */
   public void traverse(Consumer<? super T> action) {
      for (Node<T> cur = head; cur != null; cur = cur.next) {
         action.accept(cur.value);
      }
   }

   /**
    * The value k places from the end: k = 0 is the last value. O(n)
    *
    * @throws IllegalArgumentException when k is negative
    * @throws IndexOutOfBoundsException when the list has k or fewer values
    */
   public T kthFromEnd(int k) {
      if (k < 0) {
         throw new IllegalArgumentException("k must be zero or more, got " + k);
      }

      // Move lead k nodes ahead of trail, then walk both until lead is on the last node.
      Node<T> lead = head;
      for (int i = 0; i < k && lead != null; i++) {
         lead = lead.next;
      }
      if (lead == null) {
         throw new IndexOutOfBoundsException("Not enough values in the list for k = " + k);
      }

      Node<T> trail = head;
      while (lead.next != null) {
         lead = lead.next;
         trail = trail.next;
      }
      return trail.value;
   }

   /**
    * Zips other into this list: this[0], other[0], this[1], other[1], ...
    * When one list is longer, its remaining values follow at the end.
    * The nodes of other move into this list, so other is left empty. O(n)
    */
   public LinkList<T> merge(LinkList<T> other) {
      if (other == this) {
         throw new IllegalArgumentException("Cannot merge a list into itself");
      }
      if (head == null) {
         head = other.head;
      } else {
         Node<T> a = head;
         Node<T> b = other.head;
         while (a != null && b != null) {
            Node<T> aNext = a.next;
            Node<T> bNext = b.next;
            a.next = b;
            if (aNext == null) {
               break; // the rest of other is still linked after b
            }
            b.next = aNext;
            a = aNext;
            b = bNext;
         }
      }
      other.head = null;
      return this;
   }

   /** Values joined with commas, front to back, for example "1,3,2". */
   @Override
   public String toString() {
      StringJoiner joiner = new StringJoiner(",");
      traverse(value -> joiner.add(String.valueOf(value)));
      return joiner.toString();
   }

   private Node<T> find(T value) {
      for (Node<T> cur = head; cur != null; cur = cur.next) {
         if (equality.test(cur.value, value)) {
            return cur;
         }
      }
      return null;
   }
}
