"""Infinitos de distinto tamaño: lo que se puede mostrar con código. Solo biblioteca estándar.
Uso: python3 infinito.py
El programa revisa trozos finitos; que valga para TODA lista lo da el razonamiento, no el programa."""
import random
from math import gcd


def pares(n):
    """El natural n emparejado con el par 2n."""
    return 2 * n


def enteros(n):
    """1, 2, 3, 4, 5… → 0, 1, −1, 2, −2…"""
    return n // 2 if n % 2 == 0 else -(n // 2)


def fracciones(cuantas):
    """Fracciones positivas sin repetir, por diagonales: primero las que suman 2, luego 3, 4…"""
    out, s = [], 2
    while len(out) < cuantas:
        out += [(a, s - a) for a in range(1, s) if gcd(a, s - a) == 1]
        s += 1
    return out[:cuantas]


def diagonal(lista):
    """Un número que difiere del n-ésimo en su n-ésima cifra. Solo usa 5 y 6, así evita empates tipo 0,4999… = 0,5."""
    return "".join("6" if num[i] == "5" else "5" for i, num in enumerate(lista))


# la tabla que sale en el video: seis "primeros puestos" de una lista cualquiera
TABLA = ["141592", "718281", "414213", "500000", "333333", "250505"]

if __name__ == "__main__":
    print("Pares:", [(n, pares(n)) for n in range(1, 6)])
    print("Enteros:", [enteros(n) for n in range(1, 10)])
    f = fracciones(100_000)
    print("Fracciones:", ["%d/%d" % x for x in f[:10]], "| sin repetidas:", len(set(f)) == len(f))
    print("3/7 ocupa el puesto", f.index((3, 7)) + 1)
    d = diagonal(TABLA)
    print("Tabla:", TABLA, "\nNúmero construido: 0," + d, "| está en la tabla:", d in TABLA)
    r = random.Random(2027)
    for _ in range(1000):
        lista = ["".join(r.choice("0123456789") for _ in range(50)) for _ in range(50)]
        assert diagonal(lista) not in lista
    print("1.000 listas al azar de 50 números: el construido no estuvo en ninguna")
