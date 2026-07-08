import random

from producto import Producto
from recomendaciones import GrafoRecomendaciones

# --- Catálogo de ejemplo ---
laptop = Producto(1, "Laptop", 20, 3200000)
mouse = Producto(2, "Mouse", 50, 45000)
mochila = Producto(3, "Mochila para laptop", 15, 90000)
camara = Producto(4, "Cámara réflex", 8, 2100000)
tripode = Producto(5, "Trípode", 12, 60000)
memoria_sd = Producto(6, "Memoria SD 128GB", 30, 55000)
libro = Producto(7, "Libro de fotografía", 10, 70000)
lampara = Producto(8, "Lámpara de lectura", 10, 40000)

# --- Simulación de 50 pedidos con patrones realistas ---
posibles_pedidos = [
    [laptop, mouse],
    [laptop, mouse, mochila],
    [laptop, mochila],
    [camara, tripode],
    [camara, tripode, memoria_sd],
    [camara, memoria_sd],
    [libro, lampara],
]

grafo = GrafoRecomendaciones()
for _ in range(50):
    pedido = random.choice(posibles_pedidos)
    grafo.registrar_pedido(pedido)

# --- Recomendaciones ---
print("Recomendaciones para 'Laptop':")
for producto, peso in grafo.recomendar(laptop):
    print(f"  - {producto.obtener_nombre()} (comprados juntos {peso} veces)")

print("\nRecomendaciones para 'Cámara réflex':")
for producto, peso in grafo.recomendar(camara):
    print(f"  - {producto.obtener_nombre()} (comprados juntos {peso} veces)")

# --- Distancia entre productos (BFS) ---
print("\nPasos entre 'Laptop' y 'Mouse':", grafo.pasos_entre(laptop, mouse))
print("Pasos entre 'Mouse' y 'Trípode':", grafo.pasos_entre(mouse, tripode))
print("Pasos entre 'Laptop' y 'Libro':", grafo.pasos_entre(laptop, libro))