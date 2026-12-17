package datastructs;

import java.util.Optional;

/** Last in, first out, built on {@link LinkList}. push, pop and peek are O(1). */
public class Stack<T> {
   private final LinkList<T> data = new LinkList<>();

   public int count() {
      return data.count();
   }

   public boolean isEmpty() {
      return data.isEmpty();
   }

   public void push(T value) {
      data.insert(value);
   }

   /**
    * Removes and returns the top value.
    *
    * @throws java.util.NoSuchElementException when the stack is empty
    */
   public T pop() {
      return data.removeFirst();
   }

   /** The top value, or empty when the stack is empty. */
   public Optional<T> peek() {
      return data.peek();
   }

   /** Values from top to bottom, joined with commas. */
   @Override
   public String toString() {
      return data.toString();
   }
}
