from main import add


def test_returns_0_for_an_empty_string():
    assert add("") == 0


def test_returns_the_number_for_a_single_number():
    assert add("1") == 1

def test_returns_the_sum_of_two_numbers():
    assert add("1,2") == 3

# Test 4 : plus de 2 nombres → la somme de tous
def test_returns_the_sum_of_many_numbers():
    assert add("1,2,3,4,5") == 15


# Test 5 : \n est un séparateur, comme la virgule
def test_accepts_newline_as_separator():
    assert add("1\n2,3") == 6