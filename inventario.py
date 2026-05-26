# FASE 5 - Problema 3
# Control de inventario y reabastecimiento

inventario = [

    [101, "Papas", 5, 10],
    [102, "Gaseosas", 20, 10],
    [103, "Arroz", 7, 15],
    [104, "Aceite", 10, 10],
    [105, "Leche", 3, 8]

]

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


print("LISTA DE PEDIDOS")
print("---------------------")


for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad)
    print("---------------------")