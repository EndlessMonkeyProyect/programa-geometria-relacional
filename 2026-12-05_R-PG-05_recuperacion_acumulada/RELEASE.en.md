# R–PG–05 — Provisional integration note

**Endless Monkey Project / Relational Geometry Program**

- **Date:** 5 December 2026
- **Version:** 0.1, for independent mathematical review

**Español:** [RELEASE.md](RELEASE.md).

This delivery adds a per-window relational recovery measure and its cumulative ratio over complete quadratic windows. The [Spanish](README.md) and [English](README.en.md) texts present the same definitions, hypotheses, and conclusions.

## Established scope

- **Exact identity:** cumulative recovery is the weighted mean of local coefficients, using the expected periodic populations as weights.
- **Unconditional theorem:** the cumulative denominator has asymptotic order $8e^{-2\gamma}C_2X/(\log X)^2$, from Mertens' product and the sum of complete-window lengths.
- **Sufficient criterion:** a positive `limsup` of cumulative recovery along complete cuts implies infinitely many twin-prime pairs.
- **Conditional consequence:** the global quantitative Hardy–Littlewood form implies that cumulative recovery tends to $e^{2\gamma}/4$.
- **Finite observation:** the [verifier](verificacion_R_PG_05.py) recomputes the aggregate of 1,999 archived windows and independently recounts a distributed sample by direct divisibility.

The observed cumulative regularity motivates the open objective of deriving a positive bound from recurrence and inheritance relations. Local coefficients retain their window-dependent variation.

Executed checks are summarized in the [bilingual verification record](VERIFICACION_ES_EN.md).

## Reproduction

From this directory, with Python 3.10 or later and the R–PG–01–04 package in the sibling directory identified by the READMEs:

```sh
sha256sum -c SHA256SUMS.txt
python verificacion_R_PG_05.py --spot-check 3
```

The script uses only the standard library. `--csv PATH` selects another location for the archived CSV; `--out resultados_R_PG_05.json` saves the finite report. The historical R–PG–01–04 material retains its original dates and bytes; this annex records the later R–PG–05 development.

Endless Monkey Project / Relational Geometry Program
