from roman_urdu import normalize


def test_lowercase_and_punctuation():
    assert normalize("Kal 3 Bajay Appointment Chaiye!") == (
        "kal 3 baje appointment chahiye"
    )


def test_spelling_variants():
    assert normalize("aj subha") == "aaj subah"
    assert normalize("parso sham") == "parson shaam"
    assert normalize("fees kitnay hain") == "fees kitne hain"
    assert normalize("shukria") == "shukriya"


def test_greeting_variants():
    assert normalize("Assalam o Alaikum") == "assalamualaikum"
    assert normalize("salam") == "assalamualaikum"


def test_empty():
    assert normalize("") == ""
    assert normalize("   ") == ""
