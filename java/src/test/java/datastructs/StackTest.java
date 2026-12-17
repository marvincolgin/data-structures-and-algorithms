package datastructs;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.NoSuchElementException;
import java.util.Optional;

import org.junit.jupiter.api.Test;

class StackTest {

   private static Stack<String> addLots() {
      Stack<String> s = new Stack<>();
      s.push("pao de queijo");
      s.push("pappa sandwidh");
      s.push("banana");
      return s;
   }

   @Test
   void countEmpty() {
      Stack<String> s = new Stack<>();
      assertEquals(0, s.count());
      assertTrue(s.isEmpty());
   }

   @Test
   void push() {
      Stack<String> s = new Stack<>();
      s.push("pao de queijo");
      assertEquals(1, s.count());
   }

   @Test
   void peek() {
      assertEquals(Optional.of("banana"), addLots().peek());
   }

   @Test
   void peekEmpty() {
      assertEquals(Optional.empty(), new Stack<String>().peek());
   }

   @Test
   void pop() {
      Stack<String> s = new Stack<>();
      s.push("a");
      assertEquals("a", s.pop());
   }

   @Test
   void pushLots() {
      assertEquals(3, addLots().count());
   }

   @Test
   void popFromLots() {
      Stack<String> s = addLots();
      assertEquals("banana", s.pop());
      assertEquals(2, s.count());
   }

   @Test
   void popUntilEmpty() {
      Stack<String> s = addLots();

      // pop all but 1
      int len = s.count();
      for (int i = 0; i < len - 1; i++) {
         s.pop();
      }
      assertEquals(1, s.count());

      // pop last one
      assertEquals("pao de queijo", s.pop());
      assertEquals(0, s.count());
   }

   @Test
   void popEmpty() {
      assertThrows(NoSuchElementException.class, () -> new Stack<String>().pop());
   }

   @Test
   void popWithDuplicatesTakesTheTop() {
      Stack<String> s = new Stack<>();
      s.push("a");
      s.push("b");
      s.push("a");
      assertEquals("a", s.pop());
      assertEquals("b,a", s.toString());
   }

   @Test
   void toStringListsTopFirst() {
      assertEquals("banana,pappa sandwidh,pao de queijo", addLots().toString());
   }
}
