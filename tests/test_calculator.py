from calculator import add, subtract, multiply, divide


def test_subtract():
    assert subtract(9, 4) == 5


def test_multiply():
    assert multiply(6, 3) == 18


def test_divide():
    assert divide(12, 3) == 4


def test_add():
    assert add(7, 5) == 12


def test_add_zero():
    assert add(8, 0) == 8
