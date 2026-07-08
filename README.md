# Motor de recomendaciones por co-compra

Sistema de recomendación de productos tipo *"comprados juntos frecuentemente"*
/ *"también te puede interesar"*, construido en Python puro (sin librerías
externas de machine learning) usando un **grafo ponderado** sobre el
historial real de pedidos.

Es el tipo de módulo que hoy en día potencia las recomendaciones de
plataformas como Amazon o MercadoLibre a nivel conceptual: no predice nada
mágicamente, aprende de patrones de compra reales y responde con datos.

## ¿Qué hace?

- **Aprende de pedidos reales**: cada vez que dos productos aparecen en el
  mismo pedido, refuerza la conexión entre ellos.
- **Recomienda por afinidad**: dado un producto, devuelve los productos más
  frecuentemente comprados junto a él, ordenados por fuerza de relación.
- **Mide distancia entre productos**: responde "¿qué tan relacionados están
  el producto A y el producto Z?" en número de saltos de co-compra, usando
  BFS (Breadth-First Search).

## Ejemplo de uso

```python
from producto import Producto
from recomendaciones import GrafoRecomendaciones

laptop = Producto(1, "Laptop", 20, 3200000)
mouse = Producto(2, "Mouse", 50, 45000)
mochila = Producto(3, "Mochila para laptop", 15, 90000)

grafo = GrafoRecomendaciones()
grafo.registrar_pedido([laptop, mouse, mochila])  # un pedido con 3 productos

for producto, peso in grafo.recomendar(laptop):
    print(producto.obtener_nombre(), "->", peso)
```

## Salida real del demo (`demo.py`, 50 pedidos simulados)

```
Recomendaciones para 'Laptop':
  - Mouse (comprados juntos 17 veces)
  - Mochila para laptop (comprados juntos 13 veces)

Recomendaciones para 'Cámara réflex':
  - Trípode (comprados juntos 15 veces)
  - Memoria SD 128GB (comprados juntos 14 veces)

Pasos entre 'Laptop' y 'Mouse': 1
Pasos entre 'Mouse' y 'Trípode': -1
Pasos entre 'Laptop' y 'Libro': -1
```

`-1` significa que no existe ningún camino de co-compra entre esos productos
— en este catálogo de ejemplo, "Mouse" pertenece al grupo de electrónica de
oficina y "Trípode" al de fotografía; nunca se compraron juntos, ni siquiera
indirectamente.

## Diseño técnico

| Componente | Estructura | Por qué |
|---|---|---|
| `producto.py` | Encapsulamiento (POO) | Estado protegido, acceso solo por métodos validados |
| `self.conexiones` | Grafo ponderado (dict de dicts) | Modela relaciones muchos-a-muchos sin jerarquía |
| Indexado por `id` de producto | Hash table | Acceso O(1) sin importar el tamaño del catálogo |
| `recomendar()` | Ordenamiento por peso | Prioriza la relación más fuerte, no solo la más reciente |
| `pasos_entre()` | BFS con cola (FIFO) | Garantiza encontrar el camino *más corto* real, no solo *un* camino |

## Cómo correr el demo

```bash
python3 demo.py
```

## Posibles extensiones

- Persistencia en base de datos (SQLite/PostgreSQL) en vez de memoria.
- Ponderar por recencia (compras recientes pesan más que compras antiguas).
- Exponerlo como endpoint de API (Flask/FastAPI) para integrarlo a una tienda existente.
- Filtrar recomendaciones por stock disponible (`producto.obtener_stock()`).
