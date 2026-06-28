import pytest

from calculator.calculator import Calculator

calc = Calculator()


def test_invalid_operation():

    with pytest.raises(ValueError):
        calc.calculate("%",1,2)
