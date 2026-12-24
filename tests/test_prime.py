
import pytest

from src.prime_checker import is_prime


def test_prime_negative_number():
    assert is_prime(-5) is False


def test_prime_zero():
    assert is_prime(0) is False


def test_prime_one():
    assert is_prime(1) is False


def test_prime_two():
    assert is_prime(2) is True


def test_prime_three():
    assert is_prime(3) is True


def test_prime_four():
    assert is_prime(4) is False


def test_prime_nine():
    assert is_prime(9) is False


def test_prime_seventeen():
    assert is_prime(17) is True


def test_prime_twenty_five():
    assert is_prime(25) is False


def test_prime_twenty_nine():
    assert is_prime(29) is True


def test_prime_ninety_seven():
    assert is_prime(97) is True


def test_prime_hundred():
    assert is_prime(100) is False


def test_prime_invalid_string():
    with pytest.raises(TypeError):
        is_prime("17")


def test_prime_invalid_float():
    with pytest.raises(TypeError):
        is_prime(17.5)


def test_prime_invalid_boolean():
    with pytest.raises(TypeError):
        is_prime(True)
