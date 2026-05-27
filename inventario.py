inventario = [
    [101, "Teclado", 8, 10],
    [102, "Mouse", 15, 12],
    [103, "Monitor", 3, 8],
    [104, "Audifonos", 5, 5],
    [105, "Camara", 2, 6]
]


def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    return 0


print("===================================")
print("AUDITORIA DE INVENTARIO")
print("LISTA DE PEDIDOS")
print("===================================")


for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print(
        "Codigo:", codigo,
        "| Articulo:", nombre,
        "| Solicitar:", cantidad
    )