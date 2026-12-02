"""
Estudio de BASES PLANAS -- consolidaciones estrechas (rango lateral ajustado) en tendencia.

Aparte y aditivo: NO toca el radar, la app, la Watchlist VCP, las Bases VCP reales ni la Auditoria. Se corre a
mano desde Actions ("Estudio base plana"). Baja ~2 anios de apertura/maximo/minimo/cierre/volumen de Yahoo y
escribe data/estudio_base_plana.json y data/estudio_base_plana_resumen.md.

Definicion (todo con datos hasta la rueda ANTERIOR a la ruptura; nunca se mira el futuro):
  * Base = ultimas N ruedas (N=20). Pivote = maximo del dia (High) de la base. Piso = minimo del dia (Low).
  * Rango = (pivote - piso) / pivote. PLANA: rango <= 10%.
  * En tendencia: cierre >= 95% del maximo de 52 semanas, sobre la media de 50 y fuerza relativa (proxy propio) en el percentil >= 50.
  * Entrada: primer cierre sobre el pivote (el cierre anterior estaba en o bajo el pivote).
Formas:
  PLANA      rango <= 10% (la definicion simple)
  PLANA_AJ   PLANA + rango <= 5 veces el ATR% de 14 ruedas (filtra los activos que son estrechos solo porque casi no se mueven)
  PLANA_SECA PLANA + volumen de 10 ruedas menor al de 50 ruedas (secado de volumen)
  PLANA_PL   PLANA + plantilla de tendencia (9 condiciones, proxy propio)
CONTROL = ruptura del maximo de cierre de 20 ruedas en tendencia, SIN base plana (igual que la BASE del estudio VCP v4).
Stops comparables: SB (piso de la base), S10L (minimo de las ultimas 10 ruedas), F8 (8% bajo la entrada).
Operacion simulada: entrada al cierre de la ruptura; salida al tocar el stop con el MINIMO del dia (al stop, o a la
apertura si abrio por debajo) o a las 20 ruedas. Exceso = retorno menos el de SPY (cierre) en la misma tenencia.
Limitaciones: universo actual (sesgo de supervivencia), ~1 anio de eventos en un solo regimen, RS y plantilla con
proxy propio, entrada al cierre de la ruptura, umbrales (N, 10%, 5x ATR, 95%) elegidos por mi, sin costos.
No es una recomendacion.
"""
import json, logging, sys
import numpy as np
import pandas as pd

sys.path.insert(0, "scripts")
import estudio_vcp_volumen as v1
import estudio_vcp_v2 as v2
import estudio_vcp_v3 as v3
import estudio_vcp_v4 as v4

log = logging.getLogger("radar.estudio_base_plana")
RUTA_JSON = "data/estudio_base_plana.json"
RUTA_MD = "data/estudio_base_plana_resumen.md"

N_PRINCIPAL = 20
RANGO_PRINCIPAL = 10.0
AJUSTE_MAX = 5.0          # rango / ATR% maximo para PLANA_AJ
CERCA = 0.95
HORIZONTE = 20
SEPARACION = 20
MIN_HIST = 252
FORMAS = ["PLANA", "PLANA_AJ", "PLANA_SECA", "PLANA_PL", "CONTROL"]
STOPS = ["SB", "S10L", "F8"]
SENS_N = (15, 25)
SENS_RANGO = (8.0, 12.0)


def _atr_pct(H, L, C, n=14):
    pc = C.shift(1)
    tr = pd.concat([(H - L).stack(), (H - pc).abs().stack(), (L - pc).abs().stack()], axis=1).max(axis=1).unstack()
    tr = tr.reindex(index=C.index, columns=C.columns)
    return tr.rolling(n).mean() / C * 100


def _niveles(O, H, L, C, N):
    """Todo desplazado una rueda: lo que se sabia al cierre anterior a la rueda j."""
    mxh = H.rolling(N).max()
    mnl = L.rolling(N).min()
    piv = mxh.shift(1)
    piso = mnl.shift(1)
    rango = ((mxh - mnl) / mxh * 100).shift(1)
    return piv, piso, rango


def _simular(O, L, C, j, entrada, nivel, spyv):
    fut = L[j + 1:j + HORIZONTE + 1]
    bajo = np.where(fut <= nivel)[0]
    if len(bajo):
        k = int(bajo[0]) + 1
        px = min(nivel, O[j + k])
    else:
        k, px = HORIZONTE, C[j + HORIZONTE]
    ret = (px / entrada - 1) * 100
    return k, ret, ret - (spyv[j + k] / spyv[j] - 1) * 100, bool(len(bajo))


def _eventos(O, H, L, C, S, pl, spy, N, rango_max):
    idx = C.index
    spyv = spy.reindex(idx).values
    spy_sobre = (spy > spy.rolling(50).mean()).reindex(idx).fillna(False).values
    piv, piso, rango = _niveles(O, H, L, C, N)
    atr = _atr_pct(H, L, C).shift(1)
    cerca = (C.shift(1) >= CERCA * C.shift(1).rolling(252).max())
    sobre = (C.shift(1) > C.shift(1).rolling(50).mean())
    rs_ok = S["tendencia"].shift(1).fillna(False).astype(bool)      # cerca de max 52s, sobre media de 50 y RS >= percentil
    tend = (cerca & sobre & rs_ok)
    seca = S["seca"].shift(1).fillna(False).astype(bool)
    plp = pl.shift(1).fillna(False).astype(bool)
    rup = (C > piv) & (C.shift(1) <= piv)
    plana = rup & tend & (rango <= rango_max)
    aj = plana & (rango <= AJUSTE_MAX * atr)
    sec = plana & seca
    pla = plana & plp
    rup20 = tend & (C > C.shift(1).rolling(20).max())
    control = rup20 & ~(rango <= rango_max)
    M = {"PLANA": plana, "PLANA_AJ": aj, "PLANA_SECA": sec, "PLANA_PL": pla, "CONTROL": control}
    filas = []
    n = len(idx)
    for forma, mat in M.items():
        for t in C.columns:
            m = mat[t].fillna(False).values
            o, h, l, c = O[t].values, H[t].values, L[t].values, C[t].values
            pv, ps, rg, vr = piv[t].values, piso[t].values, rango[t].values, S["volrel"][t].values
            sc = seca[t].values
            ultimo = -10 ** 9
            for j in np.where(m)[0]:
                if j < MIN_HIST or j + HORIZONTE >= n or j - ultimo < SEPARACION:
                    continue
                if np.isnan(c[j]) or np.isnan(c[j + HORIZONTE]):
                    continue
                ultimo = j
                f = idx[j]
                entrada = c[j]
                niveles = {"S10L": float(np.min(l[j - 9:j + 1])), "F8": entrada * 0.92}
                if forma != "CONTROL" and np.isfinite(ps[j]):
                    niveles["SB"] = float(ps[j])
                for sk, nivel in niveles.items():
                    if not np.isfinite(nivel) or nivel >= entrada:
                        continue
                    riesgo = (entrada - nivel) / entrada * 100
                    k, ret, exc, parado = _simular(o, l, c, j, entrada, nivel, spyv)
                    filas.append(dict(forma=forma, stop=sk, ticker=t, fecha=f.strftime("%Y-%m-%d"),
                                      trimestre=f"{f.year}-T{(f.month - 1) // 3 + 1}",
                                      volrel=float(vr[j]) if pd.notna(vr[j]) else None, seca=bool(sc[j]),
                                      spy_sobre50=bool(spy_sobre[j]), riesgo=riesgo, parado=parado, ret=ret,
                                      exceso=exc, R=ret / riesgo, rango=float(rg[j]) if pd.notna(rg[j]) else None, dias=k))
    # candidatos de hoy: base plana vigente sin romper
    hoy = []
    j = n - 1
    for t in C.columns:
        mxh = float(np.nanmax(H[t].values[j - N + 1:j + 1])); mnl = float(np.nanmin(L[t].values[j - N + 1:j + 1]))
        c = float(C[t].values[j])
        if not np.isfinite(mxh) or mxh <= 0 or np.isnan(c):
            continue
        rg = (mxh - mnl) / mxh * 100
        c52 = float(np.nanmax(C[t].values[j - 251:j + 1]))
        m50 = float(np.nanmean(C[t].values[j - 49:j + 1]))
        tn = bool(S["tendencia"][t].values[j]) and c >= CERCA * c52 and c > m50
        if rg <= rango_max and tn and mnl < c <= mxh:
            a = atr[t].values[j] if j < n else None
            hoy.append(dict(ticker=t, rango_pct=round(rg, 1), pivote=round(mxh, 2), piso=round(mnl, 2), cierre=round(c, 2),
                            dist_pivote_pct=round((mxh / c - 1) * 100, 1), riesgo_pct=round((mxh - mnl) / mxh * 100, 1),
                            seca=bool(S["seca"][t].values[j]), plantilla=bool(pl[t].values[j])))
    return pd.DataFrame(filas), sorted(hoy, key=lambda x: x["dist_pivote_pct"])


def _analizar(df, C, spy):
    out = {"definiciones": {}, "mitades": {}, "regimen": {}, "trimestres": {}, "volumen": {}, "riesgo": {}}
    if df.empty:
        return out
    ini, fin = MIN_HIST, len(C) - HORIZONTE - 1
    corte = C.index[(ini + fin) // 2].strftime("%Y-%m-%d")
    out["corte_mitades"] = corte
    out["mercado"] = v3._mercado(C, spy, corte)
    for (f, s), g in df.groupby(["forma", "stop"]):
        k = f"{f}+{s}"
        out["definiciones"][k] = v3._res(g, ic=True)
        out["mitades"][k] = {"primera": v3._res(g[g["fecha"] < corte]), "segunda": v3._res(g[g["fecha"] >= corte])}
        out["regimen"][k] = {"SPY sobre su media de 50": v3._res(g[g["spy_sobre50"]]), "SPY bajo su media de 50": v3._res(g[~g["spy_sobre50"]])}
        out["trimestres"][k] = {q: v3._res(h) for q, h in g.groupby("trimestre")}
    for f in ("PLANA", "PLANA_AJ", "CONTROL"):
        g = df[(df["forma"] == f) & (df["stop"] == "S10L")]
        out["volumen"][f"{f}+S10L"] = {f"vol>={u}x": v3._res(g[g["volrel"].fillna(0) >= u]) for u in (1.0, 1.5, 2.0)}
    g = df[(df["forma"] == "PLANA") & (df["stop"] == "SB")]
    for nombre, m in (("riesgo <=5%", g["riesgo"] <= 5), ("riesgo 5-8%", (g["riesgo"] > 5) & (g["riesgo"] <= 8)),
                      ("riesgo 8-10%", (g["riesgo"] > 8) & (g["riesgo"] <= 10)), ("riesgo >10%", g["riesgo"] > 10)):
        out["riesgo"][nombre] = v3._res(g[m])
    return out


NOM = {"PLANA": "PLANA rango <= 10%", "PLANA_AJ": "PLANA_AJ + rango <= 5x ATR%", "PLANA_SECA": "PLANA_SECA + volumen seco",
       "PLANA_PL": "PLANA_PL + plantilla", "CONTROL": "CONTROL ruptura de 20 ruedas sin base plana"}


def _nom(k):
    f, s = k.split("+")
    return f"{NOM[f]} · {s}"


def _md(res, sens, hoy, nt, f0, f1):
    L = ["# Estudio de bases planas -- consolidaciones estrechas en tendencia", "",
         f"Universo: {nt} activos. Yahoo del {f0} al {f1}. Base de {N_PRINCIPAL} ruedas, todo calculado con datos hasta la rueda anterior a la ruptura. "
         "Operacion simulada: entrada al cierre de la ruptura; salida al tocar el stop con el MINIMO del dia (al stop, o a la apertura si abrio por debajo) o a las 20 ruedas. "
         "Exceso = retorno menos el de SPY (cierre) en la misma tenencia. Intervalos remuestreando DIAS completos.", "",
         "## 1. Contexto de mercado (retorno medio a 20 ruedas, cualquier dia)", "", "| Periodo | Dias | SPY % | Universo % |", "|---|---|---|---|"]
    for q, d in res["mercado"].items():
        L.append(f"| {q} | {d['dias']} | {d['spy_20r']} | {d['universo_20r']} |")
    L += ["", f"Corte de mitades: {res['corte_mitades']}.", "", "## 2. Formas y CONTROL: todo el periodo", "",
          "| Definicion | Casos | Dias | Riesgo % | % toco stop | Retorno % | Exceso vs SPY % [IC95 por dias] | % ganadoras | R |", "|---|---|---|---|---|---|---|---|---|"]
    for e in FORMAS:
        for s in STOPS:
            d = res["definiciones"].get(f"{e}+{s}")
            if d and d["n"]:
                L.append(f"| {_nom(e + '+' + s)} | {d['n']} | {d['dias']} | {d['riesgo']} | {d['pct_parado']} | {d['ret']} | {d['exceso']} {d.get('exceso_ic95') or ''} | {d['pct_gan']} | {d['R']} |")
    for titulo, clave, sub in (("3. Por mitad del periodo (exceso vs SPY %)", "mitades", ("primera", "segunda")),
                               ("4. Segun el regimen del mercado el dia de la ruptura (exceso vs SPY %)", "regimen", ("SPY sobre su media de 50", "SPY bajo su media de 50"))):
        L += ["", f"## {titulo}", "", "| Definicion | " + " | ".join(f"{x} (casos)" for x in sub) + " |", "|---|" + "---|" * len(sub)]
        for e in FORMAS:
            for s in ("S10L", "SB"):
                d = res[clave].get(f"{e}+{s}")
                if d:
                    L.append(f"| {_nom(e + '+' + s)} | " + " | ".join(f"{d[x]['exceso']} ({d[x]['n']})" if d[x]["n"] else "- (0)" for x in sub) + " |")
    qs = sorted({q for d in res["trimestres"].values() for q in d})
    L += ["", "## 5. Por trimestre, stop S10L (exceso vs SPY %, casos)", "", "| Definicion | " + " | ".join(qs) + " |", "|---|" + "---|" * len(qs)]
    for e in FORMAS:
        d = res["trimestres"].get(f"{e}+S10L")
        if d:
            L.append(f"| {NOM[e]} | " + " | ".join(f"{d[q]['exceso']} ({d[q]['n']})" if q in d and d[q]["n"] else "-" for q in qs) + " |")
    L += ["", "## 6. Volumen de la ruptura, stop S10L (exceso vs SPY %)", "", "| Definicion | Condicion | Casos | Retorno % | Exceso % | % ganadoras |", "|---|---|---|---|---|---|"]
    for k, grupos in res["volumen"].items():
        for c, d in grupos.items():
            if d["n"]:
                L.append(f"| {_nom(k)} | {c} | {d['n']} | {d['ret']} | {d['exceso']} | {d['pct_gan']} |")
    L += ["", "## 7. PLANA con el piso de la base como stop (SB): por riesgo al stop", "",
          "| Grupo | Casos | Riesgo % | % toco stop | Retorno % | Exceso % | R |", "|---|---|---|---|---|---|---|"]
    for nombre, d in res["riesgo"].items():
        if d["n"]:
            L.append(f"| {nombre} | {d['n']} | {d['riesgo']} | {d['pct_parado']} | {d['ret']} | {d['exceso']} | {d['R']} |")
    cols = list(sens)
    L += ["", "## 8. Sensibilidad a N (largo de la base) y al rango maximo (exceso vs SPY %, stop S10L, casos)", "",
          "| Definicion | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for e in FORMAS:
        cel = []
        for k in cols:
            x = sens[k].get(f"{e}+S10L")
            cel.append(f"{x['exceso']} ({x['n']})" if x and x["n"] else "-")
        L.append(f"| {NOM[e]} | " + " | ".join(cel) + " |")
    L += ["", f"## 9. Bases planas vigentes hoy, sin romper el pivote ({len(hoy)})", "",
          "| Ticker | Rango % | Cierre | Pivote | Piso | A pivote % | Volumen seco | Plantilla 9/9 |", "|---|---|---|---|---|---|---|---|"]
    for h in hoy:
        L.append(f"| {h['ticker']} | {h['rango_pct']} | {h['cierre']} | {h['pivote']} | {h['piso']} | {h['dist_pivote_pct']} | {'si' if h['seca'] else 'no'} | {'si' if h['plantilla'] else 'no'} |")
    L += ["", "## Como leerlo", "",
          "- Una forma aporta algo si su exceso le gana al del CONTROL con el mismo stop (S10L o F8), se repite en las dos mitades y en distintos regimenes, y su intervalo no incluye el cero.",
          "- Con menos de 30 casos (o menos de 30 dias) no concluir nada.",
          "- SB (piso de la base) no se puede comparar con el CONTROL: tiene otro riesgo. Se mira por su R y por tramos de riesgo.",
          "- Riesgos conocidos: ~1 anio de eventos y un solo regimen; universo actual (supervivencia); RS y plantilla con proxy propio; entrada al cierre de la ruptura (en la practica se puede comprar antes, intradia); umbrales (N=20, 10%, 5x ATR, 95%) elegidos por mi; sin costos. No es una recomendacion."]
    return "\n".join(L) + "\n"


def correr(datos=None, guardar=True):
    if datos is None:
        from config import TICKERS, BENCHMARK
        O, H, L, C, V = v4.descargar_ohlc(list(dict.fromkeys(list(TICKERS) + [BENCHMARK])))
        bench = BENCHMARK
    else:
        O, H, L, C, V = datos
        bench = "SPY"
    if bench not in C.columns or C.shape[1] < 30 or len(C) < MIN_HIST + 60:
        log.error("Pocos datos -- se aborta")
        sys.exit(1)
    spy = C[bench]
    cols = [t for t in C.columns if t != bench and V[t].notna().sum() > 200]
    C2, V2, O2, H2, L2 = C[cols], V[cols], O[cols], H[cols], L[cols]
    S = v1._senales(C2, V2)
    pl = v2._plantilla(C2)
    df, hoy = _eventos(O2, H2, L2, C2, S, pl, spy, N_PRINCIPAL, RANGO_PRINCIPAL)
    res = _analizar(df, C2, spy)
    principal = {k: v for k, v in res["definiciones"].items()}
    sens = {f"N={N_PRINCIPAL}, rango {RANGO_PRINCIPAL:g}% (principal)": principal}
    for N, rg in [(n, RANGO_PRINCIPAL) for n in SENS_N] + [(N_PRINCIPAL, r) for r in SENS_RANGO]:
        d_k, _ = _eventos(O2, H2, L2, C2, S, pl, spy, N, rg)
        sens[f"N={N}, rango {rg:g}%"] = {f"{f}+{s}": v3._res(x) for (f, s), x in d_k.groupby(["forma", "stop"])} if not d_k.empty else {}
    f0, f1 = C.index[0].strftime("%Y-%m-%d"), C.index[-1].strftime("%Y-%m-%d")
    if guardar:
        with open(RUTA_JSON, "w", encoding="utf-8") as f:
            json.dump(dict(generado=f1, universo=len(cols), N=N_PRINCIPAL, rango_max=RANGO_PRINCIPAL, resultados=res, sensibilidad=sens, hoy=hoy), f, ensure_ascii=False, indent=1)
        with open(RUTA_MD, "w", encoding="utf-8") as f:
            f.write(_md(res, sens, hoy, len(cols), f0, f1))
    return res, df, hoy


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    correr()
