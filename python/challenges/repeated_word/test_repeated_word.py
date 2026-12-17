from challenges.repeated_word.repeated_word import repeated_word


def test_sample1() -> None:
    assert repeated_word("Once upon a time, there was a brave princess who...") == "a"


def test_sample2() -> None:
    text = (
        "It was the best of times, it was the worst of times, it was the age of wisdom, "
        "it was the age of foolishness, it was the epoch of belief, it was the epoch of "
        "incredulity, it was the season of Light, it was the season of Darkness, it was "
        "the spring of hope, it was the winter of despair, we had everything before us, we "
        "had nothing before us, we were all going direct to Heaven, we were all going direct "
        "the other way - in short, the period was so far like the present period, that some "
        "of its noisiest authorities insisted on its being received, for good or for evil, "
        "in the superlative degree of comparison only..."
    )
    assert repeated_word(text) == "it"


def test_sample3() -> None:
    text = (
        "It was a queer, sultry summer, the summer they electrocuted the Rosenbergs, "
        "and I didn't know what I was doing in New York..."
    )
    assert repeated_word(text) == "summer"


def test_no_repeat() -> None:
    assert repeated_word("Every word here is different.") is None
    assert repeated_word("") is None


def test_contraction_is_one_word() -> None:
    assert repeated_word("Didn't I say I didn't?") == "i"


def test_curly_apostrophe() -> None:
    curly = "\N{RIGHT SINGLE QUOTATION MARK}"
    assert repeated_word(f"I don{curly}t know, they won{curly}t say") is None
