# Cuando un sistema falla, ¿a quién protege?

Pieza DATA4QUALITY 2026 (UTN FRRe) sobre la caída de la red de Optus en Australia el 8 de noviembre de 2023.

Sitio: https://presentacion-data4quality-2026.vercel.app/

## Uso

- **Modo charla:** abrir el sitio, `F` para pantalla completa, `→` / `←` (o un control remoto de presentaciones) para avanzar y volver. `P` oculta los controles. `L` activa el modo liviano (sin brillos) si la computadora es lenta.
- **Modo exploración:** el mismo sitio, con los botones de abajo o deslizando en el celular. El deslizador del día y el interruptor de los dos informes se pueden usar libremente.
- **Sin internet:** `index.html` es un único archivo autocontenido; se abre con doble clic en cualquier navegador.

## Datos

`datos.csv` lista cada cifra usada con su unidad, fecha, fuente, enlace y tipo (primaria, secundaria o cálculo propio).

## Desarrollo

`index.html` se genera con `python3 src/build.py` a partir de `src/index.src.html` (GSAP, fuentes Inter, mapa de Australia de 1.020 puntos y QR quedan incrustados para que funcione sin internet).
