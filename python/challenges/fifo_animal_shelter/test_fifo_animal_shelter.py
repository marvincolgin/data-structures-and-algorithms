from challenges.fifo_animal_shelter.fifo_animal_shelter import (
    Animal,
    AnimalShelter,
    AnimalType,
    Cat,
    Dog,
)

CAT_JSON = '{"animaltype": 1}'
DOG_JSON = '{"animaltype": 2}'


def serialize(animal: Animal | None) -> str:
    assert animal is not None
    return animal.serialize()


def test_class_exists() -> None:
    AnimalShelter()
    Animal(AnimalType.CAT)
    Cat()
    Dog()


def test_animal_serialize() -> None:
    assert Animal(AnimalType.CAT).serialize() == CAT_JSON
    assert Animal(AnimalType.DOG).serialize() == DOG_JSON


def test_animal_factory() -> None:
    assert serialize(Animal.Factory(CAT_JSON)) == CAT_JSON
    assert isinstance(Animal.Factory(DOG_JSON), Dog)
    assert Animal.Factory('{"animaltype": 0}') is None
    assert Animal.Factory("[]") is None


def test_shelter_create() -> None:
    assert len(AnimalShelter()) == 0


def test_shelter_enq_deq() -> None:
    shelter = AnimalShelter()
    shelter.enqueue(Animal(AnimalType.CAT))
    assert serialize(shelter.dequeue()) == CAT_JSON


def helper_shelter_enq10() -> AnimalShelter:
    shelter = AnimalShelter()
    for _ in range(5):
        shelter.enqueue(Animal(AnimalType.CAT))
        shelter.enqueue(Animal(AnimalType.DOG))
    return shelter


def test_shelter_enq_lots() -> None:
    shelter = helper_shelter_enq10()
    for x in range(10):
        expected = CAT_JSON if x % 2 == 0 else DOG_JSON
        assert serialize(shelter.dequeue()) == expected


def test_shelter_deq_empty() -> None:
    shelter = helper_shelter_enq10()
    for _ in range(10):
        shelter.dequeue()
    assert shelter.dequeue() is None


def test_shelter_deq_pref_found() -> None:
    shelter = AnimalShelter()
    for kind in [AnimalType.CAT] * 3 + [AnimalType.DOG] * 2:
        shelter.enqueue(Animal(kind))
    assert serialize(shelter.dequeue(AnimalType.DOG)) == DOG_JSON
    assert len(shelter) == 4


def test_shelter_deq_pref_notfound() -> None:
    shelter = AnimalShelter()
    for _ in range(3):
        shelter.enqueue(Animal(AnimalType.CAT))
    assert shelter.dequeue(AnimalType.DOG) is None
    assert len(shelter) == 3


def test_shelter_deq_pref_keeps_order() -> None:
    shelter = AnimalShelter()
    animals = [Cat(), Dog(), Cat(), Dog()]
    for animal in animals:
        shelter.enqueue(animal)
    assert shelter.dequeue(AnimalType.DOG) is animals[1]
    assert [shelter.dequeue() for _ in range(3)] == [animals[0], animals[2], animals[3]]
