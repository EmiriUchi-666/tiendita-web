class TiendaError(Exception):
    """Error base de la tienda."""


class ProductoNoEncontradoError(TiendaError):
    pass


class CantidadInvalidaError(TiendaError):
    pass


class StockInsuficienteError(TiendaError):
    pass


class CuponInvalidoError(TiendaError):
    pass


class CarritoVacioError(TiendaError):
    pass
