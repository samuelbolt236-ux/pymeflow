from decimal import Decimal

import pytest

from domain.exceptions import InvalidOrderPriceError, InvalidOrderQuantityError
from services.order_calculator import calcularsubtotal


def test_precio_positivo_y_cantidad_valida():
    resultado = calcularsubtotal("10.50", 3)

    assert resultado == Decimal("31.50")


def test_cantidad_cero():
    resultado = calcularsubtotal(10, 0)

    assert resultado == Decimal("0")


def test_cantidad_decimal_para_peso_o_volumen():
    resultado = calcularsubtotal("4.80", "1.25")

    assert resultado == Decimal("6.0000")


def test_cantidad_negativa():
    with pytest.raises(InvalidOrderQuantityError):
        calcularsubtotal(10, -1)


def test_precio_invalido():
    with pytest.raises(InvalidOrderPriceError):
        calcularsubtotal("abc", 2)
