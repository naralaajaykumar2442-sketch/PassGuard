import pytest

from passguard import crack_time, entropy_bits, evaluate


@pytest.mark.parametrize("pw", ["abc", "password", "qwerty123", "Password2024!"])
def test_weak(pw):
    assert evaluate(pw)[1] == "Weak"


@pytest.mark.parametrize("pw", ["Mango7river", "correcthorsebattery"])
def test_medium(pw):
    assert evaluate(pw)[1] == "Medium"


def test_strong():
    assert evaluate("T9#vLq!zR2@mWx")[:2] == (6, "Strong")


def test_common_word_and_year():
    tips = evaluate("Password2024!")[2]
    assert "Avoid common words and passwords" in tips
    assert "Avoid years like 2004" in tips


def test_sequence():
    assert "Avoid sequences like qwerty or 1234" in evaluate("xxASDFxx")[2]


def test_repeats():
    assert "Avoid repeated characters like aaa" in evaluate("Kaaa9!pz")[2]


def test_entropy():
    assert entropy_bits("") == 0
    assert entropy_bits("abcd") == pytest.approx(18.8, abs=0.1)


def test_crack_time():
    assert crack_time(10) == "less than a second"
    assert "years" in crack_time(80)