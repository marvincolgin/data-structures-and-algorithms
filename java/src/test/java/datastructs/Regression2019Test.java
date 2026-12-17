package datastructs;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;

import org.junit.jupiter.api.Test;

/**
 * One test per bug found in the 2019 code. Each one fails on the 2019
 * sources and passes now. They only use API that both versions share,
 * through {@link TestLists}, so they can be run against either.
 */
class Regression2019Test {

   // kthFromEnd(k) with k equal to the length returned the head instead of
   // failing. The 2019 test meant to cover this used k = 5 on a 4-item list.
   @Test
   void kthFromEndRejectsKEqualToLength() {
      var ll = TestLists.of("1", "3", "8", "2");
      assertThrows(RuntimeException.class, () -> ll.kthFromEnd(4));
   }

   // kthFromEnd on an empty list hit ptrA.next on a null head.
   @Test
   void kthFromEndOnEmptyListIsOutOfRangeNotNullPointer() {
      var ll = TestLists.of();
      RuntimeException e = assertThrows(RuntimeException.class, () -> ll.kthFromEnd(0));
      assertFalse(e instanceof NullPointerException, "got " + e);
   }

   // Merge dropped the rest of the second list when the first one ran out.
   @Test
   void mergeKeepsTailOfLongerSecondList() {
      var listA = TestLists.of("apple");
      var listB = TestLists.of("cheerios", "frosted flakes", "wheaties");
      TestLists.merge(listA, listB);
      assertEquals(List.of("apple", "cheerios", "frosted flakes", "wheaties"), TestLists.values(listA));
   }

   // Merge dropped the rest of the first list when the second one ran out.
   @Test
   void mergeKeepsTailOfLongerFirstList() {
      var listA = TestLists.of("apple", "bannana", "orange");
      var listB = TestLists.of("cheerios");
      TestLists.merge(listA, listB);
      assertEquals(List.of("apple", "cheerios", "bannana", "orange"), TestLists.values(listA));
   }

   // Merging into an empty list left it empty: the second list's values were lost.
   @Test
   void mergeIntoEmptyListKeepsSecondList() {
      var listA = TestLists.of();
      var listB = TestLists.of("cheerios", "wheaties");
      TestLists.merge(listA, listB);
      assertEquals(List.of("cheerios", "wheaties"), TestLists.values(listA));
   }

   // insertBefore ignored the list's comparison function, so it could not
   // find a value that includes() found.
   @Test
   void insertBeforeUsesTheListsEquality() {
      var ll = TestLists.ignoringCase("a", "b");
      assertTrue(ll.includes("B"));
      assertTrue(ll.insertBefore("B", "x"));
      assertEquals(List.of("a", "x", "b"), TestLists.values(ll));
   }

   // Same for insertAfter.
   @Test
   void insertAfterUsesTheListsEquality() {
      var ll = TestLists.ignoringCase("a", "b");
      assertTrue(ll.includes("A"));
      assertTrue(ll.insertAfter("A", "x"));
      assertEquals(List.of("a", "x", "b"), TestLists.values(ll));
   }
}
