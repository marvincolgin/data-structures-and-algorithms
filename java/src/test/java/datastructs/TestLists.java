package datastructs;

import java.util.ArrayList;
import java.util.List;

/**
 * Builds lists for {@link Regression2019Test}.
 *
 * <p>The regression tests run unchanged against the 2019 code as well. Only
 * this file knows the API: the 2019 version of it builds raw {@code LinkList}
 * objects and calls {@code mergeList(a, b)} instead of {@code a.merge(b)}.
 */
final class TestLists {

   private TestLists() {
   }

   static LinkList<String> of(String... values) {
      return fill(new LinkList<>(), values);
   }

   static LinkList<String> ignoringCase(String... values) {
      return fill(new LinkList<>(String::equalsIgnoreCase), values);
   }

   static void merge(LinkList<String> listA, LinkList<String> listB) {
      listA.merge(listB);
   }

   static List<String> values(LinkList<String> list) {
      List<String> values = new ArrayList<>();
      list.traverse(values::add);
      return values;
   }

   private static LinkList<String> fill(LinkList<String> list, String... values) {
      for (String value : values) {
         list.append(value);
      }
      return list;
   }
}
