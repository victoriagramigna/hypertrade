# Estudio de bases planas -- consolidaciones estrechas en tendencia

Universo: 346 activos. Yahoo del 2024-12-02 al 2026-12-02. Base de 20 ruedas, todo calculado con datos hasta la rueda anterior a la ruptura. Operacion simulada: entrada al cierre de la ruptura; salida al tocar el stop con el MINIMO del dia (al stop, o a la apertura si abrio por debajo) o a las 20 ruedas. Exceso = retorno menos el de SPY (cierre) en la misma tenencia. Intervalos remuestreando DIAS completos.

## 1. Contexto de mercado (retorno medio a 20 ruedas, cualquier dia)

| Periodo | Dias | SPY % | Universo % |
|---|---|---|---|
| primera mitad | 114 | 1.73 | 2.64 |
| segunda mitad | 116 | -0.14 | -0.71 |
| 2025-T4 | 19 | 1.2 | 5.25 |
| 2026-T1 | 61 | 0.26 | 0.99 |
| 2026-T2 | 62 | 2.6 | 1.96 |
| 2026-T3 | 64 | 1.14 | 0.91 |
| 2026-T4 | 24 | -3.81 | -5.06 |

Corte de mitades: 2026-05-20.

## 2. Formas y CONTROL: todo el periodo

| Definicion | Casos | Dias | Riesgo % | % toco stop | Retorno % | Exceso vs SPY % [IC95 por dias] | % ganadoras | R |
|---|---|---|---|---|---|---|---|---|
| PLANA rango <= 10% · SB | 352 | 135 | 8.3 | 17.9 | 0.99 | 0.72 [-0.33, 1.71] | 52.0 | 0.12 |
| PLANA rango <= 10% · S10L | 352 | 135 | 6.6 | 28.4 | 0.92 | 0.65 [-0.4, 1.66] | 50.6 | 0.14 |
| PLANA rango <= 10% · F8 | 352 | 135 | 8.0 | 19.9 | 0.86 | 0.66 [-0.4, 1.67] | 51.7 | 0.11 |
| PLANA_AJ + rango <= 5x ATR% · SB | 313 | 131 | 8.1 | 19.5 | 0.55 | 0.23 [-0.79, 1.23] | 48.9 | 0.07 |
| PLANA_AJ + rango <= 5x ATR% · S10L | 313 | 131 | 6.8 | 29.4 | 0.52 | 0.24 [-0.75, 1.21] | 47.3 | 0.04 |
| PLANA_AJ + rango <= 5x ATR% · F8 | 313 | 131 | 8.0 | 20.1 | 0.45 | 0.2 [-0.84, 1.22] | 48.6 | 0.06 |
| PLANA_SECA + volumen seco · SB | 246 | 111 | 8.3 | 17.9 | 0.65 | 0.24 [-0.94, 1.34] | 49.2 | 0.08 |
| PLANA_SECA + volumen seco · S10L | 246 | 111 | 6.5 | 32.5 | 0.56 | 0.17 [-0.99, 1.27] | 47.2 | 0.08 |
| PLANA_SECA + volumen seco · F8 | 246 | 111 | 8.0 | 20.7 | 0.6 | 0.24 [-0.97, 1.35] | 49.6 | 0.08 |
| PLANA_PL + plantilla · SB | 158 | 95 | 9.0 | 19.0 | 0.74 | 0.25 [-1.14, 1.62] | 53.8 | 0.08 |
| PLANA_PL + plantilla · S10L | 158 | 95 | 7.3 | 30.4 | 0.6 | 0.13 [-1.2, 1.46] | 50.6 | 0.11 |
| PLANA_PL + plantilla · F8 | 158 | 95 | 8.0 | 25.3 | 0.47 | 0.13 [-1.22, 1.54] | 51.9 | 0.06 |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | 760 | 208 | 13.1 | 26.3 | 0.8 | 0.28 [-0.97, 1.51] | 49.9 | 0.08 |
| CONTROL ruptura de 20 ruedas sin base plana · F8 | 760 | 208 | 8.0 | 42.2 | 0.78 | 0.36 [-0.65, 1.42] | 44.1 | 0.1 |

## 3. Por mitad del periodo (exceso vs SPY %)

| Definicion | primera (casos) | segunda (casos) |
|---|---|---|
| PLANA rango <= 10% · S10L | 0.89 (197) | 0.34 (155) |
| PLANA rango <= 10% · SB | 1.01 (197) | 0.34 (155) |
| PLANA_AJ + rango <= 5x ATR% · S10L | 0.28 (163) | 0.2 (150) |
| PLANA_AJ + rango <= 5x ATR% · SB | 0.29 (163) | 0.16 (150) |
| PLANA_SECA + volumen seco · S10L | 0.64 (135) | -0.4 (111) |
| PLANA_SECA + volumen seco · SB | 0.73 (135) | -0.35 (111) |
| PLANA_PL + plantilla · S10L | 0.46 (88) | -0.29 (70) |
| PLANA_PL + plantilla · SB | 0.71 (88) | -0.34 (70) |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | 2.41 (449) | -2.79 (311) |

## 4. Segun el regimen del mercado el dia de la ruptura (exceso vs SPY %)

| Definicion | SPY sobre su media de 50 (casos) | SPY bajo su media de 50 (casos) |
|---|---|---|
| PLANA rango <= 10% · S10L | 0.79 (300) | -0.17 (52) |
| PLANA rango <= 10% · SB | 0.82 (300) | 0.11 (52) |
| PLANA_AJ + rango <= 5x ATR% · S10L | 0.49 (267) | -1.22 (46) |
| PLANA_AJ + rango <= 5x ATR% · SB | 0.48 (267) | -1.21 (46) |
| PLANA_SECA + volumen seco · S10L | 0.18 (212) | 0.12 (34) |
| PLANA_SECA + volumen seco · SB | 0.22 (212) | 0.39 (34) |
| PLANA_PL + plantilla · S10L | 0.84 (136) | -4.27 (22) |
| PLANA_PL + plantilla · SB | 0.91 (136) | -3.85 (22) |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | 0.6 (630) | -1.25 (130) |

## 5. Por trimestre, stop S10L (exceso vs SPY %, casos)

| Definicion | 2025-T4 | 2026-T1 | 2026-T2 | 2026-T3 | 2026-T4 |
|---|---|---|---|---|---|
| PLANA rango <= 10% | 2.58 (44) | 2.58 (109) | -2.4 (79) | -2.01 (82) | 4.94 (38) |
| PLANA_AJ + rango <= 5x ATR% | 2.53 (31) | 1.85 (93) | -2.09 (75) | -2.1 (80) | 4.41 (34) |
| PLANA_SECA + volumen seco | 3.71 (28) | 2.72 (69) | -3.6 (55) | -2.21 (72) | 4.89 (22) |
| PLANA_PL + plantilla | 3.84 (16) | 1.53 (55) | -1.54 (36) | -3.2 (33) | 1.99 (18) |
| CONTROL ruptura de 20 ruedas sin base plana | 4.47 (81) | 1.66 (231) | -0.07 (240) | -2.3 (131) | -2.77 (77) |

## 6. Volumen de la ruptura, stop S10L (exceso vs SPY %)

| Definicion | Condicion | Casos | Retorno % | Exceso % | % ganadoras |
|---|---|---|---|---|---|
| PLANA rango <= 10% · S10L | vol>=1.0x | 180 | 1.63 | 1.73 | 54.4 |
| PLANA rango <= 10% · S10L | vol>=1.5x | 46 | 1.72 | 2.44 | 54.3 |
| PLANA rango <= 10% · S10L | vol>=2.0x | 16 | 2.43 | 2.45 | 68.8 |
| PLANA_AJ + rango <= 5x ATR% · S10L | vol>=1.0x | 157 | 1.09 | 1.12 | 52.2 |
| PLANA_AJ + rango <= 5x ATR% · S10L | vol>=1.5x | 43 | 1.94 | 2.49 | 55.8 |
| PLANA_AJ + rango <= 5x ATR% · S10L | vol>=2.0x | 16 | 1.78 | 1.58 | 62.5 |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | vol>=1.0x | 415 | 0.53 | 0.32 | 49.9 |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | vol>=1.5x | 169 | 0.36 | -0.12 | 49.1 |
| CONTROL ruptura de 20 ruedas sin base plana · S10L | vol>=2.0x | 69 | -1.55 | -1.69 | 47.8 |

## 7. PLANA con el piso de la base como stop (SB): por riesgo al stop

| Grupo | Casos | Riesgo % | % toco stop | Retorno % | Exceso % | R |
|---|---|---|---|---|---|---|
| riesgo <=5% | 25 | 4.1 | 32.0 | 0.16 | 0.93 | 0.06 |
| riesgo 5-8% | 129 | 6.7 | 20.2 | 0.68 | 0.54 | 0.09 |
| riesgo 8-10% | 132 | 9.1 | 15.9 | 1.34 | 0.81 | 0.16 |
| riesgo >10% | 66 | 11.4 | 12.1 | 1.19 | 0.81 | 0.12 |

## 8. Sensibilidad a N (largo de la base) y al rango maximo (exceso vs SPY %, stop S10L, casos)

| Definicion | N=20, rango 10% (principal) | N=15, rango 10% | N=25, rango 10% | N=20, rango 8% | N=20, rango 12% |
|---|---|---|---|---|---|
| PLANA rango <= 10% | 0.65 (352) | 0.69 (474) | 0.97 (250) | 0.67 (223) | 1.01 (476) |
| PLANA_AJ + rango <= 5x ATR% | 0.24 (313) | 0.44 (456) | 0.71 (208) | 0.46 (208) | 0.5 (412) |
| PLANA_SECA + volumen seco | 0.17 (246) | 0.59 (341) | 0.51 (169) | 0.57 (148) | 1.01 (336) |
| PLANA_PL + plantilla | 0.13 (158) | 0.64 (243) | 0.68 (93) | 0.74 (80) | 0.43 (250) |
| CONTROL ruptura de 20 ruedas sin base plana | 0.28 (760) | 0.41 (690) | 0.49 (821) | 0.57 (866) | 0.16 (634) |

## 9. Bases planas vigentes hoy, sin romper el pivote (40)

| Ticker | Rango % | Cierre | Pivote | Piso | A pivote % | Volumen seco | Plantilla 9/9 |
|---|---|---|---|---|---|---|---|
| XLU | 4.3 | 44.54 | 44.55 | 42.63 | 0.0 | si | no |
| SBUX | 8.6 | 111.6 | 111.7 | 102.09 | 0.1 | si | no |
| DEO | 7.2 | 103.63 | 103.81 | 96.31 | 0.2 | si | si |
| SPOT | 9.7 | 631.06 | 635.0 | 573.13 | 0.6 | si | si |
| PG | 7.1 | 173.24 | 174.56 | 162.13 | 0.8 | si | no |
| DD | 9.7 | 157.44 | 158.87 | 143.49 | 0.9 | no | si |
| XLY | 8.9 | 121.61 | 122.92 | 112.03 | 1.1 | no | no |
| COST | 9.2 | 1088.42 | 1101.3 | 1000.4 | 1.2 | no | si |
| MA | 8.5 | 672.66 | 681.99 | 624.11 | 1.4 | si | si |
| ADP | 7.7 | 315.02 | 319.92 | 295.15 | 1.6 | no | si |
| UNP | 7.6 | 304.46 | 309.86 | 286.25 | 1.8 | no | si |
| FDX | 9.3 | 325.62 | 332.0 | 301.17 | 2.0 | si | no |
| RSP | 7.7 | 219.85 | 224.2 | 206.86 | 2.0 | no | no |
| MMM | 9.7 | 191.99 | 196.08 | 177.07 | 2.1 | si | si |
| XLP | 4.9 | 91.44 | 93.48 | 88.87 | 2.2 | no | no |
| MRSH | 7.7 | 214.24 | 219.1 | 202.14 | 2.3 | si | si |
| V | 9.2 | 431.01 | 441.41 | 400.74 | 2.4 | no | si |
| LIN | 6.3 | 521.34 | 533.94 | 500.26 | 2.4 | no | no |
| MDLZ | 6.1 | 67.22 | 68.92 | 64.69 | 2.5 | no | si |
| WELL | 5.0 | 245.13 | 251.26 | 238.59 | 2.5 | no | si |
| GILD | 8.7 | 175.38 | 179.68 | 164.0 | 2.5 | no | si |
| ECL | 7.9 | 310.71 | 318.93 | 293.72 | 2.6 | si | no |
| AAPL | 6.3 | 351.01 | 360.83 | 338.04 | 2.8 | no | si |
| AIG | 7.4 | 81.56 | 83.91 | 77.73 | 2.9 | si | no |
| TRV | 7.7 | 406.01 | 418.0 | 385.68 | 3.0 | si | si |
| SHW | 8.9 | 358.37 | 370.37 | 337.43 | 3.3 | no | no |
| XLRE | 6.5 | 43.81 | 45.34 | 42.4 | 3.5 | no | no |
| WMT | 7.6 | 128.15 | 133.19 | 123.03 | 3.9 | no | no |
| LLY | 9.7 | 1419.08 | 1475.25 | 1331.6 | 4.0 | no | si |
| MO | 8.6 | 76.81 | 79.97 | 73.12 | 4.1 | si | si |
| BRK-B | 6.3 | 573.03 | 596.92 | 559.61 | 4.2 | si | no |
| CL | 6.7 | 97.6 | 101.81 | 94.98 | 4.3 | no | si |
| XLV | 8.1 | 184.28 | 192.32 | 176.71 | 4.4 | no | si |
| KMB | 7.3 | 108.01 | 112.91 | 104.68 | 4.5 | si | no |
| ABBV | 7.6 | 289.7 | 302.98 | 279.88 | 4.6 | no | si |
| XLF | 9.3 | 57.38 | 60.04 | 54.43 | 4.6 | no | no |
| KO | 7.5 | 95.42 | 100.0 | 92.49 | 4.8 | no | si |
| TMO | 9.1 | 693.08 | 727.56 | 661.6 | 5.0 | si | si |
| AVY | 7.7 | 184.44 | 195.34 | 180.23 | 5.9 | si | no |
| FMX | 7.9 | 126.41 | 133.98 | 123.33 | 6.0 | si | no |

## Como leerlo

- Una forma aporta algo si su exceso le gana al del CONTROL con el mismo stop (S10L o F8), se repite en las dos mitades y en distintos regimenes, y su intervalo no incluye el cero.
- Con menos de 30 casos (o menos de 30 dias) no concluir nada.
- SB (piso de la base) no se puede comparar con el CONTROL: tiene otro riesgo. Se mira por su R y por tramos de riesgo.
- Riesgos conocidos: ~1 anio de eventos y un solo regimen; universo actual (supervivencia); RS y plantilla con proxy propio; entrada al cierre de la ruptura (en la practica se puede comprar antes, intradia); umbrales (N=20, 10%, 5x ATR, 95%) elegidos por mi; sin costos. No es una recomendacion.
