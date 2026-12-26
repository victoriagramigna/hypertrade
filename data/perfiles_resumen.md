# Perfil de las alertas que rindieron (2026-12-26)

Casos con resultado a 20 ruedas: 1452. Exploratorio: genera hipotesis, no reglas. Informativo.

Candidato = p < 0.0038 (corregido por 13 datos), |AUC-0.5| >= 0.15, misma direccion en las dos mitades por fecha.
AUC 0.5 = no distingue; mayor a 0.5 = los que ganaron tenian MAS de ese dato.

## TODAS: 1452 casos (675 ganan vs SPY, 777 pierden), 53 dias distintos, mediana vs SPY -0.84

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.585 | 0.0003 | -9.8 | -13.3 | 0.609 | 0.566 | no |
| rs_score | 0.423 | 0.0003 | 66.6 | 74.7 | 0.392 | 0.454 | no |
| vol_rel | 0.439 | 0.0003 | 0.21 | 0.26 | 0.438 | 0.439 | no |
| apoyo_avwap | 0.546 | 0.0007 | 1.0 | 1.0 | 0.574 | 0.522 | no |
| pendiente_ok | 0.455 | 0.0013 | 0.0 | 1.0 | 0.429 | 0.477 | no |
| var_spy_dia_pct | 0.46 | 0.0117 | -0.02 | 0.15 | 0.452 | 0.467 | no |

## Confluencia Alcista: 427 casos (186 ganan vs SPY, 241 pierden), 45 dias distintos, mediana vs SPY -1.31

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| radar_score | 0.423 | 0.0063 | 52.8 | 56.6 | 0.409 | 0.441 | no |
| regimen_score | 0.433 | 0.0203 | 58.0 | 62.0 | 0.377 | 0.487 | no |
| rs_score | 0.446 | 0.0566 | 72.45 | 77.0 | 0.378 | 0.51 | no |
| pendiente_ok | 0.453 | 0.0097 | 1.0 | 1.0 | 0.431 | 0.475 | no |
| var_spy_dia_pct | 0.454 | 0.1006 | -0.04 | 0.12 | 0.441 | 0.464 | no |
| dist_max52w_pct | 0.544 | 0.1176 | -7.65 | -8.2 | 0.573 | 0.521 | no |

## Recién cruzó, sin confirmar: 339 casos (178 ganan vs SPY, 161 pierden), 47 dias distintos, mediana vs SPY 0.68

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.614 | 0.0007 | -12.4 | -19.8 | 0.677 | 0.571 | no |
| var_spy_dia_pct | 0.388 | 0.001 | 0.05 | 0.37 | 0.325 | 0.444 | no |
| regimen_score | 0.592 | 0.0067 | 63.0 | 58.0 | 0.585 | 0.567 | no |
| vol_rel | 0.423 | 0.0143 | 0.18 | 0.28 | 0.454 | 0.399 | no |
| rsi | 0.563 | 0.0473 | 54.65 | 53.3 | 0.439 | 0.672 | no |
| apoyo_avwap | 0.558 | 0.0013 | 1.0 | 1.0 | 0.61 | 0.527 | no |

## Confirmado: 195 casos (101 ganan vs SPY, 94 pierden), 40 dias distintos, mediana vs SPY 0.1

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.694 | 0.0003 | -9.9 | -19.0 | 0.812 | 0.613 | SI |
| regimen_score | 0.627 | 0.003 | 66.0 | 61.0 | 0.579 | 0.635 | no |
| vol_rel | 0.38 | 0.0023 | 0.28 | 0.46 | 0.378 | 0.372 | no |
| apoyo_avwap | 0.602 | 0.002 | 1.0 | 1.0 | 0.627 | 0.589 | no |
| var_spy_dia_pct | 0.402 | 0.0247 | 0.02 | 0.25 | 0.419 | 0.37 | no |
| rsi | 0.595 | 0.0187 | 53.3 | 51.2 | 0.455 | 0.719 | no |

## Gap alcista con macrotendencia: 166 casos (59 ganan vs SPY, 107 pierden), 42 dias distintos, mediana vs SPY -5.16

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.369 | 0.0073 | 83.6 | 92.8 | 0.291 | 0.43 | no |
| radar_score | 0.39 | 0.0157 | 47.4 | 52.3 | 0.332 | 0.451 | no |
| dist_max52w_pct | 0.587 | 0.0693 | -3.95 | -9.4 | 0.449 | 0.656 | no |
| rsi | 0.434 | 0.1589 | 61.2 | 66.7 | 0.275 | 0.534 | no |
| regimen_score | 0.434 | 0.1903 | 62.0 | 63.0 | 0.383 | 0.492 | no |
| var_dia_pct | 0.437 | 0.2093 | 3.3 | 3.5 | 0.368 | 0.471 | no |

## Sacudón, sin definición clara: 78 casos (40 ganan vs SPY, 38 pierden), 26 dias distintos, mediana vs SPY 0.26

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.69 | 0.0067 | -10.45 | -28.2 | 0.827 | 0.603 | no |
| var_spy_dia_pct | 0.574 | 0.3162 | -0.08 | -0.26 | 0.615 | 0.545 | no |
| pendiente_ok | 0.55 | 0.3769 | 0.0 | 0.0 | 0.708 | 0.45 | no |
| rs_score | 0.455 | 0.5042 | 54.55 | 57.55 | 0.547 | 0.37 | no |
| rsi | 0.537 | 0.5848 | 49.05 | 47.35 | 0.353 | 0.7 | no |
| regimen_score | 0.517 | 0.8127 | 63.0 | 62.0 | 0.556 | 0.511 | no |

## Rompió piso (SMA200): 75 casos (38 ganan vs SPY, 37 pierden), 28 dias distintos, mediana vs SPY 0.95

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.717 | 0.0017 | -19.65 | -29.1 | 0.807 | 0.621 | SI |
| radar_score | 0.642 | 0.0307 | 49.8 | 45.3 | 0.73 | 0.51 | no |
| rsi | 0.632 | 0.0477 | 49.4 | 44.8 | 0.456 | 0.792 | no |
| rs_score | 0.63 | 0.0516 | 53.15 | 41.3 | 0.49 | 0.708 | no |
| pendiente_ok | 0.383 | 0.0173 | 0.0 | 0.0 | 0.357 | 0.407 | no |
| apoyo_avwap | 0.56 | 0.3286 | 1.0 | 1.0 | 0.586 | 0.556 | no |

## Líder apoyando en soporte: 71 casos (26 ganan vs SPY, 45 pierden), 33 dias distintos, mediana vs SPY -5.04

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| regimen_score | 0.365 | 0.071 | 53.0 | 61.0 | 0.494 | 0.206 | no |
| rsi | 0.371 | 0.072 | 39.25 | 45.4 | 0.29 | 0.454 | no |
| dist_max52w_pct | 0.62 | 0.1113 | -12.95 | -13.4 | 0.706 | 0.543 | no |
| var_spy_dia_pct | 0.619 | 0.1146 | -0.12 | -0.23 | 0.712 | 0.564 | no |
| vol_rel | 0.386 | 0.103 | 0.13 | 0.3 | 0.356 | 0.409 | no |
| rs_score | 0.478 | 0.7757 | 86.7 | 88.8 | 0.358 | 0.566 | no |

## Rebote en EMA200 (experimental, solo en medición): 50 casos (22 ganan vs SPY, 28 pierden), 23 dias distintos, mediana vs SPY -2.14

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| radar_score | 0.433 | 0.4239 | 45.65 | 45.9 | 0.364 | 0.503 | no |
| rs_score | 0.477 | 0.7961 | 82.5 | 82.2 | 0.339 | 0.568 | no |

## Gap alcista, ahora con volumen: 33 casos (14 ganan vs SPY, 19 pierden), 17 dias distintos, mediana vs SPY -1.63

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| vol_rel | 0.314 | 0.0713 | 0.51 | 1.19 | 0.417 | 0.256 | no |
| dist_max52w_pct | 0.665 | 0.111 | -2.7 | -10.7 | 0.74 | 0.631 | no |
| rs_score | 0.342 | 0.1316 | 84.35 | 92.2 | 0.396 | 0.307 | no |
| apoyo_avwap | 0.643 | 0.0253 | 0.0 | 0.0 | 0.667 | 0.625 | no |
| var_dia_pct | 0.627 | 0.2542 | 4.65 | 3.45 | 0.734 | 0.531 | no |
| rsi | 0.389 | 0.2979 | 69.35 | 71.5 | 0.521 | 0.307 | no |

Sin analizar por muestra chica: Perdió EMA200 tras rebote - stop sugerido (17), Ruptura de máximo con volumen (1)
