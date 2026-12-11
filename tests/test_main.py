from main import add


def test_returns_0_for_an_empty_string():
    assert add("") == 0