import pytest

from app.discount import final_price


def test_no_discount_1000():
    assert final_price(1000) == 1000


def test_no_discount_4999():
    assert final_price(4999) == 4999


def test_discount_5000():
    assert final_price(5000) == 4750


def test_zero_raises():
    with pytest.raises(ValueError):
        final_price(0)


def test_negative_raises():
    with pytest.raises(ValueError):
        final_price(-1)