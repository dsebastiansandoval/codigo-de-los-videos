"""¿Y si menos por menos diera menos? Solo biblioteca estándar.
Uso: python3 menos.py
El programa revisa los enteros de -10 a 10; que valga para todos lo da el razonamiento, no el programa."""
RANGO = range(-10, 11)


def por(a, b, k=1):
    """Multiplica como siempre, salvo negativo por negativo: ahí da k veces el producto sin signos.
    k = 1 es la regla de siempre; k = -1 es «menos por menos da menos»."""
    return k * abs(a) * abs(b) if a < 0 and b < 0 else a * b


def hoja(filas, columnas, k=1):
    """8 x 7 calculado como (10 - 2) x (10 - 3): las cuatro cuentas y su suma."""
    f, c = filas - 10, columnas - 10
    partes = [por(10, 10, k), por(10, c, k), por(f, 10, k), por(f, c, k)]
    return partes, sum(partes)


def fallos(k):
    """Cuántas veces a x (b + c) no coincide con a x b + a x c."""
    return sum(por(a, b + c, k) != por(a, b, k) + por(a, c, k) for a in RANGO for b in RANGO for c in RANGO)


if __name__ == "__main__":
    print("Contados uno por uno:", sum(1 for _ in range(8) for _ in range(7)))
    for nombre, k in (("más", 1), ("cero", 0), ("menos", -1)):
        print(f"Si menos por menos da {nombre}: 8 x 7 =", *hoja(8, 7, k))
    quedan = {(f, c) for f in range(10) for c in range(10)} - {(f, c) for f in range(10) for c in range(10) if f >= 8 or c >= 7}
    esquina = [(f, c) for f in range(8, 10) for c in range(7, 10)]
    print("Hoja recortada:", len(quedan), "| esquina contada dos veces:", len(esquina))
    total = len(RANGO) ** 3
    print(f"Repartos probados: {total}. Con la regla falsa fallan {fallos(-1)} ({fallos(-1) / total:.1%})")
    print("Resultados de (-1) x (-1) que nunca fallan, de -10 a 10:", [k for k in RANGO if fallos(k) == 0])
    print("Sumar no es multiplicar: -2 + -3 =", -2 + -3, "| perdonar 3 deudas de $2: el saldo cambia en", -3 * -2)
