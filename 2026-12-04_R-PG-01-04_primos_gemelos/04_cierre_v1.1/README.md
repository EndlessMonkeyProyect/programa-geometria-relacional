# R–PG–04 v1.1 — Autorreferencia y exclusión del cierre cuadrático

**Endless Monkey Project / Relational Geometry Program** · 4 de diciembre de 2026

Complemento de R–PG–04 v0.1 y R–PG–01/02/03 v2.1. El primer retorno positivo R(p) de la grilla permite comparar la recurrencia con el cierre definitivo. La infinitud de los primos gemelos equivale a que R(p)/K(p) tenga límite inferior cero, donde K(p)=(q²−1)/6 y q es el primo sucesor de p. La finitud exige R(p)≥K(p) eventualmente. Se demuestra además el retorno normalizado R(p)/M(p)≤3/p; el control relativo al horizonte cuadrático permanece como objetivo abierto.

## Archivos y reproducción

- `nota.pdf`: manuscrito académico.
- `nota.tex`: fuente LaTeX (compilar con `pdflatex nota.tex`, dos veces).
- `verificar_cierre.py`: certificado finito (Python 3.10+, sin dependencias externas).
- `retornos_cierre.csv`: resultados por etapa; `rho_fraccion` es una razón exacta.
- `resultado.txt`: resumen de ejecución.

Ejecutar `python3 verificar_cierre.py`. Se verifican 1.999 etapas y 302 pares distintos. Los certificados son finitos; la cota asintótica es el objetivo de investigación.

Ruta sugerida: `2026-12-04_R-PG-01-02-03_primos_gemelos/R-PG-04/cierre-cuadratico-v1.1/`. Conservar las versiones anteriores. No se ha modificado el repositorio remoto.

Suggested commit: `Formalize twin-prime finite-closure dichotomy and exact first-return certificates`
