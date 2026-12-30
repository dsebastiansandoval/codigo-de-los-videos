# El número que falta: código de los videos

Los cálculos de cada video, para que los repitas y cambies los números.
Canal: https://www.youtube.com/@ElNumeroQueFalta

| Archivo | Qué calcula |
|---|---|
| `infinito.py` | La receta que fabrica el número que le falta a una lista. Video: https://www.youtube.com/watch?v=BKxPpbLPU5A |
| `juego_favorable.py` | Un juego que sube en promedio y en el que casi todos pierden |
| `alerta_fraude.py` | Por qué una alerta que acierta el 99 % puede equivocarse 9 de cada 10 veces que avisa |
| `menos.py` | Qué se rompe si menos por menos da menos: 8 × 7 pasa a valer 44 |

## Cómo usarlo

Necesitas Python 3. No hay que instalar nada más. Descarga el archivo y ejecútalo desde su carpeta:

```
python3 juego_favorable.py
```

Si no tienes Python, pega el contenido en un cuaderno de Google Colab y ejecútalo ahí.

Las simulaciones usan una semilla fija, así que siempre dan el mismo resultado. Los números que puedes cambiar están al principio de `juego_favorable.py` y `alerta_fraude.py`, en `TABLA` dentro de `infinito.py` y en `RANGO` dentro de `menos.py`.

## Prueba esto

- **El juego:** cambia `BAJA` de `0.6` a `0.65`. Ahora la cruz quita 35 % en vez de 40 %. ¿Te salva?
- **La alerta:** cambia `FRAUDES` de `100` a `1_000` y mira cuánto vale un aviso.
- **El infinito:** pon tus propios números en `TABLA`: seis números, con seis cifras cada uno.
- **Menos por menos:** cambia `RANGO` a `range(-5, 6)`. ¿Qué parte de las cuentas falla ahora?

## Límites

- El juego de `juego_favorable.py` no lo inventamos nosotros. El crédito va en la descripción de su video.
- El banco de `alerta_fraude.py` es inventado. Sirve para entender la idea, no describe a ninguna empresa.
- `juego_favorable.py` es un ejemplo de matemáticas, no un consejo financiero.
- `infinito.py` solo revisa listas finitas. Que valga para toda lista lo demuestra el razonamiento del video, no el programa.
- `menos.py` solo prueba los enteros de −10 a 10. El argumento del cero, en el video, explica por qué vale para todos.

¿Encontraste un error? Dilo en los comentarios del video.
