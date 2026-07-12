#--------------------------------------------------------
#FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
#Problema 3 - Control de inventario
#--------------------------------------------------------

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
    
#Matriz del inventario
inventario = [
    ["A101", "Teclado", 8, 15],
    ["A102", "Mouse", 20,15],
    ["A103", "Monitor", 3,8],
    ["A104", "Impresora", 6,6],
    ["A105", "Disco SSD", 2,10]
    ]

print("================================")
print("    INFORME DE REBASTECIMIENTO")
print("================================")

for articulo in inventario:
    
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print("====================================================")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("stock Actual:", stock_actual)
    print("stock Mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    
    print("=====================================================")
    print("Fin del infrome.")
    