# Java: linked list, stack and queue

A generic singly linked list (`LinkList<T>`) and a `Stack<T>` and `Queue<T>`
built on it, in package `datastructs`, with JUnit tests.

## Requirements

- JDK 21 (LTS). The build asks Gradle for a Java 21 toolchain.
- Nothing else: `gradlew` downloads Gradle 9.9.4 and checks it against the
  SHA-256 in `gradle/wrapper/gradle-wrapper.properties`.

## Run

From this `java/` folder:

```sh
./gradlew build          # compile with -Xlint:all -Werror, run all tests
./gradlew test           # tests only
```

On Windows use `gradlew.bat build`.

To build and test with another JDK as the toolchain, run Gradle on that JDK
and pass its version:

```sh
./gradlew build -PjavaVersion=25
```

Test reports land in `build/reports/tests/test/index.html`.

## Tests

- `LinkListTest`, `StackTest`, `QueueTest`: the 2019 tests, ported.
- `Regression2019Test`: one test per bug found in the 2019 code. They use
  the API through `TestLists`, so the same file also runs against the 2019
  sources, where every one of them fails. See [CHANGES.md](CHANGES.md).
