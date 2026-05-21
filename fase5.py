
# Problema 3 - Auditoría de Inventario

# Matriz de inventario
inventario = [
    [101, "Arroz", 20, 30],
    [102, "Azúcar", 50, 40],
    [103, "Aceite", 10, 25],
    [104, "Sal", 15, 15],
    [105, "Café", 5, 20]
]

# Función
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

print("LISTA DE PEDIDOS")

# Recorrido
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    if cantidad_pedir > 0:
        print("Artículo:", nombre, "| Cantidad a pedir:", cantidad_pedir)
    else:
        print("Artículo:", nombre, "| Stock suficiente")
