# R–PG–05 — Coeficiente de recuperación relacional y exclusión del cierre definitivo

**Endless Monkey Project / Relational Geometry Program**

- **Estado:** proposición de investigación, con identidades exactas, un asintótico incondicional, una consecuencia condicional y datos finitos reproducibles.
- **Fecha de esta edición:** 5 de diciembre de 2026.
- **English:** [README.en.md](README.en.md).

## 1. Definiciones y continuidad

Se emplean las ventanas y los indicadores de [R–PG–01–04](../2026-12-04_R-PG-01-04_primos_gemelos/README.md). Sean $p\geq3$ y $q$ primos consecutivos. La ventana de centros $I(p,q)$ contiene los enteros $t$ que cumplen

$$
p^2<6t-1<6t+1\mathrel{<}q^2.
$$

Su cardinal es $H(p)=|I(p,q)|$. La densidad de las clases compatibles y el número de centros recuperados son

$$
D(p)=\prod_{5\le r\le p,\ r\text{ primo}}\left(1-\frac2r\right),
\qquad
A(p)=\sum_{t\in I(p,q)}\mathbf1_{\gcd(36t^2-1,M(p))=1},
\qquad M(p)=\prod_{5\le r\le p,\ r\text{ primo}}r.
$$

Los productos vacíos valen uno. El teorema de determinación de R–PG–01–04 identifica exactamente $A(p)$ con los pares de primos gemelos cuyos extremos pertenecen a $(p^2,q^2)$. El coeficiente de recuperación **de esa ventana** es

$$
\kappa_{p,q}=\frac{A(p)}{D(p)H(p)}.
$$

Es un cociente local variable. Por ejemplo, $I(5,7)$ tiene $H=3$, $D=3/5$ y $A=2$, de modo que $\kappa_{5,7}=10/9$. La variación local conserva la información de posición que la densidad periódica $D(p)$ promedia sobre un ciclo completo.

Para un último primo $P\geq3$, sea $Q$ su sucesor primo y $X=Q^2$. Se suman **todas** las ventanas consecutivas desde $p=3$ hasta $p=P$:

$$
T(X)=\sum_{3\le p\le P}^{\prime} A(p),\qquad
B(X)=\sum_{3\le p\le P}^{\prime}D(p)H(p),\qquad
\mathcal K(X)=\frac{T(X)}{B(X)}.
$$

La prima sobre la suma indica que $p$ recorre los números primos. $B(X)>0$. El símbolo $\mathcal K(X)$ designa la recuperación acumulada; el símbolo histórico $K(p)=(q^2-1)/6$ de R–PG–04 designa el horizonte de cierre. Por definición,

$$
\mathcal K(X)=
\frac{\sum_{3\le p\le P}^{\prime}D(p)H(p)\kappa_{p,q}}
{\sum_{3\le p\le P}^{\prime}D(p)H(p)}.
\tag{1}
$$

Así, la medición acumulada es un promedio ponderado exacto de los coeficientes por ventana.

## 2. Orden asintótico de la población periódica acumulada

Sea

$$
C_2=\prod_{r>2,\ r\text{ primo}}
\left(1-\frac1{(r-1)^2}\right)
$$

la constante de los primos gemelos, con la convención habitual en la que la conjetura de Hardy–Littlewood usa $2C_2$.

**Teorema 1 (incondicional).** A lo largo de los cortes $X=Q^2$ de ventanas cuadráticas completas,

$$
B(X)\sim 8e^{-2\gamma}C_2\frac{X}{(\log X)^2}.
\tag{2}
$$

**Demostración.** La factorización exacta

$$
1-\frac2r=\left(1-\frac1r\right)^2
\left(1-\frac1{(r-1)^2}\right)
$$

y el producto de Mertens $\prod_{r\le y}^{\prime}(1-1/r)\sim e^{-\gamma}/\log y$, separando los factores $r=2,3$, dan

$$
D(p)\sim\frac{12e^{-2\gamma}C_2}{(\log p)^2}.
\tag{3}
$$

Para $p\geq5$, los extremos cuadrados son congruentes con $1\pmod6$, y

$$
H(p)=\frac{q^2-p^2}{6}-1.
$$

Como $H(3)=2$, las longitudes telescopan exactamente:

$$
\sum_{3\le p\le P}^{\prime}H(p)
=\frac{X-1}{6}-\pi(P)
=\frac X6+O(\sqrt X).
\tag{4}
$$

Se separan las ventanas con $p<\sqrt X/(\log X)^2$. Por la cota de Bertrand para primos consecutivos, la suma de sus longitudes es $O(X/(\log X)^4)$; como $0<D(p)\leq1$, su aporte a $B(X)$ es $o(X/(\log X)^2)$. En las ventanas restantes,

$$
\log p=\tfrac12\log X+O(\log\log X),
$$

uniformemente. La fórmula (3) y (4) dan

$$
B(X)\sim
\frac{48e^{-2\gamma}C_2}{(\log X)^2}\cdot\frac X6,
$$

que es (2). $\square$

## 3. Exclusión suficiente del cierre definitivo

**Proposición 2 (incondicional).** Si

$$
\limsup_{X=Q^2\to\infty}\mathcal K(X)>0,
\tag{5}
$$

entonces existen infinitos pares de primos gemelos y queda excluido un cierre definitivo de los retornos positivos.

**Demostración.** Existe $\eta>0$ y una sucesión de cortes completos $X_j\to\infty$ con $\mathcal K(X_j)\geq\eta$. Por (2), $B(X_j)\to\infty$. En consecuencia,

$$
T(X_j)=\mathcal K(X_j)B(X_j)\geq\eta B(X_j)\to\infty.
$$

Cada $A(p)$ cuenta pares gemelos de una ventana finita, por lo que hay infinitos pares. $\square$

La condición (5) solicita abundancia de orden $X/(\log X)^2$ en una subsecuencia de cortes. La identidad exacta (1) expresa el objetivo en términos de la recuperación de la estructura periódica por sus ventanas.

## 4. Límite acumulado bajo Hardy–Littlewood

Defínase $\pi_2(x)=\left|\left\lbrace r:r,r+2\text{ son primos},\quad r+2\leq x\right\rbrace\right|$. Las ventanas completas contienen todos esos pares salvo $(3,5)$ y $(5,7)$, de modo que $T(X)=\pi_2(X)-2$ para los cortes considerados.

**Corolario 3 (condicional).** Supóngase la forma cuantitativa global de la conjetura de Hardy–Littlewood para pares gemelos,

$$
\pi_2(X)=2C_2\frac{X}{(\log X)^2}
+o\left(\frac{X}{(\log X)^2}\right).
\tag{6}
$$

Entonces, a lo largo de los cortes completos,

$$
\mathcal K(X)\longrightarrow\frac{e^{2\gamma}}4.
\tag{7}
$$

**Demostración.** Se divide $T(X)=\pi_2(X)-2$, con (6), por el asintótico incondicional (2). $\square$

El límite (7) pertenece al conteo **acumulado**. Los $\kappa_{p,q}$ conservan sus fluctuaciones locales; una estimación asintótica por cada ventana requeriría una hipótesis uniforme para intervalos cortos.

## 5. Observación finita reproducible

El [CSV archivado de R–PG–02](../2026-12-04_R-PG-01-04_primos_gemelos/01-03_v2.1/datos/R_PG_02_ventanas.csv) contiene 1.999 ventanas consecutivas. El [verificador de este anexo](verificacion_R_PG_05.py) recalcula $D(p)$, $B(X)$, $\mathcal K(X)$, la geometría exacta de cada ventana y una muestra distribuida de conteos de primos gemelos mediante divisibilidad directa. Con ese conjunto finito se obtiene $T=1.175.180$, $B\approx1.479.317{,}8396$ y $\mathcal K\approx0{,}7944067$. Se registran doce ventanas con $\kappa_{p,q}>1$.

| Banda de $p$ | $\mathcal K$ agrupado |
| --- | ---: |
| $[6000,10000)$ | 0,794700 |
| $[10000,14000)$ | 0,793422 |
| $[14000,17400)$ | 0,793980 |

Estos valores describen la regularidad agregada observada en los datos archivados. El teorema (2) es analítico; el criterio (5) es una implicación exacta; el límite (7) tiene la hipótesis indicada en (6).

El [registro bilingüe de verificación](VERIFICACION_ES_EN.md) documenta la reproducción de los laboratorios y la comparación con los datos archivados.
El [manifiesto SHA-256](SHA256SUMS.txt) comprueba los ocho archivos de este anexo.

## 6. Pregunta de investigación

La secuencia conceptual **indefinición → distinción → granularidad mínima → autorreferencia → recurrencia → herencia → recuperación → comparación con el cierre** organiza esta línea dentro del Programa de Geometría Relacional. El objetivo abierto es obtener, a partir de relaciones de recurrencia y herencia, una cota acumulada positiva que satisfaga (5).

## 7. Continuidad documental

- [O40](../2026-10-24/05_ARCHIVO/navier_stokes_O39_O53/documentos/O40_NORMALIZADOR_HEREDADO_RESTO_Y_REORGANIZACION.es.md) aporta la normalización por m.c.m. y la noción de período mínimo como antecedente de escala.
- [R–01/R–02](../2026-11-17_escalas_relacionales_riemann/FORMALIZACION_R01_R02_ES.md) ofrece la herencia de criba de una clase para contrastarla con las dos exclusiones de $6t\pm1$. [R–03](../2026-11-17_escalas_relacionales_riemann/2026-11-18_r03_herencia_espectral/README.md) estudia una discrepancia de criba como trabajo relacionado.
- [T.1-HC](https://github.com/EndlessMonkeyProyect/programa-geometria-relacional/pull/18) estudia el promedio de elevaciones de una clase, objeto de comparación metodológica con la recuperación de dos clases en R–PG.

El cotejo documental de O58 y Endomía Max forma parte de la agenda de correspondencias.

## Fuentes

- F. Mertens, [*Ein Beitrag zur analytischen Zahlentheorie*](https://doi.org/10.1515/crll.1874.78.46), *Journal für die reine und angewandte Mathematik* **78** (1874), 46–62; para la fórmula del producto, véase también [*Mertens’ prime product formula, dissected*](https://arxiv.org/abs/2002.03361).
- G. H. Hardy y J. E. Littlewood, [*Some problems of “Partitio numerorum”; III*](https://doi.org/10.1007/BF02403921), *Acta Mathematica* **44** (1923), 1–70; formulación moderna del asintótico de pares en [Korevaar y te Riele](https://arxiv.org/abs/0902.4352).
- Endless Monkey Project / Relational Geometry Program, [R–PG–01–04](../2026-12-04_R-PG-01-04_primos_gemelos/README.md), definiciones, identidades exactas y datos reproducibles.

---

Endless Monkey Project / Relational Geometry Program
