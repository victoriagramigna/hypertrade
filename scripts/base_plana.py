"""
Bases planas -- consolidaciones estrechas en tendencia (seguimiento descriptivo).

ADITIVO: no usa ni modifica ninguna senal del radar, la Auditoria, la Watchlist VCP ni las Bases VCP reales.
Tiene su propio estado (data/base_plana.json) y su propia bitacora, que solo se agrega al final
(data/log_base_plana.jsonl). NO envia Telegram. Se evalua UNA vez por rueda cerrada.

Definicion (la misma del Estudio de bases planas, scripts/estudio_base_plana.py):
  * Base = ultimas 20 ruedas. Pivote = maximo del dia de la base. Piso = minimo del dia de la base (stop).
  * Rango = (pivote - piso) / pivote <= 10%.
  * En tendencia: cierre >= 95% del maximo de 52 semanas, sobre la media de 50 y FR >= 50.
  * Estados: formacion (cierre entre el piso y el pivote) -> ruptura (primer cierre sobre el pivote; pivote y piso
    quedan fijos; se sigue 20 ruedas o hasta que el minimo del dia toque el piso).
  * Marcas informativas: "ajustada" (rango <= 5 veces el ATR% de 14 ruedas), "seca" (volumen de 10 ruedas menor al
    de 50), plantilla de tendencia (9 condiciones, proxy propio).
Bitacora: alta, ruptura, resultado a 5/10/20 ruedas (retorno y exceso vs SPY al cierre), invalidada (con la salida
simulada en el piso, o en la apertura si abrio por debajo), fin_seguimiento y salida_formacion.

Limites (decirlo siempre): los umbrales (20 ruedas, 10%, 5x ATR, 95%) son mios y no estan validados; el estudio
historico (data/estudio_base_plana_resumen.md) dice si hay ventaja o no. Es descripcion, no una senal.
"""
import json
import logging
import os
from datetime import datetime, timezone

import numpy as np

log = logging.getLogger("radar.base_plana")

RUTA_ESTADO = "data/base_plana.json"
RUTA_LOG = "data/log_base_plana.jsonl"
N_BASE = 20
RANGO_MAX = 10.0
AJUSTE_MAX = 5.0
CERCA_MAX52 = 0.95
RS_MIN = 50.0
VOL_RUPTURA = 1.5
SEGUIMIENTO_RUEDAS = 20
HORIZONTES = (5, 10, 20)
MIN_RUEDAS = 200


def _evaluar(df, rs):
    """df: OHLCV hasta la rueda a evaluar. Devuelve datos de la base de las ultimas N ruedas o None."""
    from vcp_base_v4 import _plantilla
    c, h, l, o = (df[k].values.astype(float) for k in ("Close", "High", "Low", "Open"))
    n = len(c)
    if n < MIN_RUEDAS or np.isnan(c[-60:]).any() or np.isnan(h[-N_BASE:]).any() or np.isnan(l[-N_BASE:]).any():
        return None
    h = np.where(np.isnan(h), c, h)
    l = np.where(np.isnan(l), c, l)
    piv, piso = float(np.max(h[-N_BASE:])), float(np.min(l[-N_BASE:]))
    if piv <= 0:
        return None
    rango = (piv - piso) / piv * 100
    max52 = float(np.nanmax(c[-252:]))
    sma50 = float(np.mean(c[-50:]))
    tendencia = bool(c[-1] >= CERCA_MAX52 * max52 and c[-1] > sma50 and rs is not None and rs >= RS_MIN)
    pc = c[-15:-1]
    tr = np.maximum.reduce([h[-14:] - l[-14:], np.abs(h[-14:] - pc), np.abs(l[-14:] - pc)])
    atr_pct = float(np.mean(tr) / c[-1] * 100)
    v = df["Volume"].values.astype(float) if "Volume" in df else None
    vol_rel, seca = None, None
    if v is not None and len(v) == n and not np.isnan(v[-50:]).any():
        p50 = np.nanmean(v[-51:-1])
        if p50 and p50 > 0 and not np.isnan(v[-1]):
            vol_rel = float(v[-1] / p50)
        m50 = np.mean(v[-50:])
        seca = bool(m50 > 0 and np.mean(v[-10:]) < m50)
    return dict(pivote=piv, piso=piso, rango=rango, cierre=float(c[-1]), cierre_ant=float(c[-2]), minimo=float(l[-1]),
                apertura=float(o[-1]), tendencia=tendencia, plantilla=_plantilla(c, rs), vol_rel=vol_rel, seca=seca,
                ajustada=bool(atr_pct > 0 and rango <= AJUSTE_MAX * atr_pct), atr_pct=atr_pct,
                dist_max52_pct=(c[-1] / max52 - 1) * 100)


def procesar_base_plana(precios, precios_ohlc, benchmark, tickers, modo, ahora=None, ultimo=None):
    """Una pasada por rueda cerrada. Nunca lanza excepcion hacia afuera."""
    try:
        return _procesar(precios, precios_ohlc, benchmark, tickers, modo, ahora, ultimo)
    except Exception as e:
        log.warning(f"Bases planas: fallo esta pasada ({e})")
        return {"error": str(e)}


def _json_default(o):
    return bool(o) if isinstance(o, np.bool_) else float(o)


def _procesar(precios, precios_ohlc, benchmark, tickers, modo, ahora, ultimo):
    from vcp_watchlist import NY, MINUTOS_POST_CIERRE, RUTA_ULTIMO, _hasta
    from vcp_base_v4 import _ohlc_hasta, _cargar
    ahora = ahora or datetime.now(timezone.utc)
    ny = ahora.astimezone(NY)
    hoy_ny = ny.strftime("%Y-%m-%d")
    post_cierre = ny.weekday() < 5 and ny >= ny.replace(hour=16, minute=MINUTOS_POST_CIERRE, second=0, microsecond=0)
    spy_full = precios.get(benchmark)
    if spy_full is None or spy_full.dropna().empty:
        return {}
    spy = spy_full.dropna()
    fecha_proc = str(spy.index[-1])[:10]
    if fecha_proc == hoy_ny and not post_cierre:       # barra del dia todavia abierta: se usa la anterior
        spy = _hasta(spy, str(spy.index[-2])[:10])
        fecha_proc = str(spy.index[-1])[:10]
    prev = _cargar(RUTA_ESTADO, {})
    if prev.get("ultima_fecha") == fecha_proc:
        return {"ya_procesado": fecha_proc}
    if prev.get("ultima_fecha") and fecha_proc < prev["ultima_fecha"]:   # nunca retroceder
        return {"dato_viejo": fecha_proc}
    ultimo = ultimo or _cargar(RUTA_ULTIMO, {})
    rs_de = {r["Ticker"]: r.get("RS_Score") for r in ultimo.get("ranking", [])}
    items_prev = {i["ticker"]: i for i in prev.get("items", []) if i.get("ticker")}
    spy_pos = {str(d)[:10]: k for k, d in enumerate(spy.index)}
    spy_vals = spy.values
    ts = ahora.isoformat()
    items, eventos = [], []
    for t in tickers:
        if t == benchmark:
            continue
        df = precios_ohlc.get(t)
        it = items_prev.get(t)
        if df is None or df.empty:
            if it:
                items.append(it)
            continue
        df = _ohlc_hasta(df, fecha_proc)
        if len(df) < MIN_RUEDAS or str(df.index[-1])[:10] != fecha_proc:
            if it:                                     # sin dato fresco: se conserva tal cual
                items.append(it)
            continue
        ev = _evaluar(df, rs_de.get(t))
        if ev is None:
            if it:
                items.append(it)
            continue
        c = ev["cierre"]
        hoy_pct = (c / ev["cierre_ant"] - 1) * 100
        comun = dict(ticker=t, cierre=round(c, 2), hoy_pct=round(hoy_pct, 2), rs=rs_de.get(t),
                     vol_rel=None if ev["vol_rel"] is None else round(ev["vol_rel"], 2),
                     dist_max52_pct=round(ev["dist_max52_pct"], 1), plantilla=ev["plantilla"], fecha_dato=fecha_proc)
        vigente = bool(ev["tendencia"] and ev["rango"] <= RANGO_MAX and ev["piso"] < c <= ev["pivote"])

        def _niveles():
            return dict(rango_pct=round(ev["rango"], 1), pivote=round(ev["pivote"], 2), stop=round(ev["piso"], 2),
                        riesgo_pivote_pct=round((ev["pivote"] - ev["piso"]) / ev["pivote"] * 100, 1),
                        ajustada=ev["ajustada"], seca=ev["seca"], atr_pct=round(ev["atr_pct"], 2))

        if it is None:
            if vigente:
                nuevo = dict(comun, **_niveles(), estado="formacion", fecha_alta=fecha_proc,
                             dist_pivote_pct=round((ev["pivote"] / c - 1) * 100, 1))
                items.append(nuevo)
                eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="alta", precio=nuevo["cierre"], pivote=nuevo["pivote"],
                                    stop=nuevo["stop"], rango_pct=nuevo["rango_pct"], ajustada=ev["ajustada"], seca=ev["seca"],
                                    plantilla=ev["plantilla"], rs=nuevo["rs"]))
            continue

        if it.get("estado") == "formacion":
            if c > it["pivote"]:                        # ruptura del pivote vigente el dia anterior
                k = spy_pos.get(fecha_proc)
                nuevo = dict(it, **comun, estado="ruptura", fecha_ruptura=fecha_proc, precio_ruptura=round(c, 2),
                             spy_ruptura=float(spy_vals[k]) if k is not None else None,
                             con_volumen=bool(ev["vol_rel"] is not None and ev["vol_rel"] >= VOL_RUPTURA),
                             ruedas=0, resultados={}, dist_pivote_pct=round((it["pivote"] / c - 1) * 100, 1),
                             dist_stop_pct=round((it["stop"] / c - 1) * 100, 1),
                             riesgo_ruptura_pct=round((c - it["stop"]) / c * 100, 1))
                items.append(nuevo)
                eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="ruptura", precio=nuevo["cierre"], pivote=it["pivote"],
                                    stop=it["stop"], riesgo_pct=nuevo["riesgo_ruptura_pct"], vol_rel=ev["vol_rel"],
                                    con_volumen=nuevo["con_volumen"], rango_pct=it.get("rango_pct"), ajustada=it.get("ajustada"),
                                    seca=it.get("seca"), plantilla=ev["plantilla"], rs=nuevo["rs"]))
            elif vigente:
                items.append(dict(it, **comun, **_niveles(), dist_pivote_pct=round((ev["pivote"] / c - 1) * 100, 1)))
            else:
                if c <= it["stop"]:
                    motivo = "cerro bajo el piso de la base"
                elif not ev["tendencia"]:
                    motivo = "salio de la tendencia (maximo de 52s, media de 50 o FR)"
                else:
                    motivo = "el rango de la base supero el 10%"
                eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="salida_formacion", precio=round(c, 2), motivo=motivo))
            continue

        # estado ruptura: pivote y piso fijos
        k = spy_pos.get(fecha_proc)
        k0 = spy_pos.get(it["fecha_ruptura"])
        ruedas = (k - k0) if (k is not None and k0 is not None) else it.get("ruedas", 0) + 1
        res = dict(it.get("resultados") or {})
        entrada = it["precio_ruptura"]
        spy_r = it.get("spy_ruptura")
        if ev["minimo"] <= it["stop"]:                  # el minimo del dia toco el piso
            salida = min(it["stop"], ev["apertura"])
            ret = (salida / entrada - 1) * 100
            exc = ret - (float(spy_vals[k]) / spy_r - 1) * 100 if (spy_r and k is not None) else None
            eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="invalidada", stop=it["stop"], ruedas=ruedas,
                                salida_simulada=round(salida, 2), retorno_pct=round(ret, 2),
                                exceso_spy_pct=None if exc is None else round(exc, 2),
                                con_volumen=it.get("con_volumen"), ajustada=it.get("ajustada"), seca=it.get("seca"),
                                plantilla=it.get("plantilla")))
            continue
        for hz in HORIZONTES:
            if ruedas >= hz and str(hz) not in res:
                r = (c / entrada - 1) * 100
                x = r - (float(spy_vals[k]) / spy_r - 1) * 100 if (spy_r and k is not None) else None
                res[str(hz)] = dict(retorno_pct=round(r, 2), exceso_spy_pct=None if x is None else round(x, 2), fecha=fecha_proc)
                eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="resultado", horizonte=hz, retorno_pct=round(r, 2),
                                    exceso_spy_pct=None if x is None else round(x, 2), con_volumen=it.get("con_volumen"),
                                    ajustada=it.get("ajustada"), seca=it.get("seca"), plantilla=it.get("plantilla")))
        desde = (c / entrada - 1) * 100
        if ruedas >= SEGUIMIENTO_RUEDAS:
            eventos.append(dict(ts=ts, fecha=fecha_proc, ticker=t, evento="fin_seguimiento", precio=round(c, 2), ruedas=ruedas,
                                desde_ruptura_pct=round(desde, 2)))
            continue
        items.append(dict(it, **comun, ruedas=ruedas, resultados=res, desde_ruptura_pct=round(desde, 2),
                          bajo_pivote=bool(c < it["pivote"]), dist_pivote_pct=round((it["pivote"] / c - 1) * 100, 1),
                          dist_stop_pct=round((it["stop"] / c - 1) * 100, 1)))

    salida = dict(actualizado=ts, ultima_fecha=fecha_proc, items=items,
                  resumen=dict(formacion=sum(1 for i in items if i["estado"] == "formacion"),
                               ruptura=sum(1 for i in items if i["estado"] == "ruptura"),
                               altas_hoy=sum(1 for e in eventos if e["evento"] == "alta"),
                               rupturas_hoy=sum(1 for e in eventos if e["evento"] == "ruptura")))
    if modo == "produccion":
        if eventos:
            os.makedirs(os.path.dirname(RUTA_LOG), exist_ok=True)
            with open(RUTA_LOG, "a", encoding="utf-8") as f:       # solo agregar, nunca reescribir
                for e in eventos:
                    f.write(json.dumps(e, ensure_ascii=False, default=_json_default) + "\n")
        os.makedirs(os.path.dirname(RUTA_ESTADO), exist_ok=True)
        with open(RUTA_ESTADO, "w", encoding="utf-8") as f:
            json.dump(salida, f, ensure_ascii=False, indent=1, default=_json_default)
        log.info(f"Bases planas {fecha_proc}: {len(items)} activo(s), {len(eventos)} evento(s)")
    else:
        log.info(f"MODO=test -- Bases planas: {len(items)} activo(s), no se guarda")
    return dict(eventos=eventos, salida=salida)
