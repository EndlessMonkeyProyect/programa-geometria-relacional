# R–PG–04 — Recurrencia, granularidad y autorreferencia aritmética

**Endless Monkey Project / Relational Geometry Program**  
4 de diciembre de 2026 · Nota de investigación v0.1 · Continuidad de R–PG–01/02/03 v2.1

## 1. Propuesta

La grilla de comparación surge de las distinciones que se incorporan. Cada referencia prima introduce una nueva condición, conserva la posibilidad de recuperar la estructura anterior y establece un período de recurrencia más amplio. La pregunta central es si ese retorno de la estructura puede trasladarse a la frontera en la que las identidades gemelas quedan determinadas como primas.

Se toma como antecedente O40 (transporte por mínimo común múltiplo), el trabajo *Semilla, radio y reflexión* (15-XI-2026), las notas de granularidad (20–21-XI-2026) y la ley de herencia de R–PG–01. La vinculación con O58 y con el pasaje de la superficie blanca en los repositorios antiguos queda pendiente de cotejo. La realización que sigue es aritmética.

## 2. Unidad, grilla y retorno

Sea t un entero y sean 6t−1 y 6t+1 las dos posiciones reflejadas alrededor de 6t. Para p primo ≥3, defínase

- M(p) = producto de los primos r con 5 ≤ r ≤ p (producto vacío 1).
- F_p(t) = 1 si mcd((6t−1)(6t+1), M(p)) = 1, y 0 en otro caso.
- C(p) = {t mod M(p) : F_p(t)=1}.
- H_M = {j/M mod 1 : 0 ≤ j < M}, grilla de fases, de paso 1/M en la unidad normalizada.

**Proposición 1 (recurrencia fundamental).** El período entero positivo mínimo de F_p es M(p). En la coordenada física del centro m=6t, el período de traslación sobre los centros múltiplos de seis es 6M(p).

**Demostración.** El producto M(p) es un período. Si d es otro período, el teorema chino del resto identifica C(p) con el producto de los conjuntos de residuos admisibles modulo r. Cada factor es no vacío y propio: excluye exactamente los dos residuos ±6⁻¹ mod r. La invariancia por traslación d obliga a que cada factor sea invariante por d mod r. Si d no fuera cero módulo r, esa traslación generaría todo el grupo de orden primo r, contradiciendo que el conjunto sea propio. Así, todo r divide d y M(p) divide d. Para M=1 la afirmación es inmediata. □

## 3. Refinamiento y autorreferencia

**Proposición 2 (recurrencia de incorporación).** Si q es el siguiente primo después de p, entonces M(q)=qM(p) y

    F_q(t) = F_p(t) · (1 − 1_{6t ≡ ±1 (mod q)}).

Cada clase de C(p) tiene exactamente q−2 elevaciones compatibles en C(q). La proyección C(q) → C(p) por reducción módulo M(p) es sobreyectiva. El paso de la grilla normalizada pasa de 1/M(p) a 1/(qM(p)).

**Demostración.** Las q elevaciones t+hM(p), 0≤h<q, recorren todos los residuos módulo q; dos son excluidas. □

**Interpretación.** La estructura nueva conserva la anterior como imagen de una proyección, y añade una distinción. La autorreferencia se concreta en que el patrón anterior reaparece q veces antes de la nueva selección. El refinamiento de fases H_M ⊂ H_{qM} conserva coordenadas racionales, mientras que la proyección de clases expresa otra operación: herencia de la compatibilidad. No se identifican ambas operaciones.

## 4. Recurrencia de distancias

Ordenemos C(p) en un período y definamos G(p) como la mayor distancia entre centros admisibles consecutivos en la coordenada t, incluyendo el salto circular al siguiente período. Para construir las distancias de C(q), se repite q veces la lista circular anterior y se retiran las posiciones excluidas por q; retirar una posición equivale a sumar las dos distancias adyacentes. Si se retiran varias consecutivas, se suma el bloque correspondiente. Esta es una recurrencia exacta de distancias que conserva la longitud total del nuevo período.

La media de las distancias es M(p)/|C(p)| = ∏_{5≤r≤p} r/(r−2). La media y el máximo son cantidades distintas.

## 5. Criterio de transferencia a la frontera

Sean p y q primos consecutivos, p≥3. La ventana entera de centros t para la cual p² < 6t−1 < 6t+1 < q² tiene límites

    a(p)=floor((p²+1)/6)+1,
    b(p)=floor((q²−2)/6),
    H(p)=max(0,b(p)−a(p)+1).

Dentro de ella, F_p(t)=1 equivale a que ambos extremos sean primos: cualquier compuesto inferior a q² tiene un factor primo menor que q, y 2 y 3 se excluyen automáticamente.

**Proposición 3 (certificado por recurrencia local).** Si H(p) ≥ G(p), la ventana contiene al menos un par de primos gemelos. Si esta desigualdad vale para infinitos p, existen infinitos primos gemelos.

**Demostración.** Entre dos posiciones admisibles consecutivas de distancia g hay g−1 enteros no admisibles. Por definición no existe un bloque de G(p) enteros consecutivos sin una posición admisible. La conclusión sigue de la determinación por frontera y del hecho de que las ventanas son disjuntas. □

La desigualdad es suficiente, no necesaria. Un refinamiento más localizado usa la distancia de retorno hacia adelante d_p(a)=min{d≥0 : F_p(a+d)=1}; la ventana contiene un gemelo si y solo si d_p(a(p))<H(p). Este criterio exacto permite formular el problema en términos de la fase de la frontera y no solo del mayor salto global. Su estimación no puede presuponer el resultado buscado.

## 6. Primer control reproducible

| p | q | M(p) | Clases | G(p) | H(p) | Gemelos |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 1 | 1 | 1 | 2 | 2 |
| 5 | 7 | 5 | 3 | 2 | 3 | 2 |
| 7 | 11 | 35 | 15 | 5 | 11 | 4 |
| 11 | 13 | 385 | 135 | 7 | 7 | 2 |
| 13 | 17 | 5005 | 1485 | 11 | 19 | 7 |
| 17 | 19 | 85085 | 22275 | 18 | 11 | 2 |
| 19 | 23 | 1616615 | 378675 | 25 | 27 | 4 |

El caso p=17 muestra que la cota de salto máximo no es necesaria: hay dos pares aunque el certificado uniforme no se aplica. Los siete controles fueron calculados mediante la construcción recursiva y aritmética entera. Son una prueba de funcionamiento finita, no evidencia suficiente para una cota asintótica.

Reproducción: ejecutar `python3 verificar_R_PG_04.py` (biblioteca estándar; Python 3.10 o posterior).

## 7. Continuidad y objetivo

R–PG–04 conecta la granularidad con un objeto aritmético verificable: el período mínimo y su recurrencia de distancias. El objetivo es obtener una estimación de retorno en la fase cuadrática que garantice d_p(a(p))<H(p) para infinitos p, o una cota suficiente de G(p) en esas escalas. Deberá examinarse la conexión con la variación descendente de R–PG–02 y la firma de R–PG–03. El período y la ley de refinamiento están demostrados; el control asintótico, la revisión completa de Endomía Max y el cotejo de originalidad con la literatura de cribas de rueda y funciones de huecos permanecen abiertos.

**Destino sugerido:** `2026-12-04_R-PG-01-02-03_primos_gemelos/R-PG-04/`. Esta nota no modifica el repositorio remoto.
