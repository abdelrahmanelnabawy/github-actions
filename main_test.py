from main import add


def test_add():
    assert add(10, 20) == 30
    assert add(10, 30) == 40
