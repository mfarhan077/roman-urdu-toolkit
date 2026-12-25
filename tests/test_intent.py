from roman_urdu import detect_intent


def test_booking():
    assert detect_intent("kal 3 baje appointment chahiye") == "booking"
    assert detect_intent("mujhe doctor se milna hai") == "booking"
    assert detect_intent("appointment book kar dein") == "booking"


def test_cancellation_beats_booking():
    assert detect_intent("meri appointment cancel kar dein") == "cancellation"
    assert detect_intent("kal nahi aa sakta") == "cancellation"


def test_reschedule():
    assert detect_intent("appointment reschedule kar dein") == "reschedule"
    assert detect_intent("waqt badal dein") == "reschedule"


def test_price_inquiry():
    assert detect_intent("fees kitne hain?") == "price_inquiry"
    assert detect_intent("kitne paisay lagein ge") == "price_inquiry"


def test_greeting_and_thanks():
    assert detect_intent("Assalam o Alaikum") == "greeting"
    assert detect_intent("bohat shukriya") == "thanks"


def test_unknown():
    assert detect_intent("mausam acha hai") == "unknown"
    assert detect_intent("") == "unknown"
