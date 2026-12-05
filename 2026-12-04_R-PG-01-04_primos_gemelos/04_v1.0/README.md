# R–PG–04 · Granularidad y autorreferencia en el espacio de recurrencia

**Endless Monkey Project / Relational Geometry Program** · v1.0 · 4 de diciembre de 2026

Continuación autónoma de R–PG–01/02/03 v2.1. La unidad normalizada, el refinamiento de la grilla y la recurrencia de posiciones compatibles se conectan mediante un período fundamental mínimo. El manuscrito demuestra la ley de herencia, la fusión de distancias, la distribución exacta de retornos y el criterio de existencia local en la fase cuadrática. La síntesis recupera el contador de gemelos mediante transferencia, firma Chen–Liouville y retorno en fase. Se invita a la revisión matemática independiente.

## Contenido

- `manuscrito/R_PG_04.pdf` y `R_PG_04.tex`: paper y fuente LaTeX.
- `src/verificar.cpp`: construcción de ciclos completos y criba modular segmentada en 1.999 ventanas.
- `src/comparar.py`: comparación de las dos series previas, comprobación de la distribución de retornos por enumeración directa en cinco ciclos y resumen exacto.
- `datos/ciclos.csv`, `datos/retornos.csv`, `datos/resumen.json`: certificados generados.
- `antecedentes/`: nota v0.1, verificador original, paper v2.1 y series de R–PG–02/03.
- `RELEASE.md`, `CITATION.cff`, `SHA256SUMS.txt`: publicación, citación e integridad.

## Reproducción

Desde la raíz de esta carpeta, con C++17 y Python 3 (biblioteca estándar):

```sh
g++ -O3 -std=c++17 src/verificar.cpp -o verificar
./verificar
python3 src/comparar.py
```

En Windows con MinGW, usar `g++ -O3 -std=c++17 src/verificar.cpp -o verificar.exe` y `./verificar.exe` o `.\verificar.exe` en PowerShell. No compilar con `-DNDEBUG`, porque el código usa `assert`. Para regenerar el PDF: entrar en `manuscrito/` y ejecutar dos veces `pdflatex R_PG_04.tex` con una distribución TeX estándar. Verificar integridad antes de regenerar: `sha256sum -c SHA256SUMS.txt` (Linux o Git Bash).

### Convenciones de datos

`ciclos.csv`: p, período M en la coordenada t, número de clases, máximo salto circular G, suma de saltos, comprobación de reflexión. La grilla de centros m=6t tiene período 6M.

`retornos.csv`: p,q, límites enteros a,b, amplitud H, distancia al primer compatible desde a, distancia desde el último compatible hasta b, conteo de gemelos, máximo salto entre compatibles consecutivos dentro de la ventana (0 si menos de dos). Un retorno -1 significa que no hubo compatible dentro de la ventana; no estima el retorno fuera de ella. Todos los retornos de la muestra son no negativos.

### Resultado certificado

8 ciclos completos hasta p=23; 1.999 ventanas hasta q=17.393; 50.417.408 centros examinados; 1.175.180 pares gemelos; coincidencia de todos los conteos con ambas series históricas; 26 identidades de distribución verificadas en los cinco primeros ciclos. Mayor retorno absoluto 401 en p=8699. Mayor fracción de retorno 1/3 en p=19, obtenida por comparación racional exacta. La razón computada es un resultado de la muestra finita.

El objetivo abierto es controlar el retorno en fase cuadrática en infinitas ventanas. El cotejo integral de Endomía Max, O58, el pasaje histórico de la superficie blanca y la originalidad bibliográfica requieren revisión adicional. Los trabajos de Ziller y Morack (2017) sobre Jacobsthal para pares se citan como antecedentes pertinentes. El repositorio remoto no ha sido modificado; aplicar su política de licencia al incorporar el paquete.
