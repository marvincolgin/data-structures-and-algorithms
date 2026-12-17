from challenges.queue_with_stacks.queue_with_stacks import PseudoQueue


def test_class_exists() -> None:
    PseudoQueue()


def test_enqueue() -> None:
    pq: PseudoQueue[str] = PseudoQueue()
    pq.enqueue("banana")
    pq.enqueue("strawberry")
    pq.enqueue("blueberry")
    # In 2019 this test compared 3 with a hard-coded 3.
    assert pq.count() == 3


def test_dequeue() -> None:
    pq: PseudoQueue[str] = PseudoQueue()
    for fruit in ["banana", "strawberry", "blueberry"]:
        pq.enqueue(fruit)
    assert pq.dequeue() == ("banana", True)
    assert pq.dequeue() == ("strawberry", True)
    assert pq.dequeue() == ("blueberry", True)
    assert pq.dequeue() == ("", False)


def test_interleaved() -> None:
    pq: PseudoQueue[int] = PseudoQueue()
    pq.enqueue(1)
    pq.enqueue(2)
    assert pq.dequeue() == (1, True)
    pq.enqueue(3)
    assert pq.dequeue() == (2, True)
    assert pq.dequeue() == (3, True)
    assert pq.count() == 0
