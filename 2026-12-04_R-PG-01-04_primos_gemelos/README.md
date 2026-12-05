# R–PG–01–04 | From modular reflection to twin-prime recurrence

**Endless Monkey Project / Relational Geometry Program** — 4 December 2026  
**Integrated bilingual repository bundle / Paquete integrado bilingüe**

## English

How does the resolution of an arithmetic grid emerge from its own relations? This bundle brings together the exact inheritance of prime references, modular reflection, minimal phase resolution, circular gap recurrence, local transfer, Chen–Liouville signatures and the comparison of first recurrence with finite closure. The integrated English manuscript contains the definitions, proofs, finite results and quantitative research objectives of the three Spanish releases. It is a unified edition rather than a line-by-line translation of every archived historical document.

**Start here:** [English integrated paper (PDF)](english/R_PG_01_04_EN.pdf). Its editable LaTeX source is beside it.

| Folder | Contents |
|---|---|
| `01-03_v2.1/` | Spanish integrated paper, original transfer and Chen laboratories, CSV/JSON, LaTeX, source code, README and citations |
| `04_v1.0/` | Spanish minimal granularity and recurrence paper, complete-cycle and phase-specific return experiments, earlier notes and reference data |
| `04_cierre_v1.1/` | Spanish quadratic-closure supplement, first-return proof, Python verifier, exact fractions and output |
| `english/` | Unified English academic paper and LaTeX source |
| `historico/` | Earlier packages and notes preserved for provenance |
| `RELEASE.md`, `CITATION.cff`, `SHA256SUMS.txt` | Bilingual publication text, citation metadata and complete-bundle integrity manifest |

### Established results

- Every compatible class has exactly r−2 compatible lifts on introducing a new prime r≥5, with reflection preserved.
- The fundamental period determines a minimal uniform common phase grid. Circular gaps evolve by concatenation and fusion, and give the exact distribution of forward returns.
- The quadratic determination boundary turns local compatible candidates into actual twin primes. The normalized transfer identity and Chen–Liouville signature recover the same count.
- The first positive return R(p) satisfies R(p)/M(p)≤3/p. Twin-prime infinitude is equivalent to liminf R(p)/K(p)=0, with K(p)=(q²−1)/6 for the successor prime q. A finite closure requires R(p)≥K(p) eventually.

### Finite certificates and scope

The archived experiments cover 1,999 consecutive prime-square windows, 1,997,001 incorporation transitions and 1,175,180 twin pairs among 6,049,567 Chen-type centers. The phase-specific laboratory additionally reproduces eight complete cycles through p=23. The first positive return laboratory contains 1,999 stages and recovers 302 distinct twin pairs; repeated returns can certify multiple stages. These are the recorded finite results of the underlying releases. The global transfer, positive-proportion and recurrence-rate estimates are the research objectives. The twin-prime conjecture remains open in this development. The original literature review and comparison with the complete Endomía Max archive remain pending.

### Reproduce the experiments

Prerequisites: Python 3.10+ (standard library), a C++17 compiler (e.g. g++); optionally a TeX distribution with Latin Modern, AMS, booktabs and English/Spanish Babel. NumPy is only needed for the original historical Chen script. Run the commands from the root of this bundle. Keep Python and C++ assertions enabled. The large experiments can require substantial compute time; use the archived CSV/JSON for immediate inspection.

```sh
# Check integrity before regenerating any output.
sha256sum -c SHA256SUMS.txt

# R–PG–02 and R–PG–03: transfer, exact factorization, comparisons
cd 01-03_v2.1
python3 src/R_PG_02_verificar.py --windows 1999 --out regenerado
cmp regenerado/R_PG_02_ventanas.csv datos/R_PG_02_ventanas.csv
cmp regenerado/R_PG_02_resultados.json datos/R_PG_02_resultados.json
g++ -std=c++17 -O3 src/verificar_chen.cpp -o verificar_chen
./verificar_chen 1999 regenerado/R_PG_03_chen_exacto.csv
cmp regenerado/R_PG_03_chen_exacto.csv datos/R_PG_03_chen_exacto.csv
python3 src/resumir.py
cd ..

# R–PG–04: complete cycles and quadratic-phase returns
cd 04_v1.0
g++ -std=c++17 -O3 src/verificar.cpp -o verificar
./verificar
python3 src/comparar.py
cd ..

# R–PG–04: first positive return and closure threshold
cd 04_cierre_v1.1
python3 verificar_cierre.py
cd ..

# English manuscript (two passes for cross-references)
cd english
pdflatex -interaction=nonstopmode -halt-on-error R_PG_01_04_EN.tex
pdflatex -interaction=nonstopmode -halt-on-error R_PG_01_04_EN.tex
cd ..
```

Use Git Bash or a compatible shell on Windows, or adapt executable names (`.exe`) and `cmp` (`fc /b`). On macOS, `shasum -a 256 -c SHA256SUMS.txt` can replace `sha256sum`. Each preserved release has its own more detailed README and local manifest. Regeneration may change file bytes; check integrity first. No license or DOI is newly assigned by this bundle. Apply the existing repository's license policy.

## Español

La organización del paquete sigue las cuatro ramas del programa. La grilla se define por el período mínimo de sus referencias, se refina al incorporar un primo y conserva la estructura anterior por proyección modular. La distribución de retornos se obtiene exactamente de la palabra circular de distancias. La transferencia a ventanas cuadráticas y la firma de Chen–Liouville recuperan el mismo contador de primos gemelos. La comparación con el cierre definitivo aporta una dicotomía exacta para el primer retorno positivo.

**Manuscritos principales en español:**

- [R–PG–01/02/03 v2.1 — De la reflexión modular a la identidad prima gemela](01-03_v2.1/manuscrito/R_PG_integrado.pdf).
- [R–PG–04 v1.0 — Granularidad y autorreferencia en el espacio de recurrencia](04_v1.0/manuscrito/R_PG_04.pdf).
- [R–PG–04 v1.1 — Autorreferencia y exclusión del cierre cuadrático](04_cierre_v1.1/nota.pdf).
- [Edición integrada en inglés](english/R_PG_01_04_EN.pdf).

El material conserva los verificadores, datos y fuentes originales. Las comprobaciones archivadas comprenden 1.999 ventanas, 1.997.001 transiciones, 1.175.180 pares gemelos y 6.049.567 centros de tipo Chen. La nueva rama estudia ocho ciclos completos y la recurrencia de fase. El complemento de cierre certifica 1.999 primeros retornos y 302 pares distintos. Se distingue el retorno desde el origen de la distancia al primer compatible dentro de cada ventana cuadrática.

Los resultados demostrados establecen las leyes de herencia, recuperación y recurrencia, y los criterios suficientes o equivalentes que articulan las rutas de investigación. Las estimaciones globales que permitirían cerrar la conjetura permanecen abiertas. Los máximos de las muestras finitas se conservan como certificados experimentales, no como cotas universales.

**Reproducción:** los comandos de la sección inglesa se aplican sin cambios. Cada subcarpeta conserva instrucciones detalladas y el manifiesto de la entrega original. El manifiesto general permite verificar todos los archivos incluidos antes de ejecutar los experimentos.

**Publicación:** consultar `RELEASE.md`. La ruta, etiqueta y mensaje de commit son sugerencias; no se ha modificado el repositorio remoto. No se ha asignado un DOI nuevo ni cambiado la licencia. La edición inglesa integra los resultados principales de las tres entregas españolas; los documentos históricos se conservan en su idioma original.
