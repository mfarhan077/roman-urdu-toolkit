from roman_urdu import find_numbers, parse_number_words


def test_single_words():
    assert parse_number_words("ek") == 1
    assert parse_number_words("do") == 2
    assert parse_number_words("teen") == 3
    assert parse_number_words("das") == 10
    assert parse_number_words("bees") == 20
    assert parse_number_words("tees") == 30
    assert parse_number_words("pachaas") == 50


def test_compounds():
    assert parse_number_words("do sau") == 200
    assert parse_number_words("paanch sau rupay") == 500
    assert parse_number_words("ek hazaar") == 1000
    assert parse_number_words("ek hazaar do sau") == 1200
    assert parse_number_words("do lakh") == 200000


def test_digits_and_mixed():
    assert parse_number_words("fees 500 hai") == 500
    assert parse_number_words("koi number nahi") is None
    assert parse_number_words("") is None


def test_find_numbers():
    assert find_numbers("3 baje aur paanch sau rupay") == [3, 500]
    assert find_numbers("koi number nahi") == []
