# Perfil de las alertas que rindieron (2026-11-28)

Casos con resultado a 20 ruedas: 1077. Exploratorio: genera hipotesis, no reglas. Informativo.

Candidato = p < 0.0038 (corregido por 13 datos), |AUC-0.5| >= 0.15, misma direccion en las dos mitades por fecha.
AUC 0.5 = no distingue; mayor a 0.5 = los que ganaron tenian MAS de ese dato.

## TODAS: 1077 casos (516 ganan vs SPY, 561 pierden), 32 dias distintos, mediana vs SPY -0.43

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.386 | 0.0003 | 64.6 | 74.9 | 0.398 | 0.376 | no |
| dist_max52w_pct | 0.598 | 0.0003 | -9.8 | -14.15 | 0.632 | 0.575 | no |
| pendiente_ok | 0.421 | 0.0003 | 0.0 | 1.0 | 0.49 | 0.378 | no |
| var_spy_dia_pct | 0.423 | 0.0003 | -0.03 | 0.15 | 0.427 | 0.422 | no |
| vol_rel | 0.432 | 0.0003 | 0.21 | 0.28 | 0.419 | 0.443 | no |
| apoyo_avwap | 0.552 | 0.0007 | 1.0 | 1.0 | 0.599 | 0.52 | no |

## Confluencia Alcista: 290 casos (125 ganan vs SPY, 165 pierden), 26 dias distintos, mediana vs SPY -2.37

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| regimen_score | 0.365 | 0.0007 | 63.0 | 65.0 | 0.45 | 0.32 | no |
| rs_score | 0.404 | 0.004 | 70.0 | 77.0 | 0.387 | 0.416 | no |
| radar_score | 0.411 | 0.009 | 53.1 | 57.6 | 0.495 | 0.33 | no |
| var_spy_dia_pct | 0.418 | 0.0147 | -0.03 | 0.15 | 0.474 | 0.34 | no |
| dist_max52w_pct | 0.566 | 0.056 | -7.8 | -8.8 | 0.621 | 0.518 | no |
| vol_rel | 0.44 | 0.0743 | 0.1 | 0.13 | 0.431 | 0.45 | no |

## Recién cruzó, sin confirmar: 259 casos (144 ganan vs SPY, 115 pierden), 31 dias distintos, mediana vs SPY 2.37

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| var_spy_dia_pct | 0.295 | 0.0003 | -0.04 | 0.32 | 0.313 | 0.281 | SI |
| dist_max52w_pct | 0.628 | 0.0013 | -11.35 | -17.5 | 0.733 | 0.569 | no |
| rsi | 0.583 | 0.018 | 54.7 | 51.1 | 0.342 | 0.747 | no |
| vol_rel | 0.425 | 0.0363 | 0.18 | 0.29 | 0.468 | 0.39 | no |
| regimen_score | 0.563 | 0.1013 | 65.0 | 63.0 | 0.605 | 0.555 | no |
| apoyo_avwap | 0.561 | 0.0003 | 1.0 | 1.0 | 0.622 | 0.525 | no |

## Confirmado: 168 casos (93 ganan vs SPY, 75 pierden), 28 dias distintos, mediana vs SPY 0.9

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.707 | 0.0003 | -9.8 | -17.0 | 0.84 | 0.6 | SI |
| rsi | 0.628 | 0.0053 | 53.3 | 50.1 | 0.419 | 0.804 | no |
| var_spy_dia_pct | 0.385 | 0.0157 | 0.02 | 0.24 | 0.415 | 0.328 | no |
| apoyo_avwap | 0.609 | 0.0023 | 1.0 | 1.0 | 0.647 | 0.578 | no |
| vol_rel | 0.393 | 0.021 | 0.26 | 0.38 | 0.403 | 0.367 | no |
| regimen_score | 0.599 | 0.033 | 67.0 | 62.0 | 0.634 | 0.574 | no |

## Gap alcista con macrotendencia: 128 casos (43 ganan vs SPY, 85 pierden), 28 dias distintos, mediana vs SPY -7.72

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.321 | 0.002 | 83.6 | 93.1 | 0.296 | 0.354 | SI |
| var_spy_dia_pct | 0.366 | 0.0253 | -0.06 | 0.18 | 0.327 | 0.419 | no |
| radar_score | 0.373 | 0.022 | 47.7 | 53.8 | 0.339 | 0.415 | no |
| rsi | 0.392 | 0.0423 | 60.4 | 67.1 | 0.241 | 0.496 | no |
| regimen_score | 0.405 | 0.1126 | 65.0 | 68.0 | 0.367 | 0.409 | no |
| var_dia_pct | 0.413 | 0.1383 | 3.2 | 3.4 | 0.402 | 0.436 | no |

## Sacudón, sin definición clara: 70 casos (37 ganan vs SPY, 33 pierden), 22 dias distintos, mediana vs SPY 0.91

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.72 | 0.004 | -10.0 | -26.5 | 0.83 | 0.672 | no |
| var_spy_dia_pct | 0.586 | 0.2652 | -0.06 | -0.23 | 0.534 | 0.588 | no |
| radar_score | 0.556 | 0.4142 | 47.0 | 44.3 | 0.567 | 0.525 | no |
| rsi | 0.551 | 0.4708 | 48.9 | 46.4 | 0.338 | 0.713 | no |
| pendiente_ok | 0.548 | 0.5235 | 0.0 | 0.0 | 0.727 | 0.461 | no |
| rs_score | 0.47 | 0.6801 | 59.2 | 58.7 | 0.498 | 0.45 | no |

## Rompió piso (SMA200): 64 casos (34 ganan vs SPY, 30 pierden), 22 dias distintos, mediana vs SPY 2.08

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| dist_max52w_pct | 0.744 | 0.0017 | -18.25 | -29.3 | 0.83 | 0.635 | SI |
| radar_score | 0.665 | 0.0243 | 44.95 | 41.9 | 0.764 | 0.529 | no |
| rs_score | 0.652 | 0.0387 | 53.15 | 40.75 | 0.492 | 0.789 | no |
| pendiente_ok | 0.351 | 0.004 | 0.0 | 0.0 | 0.357 | 0.344 | no |
| rsi | 0.622 | 0.095 | 49.4 | 45.8 | 0.429 | 0.795 | no |
| apoyo_avwap | 0.589 | 0.1846 | 1.0 | 0.5 | 0.577 | 0.594 | no |

## Líder apoyando en soporte: 47 casos (14 ganan vs SPY, 33 pierden), 20 dias distintos, mediana vs SPY -8.54

| Dato | AUC | p | mediana ganan | mediana pierden | mitad 1 | mitad 2 | candidato |
|---|---|---|---|---|---|---|---|
| rs_score | 0.29 | 0.0257 | 84.15 | 90.1 | 0.545 | 0.182 | no |
| rsi | 0.294 | 0.0267 | 38.9 | 45.6 | 0.141 | 0.441 | no |
| var_spy_dia_pct | 0.682 | 0.0713 | 0.03 | -0.3 | 0.732 | 0.664 | no |
| vol_rel | 0.325 | 0.0653 | 0.1 | 0.35 | 0.399 | 0.273 | no |
| dist_max52w_pct | 0.586 | 0.3879 | -16.55 | -14.3 | 0.714 | 0.436 | no |
| radar_score | 0.534 | 0.7118 | 57.8 | 57.2 | 0.859 | 0.073 | no |

Sin analizar por muestra chica: Perdió EMA200 tras rebote - stop sugerido (15), Gap alcista, ahora con volumen (18), Rebote en EMA200 (experimental, solo en medición) (18)
