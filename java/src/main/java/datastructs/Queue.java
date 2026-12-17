package datastructs;

import java.util.Optional;

/** First in, first out, built on {@link LinkList}. enqueue is O(n), dequeue and peek are O(1). */
public class Queue<T> {
   private final LinkList<T> data = new LinkList<>();

   public int count() {
      return data.count();
   }

   public boolean isEmpty() {
      return data.isEmpty();
   }

   /** Adds a value at the back. */
   public void enqueue(T value) {
      data.append(value);
   }

   /**
    * Removes and returns the value at the front.
    *
    * @throws java.util.NoSuchElementException when the queue is empty
    */
   public T dequeue() {
      return data.removeFirst();
   }

   /** The value at the front, or empty when the queue is empty. */
   public Optional<T> peek() {
      return data.peek();
   }

   /** Values from front to back, joined with commas. */
   @Override
   public String toString() {
      return data.toString();
   }
}
