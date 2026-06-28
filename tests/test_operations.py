import pytest



@pytest.mark.parametrize(
    "a,b,result",
    [
        (1,2,3),
        (5,5,10),
        (-1,1,0)
    ]
)
def test_add(a,b,result):
    assert add(a,b) == result


@pytest.mark.parametrize(
    "a,b,result",
    [
        (5,2,3),
        (10,5,5),
        (-1,-1,0)
    ]
)
def test_subtract(a,b,result):
    assert subtract(a,b) == result


@pytest.mark.parametrize(
    "a,b,result",
    [
        (2,3,6),
        (5,5,25),
        (-2,2,-4)
    ]
)
def test_multiply(a,b,result):
    assert multiply(a,b) == result


@pytest.mark.parametrize(
    "a,b,result",
    [
        (6,2,3),
        (10,5,2),
        (-4,2,-2)
    ]
)
def test_divide(a,b,result):
    assert divide(a,b) == result


def test_divide_by_zero():

    with pytest.raises(ZeroDivisionError):
        divide(5,0)
