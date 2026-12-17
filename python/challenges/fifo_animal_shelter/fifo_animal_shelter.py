"""An animal shelter that adopts out cats and dogs first in, first out."""

from __future__ import annotations

import json
from enum import IntEnum

from quinnstruct import Queue


class AnimalType(IntEnum):
    UNKNOWN = 0
    CAT = 1
    DOG = 2


class Animal:
    """An animal of some :class:`AnimalType`."""

    def __init__(self, animaltype: AnimalType) -> None:
        self.animaltype = animaltype

    def serialize(self) -> str:
        """Return the animal as JSON, for example ``{"animaltype": 1}``."""
        return json.dumps({"animaltype": int(self.animaltype)})

    @staticmethod
    def Factory(jsonstr: str) -> Animal | None:  # noqa: N802 - 2019 name
        """Return the Cat or Dog that ``jsonstr`` describes, or None."""
        data = json.loads(jsonstr)
        kind = data.get("animaltype") if isinstance(data, dict) else None
        if kind == AnimalType.CAT:
            return Cat()
        if kind == AnimalType.DOG:
            return Dog()
        return None


class Cat(Animal):
    def __init__(self) -> None:
        super().__init__(AnimalType.CAT)


class Dog(Animal):
    def __init__(self) -> None:
        super().__init__(AnimalType.DOG)


class AnimalShelter:
    """Animals leave in the order they arrived, optionally by type."""

    def __init__(self) -> None:
        self.q: Queue[Animal] = Queue()

    def __len__(self) -> int:
        return len(self.q)

    def enqueue(self, animal: Animal) -> None:
        """Add ``animal`` at the back of the line."""
        self.q.enqueue(animal)

    def dequeue(self, pref: AnimalType | None = None) -> Animal | None:
        """Remove and return the animal that has waited longest.

        With ``pref``, return the longest-waiting animal of that type; the
        others keep their places. Returns None if there is no such animal.
        """
        if pref is None:
            return self.q.dequeue() if self.q else None
        found: Animal | None = None
        for _ in range(len(self.q)):
            animal = self.q.dequeue()
            if found is None and animal.animaltype == pref:
                found = animal
            else:
                self.q.enqueue(animal)
        return found
