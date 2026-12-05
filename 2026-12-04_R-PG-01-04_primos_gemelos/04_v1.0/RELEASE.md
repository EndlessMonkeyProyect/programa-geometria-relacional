# R–PG–04 v1.0 — Granularidad, autorreferencia y recurrencia

**Carpeta sugerida:** `2026-12-04_R-PG-01-02-03_primos_gemelos/R-PG-04/`  
**Etiqueta sugerida:** `r-pg-04-v1.0`  
**Commit sugerido:** `Add R-PG-04 fundamental grid, cyclic recurrence and quadratic-phase certificates`

## Español

¿Cómo surge la resolución de una grilla a partir de las relaciones que incorpora? R–PG–04 establece una realización aritmética de esa pregunta: el período fundamental de las referencias primas determina una granularidad mínima y cada incorporación conserva la estructura precedente mediante una proyección sobreyectiva. Las distancias entre candidatos se reorganizan por una ley exacta de fusión, de la que se recupera la distribución de retornos.

La frontera cuadrática introduce la fase propia de cada referencia: el primer retorno compatible determina exactamente la existencia local de primos gemelos. Esta representación integra la herencia periódica, la transferencia local y las firmas Chen–Liouville de R–PG–01/02/03. Los laboratorios reproducen ocho ciclos completos y 1.999 ventanas, con 1.175.180 pares gemelos y una fracción máxima observada de retorno de 1/3. El trabajo propone investigar una cota de retorno en la fase cuadrática que garantice persistencia a escalas ilimitadas. Se solicita corroboración independiente de las identidades y de sus conexiones con las cribas de pares.

## English

How does the resolution of a grid emerge from the relations it incorporates? R–PG–04 gives an arithmetic realization: the fundamental period of prime references determines a minimum phase resolution, and each new reference preserves the previous structure through a surjective projection. An exact gap-fusion rule describes the recurrent pattern, from which the distribution of forward return times is recovered.

The prime-square boundary selects a phase determined by the reference itself. The first compatible return exactly characterizes local twin-prime existence. This representation integrates periodic inheritance, local transfer and Chen–Liouville signatures from R–PG–01/02/03. Reproducible experiments cover eight complete cycles and 1,999 windows containing 1,175,180 twin pairs. The maximum observed return-to-window ratio is one third. The open research target is a provable phase-specific return bound on infinitely many windows. Independent review of the identities and their relation to paired sieve literature is invited.

## Publicación

Descomprimir y copiar la carpeta al destino sugerido conservando las versiones anteriores. Ejecutar los verificadores y revisar el README. Desde la raíz del repositorio:

```sh
git add 2026-12-04_R-PG-01-02-03_primos_gemelos/R-PG-04/
git commit -m "Add R-PG-04 fundamental grid, cyclic recurrence and quadratic-phase certificates"
```

Subir a la rama correspondiente y crear la release si procede. La ruta y etiqueta son sugerencias; no se ha efectuado el commit ni el push remoto.
