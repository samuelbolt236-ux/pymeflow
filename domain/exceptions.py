class InvalidOrderPriceError(ValueError):
    """Error para un precio de pedido inválido."""


class InvalidOrderQuantityError(ValueError):
    """Se lanza cuando la cantidad de un pedido no es válida."""
