# Perfil de las alertas que rindieron (2026-12-19)

Casos con resultado a 20 ruedas: 1363. Exploratorio: genera hipotesis, no reglas. Informativo.

Candidato = p < 0.0038 (corregido por 13 datos), |AUC-0.5| >= 0.15, misma direccion en las dos mitades por fecha.
AUC 0.5 = no distingue; mayor a 0.5 = los que ganaron tenian MAS de ese dato.

## TODAS: 1363 casos (639 ganan vs SPY, 724 pierden), 49 dias distintos, mediana vs SPY -0.65

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.596 | 0.0003 | -9.8 | -13.9 | 0.613 | 0.581 | no |
| rs_score | 0.424 | 0.0003 | 66.1 | 73.25 | 0.397 | 0.448 | no |
| vol_rel | 0.439 | 0.0003 | 0.21 | 0.27 | 0.437 | 0.439 | no |
| var_spy_dia_pct | 0.443 | 0.0013 | -0.01 | 0.17 | 0.447 | 0.442 | no |
| pendiente_ok | 0.452 | 0.001 | 0.0 | 1.0 | 0.442 | 0.46 | no |
| apoyo_avwap | 0.543 | 0.001 | 1.0 | 1.0 | 0.58 | 0.513 | no |

## Confluencia Alcista: 393 casos (173 ganan vs SPY, 220 pierden), 41 dias distintos, mediana vs SPY -1.1

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| regimen_score | 0.411 | 0.003 | 59.0 | 63.0 | 0.424 | 0.447 | no |
| radar_score | 0.428 | 0.014 | 52.9 | 56.85 | 0.439 | 0.429 | no |
| dist_max52w_pct | 0.567 | 0.0247 | -7.6 | -8.85 | 0.581 | 0.554 | no |
| pendiente_ok | 0.45 | 0.007 | 1.0 | 1.0 | 0.426 | 0.468 | no |
| rs_score | 0.451 | 0.098 | 71.6 | 76.0 | 0.374 | 0.515 | no |
| vol_rel | 0.453 | 0.111 | 0.11 | 0.14 | 0.464 | 0.439 | no |

## Recién cruzó, sin confirmar: 319 casos (166 ganan vs SPY, 153 pierden), 44 dias distintos, mediana vs SPY 0.6

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.341 | 0.0003 | 0.04 | 0.43 | 0.325 | 0.371 | SI |
| dist_max52w_pct | 0.62 | 0.0003 | -11.55 | -20.1 | 0.677 | 0.574 | no |
| regimen_score | 0.616 | 0.0013 | 63.0 | 60.0 | 0.585 | 0.617 | no |
| vol_rel | 0.423 | 0.0187 | 0.18 | 0.29 | 0.454 | 0.396 | no |
| rsi | 0.565 | 0.0397 | 55.1 | 53.5 | 0.439 | 0.696 | no |
| apoyo_avwap | 0.557 | 0.0017 | 1.0 | 1.0 | 0.61 | 0.522 | no |

## Confirmado: 189 casos (99 ganan vs SPY, 90 pierden), 37 dias distintos, mediana vs SPY 0.51

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.694 | 0.0003 | -9.85 | -18.0 | 0.812 | 0.609 | SI |
| regimen_score | 0.623 | 0.005 | 66.0 | 61.0 | 0.579 | 0.632 | no |
| vol_rel | 0.385 | 0.0063 | 0.29 | 0.46 | 0.378 | 0.383 | no |
| var_spy_dia_pct | 0.385 | 0.005 | 0.04 | 0.31 | 0.419 | 0.339 | no |
| rsi | 0.605 | 0.012 | 53.3 | 51.05 | 0.455 | 0.741 | no |
| apoyo_avwap | 0.597 | 0.004 | 1.0 | 1.0 | 0.627 | 0.579 | no |

## Gap alcista con macrotendencia: 159 casos (58 ganan vs SPY, 101 pierden), 38 dias distintos, mediana vs SPY -5.2

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.373 | 0.0077 | 82.6 | 92.5 | 0.291 | 0.444 | no |
| radar_score | 0.385 | 0.016 | 47.25 | 52.9 | 0.332 | 0.448 | no |
| regimen_score | 0.4 | 0.0497 | 62.0 | 64.5 | 0.383 | 0.438 | no |
| dist_max52w_pct | 0.584 | 0.0923 | -4.0 | -9.8 | 0.449 | 0.655 | no |
| rsi | 0.428 | 0.138 | 61.25 | 66.7 | 0.275 | 0.526 | no |
| var_spy_dia_pct | 0.433 | 0.1979 | 0.09 | 0.34 | 0.357 | 0.459 | no |

## Sacudón, sin definición clara: 78 casos (40 ganan vs SPY, 38 pierden), 26 dias distintos, mediana vs SPY 0.26

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.69 | 0.0093 | -10.45 | -28.2 | 0.827 | 0.603 | no |
| var_spy_dia_pct | 0.574 | 0.2979 | -0.08 | -0.26 | 0.615 | 0.545 | no |
| pendiente_ok | 0.55 | 0.3809 | 0.0 | 0.0 | 0.708 | 0.45 | no |
| rs_score | 0.455 | 0.5168 | 54.55 | 57.55 | 0.547 | 0.37 | no |
| rsi | 0.537 | 0.5718 | 49.05 | 47.35 | 0.353 | 0.7 | no |
| regimen_score | 0.517 | 0.8141 | 63.0 | 62.0 | 0.556 | 0.511 | no |

## Rompió piso (SMA200): 75 casos (38 ganan vs SPY, 37 pierden), 28 dias distintos, mediana vs SPY 0.95

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.717 | 0.001 | -19.65 | -29.1 | 0.807 | 0.621 | SI |
| radar_score | 0.642 | 0.0327 | 49.8 | 45.3 | 0.73 | 0.51 | no |
| rsi | 0.632 | 0.0477 | 49.4 | 44.8 | 0.456 | 0.792 | no |
| rs_score | 0.63 | 0.056 | 53.15 | 41.3 | 0.49 | 0.708 | no |
| pendiente_ok | 0.383 | 0.017 | 0.0 | 0.0 | 0.357 | 0.407 | no |
| apoyo_avwap | 0.56 | 0.3299 | 1.0 | 1.0 | 0.586 | 0.556 | no |

## Líder apoyando en soporte: 69 casos (24 ganan vs SPY, 45 pierden), 31 dias distintos, mediana vs SPY -5.29

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.629 | 0.094 | -0.12 | -0.23 | 0.712 | 0.572 | no |
| dist_max52w_pct | 0.62 | 0.1253 | -12.95 | -13.4 | 0.706 | 0.547 | no |
| rsi | 0.385 | 0.1146 | 39.9 | 45.4 | 0.29 | 0.49 | no |
| vol_rel | 0.387 | 0.1256 | 0.13 | 0.3 | 0.356 | 0.417 | no |
| regimen_score | 0.398 | 0.1786 | 56.5 | 61.0 | 0.494 | 0.24 | no |
| radar_score | 0.519 | 0.7971 | 54.55 | 55.8 | 0.637 | 0.403 | no |

## Rebote en EMA200 (experimental, solo en medición): 33 casos (17 ganan vs SPY, 16 pierden), 20 dias distintos, mediana vs SPY 0.48

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.333 | 0.1006 | 82.1 | 84.05 | 0.211 | 0.465 | no |
| radar_score | 0.373 | 0.2203 | 41.3 | 45.9 | 0.391 | 0.403 | no |

## Gap alcista, ahora con volumen: 31 casos (14 ganan vs SPY, 17 pierden), 15 dias distintos, mediana vs SPY -1.4

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| vol_rel | 0.309 | 0.073 | 0.51 | 1.19 | 0.417 | 0.243 | no |
| rs_score | 0.336 | 0.1266 | 84.35 | 95.7 | 0.396 | 0.312 | no |
| dist_max52w_pct | 0.651 | 0.1539 | -2.7 | -10.7 | 0.74 | 0.604 | no |
| apoyo_avwap | 0.643 | 0.033 | 0.0 | 0.0 | 0.667 | 0.625 | no |
| var_spy_dia_pct | 0.366 | 0.2139 | 0.02 | 0.41 | 0.479 | 0.333 | no |
| rsi | 0.368 | 0.2066 | 69.35 | 71.5 | 0.521 | 0.25 | no |

Sin analizar por muestra chica: Perdió EMA200 tras rebote - stop sugerido (17)
