class Producto:
    """Representa un producto del catálogo con estado encapsulado."""

    def __init__(self, id, nombre, stock, precio):
        self.__id = id
        self.__nombre = nombre
        self.__stock = stock
        self.__precio = precio

    def aplicar_descuento(self, porcentaje):
        if porcentaje < 0 or porcentaje > 100:
            raise ValueError("El porcentaje de descuento debe estar entre 0 y 100.")
        descuento = self.__precio * (porcentaje / 100)
        self.__precio -= descuento

    def vender(self, cantidad):
        if cantidad > self.__stock:
            raise ValueError("No hay suficiente stock para vender esa cantidad.")
        self.__stock -= cantidad

    def obtener_id(self):
        return self.__id

    def obtener_nombre(self):
        return self.__nombre

    def obtener_precio(self):
        return self.__precio

    def obtener_stock(self):
        return self.__stock

    def __repr__(self):
        return f"Producto({self.__nombre!r}, id={self.__id})"