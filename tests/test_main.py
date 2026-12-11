from main import add


def test_returns_0_for_an_empty_string():
    assert add("") == 0


def test_returns_the_number_for_a_single_number():
    assert add("1") == 1

def test_returns_the_sum_of_two_numbers():
    assert add("1,2") == 3


