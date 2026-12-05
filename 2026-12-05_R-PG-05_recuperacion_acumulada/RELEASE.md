# R–PG–05 — Nota de integración provisional

**Endless Monkey Project / Relational Geometry Program**

- **Fecha:** 5 de diciembre de 2026
- **Versión:** 0.1, para revisión matemática independiente

**English:** [RELEASE.en.md](RELEASE.en.md).

Esta entrega incorpora la medición de recuperación relacional por ventana y su cociente acumulado sobre ventanas cuadráticas completas. Los [textos español](README.md) e [inglés](README.en.md) presentan las mismas definiciones, hipótesis y conclusiones.

## Alcance acreditado

- **Identidad exacta:** el cociente acumulado es el promedio de los coeficientes locales ponderado por las poblaciones periódicas esperadas.
- **Teorema incondicional:** el denominador acumulado tiene orden asintótico $8e^{-2\gamma}C_2X/(\log X)^2$, mediante el producto de Mertens y la suma de las longitudes de ventanas completas.
- **Criterio suficiente:** un `limsup` positivo del cociente acumulado a lo largo de cortes completos implica infinitos pares de primos gemelos.
- **Consecuencia condicional:** la forma global cuantitativa de Hardy–Littlewood implica que el cociente acumulado converge a $e^{2\gamma}/4$.
- **Observación finita:** el [verificador](verificacion_R_PG_05.py) recalcula el agregado de 1.999 ventanas archivadas y comprueba por divisibilidad directa una muestra distribuida de ellas.

La regularidad acumulada observada motiva el objetivo abierto de obtener una cota positiva a partir de las relaciones de recurrencia y herencia. Los coeficientes locales conservan su variación por ventana.

Los controles ejecutados se reúnen en el [registro bilingüe de verificación](VERIFICACION_ES_EN.md).

## Reproducción

Desde esta carpeta, con Python 3.10 o posterior y el paquete R–PG–01–04 en la carpeta hermana indicada por los README:

```sh
sha256sum -c SHA256SUMS.txt
python verificacion_R_PG_05.py --spot-check 3
```

El script usa la biblioteca estándar. La opción `--csv RUTA` permite indicar otra ubicación del CSV archivado y `--out resultados_R_PG_05.json` guarda el informe finito. El contenido histórico de R–PG–01–04 conserva sus fechas y bytes originales; este anexo registra la elaboración posterior de R–PG–05.

Endless Monkey Project / Relational Geometry Program
