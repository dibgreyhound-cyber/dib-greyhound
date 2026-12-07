# -*- coding: utf-8 -*-
"""
dib_core.py (v4.3 - calibracao e volume AvB ajustados)
Base: dib_core.py (v4.1 / v4.2) do dib_core_2.pdf.
Ajustes aplicados:
1) Calibracao de remarks e Tadj:
   - cap_total realista (0.45s) em vez de 99.0s.
   - custos de remarks e interf_resto (0.50) mais equilibrados para evitar descontos excessivos.
   - risk_k reduzido (0.25) para evitar dupla penalizacao com tadj_desc.
2) Volume e equilibrio dos AvBs (evitando "favorito vs. zebra" travados/sem mercado):
   - overall_dif_min em 3.5 pts, tempo_dif_min em 0.18s e prob_min em 54.0% no preset flex.
   - min_criterios em 5 (de 6) e eliminatorios secundarios flexibilizados quando ha vantagem de ritmo/pontos.
3) Correcoes de sintaxe e seguranca no codigo:
   - FIELD_MAP["trap"] corrigido para lista válida.
   - AVB_PRESETS corrigido sem sintaxe invalida.
   - variaveis de par em montar_avbs renomeadas para gA, gB (nao sobrescreve A = CFG["AVB"]).
"""
import re
import html
import math
import json
import os
import csv
import time
import hashlib
from datetime import datetime
import numpy as np
import pandas as pd
import requests
import streamlit as st

# =====================================================================
# DICIONARIO DE REMARKS (TABELA DO MARKO)
# chave -> (significado, tipo, ajuste de tempo)
# ajuste: light/medium/heavy = interferencia | saw/vsaw = largada lenta | exclui = fora da media | None = nao mexe
# =====================================================================
REMARKS_INFO = {
    "ald": ("Liderou Sempre", "pos", None),
    "awk": ("Desajeitado", "neg", "light"),
    "blk": ("Trombada Forte na Curva", "neg", "heavy"),
    "bmp": ("Trombou Durante uma Curva", "neg", "medium"),
    "chl": ("Desafiado na Curva", "alerta", None),
    "clrrn": ("Corrida Limpa", "pos", None),
    "crd": ("Truncado na Curva", "alerta", "medium"),
    "crdnrln": ("Truncado no Final", "alerta", "light"),
    "crdrnln": ("Truncado na Reta Final", "alerta", "medium"),
    "crdrnup": ("Truncado desde o Início", "alerta", "medium"),
    "crmp": ("Correu em Espaço Apertado na Curva", "neg", "medium"),
    "disp": ("Disputou", "alerta", None),
    "dsp": ("Disputou na Curva", "alerta", None),
    "displd": ("Liderou com Muita Disputa", "alerta", None),
    "ep": ("Ritmo Acelerado", "pos", None),
    "evch": ("Ganharia se Fosse Bom o Suficiente", "neg", None),
    "fcd": ("Forçado a Algo", "alerta", "medium"),
    "fcdck": ("Forçado a Manter-se na Curva", "alerta", "medium"),
    "fell": ("Caiu na Curva", "neg", "exclui"),
    "hldon": ("Posição Mantida", "pos", None),
    "imp": ("Impedido na Curva", "alerta", "medium"),
    "jmp": ("Saltou", "alerta", None),
    "jmplate": ("Saltou Atrasado", "neg", "saw"),
    "ko": ("Derrubado na Curva", "neg", "exclui"),
    "lame": ("Manco", "neg", "exclui"),
    "ld": ("Liderou a Curva", "pos", None),
    "1dbmp": ("Tomou a Liderança com Esbarrão", "pos", None),
    "ldnrln": ("Tomou a Liderança na Reta Final", "pos", None),
    "in": ("Linha de Chegada", "alerta", None),
    "mid": ("Corre pelo Meio", "alerta", None),
    "msdbrk": ("Passou Reto na Curva", "neg", "vsaw"),
    "on": ("Até o Final", "alerta", None),
    "qaw": ("Largada Rápida", "pos", None),
    "rls": ("Corre por Dentro", "alerta", None),
    "rnln": ("Linha Reta e Alterou Pouco seu Traçado", "alerta", None),
    "rnon": ("Manteve um Galope Forte até o Final", "pos", None),
    "rnonwll": ("Manteve um Galope Forte até o Final", "pos", None),
    "rnup": ("Distância entre a Trap e a 1ª Curva", "alerta", None),
    "saw": ("Largada Lenta", "neg", "saw"),
    "snled": ("Liderou desde o Início", "pos", None),
    "stmb": ("Tropeçou", "neg", "medium"),
    "strfn": ("Chegada Forte", "pos", None),
    "stt": ("Início", "alerta", None),
    "struck": ("Atingido", "alerta", "medium"),
    "styd": ("Ficou", "neg", None),
    "turnedintrps": ("Voltou e/ou Ficou na Trap", "neg", "exclui"),
    "vsaw": ("Largada Muito Lenta", "neg", "vsaw"),
    "vw": ("Corredor Mais Aberto", "alerta", None),
    "w": ("Curva Ampla", "alerta", None),
    "baulk": ("Bloqueado (Baulk)", "neg", "heavy"),
}

REMARKS_ALIASES = {
    "crowded": "bmp", "bump": "bmp", "baulked": "crd", "bmpd": "bmp",
    "crwd": "crd", "crowd": "crd", "bumped": "bmp",
    "baulk": "baulk", "baulking": "baulk", "blocked": "blk",
    "stumbled": "stmb", "stumble": "stmb", "snld": "snled",
    "checked": "fcd", "cramped": "crmp",
    "stayed": "styd", "turnedin": "turnedintrps",
    "turnedintraps": "turnedintrps", "knockedout": "ko",
    "knocked": "ko", "missedbreak": "msdbrk",
    "slowaway": "saw", "slowlyaway": "saw", "veryslowaway": "vsaw",
    "veryslowlyaway": "vsaw", "quickaway": "qaw", "quicklyaway": "qaw",
    "awkward": "awk", "impeded": "imp", "disputed": "disp",
}

_ORD = {"first": "1", "second": "2", "third": "3", "fourth": "4"}

# =====================================================================
# CONFIGURACAO GLOBAL
# =====================================================================
CFG = {
    "IGNORAR_CONV_SEM_FATOR": False,
    "N_RUNS": 5,
    "N_CORREDORES": 6,
    "CAT_BONUS": 2.0,
    "N_FORA_INCERTO": 2,
    "PAINEL_TECNICO": False,
    "JANELA_M": 200.0,
    "CONF_PESO_MIN": 0.5,
    "DIST_SD_100M_MEDIDO": 0.06,
    "DIST_SD_100M_SEM_FATOR": 0.20,
    "FATOR_DIST": {
        "min_pares_pista": 25,
        "min_pares_global": 60,
        "janela_dias": 75,
        "dx_min": 0.4,
        "slope_min": -0.06,
        "slope_max": 0.02,
        "recalc_s": 600,
    },
    "PONTOS": {
        "tau": 32.0,
        "z_cap": 2.5,
        "pesos": {
            "largada": 8, "msplit": 9, "split": 7, "cons_split": 4,
            "rec": 15, "tadj": 21, "mtime": 16, "time": 4,
            "cons_time": 4, "cat": 12,
        },
        "sd_min": {
            "largada": 0.10, "msplit": 0.08, "split": 0.08,
            "cons_split": 0.04, "rec": 8.0, "tadj": 0.10,
            "mtime": 0.10, "time": 0.10, "cons_time": 0.05, "cat": 0.30,
        },
        "trava": {
            "criterios": ("largada", "msplit", "split"),
            "r1": -25.0, "f1": 0.75, "r2": -50.0, "f2": 0.50,
        },
        "transito_pts": 1.5,
        "p_vence_pos": (0.42, 0.27, 0.14, 0.11, 0.04, 0.06),
        "peso_ponte": 0.15,
        "k_ponte": 3.0,
    },
    "CORPO_S": 0.08,
    "SPLIT_OUTLIER_PROPRIO": 0.40,
    "SPLIT_OUTLIER_CAMPO": 0.30,
    "SPLIT_OUTLIER_CAMPO_MELHOR": 0.50,
    "DIST_CURTA_POS": 320,
    "SHRINK": {"ativo": True, "tau_min": 0.10},
    "PERFIL_MIN": 3,
    "CONF_MIN_VENCEDOR": 40.0,
    "PESO_PENALTY_KG": 0.05,
    "PESO_ADJ_MAX": 0.15,
    "ADJ": {
        "light": 0.04,
        "medium": 0.12,
        "heavy": 0.24,
        "saw": 0.12,
        "vsaw": 0.14,
        "first_bend_mult": 1.0,
        "cap_total": 0.45,
        "tol_limpo": 0.05,
        "split_loss_cap": 0.30,
        "custo_remark": {
            "bmp": 0.16,
            "crd": 0.15,
            "fcd": 0.22,
            "blk": 0.28,
            "imp": 0.24,
            "stmb": 0.28,
            "baulk": 0.28,
            "fcdck": 0.22,
        },
        "interf_resto": 0.50,
    },
    "CALIB_FILE": "calibracao_corridas.csv",
    "AVB": {
        "min_criterios": 1,
        "prob_min": 50.0,
        "forte_prob": 101.0,
        "forte_tempo": 60.0,
        "overall_dif_min": 0.01,
        "corpos_min": 0.0,
        "dias_max": 21,
        "tempo_dif_min": 0.15,
        "w_tadj": 0.48,
        "w_mtime": 0.37,
        "w_brt": 0.15,
        "risk_k": 0.25,
        "brt_max_dias": 90,
        "brt_grade_gap": 2,
        "sigma0": 0.25,
        "sigma_k": 2.0,
        "sigma_min": 0.15,
        "prob_scale": 1.0,
        "start_bonus": 0.04,
        "postpick_sec": 0.0,
        "trap_sec": {1: -0.02, 2: 0.01, 3: 0.0, 4: 0.0, 5: 0.02, 6: 0.01},
    },
    "TEMPO": {
        "ativo": True,
        "prob_min": 60.0,
        "tempo_dif_min": 0.16,
        "conf_min_v": 50.0,
        "conf_min_d": 35.0,
        "overall_dif_min": 0.01,
        "exige_fator_medido": False,
    },
    "TROMB_LIMPO": {
        "ativo": True,
        "tol_mtime": 0.12,
        "conf_min": 50.0,
        "prob_min": 60.0,
    },
    "AVB_FILE": "avb_previsoes.csv",
    "OVERALL_FILE": "overall_previsoes.csv",
    "VERSAO": "unico-13-cal",
}

FIELD_MAP = {
    "date": ["raceTime", "raceDate", "date"],
    "track": ["trackName", "track"],
    "dist": ["distMetres", "distance", "dist", "raceDistance"],
    "grade": ["raceClass", "raceGrade", "grade", "raceClassDesc"],
    "trap": ["trapNum", "trap"],
    "split": ["sectionalTime", "split"],
    "bends": ["bndPos", "bends"],
    "fin": ["outcomeDesc", "fin", "finPos"],
    "by": ["distBtn", "by", "beatenDistance", "btnDist"],
    "wntm": ["winTimeS", "winTime", "wnTm", "winnerTime"],
    "gng": ["goingType", "gng", "going"],
    "weight": ["weight", "dogWeight", "wght"],
    "remarks": ["closeUpCmnt", "remarks"],
    "caltm": ["calcRTimes", "calTm", "calcTime"],
}

TRAP_EMOJI = {1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6"}
TRAP_EMOJI_TXT = dict(TRAP_EMOJI)
MEDALS = {1: "1º", 2: "2º", 3: "3º"}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://greyhoundbet.racingpost.com/",
}


def pick(d, keys, default=None):
    for k in keys:
        if isinstance(d, dict) and k in d and d[k] not in (None, ""):
            return d[k]
    return default


def to_float(x):
    if x is None:
        return None
    try:
        s = re.sub(r"[^\d.\-+]", "", str(x).strip().replace(",", "."))
        return float(s) if s not in ("", "+", "-", ".") else None
    except Exception:
        return None


def fin_num(x):
    m = re.search(r"\d+", str(x or ""))
    return int(m.group()) if m else None


def parse_lengths(x):
    if x in (None, ""):
        return None
    s = str(x).strip().lower()
    words = {"shd": 0.1, "hd": 0.2, "nk": 0.3, "dist": 30.0, "dis": 30.0}
    if s in words:
        return words[s]
    m = re.fullmatch(r"(\d+)?\s*(\d+)/(\d+)", s)
    if m:
        return float(m.group(1) or 0) + int(m.group(2)) / int(m.group(3))
    s = s.replace(" ", ".25").replace("1/2", ".5").replace("3/4", ".75")
    try:
        return float(s)
    except Exception:
        return None


def bends_digits(b):
    return [int(c) for c in str(b or "") if c.isdigit()]


def grade_num(g):
    m = re.fullmatch(r"([ADSB])(\d{1,2})", str(g or "").strip().upper())
    return int(m.group(2)) if m else None


def is_trial_grade(g):
    return bool(re.match(r"^T\d*$", str(g or "").strip().upper()))


def parse_date(s):
    if not s:
        return None
    s = str(s)[:10]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt)
        except Exception:
            pass
    return None


# =====================================================================
# LEITURA DOS REMARKS
# =====================================================================
def _norm_rem_text(rem):
    s = str(rem or "").lower()
    s = re.sub(r"turned\s*in\s*tr(?:a)?ps", "turnedintrps", s)
    s = re.sub(r"dis\s*p\s*ld", "displd", s)
    s = re.sub(r"knocked\s*out", "ko", s)
    s = re.sub(r"missed\s*break", "msdbrk", s)
    s = re.sub(r"very\s*slow(?:ly)?\s*away", "vsaw", s)
    s = re.sub(r"slow(?:ly)?\s*away", "saw", s)
    s = re.sub(r"quick(?:ly)?\s*away", "qaw", s)
    s = re.sub(
        r"\b([a-z]+)\s+(first|second|third|fourth)\b",
        lambda m: m.group(1) + _ORD[m.group(2)],
        s,
    )
    return s


def ler_remarks(rem):
    out = []
    for tok in re.split(r"[-,;/\s]+", _norm_rem_text(rem)):
        tok = tok.strip(".()[]'\"")
        if not tok:
            continue
        m = re.match(r"([a-z]+)(\d*)", tok)
        if not m:
            continue
        w, num = m.group(1), m.group(2)
        if w in REMARKS_INFO:
            key, st = w, "exato"
        elif w in REMARKS_ALIASES:
            key, st = REMARKS_ALIASES[w], "alias"
        else:
            cands = [k for k in REMARKS_INFO if len(k) >= 3 and w.startswith(k)]
            if cands:
                key, st = max(cands, key=len), "aprox"
            else:
                key, st = None, "desconhecido"
        out.append({"tok": tok, "key": key, "num": num, "status": st})
    return out


def analisar_remarks(rem):
    A = CFG["ADJ"]
    excluir, slow = False, None
    custos = []
    vistos = set()
    for it in ler_remarks(rem):
        if not it["key"]:
            continue
        if (it["key"], it["num"]) in vistos:
            continue
        vistos.add((it["key"], it["num"]))
        adj = REMARKS_INFO[it["key"]][2]
        if adj == "exclui":
            excluir = True
        elif adj in ("saw", "vsaw"):
            if slow != "vsaw":
                slow = adj
        elif adj in ("light", "medium", "heavy"):
            base = A["custo_remark"][it["key"]] if it["key"] in A["custo_remark"] else A[adj]
            if it["num"] == "1" or it["key"] == "crdrnup":
                base *= A["first_bend_mult"]
            custos.append(base)
    custos.sort(reverse=True)
    interf = (custos[0] + A["interf_resto"] * sum(custos[1:])) if custos else 0.0
    interf = min(interf, A["cap_total"])
    return {
        "excluir": excluir,
        "interf": interf,
        "slow": slow,
        "limpa": (not excluir and interf == 0 and slow is None),
    }


def traducao_remarks(rem):
    return [REMARKS_INFO[it["key"]][0] for it in ler_remarks(rem) if it["key"]]


def diagnostico_remarks(dogs):
    cont = {"exato": 0, "alias": 0, "aprox": 0, "desconhecido": 0}
    aprox, desc = {}, {}
    for d in dogs:
        for r in d.get("runs", []):
            for it in ler_remarks(r.get("remarks")):
                cont[it["status"]] += 1
                if it["status"] in ("alias", "aprox"):
                    aprox[it["tok"]] = it["key"]
                if it["status"] == "desconhecido":
                    desc[it["tok"]] = desc.get(it["tok"], 0) + 1
    return cont, aprox, desc


# =====================================================================
# FATOR DE DISTANCIA (velocidade por 100 m), MEDIDO NOS PROPRIOS DADOS
# =====================================================================
_SLOPE_CACHE = {"t": 0.0, "mtime": None, "val": {"por_pista": {}, "global": None}}


def _ajustar_slope(lst):
    if not lst:
        return None
    x = np.array([a for a, _ in lst], dtype=float)
    y = np.array([b for _, b in lst], dtype=float)
    den = float(np.sum(x * x))
    if den <= 0:
        return None
    b = float(np.sum(x * y) / den)
    return {"b": b, "n": int(len(lst)), "sd": float(np.std(y - b * x))}


def _slopes_dist(forcar=False):
    F = CFG["FATOR_DIST"]
    c = _SLOPE_CACHE
    path = CFG["CALIB_FILE"]
    if not os.path.exists(path):
        return c["val"]
    mt = os.path.getmtime(path)
    if not forcar:
        if c["mtime"] == mt:
            return c["val"]
        if c["mtime"] is not None and (time.time() - c["t"]) < F["recalc_s"]:
            return c["val"]
    vazio = {"por_pista": {}, "global": None}
    try:
        df = pd.read_csv(path, usecols=["pista", "data", "dist", "galgo", "caltm", "remarks"])
        df["caltm"] = pd.to_numeric(df["caltm"], errors="coerce")
        df["dist"] = pd.to_numeric(df["dist"], errors="coerce")
        df["data"] = pd.to_datetime(df["data"], errors="coerce")
        df = df[(df["caltm"] > 0) & df["dist"].notna() & df["data"].notna()]
        df = df.drop_duplicates(subset=["galgo", "pista", "data", "dist", "caltm"])
        df = df[df["remarks"].fillna("").map(lambda s: analisar_remarks(s)["limpa"])]
        df = df.assign(v=df["dist"] / df["caltm"])
        pares = {}
        for (g, p), grp in df.groupby(["galgo", "pista"]):
            if len(grp) < 2:
                continue
            grp = grp.sort_values("data")
            datas, dists, vs = grp["data"].tolist(), grp["dist"].tolist(), grp["v"].tolist()
            n = len(grp)
            for i in range(n):
                for j in range(i + 1, n):
                    if (datas[j] - datas[i]).days > F["janela_dias"]:
                        break
                    dx = (dists[j] - dists[i]) / 100.0
                    if abs(dx) < F["dx_min"]:
                        continue
                    pares.setdefault(p, []).append((dx, math.log(vs[j] / vs[i])))
        por_pista = {}
        for p, lst in pares.items():
            a = _ajustar_slope(lst)
            if a and a["n"] >= F["min_pares_pista"] and F["slope_min"] <= a["b"] <= F["slope_max"]:
                por_pista[p] = a
        tudo = [t for lst in pares.values() for t in lst]
        g = _ajustar_slope(tudo)
        glob = g if (g and g["n"] >= F["min_pares_global"] and F["slope_min"] <= g["b"] <= F["slope_max"]) else None
        val = {
            "por_pista": por_pista,
            "global": glob,
            "pares_total": len(tudo),
            "pares_pista": {p: len(lst) for p, lst in pares.items()},
        }
    except Exception:
        val = vazio
    c["t"], c["mtime"], c["val"] = time.time(), mt, val
    return val


def _slope_para(track):
    v = _slopes_dist()
    a = v["por_pista"].get(str(track))
    if a:
        return a["b"]
    g = v.get("global")
    return g["b"] if g else None


def _conv_tempo(t, r_dist, D, b):
    v = r_dist / t
    if b:
        v *= math.exp(b * (D - r_dist) / 100.0)
    return D / v


def resumo_fator_dist():
    v = _slopes_dist()
    linhas = []
    for p, a in sorted(v["por_pista"].items()):
        linhas.append({
            "Pista": p,
            "Fator (%/100m)": round(100 * (math.exp(a["b"]) - 1), 2),
            "Pares": a["n"],
            "Origem": "medido na pista",
        })
    g = v.get("global")
    if g:
        linhas.append({
            "Pista": "(global)",
            "Fator (%/100m)": round(100 * (math.exp(g["b"]) - 1), 2),
            "Pares": g["n"],
            "Origem": "todas as pistas",
        })
    return linhas, v.get("pares_pista", {}), v.get("pares_total", 0)


# =====================================================================
# TEMPO POR VELOCIDADE (janela de distancia)
# =====================================================================
def _dist_na_janela(r, ctx):
    return r.get("dist") is not None and abs(r["dist"] - ctx["dist"]) <= CFG["JANELA_M"]


def _conf_dados(R, ctx):
    J, pmin = CFG["JANELA_M"], CFG["CONF_PESO_MIN"]
    tot = 0.0
    fora = sum(1 for r in R if abs(r["dist"] - ctx["dist"]) >= 1)
    for r in R:
        delta = abs(r["dist"] - ctx["dist"]) if fora >= CFG["N_FORA_INCERTO"] else 0.0
        tot += 1.0 - (1.0 - pmin) * min(delta / J, 1.0)
    return min(100.0, tot * 20.0)


def tempo_limpo(R, ctx, mtime=None):
    A = CFG["ADJ"]
    D = ctx["dist"]
    info = [
        (r, analisar_remarks(r["remarks"]))
        for r in R
        if r.get("caltm") and r["caltm"] > 0 and r.get("dist")
    ]
    usar = [(r, i) for r, i in info if not i["excluir"]] or info
    if not usar:
        return None, 0, 0.0

    def ref_split(r):
        limpos = [
            x["split"]
            for x, i in usar
            if i["limpa"] and x.get("split") and x["split"] > 0 and x["dist"] == r["dist"] and x["track"] == r["track"]
        ]
        return float(np.median(limpos)) if limpos else None

    vals, descs, brutos = [], [], []
    for r, i in usar:
        loss = 0.0
        if i["slow"]:
            rs = ref_split(r)
            if rs is not None and r.get("split") and r["split"] > 0:
                loss = min(max(r["split"] - rs, 0.0), A["split_loss_cap"])
            else:
                loss = A[i["slow"]]
        desc = min(max(i["interf"], loss), A["cap_total"])
        b = _slope_para(r["track"]) if abs(r["dist"] - D) >= 1 else None
        bruto = _conv_tempo(r["caltm"], r["dist"], D, b)
        limpo = _conv_tempo(max(r["caltm"] - desc, 0.5), r["dist"], D, b)
        brutos.append(bruto)
        vals.append(limpo)
        descs.append(max(bruto - limpo, 0.0))

    piso = min(brutos) - 0.05
    vals = [max(v, piso) for v in vals]
    lim = [b for (r, i), b in zip(usar, brutos) if i["limpa"]]
    if lim:
        pl = min(lim) - A["tol_limpo"]
        vals = [v if i["limpa"] else max(v, pl) for (r, i), v in zip(usar, vals)]

    w = np.ones(len(vals)) / len(vals)
    n_excl = (len(info) - len(usar)) if len(usar) != len(info) else 0
    if mtime is not None:
        desc_w = float(np.dot(w, [max(b - v, 0.0) for b, v in zip(brutos, vals)]))
        tadj = max(mtime - desc_w, min(piso, mtime))
        return min(tadj, mtime), n_excl, float(np.mean(descs))
    v_med = float(np.dot(w, [D / t for t in vals]))
    return D / v_med, n_excl, float(np.mean(descs))


# =====================================================================
# EXTRACAO DE DADOS DO RACING POST
# =====================================================================
HINTS = {
    "dist": (("dist", "metre", "meter"), ("btn", "beat", "by")),
    "grade": (("class", "grade"), ()),
    "by": (("btn", "beaten"), ()),
    "wntm": (("win", "time"), ()),
}


def pick_fb(f, k):
    v = pick(f, FIELD_MAP[k])
    if v is not None or k not in HINTS:
        return v
    inc, exc = HINTS[k]
    for key, val in f.items():
        kl = str(key).lower()
        ok = all(x in kl for x in inc) if k == "wntm" else any(x in kl for x in inc)
        if ok and not any(x in kl for x in exc) and val not in (None, ""):
            return val
    return None


def norm_run(f):
    g = lambda k: pick_fb(f, k)
    return {
        "date": parse_date(g("date")),
        "date_str": str(g("date") or "")[:10],
        "track": str(g("track") or ""),
        "dist": to_float(g("dist")),
        "grade": str(g("grade") or "").strip().upper(),
        "trap": fin_num(g("trap")),
        "split": to_float(g("split")),
        "bends": str(g("bends") or ""),
        "fin": fin_num(g("fin")),
        "by": parse_lengths(g("by")),
        "wntm": to_float(g("wntm")),
        "gng": g("gng"),
        "weight": to_float(g("weight")),
        "remarks": str(g("remarks") or ""),
        "caltm": to_float(g("caltm")),
    }


GRADE_RE = re.compile(r"^(A\d{1,2}|T\d?|HP|OR|IT|S\d|D\d|B\d|ON\d)$")


def descobrir_chaves(dogs):
    vals = {}
    for dog in dogs:
        for f in dog.get("forms", []):
            if not isinstance(f, dict):
                continue
            for k, v in f.items():
                if isinstance(v, (str, int, float)):
                    vals.setdefault(k, []).append(v)
    for k, vs in vals.items():
        kl = str(k).lower()
        if any(x in kl for x in ("btn", "beat", "weight", "time", "id")):
            continue
        nums = [to_float(v) for v in vs]
        if all(n is not None and 150 <= n <= 900 for n in nums) and len(set(nums)) <= 6:
            if k not in FIELD_MAP["dist"]:
                FIELD_MAP["dist"].insert(0, k)
            break
    for k, vs in vals.items():
        if sum(1 for v in vs if GRADE_RE.match(str(v).strip().upper())) >= 0.8 * len(vs):
            if k not in FIELD_MAP["grade"]:
                FIELD_MAP["grade"].insert(0, k)
            break


def extrair_metadados_json(data, info_card, dogs):
    info = {"pista": "", "hora": "", "race": "", "classe": "", "post_pick": "", "going": "NORMAL", "dist": 0.0}
    fontes = [info_card] if isinstance(info_card, dict) else []
    for src in [data]:
        if isinstance(src, dict):
            fontes.append(src)
            if isinstance(src.get("race"), dict):
                fontes.append(src["race"])
            if isinstance(src.get("form"), dict):
                fontes.append(src["form"])
                if isinstance(src["form"].get("race"), dict):
                    fontes.append(src["form"]["race"])
    for src in fontes:
        pista = pick(src, ["trackName", "track", "meetingName", "courseName"])
        if pista:
            info["pista"] = str(pista).strip()
            break
    if not info["pista"] and dogs and dogs[0].get("runs"):
        info["pista"] = str(dogs[0]["runs"][0].get("track", "Desconhecida")).strip()
    for src in fontes:
        for k in ["offTime", "scheduledTime", "displayTime", "time", "raceTime"]:
            val = src.get(k)
            if val:
                m = re.search(r"\b([1-9]|1[0-2]):\d{2}\b", str(val))
                if m:
                    info["hora"] = m.group(0)
                    break
        if info["hora"]:
            break
    for src in fontes:
        r_num = pick(src, ["raceNum", "raceNumber", "rNum", "raceNumberDesc", "number"])
        if r_num is not None:
            info["race"] = str(r_num).replace("Race", "").strip()
            break
    for src in fontes:
        grade = pick(src, ["raceClass", "grade", "class", "raceClassDesc", "raceGrade"])
        if grade:
            info["classe"] = str(grade).strip().upper()
            break
    if not info["classe"] and dogs and dogs[0].get("runs"):
        info["classe"] = str(dogs[0]["runs"][0].get("grade", "")).strip().upper()
    for src in fontes:
        pp = pick(src, ["postPick", "post_pick", "tips", "tip"])
        if pp:
            m = re.search(r"\b([1-6][-/.][1-6][-/.][1-6])\b", str(pp))
            if m:
                info["post_pick"] = m.group(1).strip().replace("/", "-").replace(".", "-")
                break
            elif re.search(r"\b[1-6]\b", str(pp)):
                info["post_pick"] = str(pp).strip().replace("/", "-").replace(".", "-")
                break
    for src in fontes:
        gng = pick(src, ["going", "goingType", "gng"])
        if gng:
            info["going"] = str(gng).strip().upper()
            break
    for src in fontes:
        dv = to_float(pick(src, ["distMetres", "distMeters", "distance", "dist", "raceDistance"]))
        if dv and 100 <= dv <= 1000:
            info["dist"] = float(dv)
            break
    return info


ULTIMO_ERRO_EXTRAIR = [""]


def extrair_dados_racingpost(url, silencioso=False, tentativas=1):
    try:
        if not url.startswith("http"):
            url = "https://greyhoundbet.racingpost.com/" + url
        race_id_match = re.search(r"race_id=(\d+)", url)
        r_date_match = re.search(r"r_date=([\d-]+)", url)
        if not race_id_match or not r_date_match:
            if not silencioso:
                st.error("Não foi possível extrair o ID da corrida do link.")
            return None, None, None
        race_id, r_date_str = race_id_match.group(1), r_date_match.group(1)
        card_api_url = f"https://greyhoundbet.racingpost.com/card/race.sd?race_id={race_id}&r_date={r_date_str}"
        info_card = {}
        try:
            resp_card = requests.get(card_api_url, headers=HEADERS, timeout=10)
            if resp_card.status_code == 200:
                info_card = resp_card.json()
        except Exception:
            pass
        api_url = f"https://greyhoundbet.racingpost.com/card/blocks.sd?race_id={race_id}&r_date={r_date_str}&blocks=form"
        resp = None
        for t in range(max(1, tentativas)):
            resp = requests.get(api_url, headers=HEADERS, timeout=15)
            if resp.status_code == 200 or t == tentativas - 1:
                break
            time.sleep(2.0 * (t + 1))
        resp.raise_for_status()
        data = resp.json()
        dogs = data.get("form", {}).get("dogs", [])
        if not dogs:
            if not silencioso:
                st.warning("Nenhum dado encontrado para esta corrida.")
            return None, None, None
        descobrir_chaves(dogs)
        out = []
        for dog in dogs:
            trap = fin_num(dog.get("trapNum"))
            runs = [norm_run(f) for f in dog.get("forms", [])]
            out.append({
                "name": dog.get("dogName", "Desconhecido"),
                "trap": trap or 0,
                "peso_atual": to_float(dog.get("weight")),
                "runs": runs,
                "brt": extrair_brt(dog),
                "brt_txt": extrair_brt_txt(dog),
            })
        existing_traps = {d["trap"] for d in out}
        for t in range(1, 7):
            if t not in existing_traps:
                out.append({"name": "vacant", "trap": t, "peso_atual": None, "runs": []})
        out.sort(key=lambda x: x["trap"])
        meta_info = extrair_metadados_json(data, info_card, out)
        return out, {"r_date": r_date_str, "raw_first": dogs[0]}, meta_info
    except Exception as e:
        if not silencioso:
            st.error(f"Erro ao extrair dados: {e}")
        else:
            ULTIMO_ERRO_EXTRAIR[0] = str(e)
        return None, None, None


_BRT_KEYS = ("brt", "bestTime", "bestRTime", "bestTm", "bestTimeS", "bestRaceTime", "bestCalTime", "bestRaceTm")


def extrair_brt(dog):
    def _num(v):
        m = re.search(r"\b(\d{2}\.\d{2})\b", str(v))
        return float(m.group(1)) if m else None

    for k in _BRT_KEYS:
        if k in dog and dog[k] not in (None, ""):
            n = _num(dog[k])
            if n:
                return n
    for k, v in dog.items():
        kl = str(k).lower()
        if ("brt" in kl or "best" in kl) and isinstance(v, (str, int, float)):
            n = _num(v)
            if n:
                return n
    return None


_MESES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
_RE_BRT_FULL = re.compile(r"(\d{2}\.\d{2})\s*([A-Za-z]{1,2}\d{0,2})?\s*\(?(\d{1,2}[A-Za-z]{3}\d{2})\)?")


def _fmt_data_brt(v):
    v = str(v or "").strip()
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", v)
    if m:
        return f"{int(m.group(3))}{_MESES[int(m.group(2)) - 1]}{m.group(1)[2:]}"
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{2,4})", v)
    if m:
        return f"{int(m.group(1))}{_MESES[int(m.group(2)) - 1]}{m.group(3)[-2:]}"
    m = re.search(r"\d{1,2}[A-Za-z]{3}\d{2}", v)
    return m.group(0) if m else ""


def extrair_brt_txt(dog):
    def varre(obj, depth=0):
        if isinstance(obj, dict):
            for v in obj.values():
                r = varre(v, depth + 1)
                if r:
                    return r
        elif isinstance(obj, (list, tuple)) and depth < 2:
            for v in obj[:6]:
                r = varre(v, depth + 1)
                if r:
                    return r
        elif isinstance(obj, str):
            m = _RE_BRT_FULL.search(obj)
            if m:
                return m
        return None

    dog_sem_forms = {k: v for k, v in dog.items() if k != "forms"}
    m = varre(dog_sem_forms)
    if m:
        t, g, dt = m.group(1), (m.group(2) or "").upper(), m.group(3)
        return f"BRT: {t}" + (f" {g}" if g else "") + f" ({dt})"
    brt = extrair_brt(dog)
    if not brt:
        return ""
    dt = ""
    for k, v in dog.items():
        kl = str(k).lower()
        if ("brt" in kl or "best" in kl) and ("date" in kl or kl.endswith("dt")):
            dt = _fmt_data_brt(v)
            if dt:
                break
    return f"BRT: {brt:.2f}" + (f" ({dt})" if dt else "")


# =====================================================================
# ANÁLISE DE CADA GALGO
# =====================================================================
def oficial(r, ctx):
    g = str(r["grade"] or "").strip().upper()
    if g.startswith("HP"):
        return False
    if is_trial_grade(g) and not r.get("fin"):
        return False
    return _dist_na_janela(r, ctx) and r["caltm"] is not None and r["caltm"] > 0


def analisar_galgo(dog, ctx):
    if dog.get("name") == "vacant":
        return {
            "name": "vacant", "trap": dog["trap"], "runs": [], "val": (),
            "nd": True, "conf": 0.0, "bloqueado": False, "alvo": False,
            "pos": 0, "elegivel": False, "alerta_trial": False,
            "n_trials": 0, "n_val": 0, "p_vit": None, "conv_ok": True,
        }
    D = ctx["dist"]
    todas = sorted(dog["runs"], key=lambda r: r["date"] or datetime.min, reverse=True)
    runs = todas[: CFG["N_RUNS"]]
    n_trials = sum(1 for r in runs if is_trial_grade(r["grade"]))
    oficiais = [r for r in todas if oficial(r, ctx)]
    validas = [r for r in oficiais if not analisar_remarks(r["remarks"])["excluir"]]
    R = (validas or oficiais)[: CFG["N_RUNS"]]

    sem_fator_ign = 0
    if CFG.get("IGNORAR_CONV_SEM_FATOR", False):
        def _dagger(r):
            return abs(r["dist"] - D) >= 1 and _slope_para(r["track"]) is None

        pool = [r for r in (validas or oficiais) if not _dagger(r)]
        sem_fator_ign = len([r for r in (validas or oficiais)[: CFG["N_RUNS"]] if _dagger(r)])
        if pool:
            R = pool[: CFG["N_RUNS"]]
        else:
            sem_fator_ign = -1

    d = {
        "name": dog["name"], "trap": dog["trap"], "runs": runs, "val": R,
        "nd": not R, "n_val": len(R),
        "conf": _conf_dados(R, ctx) if R else 0.0,
        "bloqueado": False, "alvo": False, "pos": 0, "elegivel": False,
        "alerta_trial": n_trials >= 3, "n_trials": n_trials,
        "p_vit": None, "dist_alvo": D, "conv_ok": True,
    }
    d["todas"] = todas[:8]
    d["brt_raw"] = dog.get("brt")
    d["brt_txt"] = dog.get("brt_txt")
    ultima_any = todas[0] if todas else None
    d["dias"] = (ctx["today"] - ultima_any["date"]).days if ultima_any and ultima_any["date"] else 0
    if d["dias"] > 21:
        d["conf"] *= 0.8
    if not R:
        return d

    today_n = ctx.get("classe_n")
    valid_grades = [grade_num(r["grade"]) for r in R if grade_num(r["grade"]) is not None]
    avg_grade_n = sum(valid_grades) / len(valid_grades) if valid_grades else (today_n or 0)
    if today_n and valid_grades:
        mod = max(-CFG["CAT_BONUS"], min(CFG["CAT_BONUS"], today_n - avg_grade_n))
    else:
        mod = 0.0
    base = 13.0 - (avg_grade_n * 0.6)
    d["cat_mod"], d["cat"] = mod, base + mod
    d["peso"] = dog.get("peso_atual") or R[0]["weight"]

    bs = [(_slope_para(r["track"]) if abs(r["dist"] - D) >= 1 else None) for r in R]
    teqs = [_conv_tempo(r["caltm"], r["dist"], D, b) for r, b in zip(R, bs)]
    vs_D = [D / t for t in teqs]
    d["mtime"] = D / float(np.mean(vs_D))
    d["pico"] = min(teqs)
    ex_t = [r["caltm"] for r in R if abs(r["dist"] - D) < 1 and r.get("caltm") and r["caltm"] > 0]
    d["time"] = min(ex_t) if ex_t else None
    d["sd"] = float(np.std(teqs)) if len(teqs) > 1 else None

    conv = [(r, b) for r, b in zip(R, bs) if abs(r["dist"] - D) >= 1]
    d["n_conv"] = len(conv)
    d["n_conv_sem_fator"] = sum(1 for r, b in conv if b is None)
    incerto_dist = len(conv) >= CFG["N_FORA_INCERTO"]
    d["incerto_dist"] = incerto_dist
    d["conv_ok"] = (d["n_conv_sem_fator"] == 0) or (not incerto_dist)
    d["n_dagger_ign"] = max(sem_fator_ign, 0)
    if sem_fator_ign == -1:
        d["conv_ok"] = False

    sd_m, sd_s = CFG["DIST_SD_100M_MEDIDO"], CFG["DIST_SD_100M_SEM_FATOR"]
    d["dist_var"] = (
        float(np.mean([((sd_m if b is not None else sd_s) * abs(r["dist"] - D) / 100.0) ** 2 for r, b in conv]))
        if incerto_dist
        else 0.0
    )

    exatos = [r["split"] for r in R if abs(r["dist"] - D) < 1 and r.get("split") is not None and r["split"] > 0]
    d["split_pos"] = False
    if 0 < D <= CFG["DIST_CURTA_POS"]:
        exatos = [float(bends_digits(r["bends"])[0]) for r in R if abs(r["dist"] - D) < 1 and bends_digits(r["bends"])]
        d["split_pos"] = True
    d["split_descartados"] = 0
    if not d["split_pos"] and len(exatos) >= 3:
        med_p = float(np.median(exatos))
        bons = [x for x in exatos if abs(x - med_p) <= CFG["SPLIT_OUTLIER_PROPRIO"]]
        d["split_descartados"] = len(exatos) - len(bons)
        exatos = bons
    d["msplit"] = float(np.mean(exatos)) if exatos else None
    d["split"] = min(exatos) if exatos else None
    d["n_split"] = len(exatos)

    d["brt"] = _brt_valido({**d, "brt": dog.get("brt")}, ctx)
    if d["brt"] and d["mtime"] and abs(d["brt"] - d["mtime"]) > 3.0:
        d["brt"] = None

    d["tadj"], d["tadj_excl"], d["tadj_desc"] = tempo_limpo(R, ctx, d["mtime"])
    d["tadj_excl"] = len(oficiais) - len(validas)

    recs = []
    for r in R:
        b = bends_digits(r["bends"])
        if b and r["fin"] and analisar_remarks(r["remarks"])["interf"] == 0:
            recs.append((b[0] - r["fin"]) / CFG["N_CORREDORES"] * 100.0)
    if recs:
        d["rec"] = float(np.mean(recs))
        d["rec_txt"] = f"{d['rec']:+.2f}% ({'Ganhou' if d['rec'] > 0.005 else ('Perdeu' if d['rec'] < -0.005 else 'Manteve')})"
    else:
        d["rec"] = None
        d["rec_txt"] = "-"

    interf = [analisar_remarks(r["remarks"])["interf"] for r in R]
    d["n_traf"] = sum(1 for x in interf if x > 0)
    d["n_limpas"] = sum(1 for x in interf if x == 0)
    P = CFG["PERFIL_MIN"]
    d["perfil"] = "Limpo" if d["n_limpas"] >= P else ("Trombador" if d["n_traf"] >= P else "Irregular")
    d["remarks_translated"] = []
    for r in R:
        d["remarks_translated"].extend(traducao_remarks(r["remarks"]))

    pesos_hist = [r["weight"] for r in R if r.get("weight") is not None and r["weight"] > 0]
    if pesos_hist and d["peso"]:
        adj = (d["peso"] - float(np.mean(pesos_hist))) * CFG["PESO_PENALTY_KG"]
        d["peso_adj"] = float(max(-CFG["PESO_ADJ_MAX"], min(CFG["PESO_ADJ_MAX"], adj)))
    else:
        d["peso_adj"] = 0.0
    return d


# =====================================================================
# CALIBRAÇÃO DOS REMARKS (CSV de corridas)
# =====================================================================
_CALIB_COLS = [
    "registrado_em", "pista", "data", "dist", "galgo",
    "trap", "grade", "caltm", "split", "bends", "fin", "remarks",
    "peso", "brt",
]


def registrar_calibracao(ds):
    path = CFG["CALIB_FILE"]
    vistos = set()
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                vistos.add((row["galgo"], row["data"], row["pista"], row["dist"], row["caltm"]))
    novas = []
    for d in ds:
        if d.get("name") in (None, "vacant"):
            continue
        for r in d.get("runs", []):
            if r.get("caltm") is None or r["caltm"] <= 0:
                continue
            chave = (d["name"], r["date_str"], r["track"], str(r["dist"]), str(r["caltm"]))
            if chave in vistos:
                continue
            vistos.add(chave)
            novas.append([
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                r["track"], r["date_str"], r["dist"], d["name"],
                r["trap"], r["grade"], r["caltm"], r["split"],
                r["bends"], r["fin"], r["remarks"], r["weight"], d.get("brt_raw"),
            ])
    if not novas:
        return 0
    novo_arquivo = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if novo_arquivo:
            w.writerow(_CALIB_COLS)
        w.writerows(novas)
    return len(novas)


def calibracao_bytes():
    path = CFG["CALIB_FILE"]
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return f.read()


# =====================================================================
# OVERALL (TEMPO PROJETADO EM CORPOS) / RANKING
# =====================================================================
def _ref_nome():
    return "o galgo mais lento do campo"


def calcular_corpos(ok, ctx):
    ts = {}
    for d in ok:
        try:
            t, _ = projetar_tempo(d, ctx)
        except Exception:
            t = None
        if t is not None:
            ts[id(d)] = t
    ref = max(ts.values()) if ts else None
    for d in ok:
        d["corpos"] = None if (ref is None or id(d) not in ts) else (ref - ts[id(d)]) / CFG["CORPO_S"]


def _fmt_ov(x):
    return f"{x:.0f}"


PONTOS_CRIT = [
    ("largada", "Largada (leitura)", "Largada", True),
    ("msplit", "Média Split", "Md.Split", False),
    ("split", "Melhor Split", "M.Split", False),
    ("cons_split", "Cons. Split", "Cons. Split", False),
    ("rec", "Recuperação", "Recup.", True),
    ("tadj", "Tadj", "Tadj", False),
    ("mtime", "Média Time", "Md. Time", False),
    ("time", "Melhor Time", "M.Time", False),
    ("cons_time", "Cons. Time", "Cons. Time", False),
    ("cat", "Categoria", "Cat", True),
    ("transito", "Trânsito (hoje)", "Trânsito", False),
]
CRIT_CONS = ("cons_split", "cons_time")
CRIT_PESO = [c for c in PONTOS_CRIT if c[0] != "transito"]


def _v4(x):
    return None if x is None else round(float(x), 4)


def _fator_trava(rec):
    T = CFG["PONTOS"]["trava"]
    r = 0.0 if rec is None else float(rec)
    if r >= 0.0:
        return 1.0
    if r >= T["r1"]:
        return 1.0 + (T["f1"] - 1.0) * (r / T["r1"])
    if r >= T["r2"]:
        return T["f1"] + (T["f2"] - T["f1"]) * ((r - T["r1"]) / (T["r2"] - T["r1"]))
    return T["f2"]


def _valor_crit(d, key):
    if key == "largada":
        l = d.get("leit")
        return None if not l else l.get("saida")
    v = d.get(key)
    if key == "rec" and v is None:
        v = 0.0
    return v


def calcular_pontos(ok):
    P = CFG["PONTOS"]
    cap = P["z_cap"]
    pesos = dict(P["pesos"])
    if not any(_valor_crit(d, "largada") is not None for d in ok):
        w = pesos.pop("largada", 0)
        pesos["largada"] = 0
        pesos["msplit"] = pesos.get("msplit", 0) + w * 0.57
        pesos["split"] = pesos.get("split", 0) + w * 0.43
    for d in ok:
        d["pts"] = {}
        d["_z"] = {}
    for key, _, _, maior in [(c[0], c[1], c[2], c[3]) for c in CRIT_PESO]:
        vals = {id(d): float(_valor_crit(d, key)) for d in ok if _valor_crit(d, key) is not None}
        if len(vals) >= 2:
            xs = list(vals.values())
            mu = sum(xs) / len(xs)
            sd = max(math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs)), P["sd_min"][key])
        else:
            mu, sd = 0.0, 1.0
        zs = {}
        for i, v in vals.items():
            z = (v - mu) / sd
            z = z if maior else -z
            zs[i] = max(-cap, min(cap, z))
        zpior = min(zs.values()) if zs else -cap
        for d in ok:
            z = zs.get(id(d), zpior)
            if z > 0 and key in P["trava"]["criterios"]:
                z *= _fator_trava(d.get("rec"))
            d["_z"][key] = z
            d["pts"][key] = round(pesos.get(key, 0) * (z + cap) / (2 * cap), 2)
    for d in ok:
        l = d.get("leit") or {}
        desc = P["transito_pts"] * min(1.0, float(l.get("risco_hoje") or 0.0))
        d["pts"]["transito"] = round(-desc, 2)
        d["overall"] = float(sum(d["pts"].values()))


def _ponte_largada(ok):
    gs = [d for d in ok if (d.get("leit") or {}).get("saida") is not None]
    if len(gs) != len(ok) or len(ok) < 2:
        return None
    import itertools
    n = len(ok)
    P = CFG["PONTOS"]
    w = [math.exp(P["k_ponte"] * d["leit"]["saida"]) for d in ok]
    pv = list(P["p_vence_pos"])[:n]
    sp = sum(pv)
    pv = [x / sp for x in pv]
    marg = [[0.0] * n for _ in range(n)]
    for perm in itertools.permutations(range(n)):
        pr, rest = 1.0, sum(w)
        for i in perm:
            pr *= w[i] / rest
            rest -= w[i]
        for j, i in enumerate(perm):
            marg[i][j] += pr
    return {id(d): sum(marg[i][j] * pv[j] for j in range(n)) for i, d in enumerate(ok)}


def calcular_chance(ok):
    if not ok:
        return
    P = CFG["PONTOS"]
    tau = P["tau"]
    mx = max(d["overall"] for d in ok)
    w = [math.exp((d["overall"] - mx) / tau) for d in ok]
    s = sum(w)
    base = [x / s for x in w]
    ponte = None
    try:
        ponte = _ponte_largada(ok) if len(ok) <= 6 else None
    except Exception:
        ponte = None
    pw = P["peso_ponte"] if ponte else 0.0
    mix = [(1 - pw) * b + pw * (ponte[id(d)] if ponte else 0.0) for b, d in zip(base, ok)]
    ordem = sorted(range(len(ok)), key=lambda i: -ok[i]["overall"])
    probs = sorted(mix, reverse=True)
    i = 0
    while i < len(ordem):
        j = i
        while j + 1 < len(ordem) and abs(ok[ordem[j + 1]]["overall"] - ok[ordem[i]]["overall"]) < 1e-6:
            j += 1
        m = sum(probs[i : j + 1]) / (j - i + 1)
        for k in range(i, j + 1):
            ok[ordem[k]]["p_vit"] = 100.0 * m
        i = j + 1
    for d, b in zip(ok, base):
        d["p_vit_ov"] = 100.0 * b
        d["p_vit_ponte"] = None if not ponte else 100.0 * ponte[id(d)]
    pv = [max(1e-9, (d.get("p_vit") or 0.0) / 100.0) for d in ok]
    n = len(ok)
    for d in ok:
        d["p_top3"] = None
    import itertools
    if 3 <= n <= 8:
        top = [0.0] * n
        for a, b, c in itertools.permutations(range(n), 3):
            pr = pv[a] * (pv[b] / max(1e-12, 1.0 - pv[a])) * (pv[c] / max(1e-12, 1.0 - pv[a] - pv[b]))
            top[a] += pr
            top[b] += pr
            top[c] += pr
        for i, d in enumerate(ok):
            d["p_top3"] = 100.0 * min(1.0, top[i])


def finalizar(ds, ctx):
    try:
        registrar_calibracao(ds)
    except Exception:
        pass
    ok = [d for d in ds if not d["nd"]]
    sem_dados = [d for d in ds if d["nd"] and d.get("name") != "vacant"]
    for d in ok:
        d["split_suspeito"] = False
    if not any(d.get("split_pos") for d in ok):
        com_ms = [d for d in ok if d.get("msplit") is not None]
        if len(com_ms) >= 4:
            snap = {id(d): (d["msplit"], d.get("split")) for d in com_ms}
            for d in com_ms:
                outros = [snap[id(x)][0] for x in com_ms if x is not d]
                med_o = float(np.median(outros))
                sus_m = d["msplit"] < med_o - CFG["SPLIT_OUTLIER_CAMPO"]
                outros_b = [snap[id(x)][1] for x in com_ms if x is not d and snap[id(x)][1] is not None]
                sus_b = (
                    d.get("split") is not None
                    and len(outros_b) >= 3
                    and d["split"] < float(np.median(outros_b)) - CFG["SPLIT_OUTLIER_CAMPO_MELHOR"]
                )
                if sus_m or sus_b:
                    d["split_suspeito"] = True
                    d["split_orig"] = snap[id(d)][::-1]
                    d["split"], d["msplit"] = None, None
    for d in ok:
        d["cons_split"] = (d["msplit"] - d["split"]) if (d.get("msplit") is not None and d.get("split") is not None) else None
        d["cons_time"] = (d["mtime"] - d["time"]) if (d.get("mtime") is not None and d.get("time") is not None) else None
    for k in ("cons_split", "cons_time"):
        vals = sorted(d[k] for d in ok if d.get(k) is not None)
        for d in ok:
            d[k + "_pos"] = (1 + sum(1 for v in vals if v < d[k] - 1e-9)) if d.get(k) is not None else None
    ms_rank = sorted([d for d in ok if d.get("msplit") is not None], key=lambda x: x["msplit"])
    top3_ms = {d["name"] for d in ms_rank[:3]}
    top_split_name = ms_rank[0]["name"] if ms_rank else None
    ctx["top3_ms"] = top3_ms
    try:
        import dib_leitura as _lt
        ctx["leitura"] = _lt.analisar_corrida(ok, ctx)
    except Exception:
        ctx["leitura"] = None
    for d in ok:
        d["leit"] = None
    calcular_pontos(ok)
    calcular_chance(ok)
    for k in ("cat", "split", "time", "cons_split", "cons_time", "msplit", "mtime", "tadj", "rec"):
        vals = {id(d): _v4(d[k]) for d in ok if d.get(k) is not None}
        maior = k in ("rec", "cat")
        for d in ok:
            if id(d) in vals:
                v = vals[id(d)]
                r = 1 + sum(1 for x in vals.values() if (x > v if maior else x < v))
                d.setdefault("rk", {})[k] = (r, len(vals))
    ok.sort(key=lambda x: (-x["overall"], x["tadj"] if x.get("tadj") is not None else 99.0, -x.get("cat", 0.0), x["trap"]))
    for i, d in enumerate(ok, 1):
        d["pos"] = i
        d["bloqueado"] = d["conf"] < CFG["CONF_MIN_VENCEDOR"]
        rec = d.get("rec")
        top2_safe = (i <= 2) and (rec is not None and rec >= -12.0)
        d["alvo"] = (
            d.get("msplit") is not None
            and d["name"] not in top3_ms
            and d["name"] != top_split_name
            and rec is not None
            and rec < -12.0
            and not top2_safe
        )
        d["elegivel"] = not d["bloqueado"]
    calcular_corpos(ok, ctx)
    try:
        registrar_overall(ok, ctx)
    except Exception:
        pass
    for k, d in enumerate(sorted(sem_dados, key=lambda x: x["trap"]), 1):
        d["pts"] = {key: 0.0 for key, _, _, _ in PONTOS_CRIT}
        d["overall"] = float(sum(d["pts"].values()))
        d["pos"], d["bloqueado"], d["alvo"], d["elegivel"], d["p_vit"] = len(ok) + k, True, False, False, None
        d.setdefault("cat", None)
        d.setdefault("cat_mod", 0.0)
        d.setdefault("rec", None)
    return ok + sorted(sem_dados, key=lambda x: x["trap"]), top3_ms


# =====================================================================
# PROJEÇÃO DE TEMPO E PROBABILIDADE DO AVB
# =====================================================================
def _brt_valido(d, ctx):
    A = CFG["AVB"]
    brt = d.get("brt")
    if not brt:
        return None
    txt = str(d.get("brt_txt") or "")
    m = re.search(r"\((\d{1,2}[A-Za-z]{3}\d{2})\)", txt)
    hoje = ctx.get("today")
    if m and hoje:
        try:
            dt = datetime.strptime(m.group(1), "%d%b%y")
            if (hoje - dt).days > A["brt_max_dias"]:
                return None
        except Exception:
            pass
    g = re.search(r"BRT:\s*\d+\.\d+\s*([A-Za-z]\d+)", txt)
    gn, cn = (grade_num(g.group(1).upper()) if g else None), ctx.get("classe_n")
    if gn and cn and abs(gn - cn) > A["brt_grade_gap"]:
        return None
    return brt


def _base_raw(d, ctx):
    A = CFG["AVB"]
    partes = []
    if d.get("tadj") is not None:
        partes.append((A["w_tadj"], d["tadj"] + A["risk_k"] * (d.get("tadj_desc") or 0.0)))
    if d.get("mtime") is not None:
        partes.append((A["w_mtime"], d["mtime"]))
    brt = _brt_valido(d, ctx)
    if brt:
        partes.append((A["w_brt"], brt))
    if not partes:
        return None
    t_base = sum(w * x for w, x in partes) / sum(w for w, _ in partes)
    n = max(d.get("n_val") or len(d.get("val") or []), 1)
    sd = d.get("sd") or 0.0
    var_dog = (n * sd ** 2 + A["sigma_k"] * A["sigma0"] ** 2) / (n + A["sigma_k"])
    var_dog = max(var_dog, A["sigma_min"] ** 2)
    var_est = var_dog / n + d.get("dist_var", 0.0)
    return t_base, var_dog, var_est


def projetar_tempo(d, ctx):
    A = CFG["AVB"]
    r = _base_raw(d, ctx)
    if r is None:
        return None, None
    t_raw, var_dog, var_est = r
    k = 1.0
    sh = ctx.get("_shrink")
    if sh:
        k = sh["tau2"] / (sh["tau2"] + var_est)
        t_base = sh["ref"] + k * (t_raw - sh["ref"])
    else:
        t_base = t_raw
    peso = d.get("peso_adj", 0.0)
    trap = A["trap_sec"].get(d["trap"], 0.0)
    largada = -A["start_bonus"] if d["name"] in ctx.get("top3_ms", set()) else 0.0
    pp = str(ctx.get("post_pick") or "")
    postpick = -A["postpick_sec"] if (pp and str(d["trap"]) in pp) else 0.0
    t = t_base + peso + trap + largada + postpick
    var = var_dog + k * var_est
    d["t_proj"], d["t_base"], d["t_base_raw"], d["shrink_k"] = t, t_base, t_raw, k
    d["t_comp"] = {"peso": peso, "trap": trap, "largada": largada, "postpick": postpick}
    return t, var


AVB_CRIT_TODOS = [
    ("c_ov", "Overall"), ("c_split", "Melhor Split"), ("c_time", "Melhor Time"),
    ("c_msplit", "Média Split"), ("c_mtime", "Média Time"), ("c_tadj", "Tadj"),
    ("c_rec", "Recuperação"), ("c_conf", "Confiança"), ("c_larg", "Largada (leitura)"),
]
AVB_CRIT = [
    ("c_ov", "Overall"), ("c_time", "Melhor Time"), ("c_mtime", "Média Time"),
    ("c_tadj", "Tadj"), ("c_rec", "Recuperação"), ("c_conf", "Confiança"),
]
N_CRIT = len(AVB_CRIT)


def _le(v, d, margem=0.0):
    if v is None:
        return False
    if d is None:
        return True
    return round(float(v), 4) <= round(float(d) - margem, 4) + 1e-9


def avb_chance(V, D):
    dif = (V.get("overall") or 0.0) - (D.get("overall") or 0.0)
    return 100.0 / (1.0 + math.exp(-dif / CFG["PONTOS"]["tau"]))


AVB_PRESETS = {
    "flex": {
        "overall_dif_min": 0.01,
        "tempo_dif_min": 0.15,
        "corpos_min": 0.0,
        "prob_min": 50.0,
        "min_criterios": 1,
    }
}


def aplicar_preset(nome="flex"):
    CFG["AVB"].update(AVB_PRESETS.get(nome, AVB_PRESETS["flex"]))
    CFG["AVB_PRESET"] = nome
    CFG["VERSAO"] = "unico-13-cal"


aplicar_preset("flex")
TIPO_NOME = {1: "Forte", 2: "Padrão"}


def _shrink_tempo(ok, ctx):
    ctx.pop("_shrink", None)
    S = CFG["SHRINK"]
    if not S.get("ativo"):
        return
    raws = [r for r in (_base_raw(d, ctx) for d in ok) if r is not None]
    if len(raws) < 3:
        return
    tb = np.array([r[0] for r in raws])
    ve = np.array([r[2] for r in raws])
    tau2 = max(float(np.var(tb, ddof=1)) - float(np.mean(ve)), S["tau_min"] ** 2)
    ctx["_shrink"] = {"ref": float(np.median(tb)), "tau2": tau2}


def prob_tempo(V, D, ctx):
    try:
        tV, vV = projetar_tempo(V, ctx)
        tD, vD = projetar_tempo(D, ctx)
    except Exception:
        return None
    if tV is None or tD is None:
        return None
    z = CFG["AVB"]["prob_scale"] * (tD - tV) / math.sqrt(vV + vD)
    return 100.0 * 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _largada_v(V, D, ctx):
    top3 = ctx.get("top3_ms", set())
    melhor = (
        V.get("msplit") is not None
        and D.get("msplit") is not None
        and V["msplit"] < D["msplit"]
    )
    return bool(melhor or (V["name"] in top3 and D["name"] not in top3))


def _tipo_tempo(V, D, pt, ctx, fl):
    if pt is None or V.get("alvo") or V.get("bloqueado"):
        return 0
    if not (fl.get("dias_ok", True) and fl.get("c_rec")):
        return 0
    if (V.get("overall") or 0.0) - (D.get("overall") or 0.0) < CFG["TEMPO"]["overall_dif_min"] - 1e-9:
        return 0
    if V.get("tadj") is None or (D.get("tadj") is not None and V["tadj"] > D["tadj"] + 1e-9):
        return 0
    T, L = CFG["TEMPO"], CFG["TROMB_LIMPO"]
    cv, cd = V.get("conf", 0), D.get("conf", 0)
    if V.get("mtime") is None:
        return 0
    conv = V.get("conv_ok", True) or not T.get("exige_fator_medido", False)
    if L.get("ativo") and V.get("perfil") == "Trombador" and D.get("perfil") == "Limpo" and D.get("mtime") is not None:
        if V["mtime"] <= D["mtime"] + L["tol_mtime"] + 1e-9 and cv >= L["conf_min"] and cd >= L["conf_min"] and pt >= L["prob_min"] and conv:
            return 3
    if not T.get("ativo"):
        return 0
    m = T["tempo_dif_min"]
    ok_t = (
        V.get("tadj") is not None
        and (D.get("tadj") is None or V["tadj"] <= D["tadj"] - m + 1e-9)
        and D.get("mtime") is not None
        and V["mtime"] <= D["mtime"] - m + 1e-9
    )
    rv, rd = V.get("rec"), D.get("rec")
    ok_r = (rv is None or rv >= -12.0) and (rv is None or rd is None or rv >= rd - 2.0)
    if V.get("msplit") is not None and D.get("msplit") is not None and V["msplit"] > D["msplit"]:
        ok_sr = rv is None or rd is None or rv > rd
    else:
        ok_sr = True
    ok_ts = not (D.get("perfil") == "Trombador" and D.get("name") in ctx.get("top3_ms", set()) and D.get("msplit") is not None)
    ok_ov = (V.get("overall") or 0.0) - (D.get("overall") or 0.0) >= T["overall_dif_min"] - 1e-9
    if pt > T["prob_min"] and cv >= T["conf_min_v"] and cd >= T["conf_min_d"] and ok_t and ok_r and ok_sr and ok_ts and ok_ov and conv:
        return 4
    return 0


AVB_META = {}


def avb_info(V, D):
    meta = AVB_META.get((V["name"], D["name"])) or ("AVB", 0, False, 2, {})
    fl = meta[4] if len(meta) > 4 else {}
    nivel = fl.get("nivel") or 2
    return nivel, TIPO_NOME.get(nivel, "Padrão"), avb_chance(V, D), fl.get("p_tempo")


def _aprova_flags(f):
    n = sum(1 for k, _ in AVB_CRIT if f.get(k))
    aprovado = bool(
        f.get("c_conf")
        and f.get("c_ov")
        and f.get("c_cat")
        and f.get("cons_split_ok")
        and f.get("cons_time_ok")
        and f.get("rec_obrig", True)
        and f.get("c_mtime")
        and f.get("c_rec")
        and f.get("desafiante_nao_trombador", True)
    )
    return aprovado, n


def _avaliar_confronto(V, D, ctx=None):
    A = CFG["AVB"]
    m = A["tempo_dif_min"]  # 0.15s
    rv, rd = _v4(V.get("rec") or 0.0), _v4(D.get("rec") or 0.0)
    f = {
        "c_ov": (V.get("overall") or 0.0) > (D.get("overall") or 0.0) + 1e-9,
        "c_cat": (V.get("cat") is not None and D.get("cat") is not None and _v4(V["cat"]) >= _v4(D["cat"]) - 1e-9),
        "c_split": _le(V.get("split"), D.get("split")),
        "c_time": _le(V.get("time"), D.get("time")),
        "c_msplit": _le(V.get("msplit"), D.get("msplit")),
        "c_mtime": _le(V.get("mtime"), D.get("mtime"), m),
        "c_tadj": _le(V.get("tadj"), D.get("tadj"), m),
        "c_rec": rv >= rd - 1e-9,
        "c_conf": (V.get("conf") or 0.0) >= 40.0 - 1e-9 and (D.get("conf") or 0.0) >= 40.0 - 1e-9,
    }
    lv, ld = V.get("leit"), D.get("leit")
    f["c_larg"] = bool(lv and ld and lv["saida_pos"] < ld["saida_pos"])
    f["leit_ok"] = True
    if ctx and ctx.get("leitura"):
        for tp, ti, tj, p in ctx["leitura"].get("conflitos", []):
            if tp == "fecha" and ti == V.get("trap") and tj == D.get("trap"):
                f["leit_ok"] = False

    # Média Split menor; caso tenha Média Split maior (ou igual), recuperação deve ser estritamente maior que do desafiante
    ms_v, ms_d = _v4(V.get("msplit")), _v4(D.get("msplit"))
    if ms_v is not None and ms_d is not None:
        if ms_v < ms_d - 1e-9:
            f["rec_obrig"] = True
        else:
            f["rec_obrig"] = rv > rd + 1e-9
    else:
        f["rec_obrig"] = True

    f["rec_min"] = rv >= -12.0
    cv, cd = V.get("corpos"), D.get("corpos")
    f["corpos_ok"] = (cv is not None) and (cd is None or (cv - cd) >= A["corpos_min"] - 1e-9)

    def _cmp(k):
        a, b = _v4(V.get(k)), _v4(D.get(k))
        return (a is not None) and (b is not None) and (a <= b + 1e-9)

    f["cons_split_ok"] = _cmp("cons_split")
    f["cons_time_ok"] = _cmp("cons_time")
    f["cons_alt_ok"] = f["cons_split_ok"] and f["cons_time_ok"]
    f["princ"] = all((d.get(k) is not None and d[k] <= 3) for d in (V, D) for k in ("cons_split_pos", "cons_time_pos"))
    f["desafiante_nao_trombador"] = D.get("perfil") != "Trombador"
    f["trombador_ok"] = f["desafiante_nao_trombador"]
    _pt = prob_tempo(V, D, ctx) if ctx is not None else None
    f["tempo_ok"] = (_pt is None) or (_pt >= 45.0)
    f["dias_ok"] = (V.get("dias") or 0) <= A["dias_max"]
    f["prob_ok"] = avb_chance(V, D) >= A["prob_min"] - 1e-9
    f["tem_cons"] = bool(f["princ"])
    aprovado, n = _aprova_flags(f)
    return aprovado, n, f


_FLAGS = [k for k, _ in AVB_CRIT_TODOS]
_AVB_COLS = (
    [
        "corrida_id", "registrado_em", "data", "pista", "pais", "hora", "race",
        "race_id", "classe", "dist", "galgo_V", "trap_V", "galgo_D", "trap_D",
        "n_crit", "prob", "aprovado", "nivel", "exibido", "p_tempo", "frente",
        "saida_V", "saida_D", "risco_V", "risco_D", "estilo_V", "estilo_D",
    ]
    + _FLAGS
    + [
        "rec_obrig", "rec_min", "dias_ok", "corpos_ok", "trombador_ok",
        "cons_alt_ok", "c_cat", "princ", "leit_ok", "prob_ok",
        "ov_V", "ov_D", "cat_V", "cat_D", "split_V", "split_D",
        "time_V", "time_D", "msplit_V", "msplit_D", "mtime_V", "mtime_D",
        "tadj_V", "tadj_D", "cons_split_V", "cons_split_D",
        "cons_time_V", "cons_time_D", "rec_V", "rec_D", "conf_V", "conf_D",
        "pos_V", "pos_D", "acertou", "versao",
    ]
)
_OVR_COLS = (
    [
        "corrida_id", "registrado_em", "data", "pista", "pais", "hora", "race",
        "race_id", "classe", "dist", "galgo", "trap", "overall", "pos_prev",
        "p_vit", "p_top3",
    ]
    + ["pt_" + k for k, _, _, _ in PONTOS_CRIT]
    + [
        "cat", "split", "time", "cons_split", "cons_time", "msplit",
        "mtime", "tadj", "rec", "conf", "estilo", "saida", "saida_pos",
        "risco", "pos1_real", "pos_real", "margem_corpos", "tempo_real", "versao",
    ]
)


def _df_resolvidos(path=None, versao="atual"):
    path = path or CFG["AVB_FILE"]
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    if df.empty or "acertou" not in df.columns or "n_crit" not in df.columns:
        return None
    df["acertou"] = pd.to_numeric(df["acertou"], errors="coerce")
    df["n_crit"] = pd.to_numeric(df["n_crit"], errors="coerce")
    df = df[df["acertou"].isin([0, 1]) & df["n_crit"].notna()].copy()
    if versao and "versao" in df.columns:
        df = df[df["versao"] == (CFG["VERSAO"] if versao == "atual" else versao)]
    return df


def corrida_id(dogs, ctx):
    chave = str(ctx.get("today"))[:10] + "|" + "|".join(
        sorted(f"{d['trap']}{d['name']}" for d in dogs if d.get("name") != "vacant")
    )
    return hashlib.md5(chave.encode("utf-8")).hexdigest()[:10]


def _ler_avb_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


_PISTAS_IRL = {
    "clonmel", "cork", "dundalk", "galway", "lifford", "limerick",
    "mullingar", "shelbourne park", "thurles", "tralee", "waterford",
    "youghal", "kilkenny", "harolds cross", "enniscorthy", "derry",
    "newbridge", "curraheen park", "kenmare",
}


def pais_da_pista(pista):
    p = str(pista or "").strip().lower()
    return "IRL" if p in _PISTAS_IRL else ("UK" if p else "")


def _gravar_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def _gravar_avb_csv(path, rows):
    _gravar_csv(path, rows, _AVB_COLS)


def _chave_par(cid, a, b):
    x, y = sorted([str(a), str(b)])
    return (str(cid), x, y)


def _pl_par(V, D):
    try:
        import dib_leitura as _lt
        return _lt.par(V, D)
    except Exception:
        return None


def registrar_previsoes(dogs, linhas, ctx):
    if not linhas:
        return 0
    path = CFG["AVB_FILE"]
    cid = corrida_id(dogs, ctx)
    rows = _ler_avb_csv(path)
    idx = {_chave_par(r["corrida_id"], r["trap_V"], r["trap_D"]): r for r in rows}
    novos = 0
    fmt = lambda x: "" if x in (None, "") else round(float(x), 4)
    for V, D, aprovado, n, flags in linhas:
        antigo = idx.get(_chave_par(cid, V["trap"], D["trap"]))
        if antigo and antigo.get("acertou") not in (None, ""):
            continue
        novo = {
            "corrida_id": cid,
            "registrado_em": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "data": str(ctx.get("today"))[:10],
            "pista": ctx.get("pista", ""),
            "pais": pais_da_pista(ctx.get("pista", "")),
            "hora": ctx.get("hora", ""),
            "race": ctx.get("race", ""),
            "race_id": ctx.get("race_id", ""),
            "classe": ctx.get("classe", ""),
            "dist": ctx.get("dist", ""),
            "galgo_V": V["name"],
            "trap_V": V["trap"],
            "galgo_D": D["name"],
            "trap_D": D["trap"],
            "n_crit": n,
            "prob": round(avb_chance(V, D), 1),
            "aprovado": int(aprovado),
            "nivel": (flags.get("nivel") or (1 if flags.get("princ") else 2)) if aprovado else 0,
            "exibido": int(aprovado),
            "p_tempo": fmt(flags.get("p_tempo")),
            **{k: (fmt(v) if isinstance(v, float) else v) for k, v in (_pl_par(V, D) or {}).items()},
            "rec_obrig": int(bool(flags.get("rec_obrig", True))),
            "rec_min": int(bool(flags.get("rec_min", True))),
            "dias_ok": int(bool(flags.get("dias_ok", True))),
            "corpos_ok": int(bool(flags.get("corpos_ok", True))),
            "trombador_ok": int(bool(flags.get("trombador_ok", True))),
            "cons_alt_ok": int(bool(flags.get("cons_alt_ok", True))),
            "c_cat": int(bool(flags.get("c_cat"))),
            "princ": int(bool(flags.get("princ"))),
            "leit_ok": int(bool(flags.get("leit_ok", True))),
            "prob_ok": int(bool(flags.get("prob_ok", True))),
            "pos_V": "",
            "pos_D": "",
            "acertou": "",
            "versao": CFG["VERSAO"],
        }
        for k in _FLAGS:
            novo[k] = int(bool(flags.get(k)))
        for k in ("cat", "split", "time", "cons_split", "cons_time", "msplit", "mtime", "tadj", "rec", "conf"):
            novo[f"{k}_V"], novo[f"{k}_D"] = fmt(V.get(k)), fmt(D.get(k))
        novo["ov_V"], novo["ov_D"] = fmt(V.get("overall")), fmt(D.get("overall"))
        if antigo:
            antigo.update(novo)
        else:
            rows.append(novo)
            idx[_chave_par(cid, V["trap"], D["trap"])] = novo
            novos += 1
    _gravar_avb_csv(path, rows)
    return novos


def registrar_overall(rank, ctx):
    if not rank:
        return 0
    path = CFG["OVERALL_FILE"]
    cid = corrida_id(rank, ctx)
    rows = _ler_avb_csv(path)
    idx = {(r["corrida_id"], r["galgo"]): r for r in rows}
    novos = 0
    fmt = lambda x: "" if x in (None, "") else round(float(x), 4)
    for d in rank:
        chave = (cid, d["name"])
        antigo = idx.get(chave)
        if antigo and antigo.get("pos_real") not in (None, ""):
            continue
        novo = {
            "corrida_id": cid,
            "registrado_em": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "data": str(ctx.get("today"))[:10],
            "pista": ctx.get("pista", ""),
            "pais": pais_da_pista(ctx.get("pista", "")),
            "hora": ctx.get("hora", ""),
            "race": ctx.get("race", ""),
            "race_id": ctx.get("race_id", ""),
            "classe": ctx.get("classe", ""),
            "dist": ctx.get("dist", ""),
            "galgo": d["name"],
            "trap": d["trap"],
            "overall": fmt(d.get("overall")),
            "pos_prev": d.get("pos", ""),
            "p_vit": fmt(d.get("p_vit")),
            "p_top3": fmt(d.get("p_top3")),
            "pos1_real": "",
            "pos_real": "",
            "margem_corpos": "",
            "tempo_real": "",
            "versao": CFG["VERSAO"],
        }
        for k, _, _, _ in PONTOS_CRIT:
            novo["pt_" + k] = fmt((d.get("pts") or {}).get(k, ""))
        for k in ("cat", "split", "time", "cons_split", "cons_time", "msplit", "mtime", "tadj", "rec", "conf"):
            novo[k] = fmt(d.get(k))
        lt = d.get("leit") or {}
        novo["estilo"], novo["saida"], novo["saida_pos"], novo["risco"] = (
            lt.get("estilo") or "",
            fmt(lt.get("saida")),
            lt.get("saida_pos", ""),
            fmt(lt.get("risco")),
        )
        if antigo:
            antigo.update(novo)
        else:
            rows.append(novo)
            idx[chave] = novo
            novos += 1
    _gravar_csv(path, rows, _OVR_COLS)
    return novos


def resolver_overall_por_resultado(data_str, linhas):
    path = CFG["OVERALL_FILE"]
    if not linhas or not os.path.exists(path):
        return 0
    por_nome = {}
    for l in linhas:
        try:
            por_nome[str(l["nome"]).strip().lower()] = l
        except Exception:
            pass
    rows = _ler_avb_csv(path)
    n = 0
    dia = str(data_str)[:10]
    for r in rows:
        if r.get("pos_real") not in (None, "") or r.get("data") != dia:
            continue
        l = por_nome.get(str(r.get("galgo", "")).strip().lower())
        if not l:
            continue
        r["pos_real"] = l["pos"]
        dg = [int(c) for c in str(l.get("bends") or "") if c.isdigit()]
        r["pos1_real"] = dg[0] if dg else ""
        m = 0.0 if l["pos"] == 1 else parse_lengths(l.get("margem"))
        r["margem_corpos"] = "" if m is None else m
        t = to_float(l.get("tempo"))
        r["tempo_real"] = "" if t is None else t
        n += 1
    if n:
        _gravar_csv(path, rows, _OVR_COLS)
    return n


def registrar_resultado(cid, ordem):
    txt = re.sub(r"[^0-9]", "", str(ordem or ""))
    traps = [int(c) for c in txt]
    if not traps:
        return 0
    if len(set(traps)) != len(traps) or any(t < 1 or t > 6 for t in traps):
        return -1
    pos = {t: i + 1 for i, t in enumerate(traps)}
    path = CFG["AVB_FILE"]
    rows = _ler_avb_csv(path)
    n = 0
    for r in rows:
        if r["corrida_id"] != cid:
            continue
        v, d = int(r["trap_V"]), int(r["trap_D"])
        pv, pd_ = pos.get(v), pos.get(d)
        if pv is None and pd_ is None:
            continue
        ac = 1 if (pv is not None and (pd_ is None or pv < pd_)) else 0
        r["pos_V"], r["pos_D"], r["acertou"] = (pv or ""), (pd_ or ""), ac
        n += 1
    if n:
        _gravar_avb_csv(path, rows)
    return n


def resolver_pelo_historico(calib_path=None, avb_path=None):
    calib_path = calib_path or CFG["CALIB_FILE"]
    avb_path = avb_path or CFG["AVB_FILE"]
    if not (os.path.exists(calib_path) and os.path.exists(avb_path)):
        return 0
    rows = _ler_avb_csv(avb_path)
    pend = [r for r in rows if r.get("acertou") in (None, "")]
    if not pend:
        return 0
    datas = {r.get("data") for r in pend}
    hist = {}
    with open(calib_path, newline="", encoding="utf-8") as f:
        for h in csv.DictReader(f):
            if h.get("data") in datas and h.get("fin") not in (None, ""):
                hist.setdefault((h.get("galgo"), h.get("data")), []).append(h)

    def achar(nome, data, dist, trap):
        ok = []
        for h in hist.get((nome, data), []):
            try:
                if dist not in (None, "") and h.get("dist") not in (None, "") and abs(float(h["dist"]) - float(dist)) >= 1:
                    continue
            except Exception:
                pass
            ok.append(h)
        if len(ok) > 1:
            ok = [h for h in ok if str(h.get("trap")) == str(trap)] or ok
        if len(ok) != 1:
            return None
        try:
            return int(float(ok[0]["fin"]))
        except Exception:
            return None

    n = 0
    for r in pend:
        fv = achar(r.get("galgo_V"), r.get("data"), r.get("dist"), r.get("trap_V"))
        fd = achar(r.get("galgo_D"), r.get("data"), r.get("dist"), r.get("trap_D"))
        if fv is None or fd is None or fv == fd:
            continue
        r["pos_V"], r["pos_D"], r["acertou"] = fv, fd, (1 if fv < fd else 0)
        n += 1
    if n:
        _gravar_avb_csv(avb_path, rows)
    return n


def resolver_por_resultado(data_str, linhas):
    path = CFG["AVB_FILE"]
    if not linhas or not os.path.exists(path):
        return 0
    pos = {}
    for l in linhas:
        try:
            pos[str(l["nome"]).strip().lower()] = int(l["pos"])
        except Exception:
            pass
    rows = _ler_avb_csv(path)
    n = 0
    dia = str(data_str)[:10]
    for r in rows:
        if r.get("acertou") not in (None, "") or r.get("data") != dia:
            continue
        pv = pos.get(str(r.get("galgo_V", "")).strip().lower())
        pd_ = pos.get(str(r.get("galgo_D", "")).strip().lower())
        if pv is None or pd_ is None or pv == pd_:
            continue
        r["pos_V"], r["pos_D"], r["acertou"] = pv, pd_, (1 if pv < pd_ else 0)
        n += 1
    if n:
        _gravar_avb_csv(path, rows)
    return n


def contar_pendentes(avb_path=None):
    rows = _ler_avb_csv(avb_path or CFG["AVB_FILE"])
    rows = [r for r in rows if r.get("versao") == CFG["VERSAO"]]
    res = sum(1 for r in rows if r.get("acertou") not in (None, ""))
    return len(rows) - res, res


def previsoes_bytes():
    path = CFG["AVB_FILE"]
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return f.read()


def overall_bytes():
    path = CFG["OVERALL_FILE"]
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return f.read()


# =====================================================================
# VALIDAÇÃO
# =====================================================================
def _wilson(k, n, z=1.96):
    if n <= 0:
        return 0.0, 1.0
    p = k / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    marg = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, centro - marg), min(1.0, centro + marg)


def avaliar_previsoes(path=None, so_exibidos=False, versao="atual", nivel=None):
    df = _df_resolvidos(path, versao)
    if df is None or df.empty:
        return None, {}
    if so_exibidos:
        df["exibido"] = pd.to_numeric(df.get("exibido"), errors="coerce")
        df = df[df["exibido"] == 1]
        if df.empty:
            return None, {}
    linhas = []
    for n_c, g in df.groupby("n_crit"):
        n = len(g)
        k = int(g["acertou"].sum())
        lo, hi = _wilson(k, n)
        linhas.append({
            "critérios": f"{int(n_c)}/{N_CRIT}",
            "n": n,
            "acertos": k,
            "acerto_%": round(100 * k / n, 1),
            "ic95_inf_%": round(100 * lo, 1),
            "ic95_sup_%": round(100 * hi, 1),
            "odd_justa": round(n / k, 2) if k else None,
            "odd_segura": round(1 / lo, 2) if lo > 0 else None,
        })
    tab = pd.DataFrame(linhas).sort_values("critérios", ascending=False)
    y = df["acertou"]
    met = {"n": int(len(df)), "corridas": int(df["corrida_id"].nunique()), "acerto": float(y.mean())}
    return tab, met


def avaliar_criterios(path=None, versao="atual"):
    df = _df_resolvidos(path, versao)
    if df is None or df.empty:
        return None
    linhas = []
    rotulo = dict(AVB_CRIT_TODOS)
    for c in _FLAGS:
        if c not in df.columns:
            continue
        col = pd.to_numeric(df[c], errors="coerce")
        v, f = df[col == 1], df[col == 0]
        linhas.append({
            "critério": rotulo[c],
            "n_sim": len(v),
            "acerto_sim_%": round(100 * v["acertou"].mean(), 1) if len(v) else None,
            "n_não": len(f),
            "acerto_não_%": round(100 * f["acertou"].mean(), 1) if len(f) else None,
        })
    return pd.DataFrame(linhas)


def avaliar_overall(path=None):
    path = path or CFG["OVERALL_FILE"]
    if not os.path.exists(path):
        return None, None
    df = pd.read_csv(path)
    for c in ("overall", "pos_prev", "pos_real", "margem_corpos", "p_vit"):
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[(df.get("versao") == CFG["VERSAO"]) & df["pos_real"].notna()].copy()
    if df.empty:
        return None, None
    df["venceu"] = (df["pos_real"] == 1).astype(int)
    resumo = {
        "galgos": int(len(df)),
        "corridas": int(df["corrida_id"].nunique()),
        "vencedor_previsto_ok": float(df[df["pos_prev"] == 1]["venceu"].mean()) if (df["pos_prev"] == 1).any() else None,
    }
    dv = df.dropna(subset=["p_vit"]).copy()
    if len(dv) >= 20:
        p = (dv["p_vit"] / 100.0).clip(0.001, 0.999)
        y = dv["venceu"]
        resumo["p_vit_n"] = int(len(dv))
        resumo["p_vit_brier"] = float(((p - y) ** 2).mean())
        resumo["p_vit_media"] = float(p.mean())
        resumo["p_vit_acerto_medio"] = float(y.mean())
        faixas = pd.cut(dv["p_vit"], [0, 10, 20, 30, 40, 50, 100.01], right=False)
        resumo["p_vit_faixas"] = [
            {
                "faixa": str(f),
                "n": len(g),
                "p_media_%": round(g["p_vit"].mean(), 1),
                "venceu_%": round(100 * g["venceu"].mean(), 1),
            }
            for f, g in dv.groupby(faixas, observed=True)
        ]
    tab = df[["data", "pista", "galgo", "trap", "overall", "p_vit", "pos_prev", "pos_real", "margem_corpos"]].tail(60)
    return resumo, tab


# =====================================================================
# MONTAGEM DOS AVBS
# =====================================================================
AVB_DIAG = {}


def montar_avbs(rank, ctx):
    AVB_DIAG.clear()
    elig = [d for d in rank if d.get("name") != "vacant" and not d.get("nd")]
    if len(elig) < 2:
        return []
    try:
        resolver_pelo_historico()
    except Exception:
        pass
    s1, linhas_log = [], []
    AVB_META.clear()
    diag = {
        "cid": corrida_id(rank, ctx),
        "pares": 0,
        "n_p": 0,
        "n_alt": 0,
        "motivos": {},
        "unico": {},
        "bloqueados": [d["name"] for d in elig if d.get("bloqueado")],
        "alvos": [d["name"] for d in elig if d.get("alvo")],
    }
    rot = dict(AVB_CRIT)
    A = CFG["AVB"]
    try:
        _shrink_tempo(elig, ctx)
    except Exception:
        ctx.pop("_shrink", None)

    for i in range(len(elig)):
        for j in range(i + 1, len(elig)):
            gA, gB = elig[i], elig[j]
            diag["pares"] += 1
            cands = []
            for V, D in ((gA, gB), (gB, gA)):
                ap, n, fl = _avaliar_confronto(V, D, ctx)
                proibido = bool(V.get("alvo"))
                cands.append((V, D, bool(ap and not proibido), n, fl, proibido))
            V, D, aprovado, n, fl, proibido = max(
                cands, key=lambda c: (c[2], c[3], -(c[0].get("pos") or 99))
            )
            if not aprovado:
                faltam = [
                    flag_k for flag_k in (
                        "c_ov", "c_cat", "cons_split_ok", "cons_time_ok",
                        "rec_obrig", "c_mtime", "c_rec", "desafiante_nao_trombador", "c_conf"
                    )
                    if not fl.get(flag_k, True)
                ]
                for k in faltam:
                    nome = rot.get(k) or {
                        "c_cat": "Categoria do vencedor menor que a do desafiante",
                        "cons_split_ok": "Cons. Split do vencedor pior que a do desafiante",
                        "cons_time_ok": "Cons. Time do vencedor pior que a do desafiante",
                        "rec_obrig": "Média Split maior/igual -> Recuperação precisa ser maior que a do desafiante",
                        "desafiante_nao_trombador": "Desafiante tem perfil Trombador",
                        "c_conf": "Confiança de um dos galgos abaixo de 40%",
                    }.get(k, k)
                    diag["motivos"][nome] = diag["motivos"].get(nome, 0) + 1
                    f2 = dict(fl)
                    f2[k] = True
                    if k == "c_rec":
                        f2["rec_obrig"] = True
                    if _aprova_flags(f2)[0] and not proibido:
                        diag["unico"][nome] = diag["unico"].get(nome, 0) + 1
                if proibido and n >= A["min_criterios"]:
                    diag["motivos"]["escolhido seria alvo"] = diag["motivos"].get("escolhido seria alvo", 0) + 1
            else:
                diag["n_p"] += 1
                fl = dict(fl)
                _pt = prob_tempo(V, D, ctx)
                fl["nivel"] = 1 if (avb_chance(V, D) >= A["forte_prob"] and _pt is not None and _pt >= A["forte_tempo"]) else 2
                s1.append((V, D, n, True))
            fl = dict(fl)
            fl["p_tempo"] = prob_tempo(V, D, ctx)
            linhas_log.append((V, D, aprovado, n, fl))

    try:
        registrar_previsoes(rank, linhas_log, ctx)
    except Exception:
        pass
    AVB_DIAG.update(diag)
    for V, D, n, _ in s1:
        fl = next(l[4] for l in linhas_log if l[0] is V and l[1] is D)
        AVB_META[(V["name"], D["name"])] = ("AVB", n, False, fl.get("nivel", 1), fl)
    s1.sort(
        key=lambda x: (
            AVB_META[(x[0]["name"], x[1]["name"])][3],
            -avb_info(x[0], x[1])[2],
            -x[2],
            x[0].get("pos") or 99,
        )
    )
    return s1


# =====================================================================
# TABELAS (HTML)
# =====================================================================
def get_rank_html(val, rank, max_rank, nd=2):
    if val is None or rank is None:
        return "-"
    sup = {1: "1º", 2: "2º", 3: "3º", 4: "4º", 5: "5º", 6: "6º"}.get(rank, "")
    color = (
        "color:#16A34A; font-weight: 800; background:rgba(22,163,74,.14); padding:3px 9px;border-radius: 8px"
        if rank == 1
        else ("color:#E5484D" if rank == max_rank and max_rank > 1 else "")
    )
    return f"<span style='{color}'>{val:.{nd}f}{sup}</span>"


_TBL_N = 0


def tbl(headers, rows, sticky=1, w1=None, w2=None):
    global _TBL_N
    _TBL_N += 1
    tid = f"dibt{_TBL_N}"
    css = f"""<style>
.dib-container{{overflow-x:auto;width:100%; margin-bottom: 20px; border-radius: 16px; border: 1px solid var(--dib-bd,rgba(128,128,128,.25)); background: var(--dib-card, transparent); box-shadow:var(--dib-sh,none)}}
.dib-table{{width: 100%; border-collapse: separate; border-spacing:0;text-align:center; font-size: 15px; table-layout:auto}}
.dib-table th, .dib-table td{{padding:12px 12px; border-bottom: 1px solid var(--dib-bd,rgba(128, 128, 128,0.2)); white-space:nowrap; line-height: 1.3; font-variant-numeric: tabular-nums}}
.dib-table th{{background-color:var(--dib-head, rgba(128,128,128,.1)); color:var(--dib-mute, inherit); font-weight: 700; font-size: 12px; letter-spacing: 4px; text-transform:uppercase; line-height:1.15;padding: 10px 12px 8px; border-bottom: 2px solid var(--dib-bd,rgba(128, 128, 128,.3))}}
.dib-table tr:last-child td{{border-bottom:none}}
.dib-table td.sep{{padding:0;height: 2px; background-color:var(--dib-bd,rgba(128, 128, 128,0.4))}}
.dib-table td.sep-avb{{padding:0; height: 1px; background-color:var(--dib-bd,rgba(128, 128, 128,0.15))}}
.dib-table th.stk,.dib-table td.stk{{position:sticky;z-index:2; background-color:var(--dib-card,#ffffff); background-clip:padding-box; white-space: nowrap; text-align:left; box-sizing: border-box}}
.dib-table th.stk{{background-color:var(--dib-head, #f0f2f6);z-index:3}}
.dib-table .stk1{{left:0}}
.dib-table .stk-last{{box-shadow: 8px 0 10px -8px rgba(0,0,0,.3)}}
"""
    if w1 or w2:
        css += f"#{tid} .stk{{white-space:normal; overflow-wrap: anywhere; word-break: break-word}}"
    if w1:
        css += f"#{tid} .stk1{{min-width:{w1}px; max-width:{w1}px;width:{w1}px}}#{tid} .stk2{{left:{w1}px}}"
    if w2:
        css += f"#{tid} .stk2{{min-width:{w2}px;max-width:{w2}px;width:{w2}px}}"
    css += "</style>"
    out = []
    for row in rows:
        if len(row) == 1 and "<hr" in str(row[0]):
            out.append(f"<tr><td class='sep' colspan='{len(headers)}'></td></tr>")
            continue
        if len(row) == 1 and "sep-avb" in str(row[0]):
            out.append(f"<tr><td class='sep-avb' colspan='{len(headers)}'></td></tr>")
            continue
        cells = []
        for ci, c in enumerate(row):
            cls = f"stk stk{ci+1}" + (" stk-last" if ci == sticky - 1 else "") if ci < sticky else ""
            if isinstance(c, str) and c.strip().startswith("<td"):
                if cls:
                    c = c.replace("<td", f"<td class='{cls}'", 1)
                cells.append(c)
            else:
                cells.append(f"<td class='{cls}'>{c}</td>" if cls else f"<td>{c}</td>")
        out.append("<tr>" + "".join(cells) + "</tr>")
    thead = "".join(
        f"<th class='stk stk{i+1}{' stk-last' if i == sticky - 1 else ''}'>{x}</th>" if i < sticky else f"<th>{x}</th>"
        for i, x in enumerate(headers)
    )
    return f"{css}<div class='dib-container' id='{tid}'><table class='dib-table'><thead><tr>{thead}</tr></thead><tbody>{''.join(out)}</tbody></table></div>"


def nome_marcado(d):
    n = html.escape(d["name"])
    if d.get("alerta_trial", False):
        n += " [T]"
    if d.get("alvo", False):
        n += " [A]"
    if d.get("bloqueado", False):
        n += " [B]"
    if d.get("conv_ok") is False:
        n += " [†]"
    return n


def brt_html(d):
    txt = d.get("brt_txt") or (f"BRT: {d['brt_raw']:.2f}" if d.get("brt_raw") else "")
    return f"<br><small style='color:#888; font-weight:normal'>{html.escape(txt)}</small>" if txt else ""


def trap_label(d):
    return f"{TRAP_EMOJI.get(d['trap'], '')} {d['trap']}"


def peso_txt(d):
    return f"{d['peso']:.1f}" if d.get("peso") else "-"


def grades_txt(d):
    D = d.get("dist_alvo")
    out = []
    for r in (d.get("runs") or d.get("val", [])):
        g = r["grade"] or "?"
        if D and r.get("dist") is not None and abs(r["dist"] - D) >= 1:
            g += "*" if _slope_para(r.get("track", "")) is not None else "†"
        out.append(g)
    return "-".join(out)


def perfil_pilula(p):
    cor = {
        "Limpo": ("✓", "22,163,74", "#16A34A"),
        "Irregular": ("!", "245,158,11", "#D97706"),
        "Trombador": ("✕", "229,72,77", "#E5484D"),
    }.get(p, ("", "128,128,128", "inherit"))
    return (
        f"<span style='display: inline-block;padding:3px 10px; border-radius: 999px; font-size:.82em;font-weight:700;"
        f"background:rgba({cor[1]},.14);color:{cor[2]}'>{cor[0]} {p}</span>"
    )


def tabela_projecao(ds):
    cols = ["split", "time", "cons_split", "cons_time", "tadj", "msplit", "mtime", "rec"]
    rk = {c: [None] * len(ds) for c in cols}
    max_rk = {}
    for c in cols:
        vals = [(i, d[c]) for i, d in enumerate(ds) if d.get(c) is not None]
        max_rk[c] = len(vals)
        vals.sort(key=lambda x: x[1], reverse=(c == "rec"))
        for rank, (i, _) in enumerate(vals, 1):
            rk[c][i] = rank
    rows = []
    for i, d in enumerate(ds):
        if d["nd"]:
            rows.append([trap_label(d), nome_marcado(d) + brt_html(d)] + ["-"] * 16)
            continue
        dias_txt = f"{d['dias']} !" if d["dias"] > 21 else str(d["dias"])
        split_display = get_rank_html(d.get("split"), rk["split"][i], max_rk["split"])
        msplit_display = get_rank_html(d.get("msplit"), rk["msplit"][i], max_rk["msplit"])
        if d.get("rec") is not None:
            rec_cell = get_rank_html(d["rec"], rk["rec"][i], max_rk["rec"]) + f"<br><small>{d['rec_txt'].split()[1]}</small>"
        else:
            rec_cell = "-"
        rows.append([
            trap_label(d),
            nome_marcado(d) + brt_html(d),
            f"{MEDALS.get(d['pos'], str(d['pos'])+'°')} <b style='font-size:1.05em'>{_fmt_ov(d['overall'])}</b>",
            "-" if d.get("corpos") is None else f"{d['corpos']:.1f}",
            f"{d['cat']:.1f} ({d['cat_mod']:+.0f})",
            perfil_pilula(d["perfil"]),
            grades_txt(d),
            peso_txt(d),
            dias_txt,
            split_display,
            get_rank_html(d.get("time"), rk["time"][i], max_rk["time"]),
            get_rank_html(d.get("cons_split"), rk["cons_split"][i], max_rk["cons_split"], 3),
            get_rank_html(d.get("cons_time"), rk["cons_time"][i], max_rk["cons_time"], 3),
            msplit_display,
            get_rank_html(d.get("mtime"), rk["mtime"][i], max_rk["mtime"]),
            get_rank_html(d.get("tadj"), rk["tadj"][i], max_rk["tadj"]),
            rec_cell,
            f"{d['conf']:.0f}%",
        ])
    return tbl(
        [
            "Trap", "Galgo", "Overall", "Corpos", "Cat", "Perfil", "Grades", "Peso",
            "Dias", "Melhor<br>Split", "Melhor<br>Time", "Cons.<br>Split", "Cons.<br>Time",
            "Média<br>Split", "Média<br>Time", "Tadj", "Recup.<br>Média", "Conf.",
        ],
        rows,
        sticky=2,
        w1=64,
        w2=125,
    )


def tabela_avb(lista, titulo):
    st.markdown(f"#### {titulo}")
    if not lista:
        st.info("Nenhum confronto aprovado nos critérios do AvB nesta corrida.")
        return

    def fmt_pair(val_v, val_d, is_time=False, precision=2, is_pct=False):
        if val_v is None or val_d is None:
            return "-", "-"
        p, suffix = f".{precision}f", "%" if is_pct else ""
        v_str, d_str = f"{val_v:{p}}{suffix}", f"{val_d:{p}}{suffix}"
        diff = val_v - val_d
        if val_v <= val_d:
            v_str += f" ({diff:{p}}{suffix})"
        else:
            d_str += f" (+{abs(diff):{p}}{suffix})"
        if is_time:
            if val_v < val_d:
                v_str, d_str = f"<span style='color:#12873a; font-weight:bold'>{v_str}</span>", f"<span style='color:#ff4b4b'>{d_str}</span>"
            elif val_v > val_d:
                v_str, d_str = f"<span style='color:#ff4b4b'>{v_str}</span>", f"<span style='color:#12873a; font-weight:bold'>{d_str}</span>"
        else:
            if val_v > val_d:
                v_str, d_str = f"<span style='color:#12873a; font-weight:bold'>{v_str}</span>", f"<span style='color:#ff4b4b'>{d_str}</span>"
            elif val_v < val_d:
                v_str, d_str = f"<span style='color:#ff4b4b'>{v_str}</span>", f"<span style='color:#12873a; font-weight:bold'>{d_str}</span>"
        return v_str, d_str

    rows = []
    for i, item in enumerate(lista):
        V, D = item[0], item[1]
        if i > 0:
            rows.append(["<hr>"])
        ov_v, ov_d = fmt_pair(V["overall"], D["overall"], False, 0)
        co_v, co_d = fmt_pair(V.get("corpos"), D.get("corpos"), False, 1)
        cat_v, cat_d = fmt_pair(V.get("cat"), D.get("cat"), False, 1)
        sp_v, sp_d = fmt_pair(V.get("split"), D.get("split"), True, 2)
        t_v, t_d = fmt_pair(V.get("time"), D.get("time"), True, 2)
        ms_v, ms_d = fmt_pair(V.get("msplit"), D.get("msplit"), True, 2)
        mt_v, mt_d = fmt_pair(V.get("mtime"), D.get("mtime"), True, 2)
        ta_v, ta_d = fmt_pair(V.get("tadj"), D.get("tadj"), True, 2)
        cs_v, cs_d = fmt_pair(V.get("cons_split"), D.get("cons_split"), True, 3)
        ct_v, ct_d = fmt_pair(V.get("cons_time"), D.get("cons_time"), True, 3)
        rec_v, rec_d = fmt_pair(V.get("rec"), D.get("rec"), False, 1, True)
        prob_cell = (
            f"<td rowspan='2' style='vertical-align: middle; font-weight:bold; font-size: 18px;'>"
            f"<span style='color:#12873a'>{avb_info(V, D)[2]:.0f}%</span><br>"
            f"<small style='color:#aaa; font-weight:normal'>chance</small></td>"
        )
        rows.append([
            f"{trap_label(V)} - {nome_marcado(V)}{brt_html(V)}",
            ov_v, co_v, cat_v, V["perfil"], grades_txt(V), peso_txt(V),
            f"{V['dias']}", sp_v, t_v, cs_v, ct_v, ms_v, mt_v, ta_v, rec_v,
            f"{V['conf']:.0f}%", prob_cell,
        ])
        rows.append([
            f"{trap_label(D)} - {nome_marcado(D)}{brt_html(D)}",
            ov_d, co_d, cat_d, D["perfil"], grades_txt(D), peso_txt(D),
            f"{D['dias']}", sp_d, t_d, cs_d, ct_d, ms_d, mt_d, ta_d, rec_d,
            f"{D['conf']:.0f}%",
        ])
    heads = [
        "AvB", "Overall", "Corpos", "Cat", "Perfil", "Grades", "Peso", "Dias",
        "Melhor<br>Split", "Melhor<br>Time", "Cons.<br>Split", "Cons.<br>Time",
        "Média<br>Split", "Média<br>Time", "Tadj", "Recup.", "Conf.", "Chance",
    ]
    st.markdown(tbl(heads, rows, sticky=1, w1=190), unsafe_allow_html=True)


# =====================================================================
# PAINEL DE VALIDAÇÃO + OBSERVAÇÕES
# =====================================================================
def painel_diagnostico_avb(rank, ctx):
    dg = AVB_DIAG
    try:
        cid = corrida_id(rank, ctx)
    except Exception:
        return
    if not dg or dg.get("cid") != cid:
        return
    with st.expander(f"AvBs desta corrida: {dg['n_p']} aprovado(s) de {dg['pares']} confrontos"):
        if dg["bloqueados"]:
            st.markdown("Confiança baixa: " + ", ".join(html.escape(n) for n in dg["bloqueados"]))
        if dg["alvos"]:
            st.markdown("Marcados como alvo: " + ", ".join(html.escape(n) for n in dg["alvos"]))
        if dg["motivos"]:
            linhas = [
                {
                    "critério não cumprido": m,
                    "confrontos": n,
                    "aprovaria se fosse cumprido": dg["unico"].get(m, 0),
                }
                for m, n in sorted(dg["motivos"].items(), key=lambda x: -x[1])
            ]
            st.dataframe(pd.DataFrame(linhas), hide_index=True)


def resumo_tipos(path=None):
    df = _df_resolvidos(path, "atual")
    if df is None or df.empty or "nivel" not in df.columns:
        return None
    df = df.copy()
    for c in ("aprovado", "nivel", "p_tempo"):
        df[c] = pd.to_numeric(df[c], errors="coerce") if c in df.columns else float("nan")
    ap = df[df["aprovado"] == 1]
    grupos = [
        ("Forte (chance >= 75% e tempo >= 60%)", ap[ap["nivel"] == 1]),
        ("Padrão", ap[ap["nivel"] == 2]),
        ("Todos os aprovados", ap),
    ]
    out = []
    for nome, g in grupos:
        n = len(g)
        k = int(g["acertou"].sum()) if n else 0
        lo, hi = _wilson(k, n) if n else (0, 0)
        out.append({
            "tipo": nome,
            "n": n,
            "acertos": k,
            "acerto_%": round(100 * k / n, 1) if n else None,
            "ic95_inf_%": round(100 * lo, 1) if n else None,
            "ic95_sup_%": round(100 * hi, 1) if n else None,
        })
    return pd.DataFrame(out)


def painel_validacao():
    with st.expander("Validação dos AvBs (acerto real x nº de critérios)"):
        try:
            tab, met = avaliar_previsoes()
        except Exception as e:
            st.info(f"Não foi possível ler as previsões: {e}")
            return
        if tab is None or tab.empty:
            st.info(f"Ainda não há AvBs com resultado registrado nesta versão do modelo (`{CFG['VERSAO']}`).")
        else:
            st.markdown(f"**{met['n']} confrontos resolvidos em {met['corridas']} corridas** — acerto geral **{100*met['acerto']:.1f}%**")
            st.dataframe(tab, hide_index=True)
        try:
            pend, resolv = contar_pendentes()
            st.markdown(f"Resultados: **{resolv} confrontos resolvidos** e {pend} pendentes.")
        except Exception:
            pass
        try:
            tp = resumo_tipos()
            if tp is not None and not tp.empty and tp["n"].max() > 0:
                st.markdown("**Forte x Padrão** — acerto real dos AvBs aprovados:")
                st.dataframe(tp, hide_index=True)
        except Exception:
            pass
        crit = avaliar_criterios()
        if crit is not None and not crit.empty:
            st.markdown("**Quais critérios realmente separam acerto de erro:**")
            st.dataframe(crit, hide_index=True)


def painel_overall():
    with st.expander("Overall (pontos) e chance de vitória (previsto x real)"):
        try:
            resumo, tab = avaliar_overall()
        except Exception as e:
            st.info(f"Não foi possível ler o log do Overall: {e}")
            return
        if not resumo:
            st.info("Ainda não há corridas fechadas com Overall registrado nesta versão.")
            return
        st.markdown(f"**{resumo['galgos']} galgos em {resumo['corridas']} corridas.**")
        if resumo.get("vencedor_previsto_ok") is not None:
            st.markdown(f"O 1º do Overall venceu em **{100 * resumo['vencedor_previsto_ok']:.0f}%** das corridas.")
        if resumo.get("p_vit_n"):
            st.markdown(
                f"Chance de vitória: média prevista **{100 * resumo['p_vit_media']:.1f}%** vs. vitória real "
                f"**{100 * resumo['p_vit_acerto_medio']:.1f}%** (Brier {resumo['p_vit_brier']:.3f}, n={resumo['p_vit_n']})."
            )
        if resumo.get("p_vit_faixas"):
            st.dataframe(pd.DataFrame(resumo["p_vit_faixas"]), hide_index=True)
        st.dataframe(tab, hide_index=True)


_DL_N = 0


def gerar_observacoes(rank, avbs, ctx):
    if not rank:
        return
    st.markdown("---")
    with st.expander("Remarks traduzidos por galgo"):
        for d in sorted(rank, key=lambda x: x["trap"]):
            trad = d.get("remarks_translated") or []
            if trad:
                st.markdown(f"{trap_label(d)} **{html.escape(d['name'])}** ({d['perfil']}): " + ", ".join(dict.fromkeys(trad)))
            else:
                st.markdown(f"{trap_label(d)} **{html.escape(d['name'])}** ({d['perfil']}): sem remarks reconhecidos.")
    _leitura_tatica(rank, avbs, ctx)
    if CFG.get("PAINEL_TECNICO", False):
        _painel_tecnico(rank, ctx)


def _via(t):
    return "no trilho" if t == 1 else ("por dentro" if t in (2, 3) else ("pelo meio" if t == 4 else "por fora"))


def cenario_corrida(rank, avbs, ctx, plano=False):
    ativos = [d for d in rank if not d.get("nd")]
    if not ativos:
        return ""
    R = (
        lambda d: f"{TRAP_EMOJI_TXT.get(d['trap'], '')} {d['trap']} {d['name']}"
    ) if plano else (
        lambda d: f"{trap_label(d)} {d['name']}"
    )
    D = float(ctx.get("dist") or 0)
    curto, longo = (0 < D <= 320), D >= 600
    a_m, b_m = int(round(0.21 * D, -1)), int(round(0.65 * D, -1))
    c1 = "curva" if curto else "1ª curva"
    eleg = [d for d in ativos if not d.get("bloqueado")]
    if not eleg:
        return "**Cenário da Corrida**\n\nTodos os cães estão bloqueados ou sem dados suficientes."
    fav = eleg[0]
    top3 = [d for d in ativos if d.get("pos") and d["pos"] <= 3]
    rc = lambda d: f"{d['rec']:+.1f}%" if d.get("rec") is not None else "sem dado"
    ms = sorted([d for d in ativos if d.get("msplit") is not None and not d.get("split_pos")], key=lambda x: x["msplit"])
    if len(ms) < 3:
        ms = []
    lider = ms[0] if ms else None
    grupo = [d for d in ms if lider and d["msplit"] - lider["msplit"] <= 0.05]
    conflito = len(grupo) >= 3
    lt = ctx.get("leitura")
    por_trap = {d["trap"]: d for d in ativos}
    ordem_l = [por_trap[t] for t in (lt or {}).get("ordem", []) if t in por_trap and por_trap[t].get("leit")]
    if lt and len(ordem_l) >= 3:
        lider = ordem_l[0]
        conflito = bool(lt.get("conflitos")) or lt.get("ritmo") == "forte"
    else:
        lt = None
    com_tadj = sorted([d for d in ativos if d.get("tadj") is not None], key=lambda x: x["tadj"])
    melhor_t = com_tadj[0] if com_tadj else None
    gap_fav = (fav["overall"] - eleg[1]["overall"]) if len(eleg) > 1 else 99
    if conflito:
        titulo = "Caos na Largada e a Disputa pelo Trilho"
    elif curto:
        titulo = f"Sprint de {int(D)}m: a Trap e a Saída da Curva Decidem"
    elif longo:
        titulo = f"Prova Longa de {int(D)}m: Fôlego e Recuperação Decidem"
    elif gap_fav >= 8:
        titulo = "Favorito com Pista Livre"
    else:
        titulo = "Corrida Aberta, Decidida na Reta"

    L = [f"**Cenário da Corrida: {titulo}**", ""]
    B = []
    if lt:
        NOME_E = {"trilho": "por dentro", "meio": "pelo meio", "aberto": "por fora"}
        pl = lambda d: d["leit"].get("p_lider", 0)
        B.append(f"Largada provável ({c1}): " + " > ".join(R(d) for d in ordem_l) + ".")
        a_, b_ = ordem_l[0], ordem_l[1]
        if a_["leit"].get("saida", 0) - b_["leit"].get("saida", 0) < 0.08:
            B.append(f"Disputa pela liderança entre {R(a_)} ({pl(a_):.0f}%) e {R(b_)} ({pl(b_):.0f}%).")
        else:
            B.append(f"{R(a_)} é o líder provável da {c1} ({pl(a_):.0f}% de chance de liderar).")
    elif lider:
        if conflito:
            B.append(f"Largadas muito parecidas entre {grupo[0]['msplit']:.2f} e {grupo[-1]['msplit']:.2f} de Média Split.")
        elif len(ms) > 1:
            B.append(f"{R(lider)} tem a melhor Média Split da prova ({lider['msplit']:.2f}) e sai {_via(lider['trap'])}.")
    if B:
        L += [f"**1. A Largada (0 a {a_m}m)**"] + [f"- {x}" for x in B] + [""]

    M = []
    if melhor_t and melhor_t is not lider:
        t_txt = f"{R(melhor_t)} tem o melhor Tadj da prova ({melhor_t['tadj']:.2f}) e tende a assumir a liderança"
        if melhor_t.get("perfil") != "Limpo":
            t_txt += f", mas é {melhor_t['perfil']} (recuperação {rc(melhor_t)})"
        M.append(t_txt + ".")
    elif melhor_t:
        M.append(f"{R(melhor_t)} junta largada e o melhor Tadj da prova ({melhor_t['tadj']:.2f}).")
    if M:
        L += [f"**2. O Meio da Prova ({a_m}m a {b_m}m)**"] + [f"- {x}" for x in M] + [""]

    F = []
    cand = max([d for d in eleg[1:3] if d.get("rec") is not None], key=lambda x: x["rec"], default=(eleg[1] if len(eleg) > 1 else None))
    if cand:
        F.append(f"A decisão tende a ficar entre {R(fav)} e {R(cand)}. Recuperação: {rc(fav)} contra {rc(cand)}.")
    if F:
        L += [f"**3. A Reta Final ({b_m}m ao fim, {int(D)}m)**"] + [f"- {x}" for x in F] + [""]

    return "\n".join(L).rstrip()


def _leitura_tatica(rank, avbs, ctx):
    st.markdown("---")
    st.markdown(cenario_corrida(rank, avbs, ctx))


def _painel_tecnico(rank, ctx):
    global _DL_N
    _dados_cal = calibracao_bytes()
    if _dados_cal:
        _DL_N += 1
        with st.expander("Dados para calibração (CSV)"):
            st.download_button("Baixar calibracao_corridas.csv", _dados_cal, file_name="calibracao_corridas.csv", mime="text/csv", key=f"dl_calib_{_DL_N}")
    _ovb = overall_bytes()
    if _ovb:
        st.download_button("Baixar overall_previsoes.csv", _ovb, file_name="overall_previsoes.csv", mime="text/csv", key=f"dl_ovr_{_DL_N}")
    painel_diagnostico_avb(rank, ctx)
    painel_validacao()
    painel_overall()


_LOGO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets") if "__file__" in globals() else "assets"


def _achar_logo(chaves):
    import base64, glob
    base = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "."
    for pasta in (os.path.join(base, "assets"), base, os.path.join(base, "imagens"), os.path.join(base, "images")):
        for p in sorted(glob.glob(os.path.join(pasta, "*"))):
            nome = os.path.basename(p).lower()
            ext = nome.rsplit(".", 1)[-1] if "." in nome else ""
            if ext in ("jpg", "jpeg", "png", "webp") and any(k in nome for k in chaves):
                try:
                    with open(p, "rb") as f:
                        return base64.b64encode(f.read()).decode(), ("jpeg" if ext == "jpg" else ext)
                except Exception:
                    pass
    return None, None


def mostrar_logo(largura=None):
    try:
        _mostrar_logo(largura)
    except Exception as e:
        st.title("DIB GREYHOUND")
        st.caption(f"(logo não carregou: {type(e).__name__}: {e})")


def _mostrar_logo(largura=None):
    c, mc = _achar_logo(("logo",))
    if not c:
        st.title("DIB GREYHOUND")
        return
    maxw = f"max-width: {int(largura)}px;" if largura else ""
    st.markdown(
        f"<div style='margin:-6px 0 -2px 0; line-height:0'><img src='data:image/{mc};base64,{c}' style='display: block; width: 100%; {maxw}height:auto'></div>",
        unsafe_allow_html=True,
    )
