# R–PG–01–05 · registro de verificación / verification record

**Endless Monkey Project / Relational Geometry Program** · 5 de diciembre de 2026 / 5 December 2026

## Español

La entrega R–PG–01–04 procede del ZIP bilingüe seleccionado. Sus 57 archivos se conservaron en una carpeta fechada. El manifiesto general `SHA256SUMS.txt` dio **56/56 OK** después de la extracción; los manifiestos internos de las tres entregas dieron **17/17**, **15/15** y **6/6 OK**. El archivo ZIP original tiene SHA-256 `3a2e92ae2cb89cc89858425ade19e51dd0ff8a19195a2a206a6948b54a09158e`.

Los verificadores se ejecutaron en copias de trabajo para conservar los datos archivados. Entorno: Windows, Python 3.12.3 y Microsoft C/C++ 19.50.35724 para x64.

| Control ejecutado | Resultado |
| --- | --- |
| R–PG–02, `R_PG_02_verificar.py --windows 1999` | 1.999 ventanas, 1.997.001 transiciones, 1.175.180 pares, cero fallos del certificado; CSV regenerado idéntico en bytes. |
| R–PG–03, `verificar_chen.cpp` | 1.999 ventanas, 1.175.180 pares y 6.049.567 centros de tipo Chen; CSV regenerado equivalente al archivado. |
| R–PG–04, `verificar.cpp` y `comparar.py` | 1.999 ventanas, 1.175.180 pares, ningún retorno ausente y 26 identidades de distribución comprobadas; CSV y JSON equivalentes a los archivados. |
| Cierre v1.1, `verificar_cierre.py` | 1.999 etapas y 302 pares distintos; CSV regenerado idéntico en bytes. |
| R–PG–05, `verificacion_R_PG_05.py --spot-check 3` | 1.999 ventanas; tres conteos directos distribuidos; recuperación acumulada `0.794406697830`; doce coeficientes locales mayores que uno. JSON regenerado idéntico en bytes. |

Los CSV de los dos programas C++ y los JSON de R–PG–02/04 coinciden en contenido tras normalizar `CRLF` y `LF`. En Microsoft C/C++, `verificar_chen.cpp` se compiló con `/FIstring` para declarar `std::stoi` mediante el encabezado estándar; la fuente archivada conserva sus bytes. Los resultados finitos comprueban las instancias indicadas. El asintótico del denominador se fundamenta en la demostración matemática de R–PG–05; la convergencia numérica propuesta se formula bajo Hardy–Littlewood.

La revisión de las demostraciones de R–PG–01–04 cubrió herencia modular, transferencia, determinación local, firma Chen–Liouville, recurrencia de huecos y primer retorno. La firma de Liouville se aplica a los centros positivos de las ventanas definidas en el manuscrito.

## English

The R–PG–01–04 delivery comes from the selected bilingual ZIP. Its 57 files retain their dated folder. The root `SHA256SUMS.txt` manifest passed **56/56** after extraction; the three internal release manifests passed **17/17**, **15/15**, and **6/6**. The source ZIP SHA-256 is `3a2e92ae2cb89cc89858425ade19e51dd0ff8a19195a2a206a6948b54a09158e`.

The verifiers ran in working copies, preserving the archived data. Environment: Windows, Python 3.12.3, and Microsoft C/C++ 19.50.35724 for x64.

| Executed check | Result |
| --- | --- |
| R–PG–02, `R_PG_02_verificar.py --windows 1999` | 1,999 windows, 1,997,001 transitions, 1,175,180 pairs, zero certificate failures; regenerated CSV byte-identical. |
| R–PG–03, `verificar_chen.cpp` | 1,999 windows, 1,175,180 pairs, 6,049,567 Chen-type centers; regenerated CSV equivalent to the archive. |
| R–PG–04, `verificar.cpp` and `comparar.py` | 1,999 windows, 1,175,180 pairs, no missing return, and 26 distribution identities checked; CSV and JSON equivalent to the archive. |
| Closure v1.1, `verificar_cierre.py` | 1,999 stages and 302 distinct pairs; regenerated CSV byte-identical. |
| R–PG–05, `verificacion_R_PG_05.py --spot-check 3` | 1,999 windows; three distributed direct counts; cumulative recovery `0.794406697830`; twelve local coefficients above one. Regenerated JSON byte-identical. |

The C++ CSV files and R–PG–02/04 JSON files match their archived content after normalizing `CRLF` and `LF` line endings. With Microsoft C/C++, `verificar_chen.cpp` was compiled using `/FIstring` to provide the standard declaration of `std::stoi`; the archived source retains its original bytes. The finite checks establish the stated instances. The denominator asymptotic rests on the mathematical proof in R–PG–05; the proposed numerical limit is stated under Hardy–Littlewood.

The proof review of R–PG–01–04 covered modular inheritance, transfer, local determination, the Chen–Liouville signature, gap recurrence, and first return. The Liouville signature is applied to positive centers in the windows defined by the manuscript.
