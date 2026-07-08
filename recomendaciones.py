from collections import deque


class GrafoRecomendaciones:
    """
    Motor de recomendaciones basado en co-compra: modela qué productos
    se compran juntos frecuentemente y sugiere productos relacionados.

    Estructura interna:
        - self.conexiones: grafo no dirigido y ponderado, indexado por
          id de producto (hash table -> acceso O(1) sin importar el
          tamaño del catálogo). Cada entrada es {id_vecino: peso}.
        - self.productos: registro id -> Producto, para poder devolver
          objetos reales (no solo ids) al recomendar.
    """

    def __init__(self):
        self.conexiones = {}
        self.productos = {}

    def _registrar_producto(self, producto):
        id_producto = producto.obtener_id()
        self.productos[id_producto] = producto
        if id_producto not in self.conexiones:
            self.conexiones[id_producto] = {}

    def registrar_compra_conjunta(self, producto_a, producto_b):
        """Aumenta en 1 el peso de la conexión entre dos productos
        que aparecieron en el mismo pedido. La relación es bidireccional."""
        self._registrar_producto(producto_a)
        self._registrar_producto(producto_b)

        id_a, id_b = producto_a.obtener_id(), producto_b.obtener_id()
        self.conexiones[id_a][id_b] = self.conexiones[id_a].get(id_b, 0) + 1
        self.conexiones[id_b][id_a] = self.conexiones[id_b].get(id_a, 0) + 1

    def registrar_pedido(self, productos_del_pedido):
        """Conveniencia: dado un pedido con varios productos, registra
        la co-compra entre cada par posible."""
        for i in range(len(productos_del_pedido)):
            for j in range(i + 1, len(productos_del_pedido)):
                self.registrar_compra_conjunta(
                    productos_del_pedido[i], productos_del_pedido[j]
                )

    def recomendar(self, producto, top_n=3):
        """Devuelve hasta top_n tuplas (Producto, peso), ordenadas de
        mayor a menor afinidad de co-compra con el producto dado."""
        id_producto = producto.obtener_id()
        if id_producto not in self.conexiones:
            return []

        ordenadas = sorted(
            self.conexiones[id_producto].items(),
            key=lambda item: item[1],
            reverse=True,
        )
        return [
            (self.productos[id_conectado], peso)
            for id_conectado, peso in ordenadas[:top_n]
        ]

    def pasos_entre(self, producto_a, producto_b):
        """BFS: distancia mínima (en saltos de co-compra) entre dos
        productos. Devuelve -1 si no existe ningún camino entre ellos."""
        id_a, id_b = producto_a.obtener_id(), producto_b.obtener_id()
        if id_a not in self.conexiones or id_b not in self.conexiones:
            return -1

        visitados = {id_a}
        cola = deque([(id_a, 0)])

        while cola:
            actual, distancia = cola.popleft()
            if actual == id_b:
                return distancia
            for vecino in self.conexiones[actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append((vecino, distancia + 1))

        return -1