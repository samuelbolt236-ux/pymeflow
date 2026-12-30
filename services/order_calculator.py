from decimal import Decimal, InvalidOperation
from domain.exceptions import InvalidOrderPriceError, InvalidOrderQuantityError


def calcularsubtotal(precio_unitario, cantidad) -> Decimal:
    try:
        precio = Decimal(str(precio_unitario))
    except (InvalidOperation, ValueError, TypeError) as error:
        raise InvalidOrderPriceError("El precio debe ser un valor numérico.") from error

    try:
        unidades = Decimal(str(cantidad))
    except (InvalidOperation, ValueError, TypeError) as error:
        raise InvalidOrderQuantityError(
            "La cantidad del pedido debe ser un valor numérico."
        ) from error

    if not precio.is_finite():
        raise InvalidOrderPriceError("El precio debe ser un valor finito.")
    if not unidades.is_finite():
        raise InvalidOrderQuantityError("La cantidad del pedido debe ser finita.")
    if precio < 0:
        raise InvalidOrderPriceError("El precio no puede ser negativo.")
    if unidades < 0:
        raise InvalidOrderQuantityError("La cantidad del pedido no puede ser negativa.")


    return precio * unidades
