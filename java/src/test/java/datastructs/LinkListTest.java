package datastructs;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;
import java.util.Optional;

import org.junit.jupiter.api.Test;

class LinkListTest {

   private static LinkList<String> insertMany() {
      LinkList<String> ll = new LinkList<>();
      for (int i = 0; i <= 9; i++) {
         ll.insert(String.valueOf(i));
      }
      return ll;
   }

   private static LinkList<String> insertBeforeList() {
      LinkList<String> ll = new LinkList<>();
      ll.insert("1");
      ll.insert("3");
      ll.insert("2");
      return ll; // 2,3,1
   }

   private static LinkList<String> kthFromEndList() {
      LinkList<String> ll = new LinkList<>();
      ll.insert("2");
      ll.insert("8");
      ll.insert("3");
      ll.insert("1");
      return ll; // 1,3,8,2
   }

   @Test
   void emptyList() {
      LinkList<String> ll = new LinkList<>();
      assertTrue(ll.isEmpty());
      assertEquals(0, ll.count());
      assertEquals("", ll.toString());
   }

   @Test
   void insert() {
      LinkList<String> ll = new LinkList<>();
      ll.insert("50");
      assertEquals("50", ll.toString());
   }

   @Test
   void count() {
      assertEquals(10, insertMany().count());
   }

   @Test
   void insertManyPutsEachValueAtTheFront() {
      assertEquals("9,8,7,6,5,4,3,2,1,0", insertMany().toString());
   }

   @Test
   void includes() {
      assertTrue(insertMany().includes("5"));
   }

   @Test
   void includesNotFound() {
      assertFalse(insertMany().includes("five"));
   }

   @Test
   void peek() {
      assertEquals(Optional.of("9"), insertMany().peek());
   }

   @Test
   void peekEmpty() {
      assertEquals(Optional.empty(), new LinkList<String>().peek());
   }

   @Test
   void append() {
      LinkList<String> ll = new LinkList<>();
      ll.insert("2");
      ll.insert("3");
      ll.insert("1");
      ll.append("5");
      assertEquals("1,3,2,5", ll.toString());
   }

   @Test
   void appendToEmptyList() {
      LinkList<String> ll = new LinkList<>();
      ll.append("5");
      assertEquals("5", ll.toString());
   }

   @Test
   void remove() {
      LinkList<String> ll = insertMany();
      assertTrue(ll.remove("5"));
      assertEquals(9, ll.count());
      assertFalse(ll.includes("5"));
   }

   @Test
   void removeNotFound() {
      LinkList<String> ll = insertMany();
      assertFalse(ll.remove("five"));
      assertEquals(10, ll.count());
   }

   @Test
   void get() {
      assertEquals("5", insertMany().get("5"));
   }

   @Test
   void getNotFound() {
      assertThrows(NoSuchElementException.class, () -> insertMany().get("five"));
   }

   @Test
   void insertBefore() {
      LinkList<String> ll = insertBeforeList();
      assertTrue(ll.insertBefore("3", "4"));
      assertEquals("2,4,3,1", ll.toString());

      ll = insertBeforeList();
      assertTrue(ll.insertBefore("1", "5"));
      assertEquals("2,3,5,1", ll.toString());

      // before the head
      ll = insertBeforeList();
      assertTrue(ll.insertBefore("2", "5"));
      assertEquals("5,2,3,1", ll.toString());

      // target not in the list
      ll = insertBeforeList();
      assertFalse(ll.insertBefore("4", "5"));
      assertEquals("2,3,1", ll.toString());
   }

   @Test
   void insertAfter() {
      LinkList<String> ll = insertBeforeList();
      assertTrue(ll.insertAfter("3", "5"));
      assertEquals("2,3,5,1", ll.toString());

      ll = insertBeforeList();
      assertTrue(ll.insertAfter("2", "5"));
      assertEquals("2,5,3,1", ll.toString());

      // after the tail
      ll = insertBeforeList();
      assertTrue(ll.insertAfter("1", "5"));
      assertEquals("2,3,1,5", ll.toString());

      // target not in the list
      ll = insertBeforeList();
      assertFalse(ll.insertAfter("4", "5"));
      assertEquals("2,3,1", ll.toString());
   }

   @Test
   void customEquality() {
      LinkList<String> ll = new LinkList<>(String::equalsIgnoreCase);
      ll.append("Apple");
      ll.append("Banana");
      assertTrue(ll.includes("APPLE"));
      assertEquals("Banana", ll.get("banana"));
      assertTrue(ll.remove("apple"));
      assertEquals("Banana", ll.toString());
   }

   @Test
   void traverse() {
      List<String> visited = new ArrayList<>();
      insertMany().traverse(visited::add);
      assertEquals(List.of("9", "8", "7", "6", "5", "4", "3", "2", "1", "0"), visited);
   }

   @Test
   void kthFromEnd() {
      LinkList<String> ll = kthFromEndList();

      assertEquals("2", ll.kthFromEnd(0));
      // "Happy Path" where k is not at the end, but somewhere in the middle of the linked list
      assertEquals("3", ll.kthFromEnd(2));
      assertEquals("1", ll.kthFromEnd(3));

      // k past the end of the list
      assertThrows(IndexOutOfBoundsException.class, () -> ll.kthFromEnd(5));
      // k is negative
      assertThrows(IllegalArgumentException.class, () -> ll.kthFromEnd(-1));
   }

   @Test
   void kthFromEndOneItemList() {
      LinkList<String> ll = new LinkList<>();
      ll.insert("blah");
      assertEquals("blah", ll.kthFromEnd(0));
   }

   @Test
   void kthFromEndException() {
      LinkList<String> ll = kthFromEndList();
      assertThrows(IndexOutOfBoundsException.class, () -> ll.kthFromEnd(6));
   }

   @Test
   void merge() {
      LinkList<String> listA = new LinkList<>();
      listA.append("apple");
      listA.append("bannana");
      listA.append("orange");

      LinkList<String> listB = new LinkList<>();
      listB.append("cheerios");
      listB.append("frosted flakes");
      listB.append("wheaties");

      listA.merge(listB);

      assertEquals("apple,cheerios,bannana,frosted flakes,orange,wheaties", listA.toString());
      assertTrue(listB.isEmpty(), "the nodes of listB now belong to listA");
   }

   @Test
   void mergeTwoEmptyLists() {
      LinkList<String> listA = new LinkList<>();
      listA.merge(new LinkList<>());
      assertTrue(listA.isEmpty());
   }

   @Test
   void mergeEmptySecondList() {
      LinkList<String> listA = new LinkList<>();
      listA.append("apple");
      listA.merge(new LinkList<>());
      assertEquals("apple", listA.toString());
   }

   @Test
   void mergeIntoItself() {
      LinkList<String> listA = insertMany();
      assertThrows(IllegalArgumentException.class, () -> listA.merge(listA));
   }
}
