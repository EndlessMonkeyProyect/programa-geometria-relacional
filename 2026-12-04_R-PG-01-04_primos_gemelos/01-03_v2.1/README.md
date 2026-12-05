# R–PG–01/02/03 — De la reflexión modular a la identidad prima gemela

**Endless Monkey Project / Relational Geometry Program**  
**Versión 2.1 — 4 de diciembre de 2026**  
**Enfoque:** reproducción de clases, recuperación local y distinción de identidades simples y compuestas.

## Documento principal

[Paper integrado en PDF](manuscrito/R_PG_integrado.pdf) · [Fuente LaTeX](manuscrito/R_PG_integrado.tex) · [Secciones nuevas sobre Chen](manuscrito/chen.tex).

¿Cómo se reorganiza la estructura de los pares gemelos cuando se incorpora una nueva referencia prima? El trabajo establece una ley exacta de herencia, una identidad de recuperación local y una firma binaria de la clase de Chen. Las tres representaciones coinciden en un mismo contador:

**T = Aₖ = Dₖ(H − Σ εⱼ/Dⱼ) = (C + Q)/2.**

La identidad de síntesis conecta el crecimiento de las clases periódicas, la recuperación en ventanas cuadráticas y la composición de una población aritmética de abundancia acumulada garantizada por Chen. Los certificados reproducibles permiten estudiar esas correspondencias a escalas crecientes.

## Resultados y alcance

| Resultado | Estado |
|---|---|
| Al incorporar un primo r ≥ 5 se conservan r−2 de las r elevaciones de cada clase compatible | Demostrado |
| Reflexión t → −t y detección exacta de gemelos en ventanas cuadráticas | Demostrado |
| Identidad de transferencia Aₖ = Dₖ(H − Σ εⱼ/Dⱼ) | Demostrado |
| E⁺ₖ < H implica Aₖ ≥ 1 | Demostrado; su persistencia en infinitas ventanas está abierta |
| C(X) ≫ X/(log X)² para la clase C10 acumulada | Deducción del teorema cuantitativo de Chen citado por Green–Tao (2006, teorema 6.1); se descuentan los pares excluidos por las fronteras |
| Firma Q = 2T − C y criterio T ≥ δC con δ > 0 | Identidad y suficiencia demostradas; cota global pendiente |
| Proporción 1/(1+2 log 9) | Heurística de correlación, no cota demostrada |

La clase C10 consta de pares simétricos (6t−1,6t+1) con al menos un extremo primo; el otro es primo o semiprimo n=uv (factores con multiplicidad, u≤v, u^10≥n). Cada centro se cuenta una sola vez. El intervalo estricto exige p² < 6t−1 < 6t+1 < q², p y q primos consecutivos. Las referencias p y q son fronteras, no los extremos del par. Los pares mixtos que tocan un cuadrado quedan fuera del laboratorio; el paper controla esa exclusión al usar Chen.

## Certificados reproducidos

Se volvió a ejecutar el verificador entero R–PG–02 y se comprobó igualdad byte a byte con los CSV y JSON anteriores. Se ejecutó una implementación segmentada de factorización en C++17 para R–PG–03, con umbral entero exacto, y se compararon sus 1.999 filas con ambos laboratorios anteriores.

| Magnitud | Valor |
|---|---:|
| Ventanas desde 3² hasta 17393² | 1.999 |
| Transiciones de la criba R–PG–02 | 1.997.001 |
| Ventanas que satisfacen E⁺ₖ < H | 1.999 / 1.999 |
| Máximo finito E⁺ₖ/H | 0,947878493109 (269, 271) |
| Pares gemelos T | 1.175.180 |
| Pares mixtos S | 4.874.387 |
| C10 = T + S | 6.049.567 |
| Firma Q = T − S | −3.699.207 |
| T/C (cociente de totales) | 19,425853 % |
| Mínimo por ventana | 21/158 ≈ 13,291139 % (1151, 1153) |
| Ventanas con T > 0 y C > 0 | 1.999 / 1.999 |

La muestra establece un banco de pruebas exacto para las estimaciones globales. La coincidencia de implementaciones proporciona corroboración algorítmica interna, abierta a auditoría externa.

## Reproducción

Requisitos: Python 3.8+ (biblioteca estándar), compilador C++17 (por ejemplo g++), y, opcionalmente, una distribución LaTeX con español, AMS, Latin Modern y booktabs. NumPy solo es necesario para el código original aportado; no se necesita para los verificadores nuevos. El código original usa una tabla global de menor factor de más de 600 MB; se recomienda la versión segmentada para reproducir la rama Chen con menor memoria. Ejecutar desde la carpeta de este README.

```bash
# 1. Regenerar el certificado R–PG–02 en una carpeta temporal
python3 src/R_PG_02_verificar.py --windows 1999 --out regenerado
# 2. Compararlo con el certificado distribuido
cmp regenerado/R_PG_02_ventanas.csv datos/R_PG_02_ventanas.csv
cmp regenerado/R_PG_02_resultados.json datos/R_PG_02_resultados.json
# 3. Reconstruir exactamente el laboratorio de Chen
g++ -std=c++17 -O3 src/verificar_chen.cpp -o verificar_chen
./verificar_chen 1999 regenerado/R_PG_03_chen_exacto.csv
cmp regenerado/R_PG_03_chen_exacto.csv datos/R_PG_03_chen_exacto.csv
# 4. Comparar las tres series, verificar las identidades y regenerar el resumen
python3 src/resumir.py
# 5. Reconstruir el documento (dos pasadas para referencias cruzadas)
(cd manuscrito && pdflatex -interaction=nonstopmode -halt-on-error R_PG_integrado.tex && pdflatex -interaction=nonstopmode -halt-on-error R_PG_integrado.tex)
```

`cmp` no imprime nada cuando los archivos son idénticos. En Windows puede usarse `fc /b` o un comparador binario equivalente. El comparador Python espera la muestra completa de 1.999 ventanas; los dos verificadores permiten muestras más pequeñas para ensayos. Las aserciones de Python deben permanecer activadas (no ejecutar con `-O`). El PDF distribuido es el original de esta versión; una recompilación puede cambiar sus metadatos o bytes sin cambiar el contenido.

Para verificar la integridad de los archivos distribuidos, antes de regenerarlos: `sha256sum -c SHA256SUMS.txt` (o `shasum -a 256 -c SHA256SUMS.txt` en macOS).

## Archivos

- `manuscrito/`: PDF integrado y dos archivos LaTeX.
- `src/R_PG_02_verificar.py`: certificado entero de la pérdida y criba independiente de pares.
- `src/verificar_chen.cpp`: factorización segmentada, cuenta Ω con multiplicidad y evalúa u^10 ≥ n sin desbordamiento.
- `src/resumir.py`: cotejo exacto de las tres series y agregación estadística.
- `datos/R_PG_02_ventanas.csv`: p, q, H (centros), A (gemelos), transiciones, excesos positivos, cociente de pérdida mostrado en decimal, certificado exacto (1/0).
- `datos/R_PG_03_chen_exacto.csv`: p, q, H, PP (gemelos), PS (pares mixtos), C10 (PP+PS), firma (PP−PS).
- `datos/*resultados.json`: resúmenes. `pooled` es la razón de totales; `mean` es la media no ponderada de razones por ventana; `minimum` es el mínimo por ventana.
- `originales/`: manuscrito v1.0, anexo v1.0 y código/CSV de Chen aportados, preservados como antecedentes.
- `RELEASE.md`: texto de publicación en español e inglés; ruta y mensaje de commit sugeridos.
- `CITATION.cff`: metadatos básicos para citar el trabajo, sin asignar DOI nuevo ni licencia no autorizada.
- `SHA256SUMS.txt`: manifiesto de integridad.

## Referencias centrales

- Chen, J. R. (1973). *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*. Sci. Sinica 16, 157–176.
- Green, B.; Tao, T. (2006). *Restriction theory of the Selberg sieve, with applications*. JTNB 18, 147–182. [Sección 6, teorema 6.1, pp. 164–165](https://jtnb.centre-mersenne.org/article/JTNB_2006__18_1_147_0.pdf#page=19).
- Tao, T. (2015). [254A, Notes 4: Some sieve theory](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), discusión de la barrera de paridad.
- Antecedentes internos R–01/R–02/R–03, nota de aparición y herencia (21-XI-2026), T.1-HC v2.3 (4-XII-2026), R–PG–02 v1.0. La revisión integral de Endomía Max y el cotejo bibliográfico de originalidad están pendientes.

## English abstract

We formulate a twin-prime sieve through exact periodic inheritance, modular reflection and a normalized local-loss identity. The positive variation of the normalized survivor count supplies a sufficient certificate for the occurrence of twin primes in consecutive prime-square windows. A second route introduces a symmetric Chen-type population and a Liouville signature distinguishing prime–prime from prime–semiprime configurations. A quantitative Chen theorem quoted by Green and Tao yields an unconditional lower bound for the cumulative population; a uniform positive proportion of twins within it would imply the twin-prime conjecture. Integer and segmented-factorization checks agree on 1,999 windows, with 1,175,180 twin pairs among 6,049,567 Chen-type centers. These finite certificates support further investigation. The global estimates needed to close either route remain open.

**Review requested:** check the exact identities, the use of Chen's theorem, the finite certificates and the relation to existing sieve literature. The two global estimates, a literature review of originality, and comparison with the external wave manuscript remain research tasks. The twin-prime conjecture remains open in this development.
