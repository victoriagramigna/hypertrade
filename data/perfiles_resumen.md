# Perfil de las alertas que rindieron (2026-12-13)

Casos con resultado a 20 ruedas: 1292. Exploratorio: genera hipotesis, no reglas. Informativo.

Candidato = p < 0.0038 (corregido por 13 datos), |AUC-0.5| >= 0.15, misma direccion en las dos mitades por fecha.
AUC 0.5 = no distingue; mayor a 0.5 = los que ganaron tenian MAS de ese dato.

## TODAS: 1292 casos (608 ganan vs SPY, 684 pierden), 43 dias distintos, mediana vs SPY -0.59

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.597 | 0.0003 | -9.7 | -14.0 | 0.63 | 0.57 | no |
| rs_score | 0.415 | 0.0003 | 65.3 | 73.25 | 0.404 | 0.422 | no |
| vol_rel | 0.43 | 0.0003 | 0.21 | 0.28 | 0.433 | 0.423 | no |
| var_spy_dia_pct | 0.437 | 0.0003 | 0.02 | 0.18 | 0.451 | 0.43 | no |
| pendiente_ok | 0.447 | 0.001 | 0.0 | 1.0 | 0.459 | 0.439 | no |
| apoyo_avwap | 0.546 | 0.0003 | 1.0 | 1.0 | 0.586 | 0.512 | no |

## Confluencia Alcista: 360 casos (159 ganan vs SPY, 201 pierden), 36 dias distintos, mediana vs SPY -1.39

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| regimen_score | 0.39 | 0.0007 | 61.0 | 63.0 | 0.433 | 0.385 | no |
| radar_score | 0.418 | 0.0097 | 53.1 | 57.1 | 0.453 | 0.395 | no |
| rs_score | 0.437 | 0.044 | 70.5 | 76.1 | 0.389 | 0.472 | no |
| dist_max52w_pct | 0.561 | 0.0513 | -7.7 | -8.8 | 0.599 | 0.528 | no |
| vol_rel | 0.444 | 0.0646 | 0.1 | 0.13 | 0.452 | 0.433 | no |
| var_spy_dia_pct | 0.446 | 0.081 | 0.05 | 0.15 | 0.491 | 0.415 | no |

## Recién cruzó, sin confirmar: 309 casos (164 ganan vs SPY, 145 pierden), 40 dias distintos, mediana vs SPY 0.87

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.334 | 0.0003 | 0.04 | 0.44 | 0.319 | 0.355 | SI |
| dist_max52w_pct | 0.618 | 0.001 | -11.5 | -19.8 | 0.68 | 0.574 | no |
| regimen_score | 0.599 | 0.005 | 63.0 | 61.0 | 0.59 | 0.598 | no |
| vol_rel | 0.409 | 0.0063 | 0.18 | 0.31 | 0.455 | 0.365 | no |
| rsi | 0.562 | 0.0573 | 55.1 | 53.6 | 0.445 | 0.673 | no |
| apoyo_avwap | 0.561 | 0.001 | 1.0 | 1.0 | 0.615 | 0.527 | no |

## Confirmado: 187 casos (99 ganan vs SPY, 88 pierden), 35 dias distintos, mediana vs SPY 0.55

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.692 | 0.0003 | -9.85 | -18.0 | 0.812 | 0.602 | SI |
| var_spy_dia_pct | 0.37 | 0.0047 | 0.04 | 0.32 | 0.419 | 0.313 | no |
| vol_rel | 0.383 | 0.005 | 0.29 | 0.46 | 0.378 | 0.38 | no |
| regimen_score | 0.614 | 0.01 | 66.0 | 61.0 | 0.579 | 0.616 | no |
| rsi | 0.603 | 0.018 | 53.3 | 51.2 | 0.455 | 0.736 | no |
| apoyo_avwap | 0.602 | 0.0013 | 1.0 | 1.0 | 0.627 | 0.585 | no |

## Gap alcista con macrotendencia: 156 casos (57 ganan vs SPY, 99 pierden), 36 dias distintos, mediana vs SPY -5.47

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.372 | 0.007 | 83.6 | 92.5 | 0.291 | 0.445 | no |
| radar_score | 0.389 | 0.0197 | 47.4 | 52.9 | 0.332 | 0.459 | no |
| regimen_score | 0.393 | 0.043 | 62.0 | 65.0 | 0.383 | 0.427 | no |
| dist_max52w_pct | 0.594 | 0.0716 | -3.95 | -9.8 | 0.449 | 0.673 | no |
| var_dia_pct | 0.434 | 0.2003 | 3.3 | 3.5 | 0.368 | 0.471 | no |
| rsi | 0.436 | 0.1906 | 61.3 | 66.7 | 0.275 | 0.541 | no |

## Rompió piso (SMA200): 75 casos (38 ganan vs SPY, 37 pierden), 28 dias distintos, mediana vs SPY 0.95

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.717 | 0.0017 | -19.65 | -29.1 | 0.807 | 0.621 | SI |
| radar_score | 0.642 | 0.0407 | 49.8 | 45.3 | 0.73 | 0.51 | no |
| rsi | 0.632 | 0.047 | 49.4 | 44.8 | 0.456 | 0.792 | no |
| rs_score | 0.63 | 0.0586 | 53.15 | 41.3 | 0.49 | 0.708 | no |
| pendiente_ok | 0.383 | 0.0123 | 0.0 | 0.0 | 0.357 | 0.407 | no |
| apoyo_avwap | 0.56 | 0.3079 | 1.0 | 1.0 | 0.586 | 0.556 | no |

## Sacudón, sin definición clara: 75 casos (39 ganan vs SPY, 36 pierden), 24 dias distintos, mediana vs SPY 0.43

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.706 | 0.0083 | -10.1 | -28.2 | 0.83 | 0.652 | no |
| var_spy_dia_pct | 0.568 | 0.3669 | -0.11 | -0.26 | 0.534 | 0.56 | no |
| rsi | 0.548 | 0.4695 | 48.9 | 46.65 | 0.338 | 0.689 | no |
| pendiente_ok | 0.548 | 0.5538 | 0.0 | 0.0 | 0.727 | 0.47 | no |
| vol_rel | 0.468 | 0.6391 | 0.12 | 0.12 | 0.358 | 0.561 | no |
| rs_score | 0.47 | 0.6604 | 55.5 | 57.55 | 0.498 | 0.448 | no |

## Líder apoyando en soporte: 57 casos (17 ganan vs SPY, 40 pierden), 27 dias distintos, mediana vs SPY -5.78

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.71 | 0.015 | 0.31 | -0.25 | 0.738 | 0.699 | no |
| vol_rel | 0.36 | 0.0986 | 0.1 | 0.33 | 0.348 | 0.402 | no |
| rs_score | 0.37 | 0.1273 | 85.3 | 89.85 | 0.401 | 0.42 | no |
| rsi | 0.376 | 0.1426 | 39.3 | 45.25 | 0.275 | 0.551 | no |
| dist_max52w_pct | 0.61 | 0.2193 | -13.1 | -13.2 | 0.778 | 0.435 | no |
| radar_score | 0.557 | 0.5012 | 61.0 | 56.7 | 0.695 | 0.355 | no |

## Gap alcista, ahora con volumen: 29 casos (13 ganan vs SPY, 16 pierden), 14 dias distintos, mediana vs SPY -1.4

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.716 | 0.055 | -2.1 | -11.6 | 0.74 | 0.705 | no |
| vol_rel | 0.325 | 0.11 | 0.38 | 1.09 | 0.417 | 0.259 | no |
| apoyo_avwap | 0.654 | 0.029 | 0.0 | 0.0 | 0.667 | 0.643 | no |
| rs_score | 0.361 | 0.2116 | 87.5 | 92.35 | 0.396 | 0.348 | no |
| var_spy_dia_pct | 0.361 | 0.2133 | 0.09 | 0.46 | 0.479 | 0.357 | no |
| var_dia_pct | 0.621 | 0.3069 | 4.1 | 3.4 | 0.734 | 0.5 | no |

## Rebote en EMA200 (experimental, solo en medición): 27 casos (12 ganan vs SPY, 15 pierden), 17 dias distintos, mediana vs SPY -2.16

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.336 | 0.1593 | 81.85 | 82.6 | 0.226 | 0.467 | no |
| radar_score | 0.372 | 0.3039 | 40.8 | 46.3 | 0.31 | 0.444 | no |

Sin analizar por muestra chica: Perdió EMA200 tras rebote - stop sugerido (17)
