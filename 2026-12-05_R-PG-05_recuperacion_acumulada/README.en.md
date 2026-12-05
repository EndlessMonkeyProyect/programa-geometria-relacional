# R–PG–05 — Relational recovery coefficient and exclusion of definitive closure

**Endless Monkey Project / Relational Geometry Program**

- **Status:** research proposition with exact identities, an unconditional asymptotic, a conditional consequence, and reproducible finite data.
- **Edition date:** 5 December 2026.
- **Español:** [README.md](README.md).

## 1. Definitions and continuity

The windows and indicators follow [R–PG–01–04](../2026-12-04_R-PG-01-04_primos_gemelos/README.md). Let $p\geq3$ and $q$ be consecutive primes. The window of centers $I(p,q)$ contains the integers $t$ satisfying

$$
p^2<6t-1<6t+1\mathrel{<}q^2.
$$

Its cardinality is $H(p)=|I(p,q)|$. The density of compatible classes and the number of recovered centers are

$$
D(p)=\prod_{5\le r\le p,\ r\text{ prime}}\left(1-\frac2r\right),
\qquad
A(p)=\sum_{t\in I(p,q)}\mathbf1_{\gcd(36t^2-1,M(p))=1},
\qquad M(p)=\prod_{5\le r\le p,\ r\text{ prime}}r.
$$

Empty products equal one. The determination theorem of R–PG–01–04 identifies $A(p)$ exactly with the twin-prime pairs whose endpoints lie in $(p^2,q^2)$. The recovery coefficient **for that window** is

$$
\kappa_{p,q}=\frac{A(p)}{D(p)H(p)}.
$$

It is a variable local ratio. For example, $I(5,7)$ has $H=3$, $D=3/5$, and $A=2$, so $\kappa_{5,7}=10/9$. Local variation records positional information averaged over a complete period by $D(p)$.

For a final prime $P\geq3$, let $Q$ be its successor prime and put $X=Q^2$. Sum **every** consecutive window from $p=3$ through $p=P$:

$$
T(X)=\sum_{3\le p\le P}^{\prime} A(p),\qquad
B(X)=\sum_{3\le p\le P}^{\prime}D(p)H(p),\qquad
\mathcal K(X)=\frac{T(X)}{B(X)}.
$$

The prime on the sum indicates that $p$ runs over primes. $B(X)>0$. The symbol $\mathcal K(X)$ denotes cumulative recovery; the historical symbol $K(p)=(q^2-1)/6$ in R–PG–04 denotes the closure horizon. By definition,

$$
\mathcal K(X)=
\frac{\sum_{3\le p\le P}^{\prime}D(p)H(p)\kappa_{p,q}}
{\sum_{3\le p\le P}^{\prime}D(p)H(p)}.
\tag{1}
$$

Thus cumulative recovery is the exact weighted mean of the window coefficients.

## 2. Asymptotic order of the cumulative periodic population

Let

$$
C_2=\prod_{r>2,\ r\text{ prime}}
\left(1-\frac1{(r-1)^2}\right)
$$

be the twin-prime constant, under the usual convention in which the Hardy–Littlewood conjecture uses $2C_2$.

**Theorem 1 (unconditional).** Along the cuts $X=Q^2$ of complete quadratic windows,

$$
B(X)\sim 8e^{-2\gamma}C_2\frac{X}{(\log X)^2}.
\tag{2}
$$

**Proof.** The exact factorization

$$
1-\frac2r=\left(1-\frac1r\right)^2
\left(1-\frac1{(r-1)^2}\right)
$$

and Mertens' product $\prod_{r\le y}^{\prime}(1-1/r)\sim e^{-\gamma}/\log y$, with the $r=2,3$ factors separated, yield

$$
D(p)\sim\frac{12e^{-2\gamma}C_2}{(\log p)^2}.
\tag{3}
$$

For $p\geq5$, the square endpoints are $1\pmod6$, and

$$
H(p)=\frac{q^2-p^2}{6}-1.
$$

Since $H(3)=2$, the lengths telescope exactly:

$$
\sum_{3\le p\le P}^{\prime}H(p)
=\frac{X-1}{6}-\pi(P)
=\frac X6+O(\sqrt X).
\tag{4}
$$

Separate the windows with $p<\sqrt X/(\log X)^2$. Bertrand's bound for consecutive primes gives a total length $O(X/(\log X)^4)$ for these windows; since $0<D(p)\leq1$, their contribution to $B(X)$ is $o(X/(\log X)^2)$. In the remaining windows,

$$
\log p=\tfrac12\log X+O(\log\log X)
$$

uniformly. Equations (3) and (4) now give

$$
B(X)\sim
\frac{48e^{-2\gamma}C_2}{(\log X)^2}\cdot\frac X6,
$$

which is (2). $\square$

## 3. A sufficient exclusion criterion for definitive closure

**Proposition 2 (unconditional).** If

$$
\limsup_{X=Q^2\to\infty}\mathcal K(X)>0,
\tag{5}
$$

then there are infinitely many twin-prime pairs, excluding definitive closure of positive returns.

**Proof.** There is $\eta>0$ and a sequence of complete cuts $X_j\to\infty$ such that $\mathcal K(X_j)\geq\eta$. Equation (2) gives $B(X_j)\to\infty$. Consequently,

$$
T(X_j)=\mathcal K(X_j)B(X_j)\geq\eta B(X_j)\to\infty.
$$

Each $A(p)$ counts twin pairs in a finite window, so infinitely many pairs occur. $\square$

Condition (5) asks for abundance of order $X/(\log X)^2$ along a subsequence of cuts. The exact identity (1) expresses this objective through the recovery of periodic structure in its windows.

## 4. Cumulative limit under Hardy–Littlewood

Set $\pi_2(x)=\left|\left\lbrace r:r,r+2\text{ are prime},\quad r+2\leq x\right\rbrace\right|$. The complete windows contain all such pairs except $(3,5)$ and $(5,7)$, so $T(X)=\pi_2(X)-2$ at these cuts.

**Corollary 3 (conditional).** Assume the global quantitative form of the Hardy–Littlewood twin-prime conjecture,

$$
\pi_2(X)=2C_2\frac{X}{(\log X)^2}
+o\left(\frac{X}{(\log X)^2}\right).
\tag{6}
$$

Then, along complete cuts,

$$
\mathcal K(X)\longrightarrow\frac{e^{2\gamma}}4.
\tag{7}
$$

**Proof.** Divide $T(X)=\pi_2(X)-2$, with (6), by the unconditional asymptotic (2). $\square$

The limit (7) concerns the **cumulative** count. The coefficients $\kappa_{p,q}$ retain their local fluctuations; a window-by-window asymptotic would require an additional uniform short-interval hypothesis.

## 5. Reproducible finite observation

The [archived R–PG–02 CSV](../2026-12-04_R-PG-01-04_primos_gemelos/01-03_v2.1/datos/R_PG_02_ventanas.csv) contains 1,999 consecutive windows. This annex's [verifier](verificacion_R_PG_05.py) recomputes $D(p)$, $B(X)$, $\mathcal K(X)$, the exact geometry of every window, and a distributed sample of twin-prime counts by direct divisibility. On this finite data set, $T=1,175,180$, $B\approx1,479,317.8396$, and $\mathcal K\approx0.7944067$. Twelve windows have $\kappa_{p,q}>1$.

| Band of $p$ | Pooled $\mathcal K$ |
| --- | ---: |
| $[6000,10000)$ | 0.794700 |
| $[10000,14000)$ | 0.793422 |
| $[14000,17400)$ | 0.793980 |

These values describe the aggregate regularity observed in the archived data. Theorem (2) is analytic; criterion (5) is an exact implication; limit (7) carries the hypothesis stated in (6).

The [bilingual verification record](VERIFICACION_ES_EN.md) documents reproduction of the laboratories and comparison with the archived data.
The [SHA-256 manifest](SHA256SUMS.txt) checks this annex's eight files.

## 6. Research question

The conceptual sequence **indefiniteness → distinction → minimal granularity → self-reference → recurrence → inheritance → recovery → comparison with closure** organizes this line within the Relational Geometry Program. The open objective is to obtain, from recurrence and inheritance relations, a positive cumulative bound satisfying (5).

## 7. Documented continuity

- [O40](../2026-10-24/05_ARCHIVO/navier_stokes_O39_O53/documentos/O40_NORMALIZADOR_HEREDADO_RESTO_Y_REORGANIZACION.es.md) supplies least-common-multiple normalization and minimal period as a scale antecedent.
- [R–01/R–02](../2026-11-17_escalas_relacionales_riemann/FORMALIZACION_R01_R02_ES.md) develops inheritance for a single sieve class, providing a comparison with the two exclusions of $6t\pm1$. [R–03](../2026-11-17_escalas_relacionales_riemann/2026-11-18_r03_herencia_espectral/README.md) studies sieve discrepancy as related work.
- [T.1-HC](https://github.com/EndlessMonkeyProyect/programa-geometria-relacional/pull/18) studies the average number of lifts of one class, a methodological comparison for the recovery of two classes in R–PG.

Documentary comparison with O58 and Endomía Max is part of the correspondence agenda.

## Sources

- F. Mertens, [*Ein Beitrag zur analytischen Zahlentheorie*](https://doi.org/10.1515/crll.1874.78.46), *Journal für die reine und angewandte Mathematik* **78** (1874), 46–62; for the product formula, see also [*Mertens’ prime product formula, dissected*](https://arxiv.org/abs/2002.03361).
- G. H. Hardy and J. E. Littlewood, [*Some problems of “Partitio numerorum”; III*](https://doi.org/10.1007/BF02403921), *Acta Mathematica* **44** (1923), 1–70; a modern statement of the prime-pair asymptotic appears in [Korevaar and te Riele](https://arxiv.org/abs/0902.4352).
- Endless Monkey Project / Relational Geometry Program, [R–PG–01–04](../2026-12-04_R-PG-01-04_primos_gemelos/README.md), definitions, exact identities, and reproducible data.

---

Endless Monkey Project / Relational Geometry Program
