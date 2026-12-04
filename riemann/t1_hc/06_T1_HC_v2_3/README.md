# T.1-HC v2.3 — De la indefinición a la singularidad / From Indeterminacy to Singularity

**Le Matt Ansatz Di Ego** · Endless Monkey Project · Relational Geometry Program · 4 de diciembre de 2026 · Expediente bilingüe para revisión matemática independiente.

La entrega reúne un manuscrito matemático por idioma, una solicitud de revisión bilingüe, fuentes y verificadores. Su hilo conceptual va de la indefinición y la reflexión a la comparación de escalas, el radio relacional, los focos de incertidumbre, la singularidad con radio propio, la normalización, la herencia y la nueva referencia. La aritmética y el espacio de Hilbert realizan estas relaciones bajo hipótesis declaradas. El manuscrito presenta equivalencias con RH, condiciones suficientes y la estimación global que se propone examinar.

## Lectura / Reading

- [Manuscrito ES](manuscritos/T1_HC_v2_3_ES.pdf) · [fuente LaTeX](manuscritos/T1_HC_v2_3_ES.tex).
- [Manuscript EN](manuscritos/T1_HC_v2_3_EN.pdf) · [LaTeX source](manuscritos/T1_HC_v2_3_EN.tex).
- [Solicitud de revisión / Review request](revision/Solicitud_Review_ES_EN.pdf) · [fuente LaTeX / LaTeX source](revision/Solicitud_Review_ES_EN.tex), una página por idioma.
- [Terminología ES/EN](revision/LENGUAJE_ES_EN.md), [trazabilidad](revision/TRAZABILIDAD.md), [fuente rectora v0.2](revision/fuentes/PGR_Lenguaje_Canonico_v0.2.md) y [registro de cambios](CHANGELOG.md).

La parte IV (§§29–33) integra la cadena de primeros retornos de Mersenne y referencias compuestas, el árbol de herencia, la comparación de firmas y normalización de fronteras, los certificados de economía de recuperación por bloques y el puente espectral R–03/T.1-HC. El cuerpo de v2.0 se presenta con revisión de lenguaje; las ecuaciones mostradas de sus fuentes se cotejaron textualmente. La [trazabilidad](revision/TRAZABILIDAD.md) identifica las notas que sustentan las secciones integradas.

## Reproduction / Reproducción

From `manuscritos/`, compile each `T1_HC_v2_3_*.tex` with `pdflatex` three times, keeping the corresponding `integracion_*.tex` alongside it. In `revision/`, compile `Solicitud_Review_ES_EN.tex`. TeX Live with Latin Modern, AMS, TikZ, babel (Spanish), titlesec, mathrsfs, longtable and hyperref is required.

Run the three finite verification scripts from their own subdirectories under `verificadores/`: `python verificar_v1_6.py`, `python verificar_balance.py`, `python verify_first_return.py`. The last two require NumPy and mpmath, respectively. `cascada_energia.py` reproduces the quadratic-sum table. The [earlier Arb audit](../04_auditoria_Arb/README.md) records interval results for the preceding T.1 dossier. Numerical diagnostics and interval certificates are identified separately. File integrity: `sha256sum -c SHA256SUMS` at this directory's root.

## Estado de revisión / Review status

This integrated edition is prepared for independent mathematical review in the existing Issue 16 dossier. Historical versions retain their dates, titles, and links. The questions for reviewers are collected in the bilingual review request.

[Discussion / Issue 16](https://github.com/EndlessMonkeyProyect/programa-geometria-relacional/issues/16)

La v2.3 coteja la fuente rectora v0.2 completa y adjunta su original. Esta preparación conserva los bloques de ecuaciones del paquete recibido; la revisión independiente se centra en las demostraciones y en la estimación global propuesta.

Se conservan los derechos correspondientes a cada archivo y a las fuentes citadas. No general reuse license is granted.
