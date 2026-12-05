# Perfil de las alertas que rindieron (2026-12-05)

Casos con resultado a 20 ruedas: 1212. Exploratorio: genera hipotesis, no reglas. Informativo.

Candidato = p < 0.0038 (corregido por 13 datos), |AUC-0.5| >= 0.15, misma direccion en las dos mitades por fecha.
AUC 0.5 = no distingue; mayor a 0.5 = los que ganaron tenian MAS de ese dato.

## TODAS: 1212 casos (574 ganan vs SPY, 638 pierden), 37 dias distintos, mediana vs SPY -0.52

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.401 | 0.0003 | 64.7 | 73.85 | 0.412 | 0.388 | no |
| dist_max52w_pct | 0.593 | 0.0003 | -9.8 | -14.15 | 0.632 | 0.56 | no |
| vol_rel | 0.43 | 0.0003 | 0.21 | 0.28 | 0.435 | 0.422 | no |
| var_spy_dia_pct | 0.436 | 0.0003 | -0.01 | 0.15 | 0.447 | 0.43 | no |
| pendiente_ok | 0.438 | 0.0003 | 0.0 | 1.0 | 0.471 | 0.416 | no |
| apoyo_avwap | 0.545 | 0.001 | 1.0 | 1.0 | 0.587 | 0.511 | no |

## Confluencia Alcista: 319 casos (138 ganan vs SPY, 181 pierden), 31 dias distintos, mediana vs SPY -1.8

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| regimen_score | 0.38 | 0.0003 | 62.0 | 63.0 | 0.473 | 0.336 | no |
| radar_score | 0.404 | 0.0037 | 52.8 | 57.7 | 0.463 | 0.346 | no |
| rs_score | 0.411 | 0.0073 | 69.95 | 76.1 | 0.382 | 0.434 | no |
| dist_max52w_pct | 0.559 | 0.0723 | -7.8 | -8.8 | 0.609 | 0.522 | no |
| var_spy_dia_pct | 0.441 | 0.0596 | 0.01 | 0.15 | 0.457 | 0.4 | no |
| pendiente_ok | 0.445 | 0.0113 | 1.0 | 1.0 | 0.444 | 0.446 | no |

## Recién cruzó, sin confirmar: 294 casos (161 ganan vs SPY, 133 pierden), 36 dias distintos, mediana vs SPY 1.54

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.34 | 0.0003 | 0.03 | 0.35 | 0.331 | 0.351 | SI |
| dist_max52w_pct | 0.608 | 0.0027 | -11.5 | -17.5 | 0.728 | 0.529 | no |
| vol_rel | 0.416 | 0.0123 | 0.18 | 0.29 | 0.455 | 0.378 | no |
| rsi | 0.578 | 0.025 | 55.1 | 53.4 | 0.391 | 0.726 | no |
| regimen_score | 0.569 | 0.06 | 63.5 | 61.0 | 0.57 | 0.574 | no |
| apoyo_avwap | 0.555 | 0.003 | 1.0 | 1.0 | 0.62 | 0.514 | no |

## Confirmado: 181 casos (97 ganan vs SPY, 84 pierden), 32 dias distintos, mediana vs SPY 0.75

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.695 | 0.0003 | -9.85 | -18.0 | 0.812 | 0.601 | SI |
| var_spy_dia_pct | 0.363 | 0.0037 | 0.04 | 0.32 | 0.419 | 0.293 | no |
| vol_rel | 0.386 | 0.006 | 0.28 | 0.42 | 0.378 | 0.383 | no |
| regimen_score | 0.609 | 0.0147 | 66.0 | 62.0 | 0.579 | 0.611 | no |
| apoyo_avwap | 0.609 | 0.0027 | 1.0 | 1.0 | 0.627 | 0.595 | no |
| rsi | 0.608 | 0.0103 | 53.3 | 50.95 | 0.455 | 0.744 | no |

## Gap alcista con macrotendencia: 149 casos (54 ganan vs SPY, 95 pierden), 34 dias distintos, mediana vs SPY -5.65

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.362 | 0.005 | 82.6 | 92.5 | 0.296 | 0.414 | no |
| radar_score | 0.384 | 0.015 | 47.25 | 52.9 | 0.339 | 0.433 | no |
| regimen_score | 0.386 | 0.0267 | 62.0 | 66.0 | 0.367 | 0.405 | no |
| var_spy_dia_pct | 0.418 | 0.1253 | 0.09 | 0.26 | 0.327 | 0.452 | no |
| dist_max52w_pct | 0.58 | 0.13 | -4.0 | -9.4 | 0.403 | 0.646 | no |
| var_dia_pct | 0.43 | 0.1979 | 3.3 | 3.5 | 0.402 | 0.45 | no |

## Sacudón, sin definición clara: 75 casos (39 ganan vs SPY, 36 pierden), 24 dias distintos, mediana vs SPY 0.43

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.706 | 0.0047 | -10.1 | -28.2 | 0.83 | 0.652 | no |
| var_spy_dia_pct | 0.568 | 0.3522 | -0.11 | -0.26 | 0.534 | 0.56 | no |
| rsi | 0.548 | 0.4868 | 48.9 | 46.65 | 0.338 | 0.689 | no |
| pendiente_ok | 0.548 | 0.5472 | 0.0 | 0.0 | 0.727 | 0.47 | no |
| vol_rel | 0.468 | 0.6341 | 0.12 | 0.12 | 0.358 | 0.561 | no |
| rs_score | 0.47 | 0.6611 | 55.5 | 57.55 | 0.498 | 0.448 | no |

## Rompió piso (SMA200): 73 casos (38 ganan vs SPY, 35 pierden), 26 dias distintos, mediana vs SPY 2.02

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.727 | 0.0007 | -19.65 | -29.5 | 0.807 | 0.639 | SI |
| radar_score | 0.649 | 0.029 | 49.8 | 44.8 | 0.73 | 0.528 | no |
| rsi | 0.642 | 0.041 | 49.4 | 44.8 | 0.456 | 0.814 | no |
| rs_score | 0.624 | 0.0716 | 53.15 | 41.3 | 0.49 | 0.709 | no |
| pendiente_ok | 0.388 | 0.0323 | 0.0 | 0.0 | 0.357 | 0.416 | no |
| apoyo_avwap | 0.572 | 0.3276 | 1.0 | 1.0 | 0.586 | 0.573 | no |

## Líder apoyando en soporte: 55 casos (15 ganan vs SPY, 40 pierden), 25 dias distintos, mediana vs SPY -7.18

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.691 | 0.0453 | 0.08 | -0.25 | 0.744 | 0.667 | no |
| rs_score | 0.322 | 0.0407 | 84.4 | 89.85 | 0.43 | 0.26 | no |
| vol_rel | 0.345 | 0.081 | 0.1 | 0.33 | 0.352 | 0.353 | no |
| rsi | 0.348 | 0.0813 | 39.2 | 45.25 | 0.185 | 0.51 | no |
| dist_max52w_pct | 0.589 | 0.3412 | -15.5 | -13.2 | 0.774 | 0.423 | no |
| regimen_score | 0.574 | 0.4412 | 63.0 | 63.0 | 0.482 | 0.65 | no |

## Gap alcista, ahora con volumen: 28 casos (13 ganan vs SPY, 15 pierden), 13 dias distintos, mediana vs SPY -1.25

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.723 | 0.0437 | -2.1 | -12.5 | 0.74 | 0.724 | no |
| var_spy_dia_pct | 0.318 | 0.1106 | 0.09 | 0.52 | 0.479 | 0.265 | no |
| vol_rel | 0.346 | 0.1813 | 0.38 | 1.0 | 0.417 | 0.296 | no |
| apoyo_avwap | 0.654 | 0.0377 | 0.0 | 0.0 | 0.667 | 0.643 | no |
| rs_score | 0.374 | 0.2599 | 87.5 | 89.0 | 0.396 | 0.378 | no |
| var_dia_pct | 0.621 | 0.3049 | 4.1 | 3.4 | 0.734 | 0.5 | no |

Sin analizar por muestra chica: Perdió EMA200 tras rebote - stop sugerido (16), Rebote en EMA200 (experimental, solo en medición) (22)
