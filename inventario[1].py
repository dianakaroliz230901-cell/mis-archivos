"""
Fundamentos de Programación (213022) - Fase 5: Evaluación Final POA
Problema 3: reabastecimiento de inventario.
Autor: Diana Carolina Rivera Cardenas
"""

# Cada fila: [código, nombre, stock actual, stock mínimo requerido]
INVENTARIO = [
    ["A001", "Cable UTP (metros)", 120, 300],
    ["A002", "Conector RJ45", 500, 200],
    ["A003", "Router inalámbrico", 4, 10],
    ["A004", "Switch de 8 puertos", 6, 6],
    ["A005", "Patch cord", 15, 40],
    ["A006", "Fuente de poder", 12, 8],
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades que se deben pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reporte(inventario):
    """Muestra cada artículo con la cantidad que se debe solicitar."""
    por_reabastecer = 0

    print("REPORTE DE REABASTECIMIENTO")
    print("-" * 62)
    print(f"{'Código':<8}{'Artículo':<24}{'Actual':>8}{'Mínimo':>8}{'Pedir':>8}")
    print("-" * 62)

    for articulo in inventario:
        codigo, nombre, actual, minimo = articulo
        cantidad = calcular_cantidad_pedir(actual, minimo)
        if cantidad > 0:
            por_reabastecer += 1
        print(f"{codigo:<8}{nombre:<24}{actual:>8}{minimo:>8}{cantidad:>8}")

    print("-" * 62)
    print(f"Artículos que necesitan reabastecimiento: {por_reabastecer}")


def main():
    mostrar_reporte(INVENTARIO)


if __name__ == "__main__":
    main()
