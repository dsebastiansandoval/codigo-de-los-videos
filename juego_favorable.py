"""Juego: cara +50 %, cruz -40 %, apostando siempre todo. Solo biblioteca estándar.
Uso: python3 juego_favorable.py   (semilla fija: siempre da lo mismo)"""
import random
from math import comb, log, sqrt
from statistics import median

# SUBE y BAJA son factores: +50 % es 1.5 y -40 % es 0.6 (para -35 % escribe 0.65)
SUBE, BAJA, INICIO, RONDAS, PERSONAS, SEMILLA = 1.5, 0.6, 100, 100, 10_000, 2027


def final(caras, n, f=1.0):
    """Dinero final apostando la fracción f en cada ronda."""
    return INICIO * (1 + f * (SUBE - 1)) ** caras * (1 - f * (1 - BAJA)) ** (n - caras)


def exacto(n, f=1.0):
    p = [comb(n, k) / 2**n for k in range(n + 1)]
    v = [final(k, n, f) for k in range(n + 1)]
    return {"media": sum(a * b for a, b in zip(p, v)), "tipico": final(n // 2, n, f) if n % 2 == 0 else None,
            "gana": sum(a for a, b in zip(p, v) if b > INICIO), "menos_de_1": sum(a for a, b in zip(p, v) if b < 1),
            "caras_para_ganar": next(k for k in range(n + 1) if v[k] > INICIO)}


def simular(f=1.0, semilla=SEMILLA):
    r = random.Random(semilla)
    return sorted(final(sum(r.random() < .5 for _ in range(RONDAS)), RONDAS, f) for _ in range(PERSONAS))


if __name__ == "__main__":
    print("Media por ronda:", (SUBE + BAJA) / 2, "| una cara y una cruz:", SUBE * BAJA, "| por ronda típica:", round(sqrt(SUBE * BAJA), 4))
    for n in (2, 10, 100):
        print(f"{n} rondas, todo:", exacto(n))
    s = simular()
    t = sum(s)
    print("Simulación:", {"mediana": median(s), "media": t / PERSONAS, "ganan": sum(x > INICIO for x in s), "menos_de_1": sum(x < 1 for x in s),
                          "max": s[-1], "parte_del_mas_rico": s[-1] / t, "parte_10_mas_ricos": sum(s[-10:]) / t})
    print("Otras semillas (ganan, media):", [(sum(x > INICIO for x in q), round(sum(q) / PERSONAS)) for q in (simular(semilla=k) for k in range(1, 6))])
    # Fracción que maximiza el crecimiento típico, con las reglas definidas arriba
    g = lambda f: .5 * log(1 + f * (SUBE - 1)) + .5 * log(1 - f * (1 - BAJA))
    m = max(range(0, 1001), key=lambda i: g(i / 1000)) / 1000
    print("Mejor fracción:", m)
    print("100 rondas con 1/4:", exacto(100, .25)); s = simular(.25)
    print("Simulación con 1/4:", {"mediana": median(s), "ganan": sum(x > INICIO for x in s)})
    print("Fracción donde el resultado típico deja de crecer:", next((i / 1000 for i in range(1, 1001) if g(i / 1000) <= 1e-12), "ninguna: crece incluso apostando todo"))
