package datastructs;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.NoSuchElementException;
import java.util.Optional;

import org.junit.jupiter.api.Test;

class QueueTest {

   private static Queue<String> lotsOfSnacks() {
      Queue<String> q = new Queue<>();
      q.enqueue("pao de queijo");
      q.enqueue("pappa sandwidh");
      q.enqueue("banana");
      q.enqueue("crackers");
      q.enqueue("strawberries");
      q.enqueue("chocolate chips");
      return q;
   }

   @Test
   void countEmpty() {
      Queue<String> q = new Queue<>();
      assertEquals(0, q.count());
      assertTrue(q.isEmpty());
   }

   @Test
   void enqueue() {
      Queue<String> q = new Queue<>();
      q.enqueue("pao de queijo");
      assertEquals(1, q.count());
   }

   @Test
   void enqueueLots() {
      assertEquals(6, lotsOfSnacks().count());
   }

   @Test
   void dequeueSuccess() {
      Queue<String> q = lotsOfSnacks();
      assertEquals("pao de queijo", q.dequeue());
      assertEquals(5, q.count());
      assertEquals(Optional.of("pappa sandwidh"), q.peek());
   }

   @Test
   void dequeueEmpty() {
      Queue<String> q = new Queue<>();
      assertThrows(NoSuchElementException.class, q::dequeue);
      assertEquals(0, q.count());
   }

   @Test
   void peek() {
      assertEquals(Optional.of("pao de queijo"), lotsOfSnacks().peek());
   }

   @Test
   void peekEmpty() {
      assertEquals(Optional.empty(), new Queue<String>().peek());
   }

   @Test
   void dequeueUntilEmptyComesOutInOrder() {
      Queue<String> q = lotsOfSnacks();
      String[] expected = q.toString().split(",");
      for (String value : expected) {
         assertEquals(value, q.dequeue());
      }
      assertEquals(0, q.count());
   }
}
