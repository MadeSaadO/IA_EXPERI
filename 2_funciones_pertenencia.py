def triangular(x, a, b, c):
    """
    Funcion de pertenencia triangular.
    a: inicio de la base (grado 0)
    b: punto maximo (grado 1)
    c: fin de la base (grado 0)
    """
    if x <= a or x >= c:
        return 0
    elif a < x < b:
        return (x - a) / (b - a)
    elif b <= x < c:
        return (c - x) / (c - b)
    else:
        return 0

# Ejemplo: temperatura calida en [15, 25, 35]
temperatura = 25
grado = triangular(temperatura, 15, 25, 35)
print(f"Grado de pertenencia de {temperatura}C a 'calida': {grado:.2f}")
