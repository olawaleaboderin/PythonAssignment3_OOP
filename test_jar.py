from jar import Jar
import pytest


def test_init():
    jar = Jar(10)
    assert jar.capacity == 10 # capacity should be set correctly
    assert jar.size == 0  # size should always start at 0

 # Invalid capacities should raise ValueError
    with pytest.raises(ValueError):
        Jar(-5)

    with pytest.raises(ValueError):
        Jar("hello")


def test_str():
    """
    Test that (__str__) returns the correct number of cookie emojis based on the jar's current size.
    """
    jar = Jar()
    assert str(jar) == ""

    jar.deposit(1)
    assert str(jar) == "🍪"

    jar.deposit(5)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪"


def test_deposit():
    """
    Test that depositing cookies increases size correctly,
    and that depositing beyond capacity raises ValueError.
    """
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3

# depositing more than the remaining capacity should fail
    with pytest.raises(ValueError):
        jar.deposit(3)  # exceeds capacity


def test_withdraw():
    """
    Test that withdrawing cookies decreases size correctly,
    and that withdrawing more cookies than available raises ValueError.
    """
    jar = Jar(5)
    jar.deposit(4)
    jar.withdraw(2)
    assert jar.size == 2

   # withdrawing more cookies than available should fail
    with pytest.raises(ValueError):
        jar.withdraw(5)  # too many
