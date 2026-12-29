"""Una alerta que acierta el 99 % y fraudes muy raros. Solo biblioteca estándar.
Uso: python3 alerta_fraude.py   (semilla fija: siempre da lo mismo)"""
import random
from fractions import Fraction as F
from statistics import mean

# Cambia estos números (FRAUDES mayor que 0 y COMPRAS mucho mayor que FRAUDES). DETECTA: parte de los fraudes con los que avisa. CALLA: parte de las compras normales que deja pasar.
COMPRAS, FRAUDES, DETECTA, CALLA, SEMILLA, DIAS = 100_000, 100, F(99, 100), F(99, 100), 2027, 300


def exacto(fraudes=FRAUDES, detecta=DETECTA, calla=CALLA, lecturas=1):
    """Valores esperados. Con varias lecturas cuentan solo las que reciben aviso en todas, con errores independientes."""
    bien, mal = fraudes * detecta**lecturas, (COMPRAS - fraudes) * (1 - calla) ** lecturas
    return {"aviso_fraude": float(bien), "aviso_normal": float(mal), "fraude_si_avisa": float(bien / (bien + mal))}


def dia(r):
    """Un dia: devuelve avisos correctos, avisos errados y ambos tras una segunda lectura."""
    a, c = float(DETECTA), float(CALLA)
    b1 = sum(r.random() < a for _ in range(FRAUDES)); m1 = sum(r.random() >= c for _ in range(COMPRAS - FRAUDES))
    return b1, m1, sum(r.random() < a for _ in range(b1)), sum(r.random() >= c for _ in range(m1))


if __name__ == "__main__":
    print("Una lectura:", exacto())
    print("Fraude si NO avisa:", f"1 de {round(float(((COMPRAS - FRAUDES) * CALLA + FRAUDES * (1 - DETECTA)) / (FRAUDES * (1 - DETECTA))))}" if DETECTA < 1 else "ninguna")
    print("Sistema apagado, aciertos:", float(1 - F(FRAUDES, COMPRAS)), "| sistema encendido:", float((FRAUDES * DETECTA + (COMPRAS - FRAUDES) * CALLA) / COMPRAS))
    print("Dos lecturas independientes:", exacto(lecturas=2))
    for f in (10, 100, 1_000, 10_000):
        print(f"{f} fraudes de {COMPRAS}:", exacto(f))
    print("Mismos avisos errados repetidos, fraudes revisados aparte:", round(float(FRAUDES * DETECTA**2 / (FRAUDES * DETECTA**2 + (COMPRAS - FRAUDES) * (1 - CALLA))), 4))
    print("Para 50 % con 100 fraudes y la misma tasa en ambos sentidos, acierto necesario:", 1 - F(FRAUDES, COMPRAS))
    r = random.Random(SEMILLA); v = [dia(r) for _ in range(DIAS)]
    print("Primer día simulado:", v[0], "fraudes entre avisos:", round(v[0][0] / sum(v[0][:2]), 4))
    p = [a / (a + b) for a, b, _, _ in v]
    print(f"{DIAS} días: media {mean(p):.4f}, mínimo {min(p):.4f}, máximo {max(p):.4f}; avisos errados {min(x[1] for x in v)}-{max(x[1] for x in v)}")
    print("Con segunda lectura, sumando días:", round(sum(x[2] for x in v) / sum(x[2] + x[3] for x in v), 4))
