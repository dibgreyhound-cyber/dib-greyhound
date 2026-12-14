# -*- coding: utf-8 -*-
"""
app.py - Lista de corridas / Filtro na barra lateral + analise e Form na pagina principal.
Usa o dib_core.py (v3) para calculo e tabelas.
Novidades desta versao:
  - Busca do resultado com track_id/r_time e varredura automatica de enderecos (o que funcionar fica salvo em endereco_resultado.json)
  - Resultado lido pelo site fecha sozinho os confrontos de AvB (sem digitar a ordem de chegada)
  - Botao "Fechar resultados pendentes" na barra lateral
  - Correcoes no texto exportado (Grades das corridas validas, Recup. sem dado, alerta de split)
"""
import re
import time
import threading
import json
import urllib.parse
import os
import csv
from urllib.parse import quote
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from curl_cffi import requests as curl_requests
import streamlit as st
import streamlit.components.v1 as components

_HEADLESS = bool(os.environ.get("DIB_HEADLESS"))   # coletor.py (GitHub Actions) importa este arquivo sem a tela
if not _HEADLESS:
    st.set_page_config(page_title="DIB GREYHOUND", layout="wide", initial_sidebar_state="auto")

    # --- BLOCO PARA O GALGO CORRENDO NO STATUS DO STREAMLIT ---
    st.markdown(
        """
        <style>
        /* 1. Força a esconder qualquer ícone de esporte original */
        [data-testid="stStatusWidget"] svg {
            display: none !important;
        }

        /* 2. Adiciona o Galgo no lugar */
        [data-testid="stStatusWidget"] > div::before {
            content: "";
            display: inline-block;
            width: 32px;
            height: 32px;
            /* Silhueta de Galgo em SVG na cor cinza escuro (#31333F) */
            background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 104 42"><g fill="%2331333F" stroke="%2331333F" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="0.4" d="M24 13 C32 9.6 44 8.8 54 8.6 C62 8.4 68 7.2 74 6 C78 5 81 4.2 84 3.8 C87 3.4 89 4 91 5 L99 9 C100.4 9.8 100.4 11 99 11.6 L94 12.4 C91 12.6 89.4 11.4 87 11.2 C83 11.6 80 13 78.4 15.6 C77.4 19.2 75 22.6 70 22.6 C65 22.6 60 20 55 18.4 C50 16.8 44 15.8 38 16 C32 16 27 16.6 24 14.8 Z"/><path stroke-width="0.3" d="M85.4 3.8 L86.4 0.6 L88.8 3.4 Z"/><path fill="none" stroke-width="2.6" d="M77 15.4 L88 18"/><path fill="none" stroke-width="1.6" d="M88 18 L98 18.6"/><path fill="none" stroke-width="2.4" d="M76 17 L85 21.6"/><path fill="none" stroke-width="1.6" d="M85 21.6 L94 22.4"/><path fill="none" stroke-width="5" d="M29 13.6 L19 19.4"/><path fill="none" stroke-width="2.4" d="M19 19.4 L10 24.6"/><path fill="none" stroke-width="1.7" d="M10 24.6 L4 26.4"/><path fill="none" stroke-width="3.8" d="M30 15.6 L23 24"/><path fill="none" stroke-width="2.2" d="M23 24 L15 30.4"/><path fill="none" stroke-width="1.7" d="M15 30.4 L8.4 32.6"/><path fill="none" stroke-width="1.2" d="M24 12.6 C18 14.2 12 15 5 13.4"/></g></svg>');
            background-size: contain;
            background-repeat: no-repeat;
            background-position: center;
            margin-right: 8px;
            vertical-align: middle;
        
            /* Animação do galgo correndo */
            animation: runDog 0.4s infinite alternate;
        }

        @keyframes runDog {
            from { transform: translateX(-3px); }
            to { transform: translateX(3px); }
        }
        </style>
        """,
        unsafe_allow_html=True
    )
# --- FIM DO BLOCO DO GALGO ---

import dib_core as dib
import dib_ui
import dib_rel

BASE = "https://greyhoundbet.racingpost.com"
LISTA_CANDIDATOS = [
    BASE + "/meeting/blocks.sd?r_date={d}&blocks=header%2Clist",
    BASE + "/meeting/blocks.sd?r_date={d}&blocks=list",
    BASE + "/meeting-list/blocks.sd?r_date={d}&blocks=list",
    BASE + "/meeting/list.sd?r_date={d}",
]

# [NOVO] Resultado: o site tem /results/blocks.sd e /card/blocks.sd. A pagina de resultado usa race_id + track_id + r_date + r_time.
CTRLS_RES = ("results", "result", "result-meeting", "card")
CONJ_PARAMS = (
    ("race_id", "track_id", "r_date", "r_time"),
    ("race_id", "track_id", "r_date"),
    ("race_id", "r_date"),
    ("track_id", "r_date", "r_time"),
)
BLOCOS_RES = (
    "results-dog-header%2Cresults-dog", "results-dog", "results-dog-header", "results-dog-details", "results-dog-list",
    "result-meeting-result%2Cresult-meeting-header", "race-details", "result-race", "result-dog",
    "result", "results", "meeting-result", "result-meeting-result", "race-result", "result-details", "result-list",
    "list", "header%2Clist", "header%2Cresult", "result-header%2Cresult",
    "result-pager%2Cresult-header%2Cresult-tabs%2Cresult-title%2Cresult",
    "card-pager%2Ccard-header%2Ccard-tabs%2Ccard-title%2Cresult",
)
RES_PADRAO_ARQ = "endereco_resultado.json"
# Endereço descoberto pelo app (28-29/11/2026): o encontro inteiro vem em /results/blocks.sd com track_id + r_date + r_time.
# Fica fixo aqui porque o arquivo salvo some quando o Streamlit Cloud reinicia.
PADRAO_FIXO = {"ctrl": "results", "params": ["track_id", "r_date", "r_time"], "blocks": "header%2Clist"}

# Blocos da própria ficha da corrida (card/blocks.sd com race_id): depois da corrida podem trazer posição/SP/tempo de todos os galgos.
_RMR = ["result-meeting-result", "result-meeting-header%2Cresult-meeting-result", "result-meeting-result%2Cresult-meeting-header",
        "header%2Cresult-meeting-result", "result-meeting-result%2Cheader", "result-meeting"]
CAND_CARD = (
    # página real do site: #result-meeting-result/race_id=..&track_id=..&r_date=..&r_time=..  (o endpoint que deu certo só aceita track_id+r_date+r_time)
    # config real do site (result-meeting-result): bloco "list", cacheBy race_id + track_id + r_date
    {"ctrl": "results", "params": ["race_id", "track_id", "r_date"], "blocks": "list"},
    {"ctrl": "results", "params": ["race_id", "track_id", "r_date"], "blocks": "meetingHeader%2Clist"},
    {"ctrl": "card", "params": ["race_id", "track_id", "r_date"], "blocks": "list"},
    {"ctrl": "results", "params": ["race_id", "track_id", "r_date", "r_time"], "blocks": "meetingHeader%2Cresults-meeting-pager%2Clist"},
    {"ctrl": "results", "params": ["race_id", "track_id", "r_date"], "blocks": "meetingHeader%2Cresults-meeting-pager%2Clist"},
    {"ctrl": "card", "params": ["race_id", "track_id", "r_date", "r_time"], "blocks": "list"},
    {"ctrl": "card", "params": ["race_id", "track_id", "r_date", "r_time"], "blocks": "meetingHeader%2Cresults-meeting-pager%2Clist"},
    {"ctrl": "results", "params": ["race_id", "track_id", "r_date", "r_time"], "blocks": "results-dog-header"},
    *({"ctrl": "results", "params": ["track_id", "r_date", "r_time"], "blocks": b} for b in _RMR),
    *({"ctrl": "results", "params": ["race_id", "track_id", "r_date", "r_time"], "blocks": b} for b in _RMR[:2]),
    {"ctrl": "card", "params": ["race_id", "r_date"], "blocks": "card"},
    {"ctrl": "card", "params": ["race_id", "r_date"], "blocks": "card%2Cform"},
    {"ctrl": "card", "params": ["race_id", "r_date"], "blocks": "card-header%2Ccard"},
    {"ctrl": "card", "params": ["race_id", "r_date"], "blocks": "form"},
)

KEYS = {
    "id": ["raceId", "race_id", "rid"],
    "tid": ["trackId", "track_id", "trackID"],
    "hora": ["raceDate", "offTime", "scheduledTime", "displayTime", "raceTime", "time", "startTime"],
    "pista": ["trackName", "track", "meetingName", "courseName", "venue"],
    "num": ["raceTitle", "raceNum", "raceNumber", "rNum", "number", "raceNo"],
    "grade": ["raceClass", "raceGrade", "grade", "class", "raceClassDesc"],
    "dist": ["distMetres", "distMeters", "distance", "dist", "raceDistance"],
    "clip": ["clipId", "clip_id", "videoId", "replayId"],
}
RES = {
    "nome": ["dogName", "dog_name", "name"],
    "pos": ["finishPos", "finPos", "outcomeDesc", "position", "pos", "fin", "outcome", "result",
            "finishPosition", "place", "placing", "finish", "resultPos"],
    "trap": ["trapNum", "trap", "dogTrap"],
    "sp": ["SP", "sp", "startingPrice", "fract", "price", "odds"],
    "tempo": ["calcRTimeS", "calcRTimes", "calTm", "finishTime", "winnersTimeS", "winTime", "time"],
    "margem": ["rpDistDesc", "distBtn", "by", "beatenDistance"],
    "coment": ["closeUpCmnt", "comment", "cmnt", "commentary", "description"],
    "split": ["sectionalTime", "sectionalTimeS", "split", "splitTime", "sectional"],
}
EXTRA = {"winsec": ["winnerOrSecond", "winSec", "wnSec", "winnerName", "secondName"],
         "sp": ["SP", "sp", "startingPrice", "price"],
         "trainer": ["trainerName", "trainer", "trainer_name"]}


# ---------------------------------------------------------------- conexao com o site (CURL_CFFI LIMPO)
if not hasattr(dib, "HTTP_LOG"): dib.HTTP_LOG = []   # últimas respostas do site para a thread de fundo (diagnóstico do Acompanhamento)


class _Http:
    def __init__(self):
        # O impersonate="chrome120" já cuida de todo o disfarce de TLS e User-Agent perfeitamente
        self.s = curl_requests.Session(impersonate="chrome120")
        self.s.headers.update({
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
            "Referer": BASE + "/",
            "Origin": BASE,
        })
        self.pronto = False
        self.ultimo_status = None
        self.lock = threading.Lock()
        self.ult_pedido = 0.0

    def _nova_sessao(self):
        self.s = curl_requests.Session(impersonate="chrome120")
        self.s.headers.update({"Accept": "application/json, text/plain, */*", "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
                               "Referer": BASE + "/", "Origin": BASE})
        self.s.get(BASE + "/", timeout=10)

    def get(self, url, headers=None, timeout=15):
        # ritmo: no mínimo 0,5 s entre pedidos (trocar de corrida rápido dispara o limite do site e dá erro 580)
        with self.lock:
            esp = 0.5 - (time.time() - self.ult_pedido)
            if esp > 0:
                time.sleep(esp)
            self.ult_pedido = time.time()
        r = self._get(url, headers=headers, timeout=timeout)
        self.ultimo_status = getattr(r, "status_code", None)
        return r

    def _get(self, url, headers=None, timeout=15):
        if not self.pronto:
            try: 
                # Visita a home page primeiro para capturar os cookies de sessão do WAF
                self.s.get(BASE + "/", timeout=10)
                time.sleep(1)
            except Exception: 
                pass
            self.pronto = True

        try:
            r = self.s.get(url, headers=headers, timeout=timeout)
        except Exception as ex_:
            if threading.current_thread().name == "acompanhamento":
                dib.HTTP_LOG.append((time.time(), re.sub(r"^https?://[^/]+", "", url)[:70], "erro: " + str(ex_)[:60]))
                del dib.HTTP_LOG[:-25]
            return None

        if r.status_code in (580, 503):
            # sessão recusada pelo site: sessão nova (cookies e conexão novos) e tenta de novo; se ainda recusar, espera mais e tenta uma última vez
            for espera in (1.5, 7.0):
                try:
                    time.sleep(espera)
                    self._nova_sessao()
                    r = self.s.get(url, headers=headers, timeout=timeout)
                    if r.status_code not in (580, 503):
                        break
                except Exception:
                    pass
        if r.status_code in (403, 406, 429):
            time.sleep(2)
            url_retry = url + ("&" if "?" in url else "?") + f"_={int(time.time()*1000)}"
            try:
                r = self.s.get(url_retry, headers=headers, timeout=timeout)
            except Exception:
                pass
        
        try:
            if threading.current_thread().name == "acompanhamento":
                dib.HTTP_LOG.append((time.time(), re.sub(r"^https?://[^/]+", "", url)[:70], getattr(r, "status_code", "sem resposta")))
                del dib.HTTP_LOG[:-25]
        except Exception:
            pass
        return r


class _Roteador:
    """Duas conexões separadas com o site: uma para você (telas) e outra para a thread de fundo do acompanhamento.
    Assim uma não derruba a sessão da outra quando o Racing Post limita os pedidos (HTTP 580)."""
    def __init__(self):
        self.usuario = _Http()
        self.fundo = _Http()

    def get(self, url, headers=None, timeout=15):
        if threading.current_thread().name == "acompanhamento":
            return self.fundo.get(url, headers=headers, timeout=timeout)
        return self.usuario.get(url, headers=headers, timeout=timeout)


@st.cache_resource
def http():
    return _Roteador()


dib.requests = http()

# ---------------------------------------------------------------- numeros dos galgos
BADGE_STYLE = {
    1: "background:#d62828;color:#fff;",
    2: "background:#1d4ed8;color:#fff;",
    3: "background:#fff;color:#000;border:1px solid #000;",
    4: "background:#111;color:#fff;border:1px solid #444;",
    5: "background:#f97316;color:#fff;",
    6: "background:repeating-linear-gradient(90deg,#111 0 4px,#fff 4px 8px);color:#e11;"
       "text-shadow:0 0 2px #fff,0 0 2px #fff,0 0 2px #fff;",
}


def badge(t):
    try: t = int(t)
    except Exception: return ""
    return (f"<span style='display:inline-block;min-width:24px;height:24px;line-height:24px;text-align:center;"
            f"border-radius:4px;font-weight:700;font-size:16px;vertical-align:middle;{BADGE_STYLE.get(t, '')}'>{t}</span>")


class _St:
    def __getattr__(self, n): return getattr(st, n)
    def markdown(self, body, *a, **k):
        k.setdefault("unsafe_allow_html", True)
        return st.markdown(body, *a, **k)


dib.st = _St()
dib.TRAP_EMOJI = {t: badge(t) for t in range(1, 7)}
dib.trap_label = lambda d: badge(d["trap"])


# ---------------------------------------------------------------- botao copiar (JavaScript)
def botao_copiar(texto):
    texto_js = json.dumps(texto)

    html = f"""
    <html>
    <head>
    <style>
    .copy-btn {{
        background-color: #ff4b4b;
        color: white;
        border: none;
        padding: 12px 20px;
        border-radius: 8px;
        cursor: pointer;
        font-size: 16px;
        font-weight: bold;
        width: 100%;
        transition: 0.2s;
    }}
    .copy-btn:active {{ background-color: #cc0000; }}
    </style>
    </head>
    <body>
    <button class="copy-btn" id="copyBtn">📋 Copiar Análise para o Chat</button>
    <script>
    const textToCopy = {texto_js};
    document.getElementById("copyBtn").addEventListener("click", async () => {{
        try {{
            await navigator.clipboard.writeText(textToCopy);
            document.getElementById("copyBtn").innerText = "✅ Texto Copiado! Cole no Chat.";
            document.getElementById("copyBtn").style.backgroundColor = "#28a745";
            setTimeout(() => {{
                document.getElementById("copyBtn").innerText = "📋 Copiar Análise para o Chat";
                document.getElementById("copyBtn").style.backgroundColor = "#ff4b4b";
            }}, 4000);
        }} catch (err) {{
            document.getElementById("copyBtn").innerText = "❌ Erro (Copie manualmente abaixo)";
            document.getElementById("copyBtn").style.backgroundColor = "#ff9800";
        }}
    }});
    </script>
    </body>
    </html>
    """
    components.html(html, height=65)


# ---------------------------------------------------------------- leitura de JSON
def _get(d, k, tabela=KEYS):
    for key in tabela[k]:
        if key in d and d[key] not in (None, "", {}, []):
            return d[key]
    return None


def _hhmm(v):
    m = re.search(r"(\d{1,2}):(\d{2})", str(v or ""))
    return f"{int(m.group(1)):02d}:{m.group(2)}" if m else None


def achar_corridas(obj):
    achados = {}

    def walk(o, pista_ctx, tid_ctx):
        if isinstance(o, dict):
            p = _get(o, "pista")
            if isinstance(p, str): pista_ctx = p
            t = _get(o, "tid")  # [NOVO] id da pista (track_id), herdado do encontro
            if t is not None and re.fullmatch(r"\d{1,6}", str(t).strip()): tid_ctx = str(t).strip()
            rid = _get(o, "id")
            hora = _hhmm(_get(o, "hora"))
            if rid is not None and re.fullmatch(r"\d{5,9}", str(rid)) and hora:
                g, d = _get(o, "grade"), _get(o, "dist")
                achados[str(rid)] = {
                    "id": str(rid), "hora": hora, "pista": (pista_ctx or "?").title(),
                    "num": str(_get(o, "num") or "").replace("Race", "").strip(),
                    "grade": re.sub(r"[()\s]", "", str(g or "")).upper(),
                    "dist": int(re.sub(r"\D", "", str(d))) if d and re.search(r"\d", str(d)) else 0,
                    "clip": str(_get(o, "clip") or ""),
                    "tid": tid_ctx,
                }
            for v in o.values(): walk(v, pista_ctx, tid_ctx)
        elif isinstance(o, list):
            for v in o: walk(v, pista_ctx, tid_ctx)

    walk(obj, "", "")
    return sorted(achados.values(), key=lambda c: (c["hora"], c["pista"]))


def achar_resultados(obj, race_id=None):
    """Lê as linhas de resultado. Se race_id for dado e o JSON trouxer o encontro inteiro (várias corridas), guarda só as linhas
    cuja corrida (raceId na própria linha, num dict pai ou numa chave numérica do dict pai) é a pedida."""
    achados = {}
    rid_alvo = str(race_id) if race_id else None

    def walk(o, rid):
        if isinstance(o, dict):
            r_own = o.get("raceId", o.get("race_id"))
            if r_own not in (None, ""): rid = str(r_own)
            nome = _get(o, "nome", RES)
            m = re.search(r"\d+", str(_get(o, "pos", RES) or ""))
            if isinstance(nome, str) and m and 1 <= int(m.group()) <= 8:
                t = re.search(r"\d+", str(_get(o, "trap", RES) or ""))
                achados[(rid, nome)] = {
                    "pos": int(m.group()), "trap": int(t.group()) if t else None, "nome": nome, "rid": rid,
                    "sp": str(_get(o, "sp", RES) or ""), "tempo": str(_get(o, "tempo", RES) or ""),
                    "margem": str(_get(o, "margem", RES) or ""), "coment": str(_get(o, "coment", RES) or ""),
                    "split": dib.to_float(_get(o, "split", RES)),
                    "dog_id": str(o.get("dogId", "") or ""),
                }
                # winnersTimeS é o tempo do VENCEDOR (vem repetido em todos): só vale para o 1º
                wt = str(o.get("winnersTimeS", "") or "")
                if wt and achados[(rid, nome)]["tempo"] == wt and int(m.group()) != 1:
                    achados[(rid, nome)]["tempo"] = ""
            for k, v in o.items():
                walk(v, str(k) if re.fullmatch(r"\d{6,}", str(k)) else rid)
        elif isinstance(o, list):
            for v in o: walk(v, rid)

    walk(obj, None)
    linhas = list(achados.values())
    if rid_alvo and any(l["rid"] for l in linhas):
        linhas = [l for l in linhas if l["rid"] == rid_alvo]   # só a corrida pedida (sem misturar o encontro todo)
    return sorted(linhas, key=lambda x: x["pos"])


def _chaves(js):
    if not isinstance(js, dict): return f"({type(js).__name__} com {len(js) if hasattr(js, '__len__') else '?'} itens)"
    return ", ".join(f"{k}{'(erro)' if isinstance(v, dict) and 'errorCode' in v else ''}" for k, v in js.items())[:90]


def tentar(urls, parser):
    tentativas, achado, primeira = [], [], None
    for u in urls:
        curto = u.replace(BASE, "")
        time.sleep(0.5)
        r = http().get(u, timeout=10)
        js, resposta = None, ""
        if r is not None and r.status_code == 200:
            try:
                js = r.json()
            except Exception:
                resposta = r.text[:90].replace("\n", " ")
        status = r.status_code if r is not None else "Erro"
        res = parser(js) if js is not None else []
        tentativas.append({"Status": status, "Achados": len(res),
                           "Chaves": _chaves(js) if js is not None else "", "Resposta": resposta,
                           "Endereço": curto})
        if primeira is None and js is not None and not res: primeira = js
        if res:
            achado = res
            break
    return achado, tentativas, primeira


@st.cache_data(ttl=120, show_spinner=False)
def descobrir_site_novo(data_str):
    """Site novo (Next.js), rodada 3: mostra os dados dos galgos (cartão de uma corrida de hoje ainda não corrida), a ficha
    do galgo (histórico/form), o resultado e como a página do dia informa classe e distância. Só leitura."""
    import json as _j
    L, t0 = [], time.time()
    def get(u, t=20):
        try:
            return http().get(u, timeout=t)
        except Exception as e:
            L.append(f"ERRO {u}: {type(e).__name__}")
            return None
    def corta(x, n=220):
        return re.sub(r"\s+", " ", x)[:n]
    def texto(h):
        h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", h)
        h = re.sub(r"(?s)<[^>]+>", " ", h)
        return re.sub(r"\s+", " ", h)
    def payload(h):
        partes = []
        for m in re.finditer(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', h, re.S):
            try:
                partes.append(_j.loads('"' + m.group(1) + '"'))
            except Exception:
                pass
        return "".join(partes)
    RUIDO = {"children", "className", "href", "src", "alt", "style", "id", "key", "type", "aria", "role", "title", "name", "width",
             "height", "viewBox", "fill", "stroke", "loading", "decoding", "async", "nonce", "rel", "content", "data", "label", "short"}
    def chaves(p, n=170):
        ks = {}
        for m in re.finditer(r'"([a-z][A-Za-z0-9_]{2,32})":', p):
            k = m.group(1)
            if k not in RUIDO and not k.startswith(("aria", "data-", "on")):
                ks[k] = ks.get(k, 0) + 1
        return ", ".join(f"{k}({v})" for k, v in sorted(ks.items(), key=lambda x: -x[1])[:n])
    def array_apos(p, chave):
        i = p.find('"%s":[' % chave)
        if i < 0:
            return None
        j = p.index("[", i)
        d, k = 0, j
        while k < len(p):
            c = p[k]
            if c == "[": d += 1
            elif c == "]":
                d -= 1
                if d == 0:
                    break
            k += 1
        try:
            return _j.loads(p[j:k + 1])
        except Exception:
            return p[j:j + 1500]
    r = get(f"{BASE}/racecards/{data_str}")
    cartao_hoje = res_hoje = None
    if r is not None:
        h = r.text or ""
        cartao = re.findall(r'href="(/racecards/%s/[a-z0-9-]+/\d+)"' % re.escape(data_str), h)
        feito = re.findall(r'href="(/results/%s/[a-z0-9-]+/\d+)"' % re.escape(data_str), h)
        L.append(f"=== DIA {data_str}: {len(cartao)} links de cartão (a correr), {len(feito)} de resultado (corridas feitas)")
        cartao_hoje = cartao[-1] if cartao else None
        res_hoje = feito[0] if feito else None
        T = texto(h)
        i = T.find("Racecards and meetings")
        L.append("  TEXTO DA LISTA (trecho): " + corta(T[T.find("Monmore") - 200:T.find("Monmore") + 900] if "Monmore" in T else T[1500:2400], 1100))
        for kw in ("Grade", "grade", "500m", "A5", "A6"):
            j = h.find(kw)
            if j >= 0:
                L.append(f"  [dia:{kw}] " + corta(re.sub(r"<[^>]+>", " ", h[max(0, j - 200):j + 300]), 380))
                break
    # cartão de corrida ainda por correr
    if cartao_hoje:
        rr = get(BASE + cartao_hoje)
        if rr is not None:
            h = rr.text or ""
            p = payload(h)
            L.append(f"=== CARTAO DE HOJE {cartao_hoje} | {len(h)} bytes | payload {len(p)}")
            L.append("  TEXTO: " + texto(h)[texto(h).find("Racecards >"):][:1500])
            L.append("  CHAVES: " + chaves(p))
            runners = array_apos(p, "runners")
            if isinstance(runners, list) and runners:
                L.append(f"  RUNNERS: {len(runners)} | 1o galgo completo: " + _j.dumps(runners[0], ensure_ascii=False)[:1800])
                L.append("  2o galgo: " + _j.dumps(runners[1], ensure_ascii=False)[:900] if len(runners) > 1 else "")
                dog = next((x for x in runners if isinstance(x, dict) and x.get("dogId")), None)
            else:
                L.append("  RUNNERS (texto): " + str(runners)[:800])
                dog = None
            if dog:
                for pt in (f"/dogs/{dog['dogId']}/{dog.get('dogSlug', 'dog')}", f"/dogs/{dog['dogId']}"):
                    rd = get(BASE + pt)
                    if rd is not None:
                        hd = rd.text or ""
                        pd_ = payload(hd)
                        L.append(f"=== FICHA {pt} | status {rd.status_code} | {len(hd)} bytes")
                        L.append("  TEXTO: " + texto(hd)[texto(hd).find(dog.get('dogName', 'zzzz')):][:2200])
                        L.append("  CHAVES: " + chaves(pd_, 120))
                        for k in ("runs", "form", "history", "results", "races", "formRuns", "previousRuns"):
                            arr = array_apos(pd_, k)
                            if isinstance(arr, list) and arr:
                                L.append(f"  [{k}] {len(arr)} itens | 1o: " + _j.dumps(arr[0], ensure_ascii=False)[:1400])
                                break
                        break
    # resultado de uma corrida feita hoje
    if res_hoje:
        rr = get(BASE + res_hoje)
        if rr is not None:
            h = rr.text or ""
            p = payload(h)
            T = texto(h)
            L.append(f"=== RESULTADO DE HOJE {res_hoje} | {len(h)} bytes")
            L.append("  TEXTO: " + T[T.find("Results >"):][:1800])
            L.append("  CHAVES: " + chaves(p))
            for k in ("results", "finishers", "runners", "finishingOrder", "dogs"):
                arr = array_apos(p, k)
                if isinstance(arr, list) and arr:
                    L.append(f"  [{k}] {len(arr)} itens | 1o: " + _j.dumps(arr[0], ensure_ascii=False)[:1600])
                    break
    L.append(f"(duração {time.time() - t0:.0f}s)")
    return "\n".join(L)


def buscar_lista(data_str, url_custom):
    urls = ([url_custom.replace("{data}", data_str)] if url_custom.strip() else []) \
        + [u.format(d=data_str) for u in LISTA_CANDIDATOS]
    return tentar(urls, achar_corridas)


# ---------------------------------------------------------------- [NOVO] resultado da corrida
def _ler_padrao():
    try:
        with open(RES_PADRAO_ARQ, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _gravar_padrao(p):
    try:
        with open(RES_PADRAO_ARQ, "w", encoding="utf-8") as f:
            json.dump(p, f)
    except Exception:
        pass


def _url_res(ctrl, params, blocos, race_id, data_str, track_id, r_time):
    vals = {"race_id": race_id, "track_id": track_id, "r_date": data_str, "r_time": r_time}
    if any(not vals.get(k) for k in params):
        return None
    q = "&".join(f"{k}={quote(str(vals[k]), safe='')}" for k in params)
    return f"{BASE}/{ctrl}/blocks.sd?{q}&blocks={blocos}"


def _testar_url(u):
    time.sleep(0.2)
    r = http().get(u, timeout=10)
    js, resposta = None, ""
    if r is not None and r.status_code == 200:
        try:
            js = r.json()
        except Exception:
            resposta = r.text[:90].replace("\n", " ")
    return (r.status_code if r is not None else "Erro"), js, resposta


def _linhas_da_corrida(js, race_id):
    """Lê as posições da corrida pedida; se o JSON trouxer o encontro inteiro, filtra pelo race_id."""
    linhas = achar_resultados(js, race_id)
    if len(linhas) >= 2:
        return linhas
    alvo = _corrida_no_json(js, race_id)
    return achar_resultados(alvo, race_id) if alvo is not None else []


def varredura_resultado(race_id, data_str, track_id, r_time, completo=False, extras=(), limite_s=170):
    """Testa combinações de endereço/bloco. Procura o endereço que devolve o campo COMPLETO da corrida (>= 4 galgos, de preferência
    com tempo/SP); se só achar o top 3 (lista do encontro), devolve esse como reserva.
    Retorna (testes, padrao, linhas). padrao = {'ctrl','params','blocks'}."""
    prio = ["list", "meetingHeader%2Clist", "result-meeting-result", "result-meeting-result%2Cresult-meeting-header", "result-meeting-header%2Cresult-meeting-result"]
    blocos = prio + [b for b in list(extras) + list(BLOCOS_RES) if b not in prio]
    if completo:
        # pagina real do site: #result-meeting-result/race_id&track_id&r_date&r_time -> testa primeiro esse conjunto completo
        combos = [(ctrl, ps) for ps in CONJ_PARAMS for ctrl in CTRLS_RES]
        combos.sort(key=lambda x: (x[1] != CONJ_PARAMS[1], x[0] != "results"))
    else:
        combos = [("results", CONJ_PARAMS[0]), ("results", CONJ_PARAMS[2])]
    testes, t0 = [], time.time()
    melhor = (None, [])  # (padrao, linhas) com mais linhas
    if completo:   # candidatos baseados na config real do site primeiro (inclui /card/ com bloco list)
        for pad in CAND_CARD[:8]:
            u = _url_res(pad["ctrl"], tuple(pad["params"]), pad["blocks"], race_id, data_str, track_id, r_time)
            if not u:
                continue
            status, js, resposta = _testar_url(u)
            linhas = _linhas_da_corrida(js, race_id) if js is not None else []
            testes.append({"Status": status, "Galgos": len(linhas), "Chaves": _chaves(js) if js is not None else "",
                           "Amostra": (str(js)[:600] if js not in (None, [], {}) else resposta), "Endereço": u.replace(BASE, "")})
            if len(linhas) > len(melhor[1]):
                melhor = (dict(pad), linhas)
            if len(linhas) >= 4 and any(l.get("tempo") or l.get("sp") for l in linhas):
                return testes, dict(pad), linhas
    for ctrl, ps in combos:
        for b in blocos:
            if time.time() - t0 > limite_s:
                return testes, melhor[0], melhor[1]
            u = _url_res(ctrl, ps, b, race_id, data_str, track_id, r_time)
            if not u:
                continue
            status, js, resposta = _testar_url(u)
            linhas = _linhas_da_corrida(js, race_id) if js is not None else []
            testes.append({"Status": status, "Galgos": len(linhas),
                           "Chaves": _chaves(js) if js is not None else "",
                           "Amostra": (str(js)[:140] if js not in (None, [], {}) else resposta),
                           "Endereço": u.replace(BASE, "")})
            if len(linhas) > len(melhor[1]):
                melhor = ({"ctrl": ctrl, "params": list(ps), "blocks": b}, linhas)
            completo_ok = len(linhas) >= 4 and any(l.get("tempo") or l.get("sp") for l in linhas)
            if completo_ok:
                return testes, {"ctrl": ctrl, "params": list(ps), "blocks": b}, linhas
    return testes, melhor[0], melhor[1]


_GRID_TS = {"t": 0.0}


def _form_fresco(race_id, data_str):
    """Form sem cache (o resultado só aparece nele depois da corrida; o cache de 5 min poderia devolver a versão antiga)."""
    try:
        r = http().get(f"{BASE}/card/blocks.sd?race_id={race_id}&r_date={data_str}&blocks=form", timeout=15)
        if r is not None and r.status_code == 200:
            return r.json().get("form", {}).get("dogs", [])
    except Exception:
        pass
    return []


def _split_da_linha(f, n):
    """Split (sectional) da linha do Form: campo normal ou, se faltar, qualquer campo cujo nome lembre split/sectional."""
    if n.get("split"):
        return n["split"]
    for k, v in (f or {}).items():
        if re.search(r"split|sect", str(k), re.I) and v not in (None, "", 0, "0"):
            x = dib.to_float(v)
            if x:
                return x
    return None


def _resultado_do_form(race_id, data_str, fresco=False):
    """Resultado COMPLETO (todos os galgos, com SP, tempo, margem e comentário) lido do Form: depois que a corrida acontece,
    ela aparece nas corridas anteriores de cada galgo, com a data dela."""
    try:
        raw = _form_fresco(race_id, data_str) if fresco else buscar_form_raw(race_id, data_str)
    except Exception:
        raw = None
    linhas = []
    for dog in raw or []:
        trap_dog = dib.fin_num(dog.get("trapNum"))
        for f in dog.get("forms", []):
            n = dib.norm_run(f)
            mesma = str(f.get("raceId", f.get("race_id", ""))) == str(race_id)
            if (n["date_str"] != data_str and not mesma) or not n["fin"]:
                continue
            if n["trap"] and trap_dog and int(n["trap"]) != int(trap_dog):
                continue
            tempo = n["caltm"] or n["wntm"]
            linhas.append({"pos": int(n["fin"]), "trap": int(trap_dog) if trap_dog else None, "nome": dog.get("dogName", "?"),
                           "rid": str(race_id), "sp": str(_get(f, "sp", EXTRA) or ""),
                           "tempo": f"{tempo:.2f}" if tempo else "", "margem": "" if n["by"] is None else str(n["by"]),
                           "coment": n["remarks"], "bends": n["bends"], "split": _split_da_linha(f, n)})
            break
    return sorted(linhas, key=lambda x: x["pos"])


def _clip_do_json(js, race_id):
    """Procura clipId (replay) de uma corrida no JSON (dict com raceId igual ao pedido)."""
    achado = []

    def walk(o, rid):
        if achado:
            return
        if isinstance(o, dict):
            r_own = o.get("raceId", o.get("race_id"))
            if r_own not in (None, ""): rid = str(r_own)
            if rid == str(race_id):
                c = _get(o, "clip")
                if c: achado.append(str(c)); return
            for k, v in o.items():
                walk(v, str(k) if re.fullmatch(r"\d{6,}", str(k)) else rid)
        elif isinstance(o, list):
            for v in o: walk(v, rid)

    walk(js, None)
    return achado[0] if achado else ""


def _fragmento_corrida(js, race_id, limite=3500):
    """Trecho do JSON que diz respeito a esta corrida (para diagnóstico quando faltam colunas)."""
    partes = []

    def walk(o, rid):
        if isinstance(o, dict):
            r_own = o.get("raceId", o.get("race_id"))
            if r_own not in (None, ""): rid = str(r_own)
            if rid == str(race_id) and not any(isinstance(v, (dict, list)) for v in o.values()):
                partes.append(o)
            for k, v in o.items():
                walk(v, str(k) if re.fullmatch(r"\d{6,}", str(k)) else rid)
        elif isinstance(o, list):
            for v in o: walk(v, rid)

    walk(js, None)
    txt = json.dumps(partes[:12], ensure_ascii=False)
    return {"linhas_da_corrida": partes[:12]} if len(txt) < limite else {"(cortado)": txt[:limite]}


@st.cache_data(ttl=60, show_spinner=False)
def buscar_resultado(race_id, data_str, track_id="", r_time=""):
    """Devolve (linhas, tentativas, extra). extra = {'json': trecho do JSON, 'clip': código do replay}.
    Usa o endereço descoberto (endereco_resultado.json) e o endereço fixo; fica com o que trouxer mais galgos."""
    cands = []
    for pad in (_ler_padrao(), CAND_CARD[0], PADRAO_FIXO, *CAND_CARD[1:]):
        if pad and pad not in cands:
            cands.append(pad)
    melhor, tent, extra = [], [], {"json": None, "clip": ""}
    for padrao in cands:
        u = _url_res(padrao["ctrl"], tuple(padrao["params"]), padrao["blocks"], race_id, data_str, track_id, r_time)
        if not u:
            continue
        status, js, resposta = _testar_url(u)
        linhas = _linhas_da_corrida(js, race_id) if js is not None else []
        tent.append({"Status": status, "Achados": len(linhas), "Chaves": _chaves(js) if js is not None else "",
                     "Resposta": resposta, "Endereço": u.replace(BASE, "")})
        if js is not None:
            extra["clip"] = extra["clip"] or _clip_do_json(js, race_id)
            if extra["json"] is None or len(linhas) > len(melhor):
                extra["json"] = _fragmento_corrida(js, race_id) if linhas else js
        if len(linhas) > len(melhor):
            melhor = linhas
        if len(melhor) >= 4 and any(l.get("tempo") or l.get("sp") for l in melhor):
            break
    if len(melhor) < 4 or not any(l.get("tempo") or l.get("sp") for l in melhor):
        do_form = _resultado_do_form(race_id, data_str)
        if len(do_form) > len(melhor) or (do_form and not any(l.get("tempo") or l.get("sp") for l in melhor)):
            tent.append({"Status": 200, "Achados": len(do_form), "Chaves": "", "Resposta": "resultado lido do Form dos galgos",
                         "Endereço": "(Form)"})
            melhor = do_form
    if melhor:
        return melhor, tent, extra
    if time.time() - _GRID_TS["t"] < 600:
        return [], tent + [{"Status": "-", "Achados": 0, "Chaves": "", "Resposta": "Varredura recente sem sucesso; use o botão de descoberta abaixo.",
                            "Endereço": ""}], extra
    _GRID_TS["t"] = time.time()
    testes, padrao, linhas = varredura_resultado(race_id, data_str, track_id, r_time, completo=False)
    if padrao and linhas:
        _gravar_padrao(padrao)
    tent += [{"Status": t["Status"], "Achados": t["Galgos"], "Chaves": t["Chaves"], "Resposta": t["Amostra"][:60],
              "Endereço": t["Endereço"]} for t in testes[-12:]]
    return linhas, tent, extra


@st.cache_data(ttl=300, show_spinner=False)
def buscar_form_raw(race_id, data_str):
    try:
        r = http().get(f"{BASE}/card/blocks.sd?race_id={race_id}&r_date={data_str}&blocks=form", timeout=15)
        if r is not None:
            r.raise_for_status()
            return r.json().get("form", {}).get("dogs", [])
    except Exception:
        pass
    return []


def _dogs_da_corrida(race_id, data_str):
    out = []
    for dog in buscar_form_raw(race_id, data_str) or []:
        t = dib.fin_num(dog.get("trapNum"))
        out.append({"trap": int(t) if t else None, "nome": dog.get("dogName", "?"),
                    "dog_id": str(dog.get("dogId", dog.get("dog_id", "")) or "")})
    return out


@st.cache_data(ttl=300, show_spinner=False)
def completar_campo(race_id, data_str, track_id, r_time, vistos):
    """Galgos da corrida que o resultado do site não trouxe (só vem o top 3). Tenta buscar a linha de cada um pelo dogId;
    se não achar, devolve o galgo sem posição. Retorna (linhas, relatorio)."""
    vistos = set(vistos)
    falta = [d for d in _dogs_da_corrida(race_id, data_str) if d["nome"] not in vistos]
    rel, out, t0 = [], [], time.time()
    for d in falta:
        achada = None
        if d["dog_id"]:
            for ctrl, qs, blocos in (("results", "race_id={r}&dog_id={d}&r_date={dt}", "results-dog-header%2Cresults-dog"),
                                     ("results", "dog_id={d}&race_id={r}", "results-dog-header"),
                                     ("dog", "dog_id={d}", "dog-header"), ("dog", "dog_id={d}", "header"),
                                     ("dog", "dog_id={d}", "form"), ("dog", "dog_id={d}", "dog-form"),
                                     ("dog", "dog_id={d}", "results"), ("dog", "dog_id={d}", "profile"),
                                     ("dog", "dog_id={d}", "dog-details"), ("dog", "dog_id={d}", "details")):
                if time.time() - t0 > 25:
                    break
                u = f"{BASE}/{ctrl}/blocks.sd?" + qs.format(r=race_id, d=d["dog_id"], dt=data_str) + f"&blocks={blocos}"
                status, js, resposta = _testar_url(u)
                achou = [l for l in (_linhas_da_corrida(js, race_id) if js is not None else []) if l["nome"] == d["nome"]]
                rel.append(f"{status} | {d['nome']} | {'achou' if achou else (str(js)[:120] if js not in (None, [], {}) else resposta or 'vazio')} | {u.replace(BASE, '')}")
                if achou:
                    achada = achou[0]
                    break
                if js not in (None, [], {}) and not (isinstance(js, dict) and any(isinstance(v, dict) and "errorCode" in v for v in js.values())):
                    rel.append("    RESPOSTA: " + json.dumps(js, ensure_ascii=False)[:700])
        out.append(achada or {"pos": None, "trap": d["trap"], "nome": d["nome"], "rid": str(race_id), "sp": "", "tempo": "",
                              "margem": "", "coment": "", "dog_id": d["dog_id"]})
    return out, rel


# ---------------------------------------------------------------- acompanhamento: análise + resultado, corrida a corrida
ACOMP_ARQ = "acompanhamento.json"
ACOMP_ESPERA = 10          # minutos depois da largada até o Racing Post liberar o resultado


def _aco_ler():
    try:
        with open(ACOMP_ARQ, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _aco_gravar(dados):
    try:
        with open(ACOMP_ARQ, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
    except Exception:
        pass


def _aco_mesclar(dados, novos):
    """Junta um backup nos dados atuais; uma corrida que já tem resultado não é sobrescrita."""
    for dia, corr in (novos or {}).items():
        d = dados.setdefault(dia, {})
        for rid, e in (corr or {}).items():
            if rid not in d or (e.get("real") and not d[rid].get("real")) or (e.get("rank") and not d[rid].get("rank")):
                d[rid] = e
    return dados


def _aco_devida(c, data_str):
    """True se a corrida já passou da largada + ACOMP_ESPERA minutos (hora do Reino Unido)."""
    agora = agora_uk()
    hoje = agora.strftime("%Y-%m-%d")
    if data_str < hoje:
        return True
    if data_str > hoje:
        return False
    try:
        h, m = [int(x) for x in str(c.get("hora", "")).split(":")[:2]]
    except Exception:
        return False
    return h * 60 + m + ACOMP_ESPERA <= agora.hour * 60 + agora.minute


def _aco_analisar(c, data_str, cache=None):
    """Analisa a corrida só com corridas anteriores ao dia (sem enxergar o resultado) e devolve a entrada para guardar."""
    p = preparar(c["id"], data_str, c, "", "", "", so_antes=True, silencioso=True, cache=cache)
    if cache is not None:
        cache.clear()      # não acumula memória: a análise já foi feita
    if not p or not p["rank"]:
        return None
    rank = [{"trap": d["trap"], "name": d["name"], "overall": d.get("overall") or 0.0, "pos": d.get("pos") or 9,
             "p_vit": d.get("p_vit"), "perfil": d.get("perfil"), "pts": dict(d.get("pts") or {}), "leit": d.get("leit")}
            for d in p["rank"] if d.get("name") != "vacant"]
    avbs = []
    for it in (p["s1"] or []):
        V, D, n = it[0], it[1], it[2]
        meta = dib.AVB_META.get((V["name"], D["name"])) or ("AVB", n, False, 1, {})
        fl = meta[4] if len(meta) > 4 else {}
        avbs.append({"vt": V["trap"], "vn": V["name"], "dt": D["trap"], "dn": D["name"], "n": n,
                     "tipo": dib.avb_info(V, D)[1], "chance": dib.avb_info(V, D)[2], "p_tempo": dib.avb_info(V, D)[3]})
    return {"id": c["id"], "hora": c.get("hora", ""), "pista": c.get("pista", ""), "num": c.get("num", ""),
            "grade": c.get("grade", ""), "dist": int(p["dist"]), "rank": rank, "avbs": avbs, "real": [],
            "leitura": (p["ctx"].get("leitura") if p.get("ctx") else None)}


def _aco_resultado(c, data_str):
    # 1) Form dos galgos (1 requisição, traz os 6); 2) só se vier incompleto, os endereços de resultado (reserva)
    linhas_ = _resultado_do_form(c["id"], data_str, fresco=True)
    if len(linhas_) < 4:
        try:
            l2, _, _ = buscar_resultado(c["id"], data_str, c.get("tid", ""), c.get("hora", ""))
            if len(l2 or []) > len(linhas_):
                linhas_ = l2
        except Exception:
            pass
    real = [{"pos": l.get("pos"), "trap": l.get("trap"), "nome": l.get("nome"), "sp": l.get("sp"), "tempo": l.get("tempo"),
             "margem": l.get("margem"), "coment": l.get("coment"), "bends": l.get("bends", ""), "split": l.get("split")} for l in (linhas_ or []) if l.get("pos")]
    if real:
        _fechar_confrontos(data_str, linhas_)     # fecha também os confrontos no log de AvBs e do Overall
    return real


def acomp_backfill(dias_min=3, dias_max=12, max_n=1):
    """Completa as posições 4º-6º de corridas antigas. O resultado do site só traz o top 3; as posições dos outros galgos só
    chegam ao Form dos galgos uns 3 dias depois. Volta nessas corridas (1 pedido por corrida, no máx. 4 vezes, 1x por dia),
    troca o resultado pelo completo e fecha os AvBs que ficaram sem desfecho. Devolve {"msg"} ou None se não há nada a fazer."""
    dados = _aco_ler()
    agora = time.time()
    hoje = agora_uk().date()
    feitos = 0
    for data_str in sorted(dados.keys(), reverse=True):
        try:
            idade = (hoje - datetime.strptime(data_str, "%Y-%m-%d").date()).days
        except Exception:
            continue
        if idade < dias_min or idade > dias_max:
            continue
        for rid, e in (dados[data_str] or {}).items():
            if not isinstance(e, dict) or not e.get("real") or not e.get("rank"):
                continue
            if len(e["real"]) >= len(e["rank"]) or e.get("bf_tent", 0) >= 4 or e.get("bf_prox", 0) > agora:
                continue
            e["bf_tent"] = e.get("bf_tent", 0) + 1
            e["bf_prox"] = agora + 20 * 3600
            try:
                novo = _resultado_do_form(rid, data_str, fresco=True) or []
            except Exception:
                novo = []
            antes = len(e["real"])
            if len(novo) > antes:
                antigos = {l.get("trap"): l for l in e["real"]}
                completo = []
                for l in novo:
                    a_ = antigos.get(l.get("trap")) or {}
                    for k_ in ("coment", "bends", "sp", "tempo", "margem", "split"):
                        if not l.get(k_) and a_.get(k_): l[k_] = a_[k_]
                    completo.append({"pos": l.get("pos"), "trap": l.get("trap"), "nome": l.get("nome"), "sp": l.get("sp"), "tempo": l.get("tempo"),
                                     "margem": l.get("margem"), "coment": l.get("coment"), "bends": l.get("bends", ""), "split": l.get("split")})
                e["real"] = completo
                _fechar_confrontos(data_str, novo)
            _aco_gravar(dados)
            feitos += 1
            return {"msg": f"{data_str} {e.get('hora', '')} {e.get('pista', '')}: posições completadas ({antes} -> {len(e['real'])} de {len(e['rank'])})"
                           if len(e["real"]) > antes else
                           f"{data_str} {e.get('hora', '')} {e.get('pista', '')}: o site ainda não publicou as posições 4º-6º (tentativa {e['bf_tent']}/4)"}
    return None


def acomp_passo(corridas, data_str, cache=None):
    """Faz UM passo: analisa uma corrida que já passou da largada + 10 min, ou busca o resultado de uma já analisada.
    Devolve {"msg", "espera" (segundos até o próximo passo; None = tudo concluído)}."""
    dados = _aco_ler()
    est = dados.setdefault(data_str, {})
    agora = time.time()
    ordem = sorted(corridas, key=lambda c: (c.get("hora", ""), c.get("pista", "")))
    devidas = [c for c in ordem if _aco_devida(c, data_str)]
    pend = [c for c in devidas if not (est.get(c["id"]) or {}).get("real")]
    futuras = len(ordem) - len(devidas)
    prontas = [c for c in pend if (est.get(c["id"]) or {}).get("prox", 0) <= agora]
    prontas.sort(key=lambda c: (est.get(c["id"]) or {}).get("tent", 0))      # quem já falhou várias vezes vai para o fim da fila (não trava as outras)
    if not prontas:
        # Complemento: o site so publica remarks/bends da corrida horas depois. Volta (ate 4x, de 3 em 3 h) em corridas ja com resultado,
        # com 3 h ou mais desde a largada, para preencher comentario e curvas reais (leitura de transito/largada).
        for c in ordem:
            e = est.get(c["id"]) or {}
            if not e.get("real"):
                continue
            n_run = len(e.get("rank") or [])
            if any(l.get("coment") or l.get("bends") for l in e["real"]) and len(e["real"]) >= n_run:
                continue          # já tem remarks/curvas e todas as posições
            if e.get("comp_tent", 0) >= 4 or e.get("comp_prox", 0) > agora:
                continue
            try:
                h_, m_ = [int(x) for x in str(c.get("hora", "")).split(":")[:2]]
            except Exception:
                continue
            if data_str >= agora_uk().strftime("%Y-%m-%d") and (h_ * 60 + m_ + 180 > agora_uk().hour * 60 + agora_uk().minute):
                continue
            e["comp_tent"] = e.get("comp_tent", 0) + 1
            e["comp_prox"] = agora + 3 * 3600
            try:
                novo = _aco_resultado(c, data_str)
            except Exception:
                novo = []
            if len(novo or []) > len(e["real"]):          # o site publicou mais posições (4-6): troca, mantendo o que já tinha
                antigos = {l.get("trap"): l for l in e["real"]}
                for l in novo:
                    a_ = antigos.get(l.get("trap")) or {}
                    for k_ in ("coment", "bends", "sp", "tempo", "margem", "split"):
                        if not l.get(k_) and a_.get(k_): l[k_] = a_[k_]
                e["real"] = novo
            por_trap = {l.get("trap"): l for l in novo or []}
            for l in e["real"]:
                n_ = por_trap.get(l.get("trap")) or {}
                if n_.get("coment") and not l.get("coment"): l["coment"] = n_["coment"]
                if n_.get("bends") and not l.get("bends"): l["bends"] = n_["bends"]
            est[c["id"]] = e
            _aco_gravar(dados)
            ok_ = any(l.get("coment") or l.get("bends") for l in e["real"])
            return {"msg": f"{c.get('hora', '')} {c.get('pista', '')}: analisada (remarks " + ("completados" if ok_ else "ainda não publicados") + f"; {len(e['real'])} posições)", "espera": 30}
        if pend:
            return {"msg": f"{len(pend)} corrida(s) esperando o site liberar o resultado ou a nova tentativa.", "espera": 45}
        if futuras:
            return {"msg": f"Tudo em dia. {futuras} corrida(s) ainda vão acontecer; verifico de novo em 1 minuto.", "espera": 60}
        return {"msg": "✅ Todas as corridas do dia foram analisadas e têm resultado.", "espera": None}
    c = prontas[0]
    rot = f"{c.get('hora', '')} {c.get('pista', '')}"
    e = est.get(c["id"]) or {}
    if not e.get("rank"):
        try:
            novo = _aco_analisar(c, data_str, cache)
        except Exception:
            novo = None
        if not novo:
            est[c["id"]] = {"id": c["id"], "hora": c.get("hora", ""), "pista": c.get("pista", ""), "tent": e.get("tent", 0) + 1,
                            "prox": agora + min(14400, 600 * (e.get("tent", 0) + 1) ** 2), "falha": getattr(dib, "ULTIMO_ERRO_EXTRAIR", [""])[0] or "sem dados"}
            _aco_gravar(dados)
            return {"msg": f"Não consegui analisar {rot} ({est[c['id']]['falha']}). O site está limitando (580); espero mais tempo antes de tentar de novo.", "espera": 180, "falha": True}
        e = novo
    real = _aco_resultado(c, data_str)
    e["tent"] = e.get("tent", 0) + 1
    if real:
        e["real"] = real
        e.pop("prox", None)
    else:
        e["prox"] = agora + (300 if e["tent"] < 4 else (1800 if e["tent"] < 8 else 10800))      # resultado ainda não liberado: tenta de novo em 5 min
    est[c["id"]] = e
    _aco_gravar(dados)
    return {"msg": f"{rot}: analisada" + (" e com resultado." if real else "; resultado ainda não liberado (tento de novo em 5 min)."), "espera": 30}


# ---------------------------------------------------------------- thread de fundo: acompanha o dia sozinha, com ou sem tela aberta
def _worker_loop(estado):
    while True:
        espera = 30
        try:
            if estado.get("ligado", True) and time.time() - estado.get("uso", 0) < 60:
                estado["msg"] = "Em pausa enquanto você usa o app (volta sozinho 1 minuto depois do último toque)."
                espera = 15
            elif estado.get("ligado", True) and time.time() < estado.get("ate", 0):
                estado["msg"] = f"Freio ativo: o site recusou várias vezes seguidas; volto às {datetime.fromtimestamp(estado['ate']).strftime('%H:%M')} (hora do servidor)."
                espera = 60
            elif estado.get("ligado", True):
                hoje = agora_uk()
                data_str = hoje.strftime("%Y-%m-%d")
                # hoje primeiro; quando não há nada pronto hoje, recupera ontem e os dias pedidos em "Coletar este dia também"
                datas = [data_str, (hoje - timedelta(days=1)).strftime("%Y-%m-%d")] + sorted(estado.get("extras", []), reverse=True)
                datas = list(dict.fromkeys(datas))
                ps = estado.get("pistas") or []
                espera, r_hoje, fez = 120, None, False
                for d_ in datas:
                    lcs = estado.setdefault("lista_cache", {})
                    lc = lcs.get(d_) or {}
                    if lc.get("corridas") and time.time() - lc.get("ts", 0) < 1800:
                        corridas = lc["corridas"]          # a lista do dia não muda: busca no máximo a cada 30 min (menos pedidos ao site)
                    else:
                        corridas = buscar_lista(d_, "")[0] or []
                        if corridas:
                            lcs[d_] = {"corridas": corridas, "ts": time.time()}
                    corridas = [c for c in corridas if not ps or c["pista"] in ps]
                    if not corridas:
                        if d_ == data_str:
                            estado["msg"] = "Lista de corridas do dia indisponível; tento de novo em 2 minutos."
                        continue
                    r = acomp_passo(corridas, d_, estado["cache"])
                    if d_ == data_str:
                        r_hoje = r
                    if ": analisada" in r["msg"] or r.get("falha"):      # houve trabalho real neste dia: usa este passo
                        estado["msg"] = (f"[{d_}] " if d_ != data_str else "") + r["msg"]
                        estado.setdefault("log", []).append((time.time(), f"[{d_}] " + r["msg"]))
                        del estado["log"][:-20]
                        # ritmo adaptativo: cada recusa do site dobra a espera entre corridas (até 4 min); cada sucesso a reduz aos poucos (mínimo 30 s)
                        estado["ritmo"] = min(240.0, estado.get("ritmo", 40.0) * 2) if r.get("falha") else max(30.0, estado.get("ritmo", 40.0) * 0.92)
                        estado["falhas"] = estado.get("falhas", 0) + 1 if r.get("falha") else 0
                        if estado["falhas"] >= 4:           # o site está recusando: para por 10 min em vez de insistir
                            estado["ate"] = time.time() + 600
                            estado["falhas"] = 0
                        espera = r["espera"] or 120
                        if not r.get("falha"):
                            espera = max(30.0, estado["ritmo"])
                        fez = True
                        break
                if not fez:
                    if r_hoje:
                        estado["msg"] = r_hoje["msg"]
                        espera = r_hoje["espera"] or 120
                estado["ts"] = time.time()
                estado["data"] = data_str
        except Exception as ex:
            estado["msg"] = f"Erro no acompanhamento: {ex}"
            espera = 120
        time.sleep(espera)


@st.cache_resource
def worker_acomp():
    """Cria UMA vez por servidor a thread que analisa cada corrida 10 min depois da largada e guarda a análise + resultado.
    Roda enquanto o app estiver ativo (aberto em qualquer aba/aparelho); o Streamlit Cloud hiberna o app depois de muitas horas sem acesso."""
    estado = {"ligado": False, "pistas": [], "cache": {}, "msg": "Desligado (use ▶️ Retomar no Acompanhamento para ligar).", "ts": 0.0, "data": "", "uso": 0.0, "falhas": 0, "ate": 0.0}
    threading.Thread(target=_worker_loop, args=(estado,), daemon=True, name="acompanhamento").start()
    return estado


def _aco_escolher(rid):
    st.session_state["aco_sel"] = rid
    st.session_state["fechar"] = True


def mostrar_acomp(e):
    from datetime import datetime as _dt
    st.markdown(f"#### {e.get('pista', '')} {e.get('hora', '')} (BR {hora_br(e['hora'], True) if e.get('hora') else ''}) · R{e.get('num') or '?'} · {e.get('grade') or '?'} · {e.get('dist') or '?'}m")
    real = {r["trap"]: r for r in (e.get("real") or []) if r.get("trap")}
    rows = []
    for d in sorted(e.get("rank") or [], key=lambda d: d["pos"]):
        r = real.get(d["trap"])
        rows.append([f"{d['pos']}º", f"{badge(d['trap'])} {d['name']}", f"{d['overall']:.0f}", f"{(d.get('p_vit') or 0):.0f}%",
                     d.get("perfil") or "-", (f"{r['pos']}º" if r else ("fora do top 3" if real else "—")), ((r.get("sp") or "-") if r else "-")])
    tabela_html(["Prev.", "Galgo", "Pts", "Chance", "Perfil", "Real", "SP"], rows)
    if e.get("real"):
        st.markdown("**Resultado do site (top 3)**")
        tabela_html(["Pos", "Galgo", "SP", "Tempo", "Margem"],
                    [[f"{r['pos']}º", f"{badge(r['trap']) if r.get('trap') else ''} {r.get('nome', '')}", r.get("sp") or "-", r.get("tempo") or "-", r.get("margem") or "-"]
                     for r in e["real"]])
    else:
        st.caption("⏳ Resultado ainda não liberado pelo site.")
    if e.get("avbs"):
        st.markdown("**AvBs desta corrida**")
        pos = {t: int(r["pos"]) for t, r in real.items()}
        rows = []
        for a_ in e["avbs"]:
            r_ = dib_rel._res_avb(a_, pos) if real else None
            rows.append([a_["tipo"], f"{badge(a_['vt'])} {a_['vn']}", f"{badge(a_['dt'])} {a_['dn']}", f"{a_['chance']:.0f}%", f"{a_['n']}/{dib.N_CRIT}",
                         ("✅ acertou" if r_ == 1 else "❌ errou" if r_ == 0 else ("—" if real else "⏳"))])
        tabela_html(["Tipo", "Vencedor", "Desafiante", "Chance", "Crit.", "Resultado"], rows)
    else:
        st.caption("Nenhum AvB aprovado nesta corrida.")


def painel_acomp(corridas, data_str):
    st.markdown(f"### 📈 Acompanhamento · {data_str}")
    st.caption("O app trabalha sozinho em segundo plano: 10 min depois da largada de cada corrida ele analisa (só com corridas anteriores) e busca o resultado, "
               "uma por vez, mesmo com esta tela fechada, enquanto o app estiver ativo. Escolha as pistas no menu para acompanhar menos corridas.")
    dados = _aco_ler()
    est = dados.get(data_str, {})
    ids = {c["id"] for c in corridas}
    ana = [e for k, e in est.items() if e.get("rank") and (not ids or k in ids)]
    com = [e for e in ana if e.get("real")]
    c1, c2, c3 = st.columns(3)
    c1.metric("Corridas", len(corridas))
    c2.metric("Analisadas", len(ana))
    c3.metric("Com resultado", len(com))
    w = worker_acomp()
    cA, cB = st.columns([3, 2])
    ts = w.get("ts") or 0
    cA.caption(("🟢 Em segundo plano" if w.get("ligado", True) else "⏸️ Pausado") + (f" · última verificação há {int(time.time() - ts)} s" if ts else "") + f"\n\n{w.get('msg', '')}")
    if cB.button("⏸️ Pausar" if w.get("ligado", True) else "▶️ Retomar", key="aco_pausa"):
        w["ligado"] = not w.get("ligado", True)
        st.rerun()
    if data_str != agora_uk().strftime("%Y-%m-%d"):
        if data_str in w.get("extras", []):
            st.info(f"📥 {data_str} está na fila de recuperação: o app analisa e busca o resultado dessas corridas (uma a cada ~30 s) quando não há nada para fazer hoje.")
        elif st.button(f"📥 Coletar este dia também ({data_str})", key="aco_extra"):
            w.setdefault("extras", []).append(data_str)
            st.rerun()
    auto = st.checkbox("Atualizar esta tela a cada 30 s", value=True, key="aco_auto")
    with st.expander("🔧 Diagnóstico do acompanhamento (copie e cole no chat se travar)"):
        _hh = lambda t: datetime.fromtimestamp(t).strftime("%H:%M:%S")
        vivo = any(t.name == "acompanhamento" and t.is_alive() for t in threading.enumerate())
        st.write(f"Thread de fundo viva: {'sim' if vivo else 'NÃO'} · ligado: {w.get('ligado', True)} · falhas seguidas: {w.get('falhas', 0)} · "
                 + (f"freio até {_hh(w['ate'])}" if time.time() < w.get("ate", 0) else "sem freio"))
        if st.button("🔓 Liberar freio e tentar agora", key="aco_libera"):
            w["ate"] = 0.0; w["falhas"] = 0
            _d = _aco_ler()
            for _e in _d.get(data_str, {}).values():
                _e.pop("prox", None)
            _aco_gravar(_d)
            st.rerun()
        linhas_d = ["Últimos passos:"] + [f"{_hh(t)} {m}" for t, m in (w.get("log") or [])[-10:]]
        linhas_d += ["", "Últimas respostas do site (fundo):"] + [f"{_hh(t)} {u} → {c_}" for t, u, c_ in dib.HTTP_LOG[-12:]]
        linhas_d += ["", "Corridas:"]
        for k_, e_ in sorted(est.items(), key=lambda kv: (kv[1].get("hora", ""), kv[1].get("pista", ""))):
            linhas_d.append(f"{e_.get('hora', '')} {e_.get('pista', '')}: " + ("analisada" if e_.get("rank") else "NÃO analisada")
                            + (" · com resultado" if e_.get("real") else "") + f" · tentativas {e_.get('tent', 0)}"
                            + (f" · falha: {e_['falha']}" if e_.get("falha") else "")
                            + (f" · próxima tentativa em {max(0, int((e_['prox'] - time.time()) / 60))} min" if e_.get("prox") else ""))
        st.text_area("Diagnóstico:", "\n".join(linhas_d), height=260)

    if st.button("📑 Gerar relatório", help="Monta o relatório com as corridas já finalizadas e com resultado."):
        entradas = sorted(com, key=lambda e: (e.get("hora", ""), e.get("pista", "")))
        if not entradas:
            st.session_state["aco_rel"] = (data_str, "")
        else:
            st.session_state["aco_rel"] = (data_str, dib_rel.gerar(entradas, data_str, getattr(dib, "CFG", {}).get("VERSAO", "")))
    rel = st.session_state.get("aco_rel")
    if rel and rel[0] == data_str:
        if not rel[1]:
            st.warning("Ainda não há corridas finalizadas com resultado para gerar o relatório.")
        else:
            st.success(f"Relatório com {len(com)} corrida(s) finalizada(s) com resultado.")
            st.download_button("⬇️ Baixar relatório (.md)", rel[1].encode("utf-8"), file_name=f"relatorio_{data_str}.md", mime="text/markdown", key="dl_aco_rel")
            with st.expander("Ver relatório"):
                st.text_area("Copie e cole no chat se preferir:", rel[1], height=300)

    with st.expander("💾 Backup dos dados (o disco do app é apagado quando ele reinicia)"):
        st.download_button("⬇️ Baixar acompanhamento.json", json.dumps(dados, ensure_ascii=False, default=str).encode("utf-8"),
                           file_name="acompanhamento.json", mime="application/json", key="dl_aco_json")
        up = st.file_uploader("Restaurar backup (.json)", type="json", key="aco_up")
        if up is not None and st.session_state.get("aco_up_feito") != (up.name, up.size):
            try:
                _aco_gravar(_aco_mesclar(_aco_ler(), json.loads(up.getvalue().decode("utf-8"))))
                st.session_state["aco_up_feito"] = (up.name, up.size)
                st.success("Backup restaurado.")
                st.rerun()
            except Exception as ex:
                st.error(f"Não consegui ler o backup: {ex}")

    sel = st.session_state.get("aco_sel")
    if sel and sel in est and est[sel].get("rank"):
        st.markdown("---")
        mostrar_acomp(est[sel])
    if st.session_state.pop("fechar", False):
        fechar_sidebar()

    if auto:
        time.sleep(30)          # só atualiza a tela; quem trabalha é a thread de fundo
        st.rerun()


def _fechar_confrontos(data_str, linhas):
    """Usa a ordem de chegada lida do site para fechar, no log de AvBs, os confrontos dessa corrida."""
    if not linhas:
        return 0
    n = 0
    if hasattr(dib, "resolver_por_resultado"):
        try:
            n = int(dib.resolver_por_resultado(data_str, linhas) or 0)
        except Exception:
            n = 0
    if hasattr(dib, "resolver_overall_por_resultado"):  # posicao real e margem para calibrar o Overall
        try:
            dib.resolver_overall_por_resultado(data_str, linhas)
        except Exception:
            pass
    return n


def hora_br(hhmm, h24=False):
    h, m = [int(x) for x in hhmm.split(":")]
    t = datetime(2000, 1, 1, h, m) - timedelta(hours=3)
    if h24:
        return f"{t.hour:02d}:{t.minute:02d}"
    return f"{t.hour % 12 or 12}:{t.minute:02d}"


def agora_uk():
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/London"))
    except Exception:
        return datetime.utcnow()


def escolher(c, data_str, modo):
    st.session_state["sel"] = dict(c, data=data_str, modo=modo)
    st.session_state["fechar"] = True
    st.session_state.pop("vista_res", None)
    st.session_state.pop("vista_ana", None)


def fechar_sidebar():
    """Recolhe o menu lateral no celular. O HTML leva um carimbo de tempo: sem ele o Streamlit reaproveita o iframe
    idêntico da vez anterior e o script não roda de novo (por isso só funcionava na primeira corrida)."""
    components.html(
        """<script>
        (function () {
          var win, d;
          try { win = window.parent; d = win.document; } catch (e) { return; }
          function fechar() {
            try {
              if (win.innerWidth >= 900) return true;
              var sb = d.querySelector('section[data-testid="stSidebar"]') || d.querySelector('[data-testid="stSidebar"]');
              if (!sb) return false;
              if (sb.getAttribute('aria-expanded') === 'false') return true;      // já recolhido
              var b = d.querySelector('[data-testid="stSidebarCollapseButton"] button')
                   || d.querySelector('[data-testid="stSidebarCollapseButton"]')
                   || sb.querySelector('button[data-testid="stBaseButton-headerNoPadding"]')
                   || sb.querySelector('button[kind="headerNoPadding"]');
              if (b) { b.click(); return false; }
            } catch (e) {}
            return false;
          }
          [0, 120, 350, 800, 1500].forEach(function (ms) { setTimeout(fechar, ms); });
        })();
        </script><!-- """ + str(time.time()) + " -->", height=0)


URL_REPLAYS = "https://greyhounds.attheraces.com/"


def abrir_sidebar():
    """Abre o menu lateral (botão da barra do topo). Mesmo cuidado do fechar_sidebar: carimbo de tempo para o script rodar sempre."""
    components.html(
        """<script>
        (function () {
          var win, d;
          try { win = window.parent; d = win.document; } catch (e) { return; }
          function abrir() {
            try {
              var sb = d.querySelector('section[data-testid="stSidebar"]') || d.querySelector('[data-testid="stSidebar"]');
              if (sb && sb.getAttribute('aria-expanded') === 'true') return true;
              var b = d.querySelector('[data-testid="stExpandSidebarButton"]')
                   || d.querySelector('[data-testid="stSidebarCollapsedControl"] button')
                   || d.querySelector('[data-testid="stSidebarCollapsedControl"]')
                   || d.querySelector('[data-testid="collapsedControl"] button')
                   || d.querySelector('[data-testid="collapsedControl"]');
              if (b) { b.click(); return true; }
            } catch (e) {}
            return false;
          }
          [0, 120, 350, 800, 1500].forEach(function (ms) { setTimeout(abrir, ms); });
        })();
        </script><!-- """ + str(time.time()) + " -->", height=0)


def barra_topo():
    """Faixa compacta no lugar do logo quando já há corrida escolhida (ou no Filtro): botão que abre o menu de corridas/filtro."""
    if st.button("☰  Corridas / Filtro", key="btn_abrir_menu", use_container_width=True):
        st.session_state["abrir_menu"] = True
        st.rerun()
    if st.session_state.pop("abrir_menu", False):
        abrir_sidebar()


def tabela_html(headers, rows):
    st.markdown(dib.tbl(headers, rows), unsafe_allow_html=True)


def _link(url, rotulo):
    try:
        st.link_button(rotulo, url)
    except Exception:
        st.markdown(f"[{rotulo}]({url})")


# ---------------------------------------------------------------- replay
_RE_VIDEO = re.compile(r"""https?:\\?/\\?/[^\s"'\\]+?\.(?:m3u8|mp4)[^\s"'\\]*|https?:\\?/\\?/(?:www\.)?(?:youtube\.com|youtu\.be|player\.vimeo\.com)[^\s"'\\]+""")


def _url_video_no_json(js):
    """Procura o endereço do vídeo no JSON do /video/blocks.sd. O site guarda em ['video-urls']['hlsUrl'] (HLS .m3u8)."""
    achado = []

    def walk(o):
        if achado:
            return
        if isinstance(o, dict):
            for k, v in o.items():
                if str(k).lower() in ("hlsurl", "hls_url", "hls", "videourl", "video_url", "mp4url", "url", "videofilename", "video_file_name", "videofile") \
                        and isinstance(v, str) and v.startswith(("http", "//")):
                    achado.append("https:" + v if v.startswith("//") else v)
                    return
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)

    def walk_rp(o):
        """O Racing Post entrega o endereço do replay (ATR) em races[].raceReplayFileName, codificado (https%3A%2F%2F...m3u8)."""
        if achado:
            return
        if isinstance(o, dict):
            v = o.get("raceReplayFileName")
            if isinstance(v, str):
                dec = urllib.parse.unquote(v)
                if dec.startswith("http") and (".m3u8" in dec or ".mp4" in dec):
                    achado.append(dec)
                    return
            for x in o.values(): walk_rp(x)
        elif isinstance(o, list):
            for x in o: walk_rp(x)

    walk_rp(js)
    if achado:
        return achado[0]
    walk(js)
    if achado:
        return achado[0]
    txt = json.dumps(js, ensure_ascii=False) if js not in (None, [], {}) else ""
    m = _RE_VIDEO.search(txt.replace("\\/", "/")) if txt else None
    return m.group(0) if m else ""


def _achar_video_no_json(js, race_id):
    """Para o diagnóstico: campos de vídeo/replay da corrida e qualquer texto com m3u8/fastly/token (com o caminho dentro do JSON)."""
    achados, ok = [], False
    def anda(o, caminho):
        nonlocal ok
        if isinstance(o, dict):
            if str(o.get("raceId", "")) == race_id and ("videoid" in o or "clipId" in o):
                ok = True
                achados.append(f"RACE {caminho}: " + json.dumps({k: v for k, v in o.items() if re.search(r"vid|clip|replay|file|url|atr|tv|provider|sec", k, re.I)}, ensure_ascii=False))
            for k, v in o.items():
                anda(v, f"{caminho}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o[:300]):
                anda(v, f"{caminho}[{i}]")
        elif isinstance(o, str) and re.search(r"m3u8|fastly|token=|vod-sms", o, re.I):
            achados.append(f"TEXTO {caminho}: {o[:400]}")
    anda(js, "")
    return " || ".join(achados[:6])[:3000]


@st.cache_data(ttl=300, show_spinner=False)
def buscar_replay(clip, race_id, data_str, track_id="", r_time=""):
    """Procura o endereço do vídeo (HLS .m3u8 com token) do replay da corrida. Retorna (url_do_video, testes).
    1) O código do replay (clipId/videoid) vem na lista de resultados do encontro (/results/blocks.sd ... blocks=header,list),
       onde cada corrida traz raceReplayATR=true e clipId. 2) Com o código, pede o vídeo em /video/blocks.sd com video_id + atr=true
       (os mesmos parâmetros do link #result-video do site)."""
    testes = []
    vals = {"race_id": race_id, "video_id": clip, "r_date": data_str, "track_id": track_id,
            "r_time": (r_time or "").replace(":", "%3A"), "atr": "true"}
    t0 = time.time()

    def tenta(u):
        status, js, resposta = _testar_url(u)
        url = _url_video_no_json(js) if js is not None else ""
        amostra = json.dumps(js, ensure_ascii=False)[:1500] if js not in (None, [], {}) else resposta
        testes.append({"Status": status, "Amostra": amostra, "Endereço": u.replace(BASE, "")})
        if js is not None:
            try:
                ach = _achar_video_no_json(js, str(race_id))
                if ach:
                    testes.append({"Status": "-", "Amostra": ach, "Endereço": "(campos de vídeo desta corrida e textos com m3u8/fastly/token)"})
            except Exception:
                pass
        return url, js

    # 1) código do replay na lista de resultados do encontro
    if track_id:
        for u in (f"{BASE}/results/blocks.sd?track_id={track_id}&r_date={data_str}&r_time={vals['r_time']}&blocks=header%2Clist",
                  f"{BASE}/results/blocks.sd?race_id={race_id}&track_id={track_id}&r_date={data_str}&r_time={vals['r_time']}&blocks=header"):
            url, js = tenta(u)
            if url:
                return url, testes
            if not clip and js is not None:
                clip = _clip_do_json(js, race_id) or _clip_do_json(js, str(race_id))
                if clip:
                    vals["video_id"] = clip
                    testes.append({"Status": "-", "Amostra": f"clip encontrado: {clip}", "Endereço": "(código do replay)"})
                    break
    # 1b) bloco "player-data" da página #result-video (arquivo do vídeo)
    if clip and track_id:
        for ps in (("race_id", "track_id", "r_date", "video_id", "atr"), ("video_id", "r_date", "atr")):
            for bl in ("header%2Cplayer-data", "player-data", "header%2Cplayer-data%2Clist"):
                if time.time() - t0 > 30:
                    return "", testes
                u = f"{BASE}/results/blocks.sd?" + "&".join(f"{k}={vals[k]}" for k in ps) + f"&blocks={bl}"
                url, _js = tenta(u)
                if url:
                    return url, testes
    # 2) endereço do vídeo com o código
    if clip:
        conj = [("race_id", "video_id", "r_date", "atr"), ("video_id", "atr"), ("race_id", "video_id", "r_date", "track_id", "r_time", "atr")]
        for ps in conj:
            if any(k in ("track_id", "r_time") for k in ps) and not track_id:
                continue
            for bl in ("video-urls%2Ccontent", "video-urls"):
                if time.time() - t0 > 30:
                    return "", testes
                u = f"{BASE}/video/blocks.sd?" + "&".join(f"{k}={vals[k]}" for k in ps) + f"&blocks={bl}"
                url, _js = tenta(u)
                if url:
                    return url, testes
    return "", testes


def descobrir_replay(clip, race_id, data_str, track_id="", r_time="", blocos_video=()):
    url, testes = buscar_replay(clip, race_id, data_str, track_id, r_time)
    return testes, url


def _player_hls(url, altura=200):
    """Toca o vídeo HLS (.m3u8) com hls.js (com recuperação de erros); mostra uma linha de estado embaixo para diagnóstico."""
    html = f"""<style>html,body{{margin:0;padding:0;background:transparent}}</style>
<div style="position:relative"><video id="v" controls playsinline preload="auto" style="display:block;width:100%;max-height:{altura}px;background:#000;border-radius:8px"></video>
<p id="msg" style="display:none;position:absolute;left:6px;right:6px;bottom:44px;margin:0;padding:4px 6px;font:11px monospace;color:#fff;background:rgba(176,0,32,.85);border-radius:4px;word-break:break-all"></p></div>
<script src="https://cdn.jsdelivr.net/npm/hls.js@1.5.8/dist/hls.min.js"></script>
<script>
var url = {json.dumps(url)}; var v = document.getElementById('v'); var msg = document.getElementById('msg'); var _l = [];
function log(t) {{ _l.push(t); if (_l.length > 3) _l.shift(); if (/FATAL|erro|Este navegador/.test(t)) {{ msg.style.display = 'block'; msg.textContent = _l.join(' | '); }} }}
v.addEventListener('error', function() {{ log('video erro ' + (v.error ? v.error.code + ':' + (v.error.message || '') : '')); }});
v.addEventListener('stalled', function() {{ log('stalled ' + v.currentTime.toFixed(1)); }});
v.addEventListener('ended', function() {{ log('fim'); }});
if (window.Hls && Hls.isSupported()) {{
  var h = new Hls({{maxBufferLength: 120, maxMaxBufferLength: 180, maxBufferSize: 300*1000*1000, maxBufferHole: 1.0,
                   nudgeOffset: 0.2, nudgeMaxRetry: 10, backBufferLength: 90, enableWorker: false}});
  h.loadSource(url); h.attachMedia(v);
  h.on(Hls.Events.MANIFEST_PARSED, function(e, d) {{ log('hls.js: ' + d.levels.length + ' nivel(is)'); }});
  h.on(Hls.Events.LEVEL_LOADED, function(e, d) {{ log('segmentos ' + d.details.fragments.length + ', ' + d.details.totalduration.toFixed(1) + 's'); }});
  h.on(Hls.Events.ERROR, function(ev, d) {{
    log((d.fatal ? 'FATAL ' : '') + d.type + '/' + d.details + (d.response && d.response.code ? ' HTTP ' + d.response.code : ''));
    if (d.fatal) {{
      if (d.type === Hls.ErrorTypes.MEDIA_ERROR) {{ h.recoverMediaError(); }}
      else if (d.type === Hls.ErrorTypes.NETWORK_ERROR) {{ h.startLoad(); }}
    }}
  }});
}} else if (v.canPlayType('application/vnd.apple.mpegurl')) {{ v.src = url; log('player nativo'); }}
else {{ log('Este navegador não toca este vídeo aqui.'); }}
</script>"""
    components.html(html, height=altura + 4)


@st.cache_data(ttl=3600, show_spinner=False)
def _js_video_ctx():
    """Lê o JavaScript do site e devolve os trechos que falam do vídeo/replay (para descobrir de onde vem o endereço do vídeo)."""
    html = _baixar(BASE + "/")
    scripts = []
    for u in re.findall(r"""<script[^>]+src=["']([^"']+)["']""", html):
        u = "https:" + u if u.startswith("//") else (BASE + u if u.startswith("/") else (u if u.startswith("http") else BASE + "/" + u))
        if "racingpost" in u and u not in scripts:
            scripts.append(u)
    textos = {u: _baixar(u) for u in scripts[:8]}
    tudo = "\n".join(t for u, t in textos.items() if "MediaElement.js" not in t[:3000] and "jQuery" not in t[:3000])
    pads = [r"raceReplayFileName|raceReplayVideoUrl|raceReplayATR", r"result-video/|result-video\?|#result-video", r"videoFileName=|video_file_name|videoFile",
            r"archive-player|player-data|playerData", r"fastly|token=|etime|vod-sms", r"\bATR Replay|replayUrl|replay_url|replayLink"]
    return {"scripts": [u.replace(BASE, "") for u in scripts], "chars": len(tudo),
            "ctx": [(p, _contextos(tudo, p, 260, 6)) for p in pads]}


def mostrar_replay(c):
    """Botão "Watch Replay" (como no Racing Post) acima do resultado. O endereço do vídeo só é procurado quando o botão é tocado
    (poupa pedidos ao site); o vídeo toca dentro do app."""
    clip = str(c.get("clip") or "").strip()
    chave = f"rep_{c['id']}"
    if st.button("▶  Watch Replay", key="btn_" + chave, use_container_width=True):
        st.session_state[chave] = True
    if not st.session_state.get(chave):
        return
    with st.spinner("Carregando o replay..."):
        try:
            url_ok, testes = buscar_replay(clip, str(c["id"]), c["data"], c.get("tid", ""), c.get("hora", ""))
        except Exception:
            url_ok, testes = "", []
    if url_ok:
        if ".m3u8" in url_ok:
            _player_hls(url_ok)
        else:
            try:
                st.video(url_ok)
            except Exception:
                st.write("Não consegui incorporar o vídeo aqui.")
    else:
        st.warning("Não consegui carregar o replay desta corrida: o site não entregou o endereço do vídeo ao app. "
                   "Abra o diagnóstico abaixo, toque em copiar e cole no chat que eu ajusto a busca.")
        with st.expander("🔎 Diagnóstico do replay (copie e cole no chat)", expanded=True):
            linhas = [f"REPLAY clip={clip or '-'} race_id={c['id']} track_id={c.get('tid', '')} data={c['data']} hora={c.get('hora', '')}"]
            linhas += [f"{t['Status']} | {t['Endereço']} | {(t['Amostra'] or '(vazio)')[:3000] if ('campos de vídeo' in t['Endereço'] or 'player-data' in t['Endereço']) else (t['Amostra'] or '(vazio)')[:350]}" for t in (testes or [])[:30]]
            try:
                jv = _js_video_ctx()
                linhas.append(f"JS DO SITE: {len(jv['scripts'])} arquivos, {jv['chars']} caracteres: " + ", ".join(jv["scripts"]))
                for p_, ctxs in jv["ctx"]:
                    linhas.append(f"JS CONTEXTO [{p_}] ({len(ctxs)}):")
                    linhas += ctxs
            except Exception as e_:
                linhas.append(f"JS DO SITE: erro {type(e_).__name__}")
            botao_copiar("\n".join(linhas))


# ---------------------------------------------------------------- descobrir enderecos
_RE_SD = re.compile(r"""["']((?:/?[\w\-]+/)*[\w\-]*\.sd)(?:\?[^"']*)?["']""")
_RE_BLOCKS = re.compile(r"""blocks\s*[:=]\s*["']([\w,%\-]+)["']""")


def _baixar(url, tam=3_000_000):
    r = http().get(url, timeout=15)
    if r is not None and r.status_code == 200:
        return r.text[:tam]
    return ""


def _contextos(texto, padrao, n=70, limite=20):
    vistos, res = set(), []
    for m in re.finditer(padrao, texto, flags=re.I):
        ini, fim = max(0, m.start() - n), min(len(texto), m.end() + n)
        trecho = texto[ini:fim].replace("\n", " ")
        chave = trecho[n - 10:n + 20]
        if chave not in vistos:
            vistos.add(chave)
            res.append(trecho)
        if len(res) >= limite:
            break
    return res


def _extrair_blocos_ctrl(txt):
    """Procura nomes de blocos declarados no arquivo de controladores (ex.: 'results-dog-header', 'card-pager')."""
    achados = []

    def add(enc):
        if enc not in achados and len(enc) < 120:
            achados.append(enc)

    for m in re.finditer(r"blocks[^;\n]{0,200}", txt, flags=re.I):
        for s_ in re.findall(r"""['"]([a-z][\w\-]*(?:\s*,\s*[a-z][\w\-]*)*)['"]""", m.group(0), flags=re.I):
            s_ = re.sub(r"\s+", "", s_)
            if any(x in s_.lower() for x in ("result", "card", "header", "list", "dog", "race")):
                add(s_.replace(",", "%2C"))
    # nomes de blocos citados em qualquer lugar (ex.: 'results-dog-header', 'result-meeting-header')
    for nome in re.findall(r"""['"]((?:results?|race|video|clip|replay)[\w\-]{2,40})['"]""", txt, flags=re.I):
        add(nome)
    return achados[:40]


@st.cache_data(ttl=3600, show_spinner=False)
def varrer_site():
    html = _baixar(BASE + "/")
    scripts = []
    for u in re.findall(r"""<script[^>]+src=["']([^"']+)["']""", html):
        u = "https:" + u if u.startswith("//") else (BASE + u if u.startswith("/") else
                                                      (u if u.startswith("http") else BASE + "/" + u))
        if "racingpost" in u and u not in scripts:
            scripts.append(u)
    scripts = scripts[:8]
    textos = {u: _baixar(u) for u in scripts}
    tudo = "\n".join(textos.values())
    ctrl = "\n".join(t for u, t in textos.items() if "controllers" in u)
    return {
        "html": len(html), "scripts": [u.replace(BASE, "") for u in scripts], "chars": len(tudo),
        "caminhos": sorted({m.group(1) for m in _RE_SD.finditer(tudo)})[:120],
        "blocos": sorted({m.group(1) for m in _RE_BLOCKS.finditer(tudo)})[:120],
        "rotas": _contextos(ctrl, r"result-meeting|results-dog|results/blocks|card-meeting-result", 140, 20),
        "ctrl_blocks": _contextos(ctrl, r"blocks", 90, 40),
        "blocos_ctrl": _extrair_blocos_ctrl(ctrl),
        "result": _contextos(ctrl, r"result", 70, 15),
        "cfg_blocos": sorted({m.group(1) for m in re.finditer(r"""['"]([a-z]+(?:[-_][a-z0-9]+)+)['"]\s*:\s*\{""", tudo)})[:200],
        "res_ctx": _contextos(tudo, r"result-meeting-result|results-dog|resultMeeting|results-meeting|result-race|resultsDog", 320, 14),
        "cfg_res": [m.group(1) for m in re.finditer(r"""(?=(["'](?:results-dog|results-dog-header|results-meeting-pager)["']\s*:\s*\{.{0,1100}))""", tudo, flags=re.S)][:3],
        "req_ctx": _contextos(tudo, r"blocks\.sd|/blocks|\.sd['\"]|dataType|type\s*:\s*['\"](?:POST|GET)", 260, 14),
        "replay": _contextos("\n".join(t for t in textos.values() if "MediaElement.js" not in t[:3000] and "jQuery" not in t[:3000]),
                             r"clip_?id|clip-id|replay|video[_-]?url|\.mp4|m3u8|rtmp", 110, 25),
    }


def painel_descobrir(c, sufixo=""):
    race_id, data_str = c["id"], c["data"]
    track_id, r_time = c.get("tid", ""), c.get("hora", "")
    st.markdown("---")
    st.markdown("#### 🧪 Procurando o endereço do resultado")
    st.caption(f"Corrida {race_id} · {data_str} · track_id={track_id or '(não veio na lista)'} · r_time={r_time or '-'}")
    if not st.button("🔎 Procurar o endereço agora (leva ~1 minuto)", key=f"desc_{race_id}{sufixo}"):
        st.caption("Toque no botão para testar os endereços possíveis. O que funcionar fica salvo e o app passa a usar sozinho.")
        return
    with st.spinner("Lendo o código do site..."):
        v = varrer_site()
    with st.spinner("Testando endereços (até ~2 minutos)..."):
        testes, padrao, linhas = varredura_resultado(race_id, data_str, track_id, r_time, completo=True,
                                                     extras=tuple(v["blocos_ctrl"]))
    completo_ok = bool(padrao) and len(linhas) >= 4 and any(l.get("tempo") or l.get("sp") for l in linhas)
    if completo_ok:
        _gravar_padrao(padrao)
        buscar_resultado.clear()
        st.success("Achei o resultado completo! O endereço foi salvo e o app já vai usá-lo. Reabra o resultado desta corrida.")
        st.code(json.dumps(padrao))
    elif padrao:
        st.warning(f"Só achei o top {len(linhas)} (lista do encontro), sem SP/tempo/margem. Toque em copiar e cole o relatório no chat que eu ajusto.")
    else:
        st.warning("Ainda não achei. Toque em copiar e cole o relatório no chat que eu ajusto.")
    nao_vazios = [t for t in testes if t["Status"] == 200 and t["Amostra"]]
    linhas_rel = [f"Corrida {race_id} {data_str} track_id={track_id} r_time={r_time}",
                  f"Pagina inicial: {v['html']} caracteres | JavaScript: {len(v['scripts'])} arquivos",
                  "ENDERECOS .sd: " + ", ".join(v["caminhos"]),
                  "BLOCOS (extraidos do controllers): " + ", ".join(v["blocos_ctrl"]),
                  "SCRIPTS: " + ", ".join(v["scripts"]),
                  "BLOCOS CONFIGURADOS: " + ", ".join(v["cfg_blocos"]),
                  "COMO O SITE FAZ A REQUISICAO:", *v["req_ctx"],
                  "CONFIG DOS BLOCOS DE RESULTADO:", *[t.replace("\n", " ") for t in v["cfg_res"][:4]],
                  "CTRL BLOCKS:", *v["ctrl_blocks"], "CTRL ROTAS:", *v["rotas"], "CTRL RESULT:", *v["result"],
                  f"RESPOSTAS NAO VAZIAS ({len(nao_vazios)}):",
                  *[f"{t['Status']} | {t['Chaves']} | {t['Amostra']} | {t['Endereço']}" for t in nao_vazios[:15]],
                  f"TESTES ({len(testes)}):",
                  *[f"{t['Status']} | galgos={t['Galgos']} | {t['Chaves']} | {t['Endereço']}" for t in testes[:60]]]
    clip = str(c.get("clip") or "").strip()
    if clip:
        with st.spinner("Procurando o endereço do replay..."):
            t_rep, url_rep = descobrir_replay(clip, race_id, data_str, track_id, r_time,
                                              tuple(b for b in v["blocos_ctrl"] if re.match(r"(video|clip|replay)", b, flags=re.I)))
        if url_rep:
            st.session_state["replay_url_" + str(race_id)] = url_rep
            st.success(f"Achei um link de vídeo: {url_rep}")
        # testes ANTES do contexto do JS (que é longo), para o relatório não cortar o que importa
        linhas_rel.insert(1, "VERSAO replay-v3 (video-urls,content)")
        linhas_rel.insert(2, f"REPLAY clip={clip} url_achada={url_rep or '-'}")
        linhas_rel.insert(3, "REPLAY TESTES (todos):")
        ordem = sorted(t_rep[:24], key=lambda t: 0 if t["Amostra"] else 1)   # respostas com conteúdo primeiro (completas)
        for k_, t in enumerate(ordem):
            linhas_rel.insert(4 + k_, f"{t['Status']} | {t['Endereço']} | {t['Amostra'] if t['Amostra'] else '(vazio)'}")
        linhas_rel += ["REPLAY (contexto no JS):", *v["replay"][:8]]
    relatorio = "\n".join(linhas_rel)
    botao_copiar(relatorio)
    st.text_area("Relatório (se o botão não copiar, selecione e copie daqui):", relatorio, height=220)
    if testes:
        st.dataframe(pd.DataFrame(testes), use_container_width=True, hide_index=True)


# ---------------------------------------------------------------- grafico estilo "Predictor"
BAR_STYLE = {
    1: ("background:#c62828;", "invert"),
    2: ("background:#1d4ed8;", "invert"),
    3: ("background:#eeeeee;", "dark"),
    4: ("background:#151515;", "invert"),
    5: ("background:#f26b21;", "invert"),
    6: ("background:repeating-linear-gradient(180deg,#111 0 3px,#fff 3px 6px);", "stripe"),
}


def greyhound_svg(trap):
    cor = "#111" if trap == 3 else "#fff"
    if trap == 6:
        sh = "filter:drop-shadow(0 0 .6px #000) drop-shadow(0 0 .6px #000) drop-shadow(0 0 .6px #000);"
    elif trap == 3:
        sh = ""
    else:
        sh = "filter:drop-shadow(0 0 .7px rgba(0,0,0,.8));"
    return (
        f"<svg viewBox='0 0 104 42' width='28' height='11' xmlns='http://www.w3.org/2000/svg' "
        f"style='display:block;{sh}'>"
        f"<g fill='{cor}' stroke='{cor}' stroke-linecap='round' stroke-linejoin='round'>"
        "<path stroke-width='0.4' d='M24 13 C32 9.6 44 8.8 54 8.6 C62 8.4 68 7.2 74 6 C78 5 81 4.2 84 3.8 "
        "C87 3.4 89 4 91 5 L99 9 C100.4 9.8 100.4 11 99 11.6 L94 12.4 C91 12.6 89.4 11.4 87 11.2 "
        "C83 11.6 80 13 78.4 15.6 C77.4 19.2 75 22.6 70 22.6 C65 22.6 60 20 55 18.4 C50 16.8 44 15.8 38 16 "
        "C32 16 27 16.6 24 14.8 Z'/>"
        "<path stroke-width='0.3' d='M85.4 3.8 L86.4 0.6 L88.8 3.4 Z'/>"
        "<path fill='none' stroke-width='2.6' d='M77 15.4 L88 18'/>"
        "<path fill='none' stroke-width='1.6' d='M88 18 L98 18.6'/>"
        "<path fill='none' stroke-width='2.4' d='M76 17 L85 21.6'/>"
        "<path fill='none' stroke-width='1.6' d='M85 21.6 L94 22.4'/>"
        "<path fill='none' stroke-width='5' d='M29 13.6 L19 19.4'/>"
        "<path fill='none' stroke-width='2.4' d='M19 19.4 L10 24.6'/>"
        "<path fill='none' stroke-width='1.7' d='M10 24.6 L4 26.4'/>"
        "<path fill='none' stroke-width='3.8' d='M30 15.6 L23 24'/>"
        "<path fill='none' stroke-width='2.2' d='M23 24 L15 30.4'/>"
        "<path fill='none' stroke-width='1.7' d='M15 30.4 L8.4 32.6'/>"
        "<path fill='none' stroke-width='1.2' d='M24 12.6 C18 14.2 12 15 5 13.4'/>"
        "</g></svg>"
    )


def badge_p(t):
    return (badge(t).replace("min-width:24px;height:24px;line-height:24px", "min-width:16px;height:16px;line-height:16px")
            .replace("font-size:16px", "font-size:13px"))


def grafico_predictor(ds):
    """Barras = probabilidade de vitoria (simulacao sobre o tempo projetado), nao o Overall."""
    com = [d for d in ds if not d.get("nd") and d.get("p_vit") is not None]
    if not com:
        return ""
    mx = max(d["p_vit"] for d in com)
    linhas = []
    for d in sorted(ds, key=lambda x: x["trap"]):
        t = d["trap"]
        estilo, _ = BAR_STYLE.get(t, ("background:#888;", "invert"))
        pct = ""
        if d.get("nd") or d.get("p_vit") is None:
            fill = ""
        else:
            w = 100.0 if mx <= 0 else max(11.0, min(100.0, d["p_vit"] / mx * 100.0))
            tip = f"{d['name']} · {d['p_vit']:.1f}% de vencer"
            fill = (f"<div title=\"{tip}\" style='position:relative;width:{w:.1f}%;height:100%;"
                    f"border-radius:8px;box-shadow:inset 0 0 0 1px rgba(128,128,128,.35);{estilo}'>"
                    f"<span style='position:absolute;right:4px;top:50%;transform:translateY(-50%);"
                    f"line-height:0;'>{greyhound_svg(t)}</span></div>")
            pct = (f"<span style='color:var(--dib-tx,#14181F);font-size:14px;font-weight:800;min-width:36px;text-align:right'>"
                   f"{d['p_vit']:.0f}%</span>")
        linhas.append(f"<div style='display:flex;align-items:center;gap:6px;margin:4px 0'>{badge_p(t)}"
                      f"<div style='flex:1;height:15px;background:var(--dib-track,#E8ECF2);border-radius:8px;overflow:hidden'>"
                      f"{fill}</div>{pct}</div>")
    return ("<div style='background:var(--dib-card,#fff);border:1px solid var(--dib-bd,#E3E8EF);box-shadow:var(--dib-sh,none);"
            "border-radius:16px;padding:14px 12px 7px;margin:18px 0 6px;position:relative'>"
            "<div style='position:absolute;top:-1px;left:12px;background:var(--dib-acc,#2F6BFF);color:#fff;font-weight:700;"
            "font-size:13px;padding:3px 12px;border-radius:0 0 10px 10px'>Predictor · chance de vencer</div>"
            "<div style='height:6px'></div>" + "".join(linhas) + "</div>")


# ---------------------------------------------------------------- post pick
_RE_PP_TXT = re.compile(r"post\s*pick\s*[:\-]?\s*((?:[1-6]\s*[-,/]\s*)*[1-6])(?!\d)", re.I)
_RE_SEQ = re.compile(r"[1-6](?:\s*[-,/]\s*[1-6]){1,5}")
_TRAP_KEYS = ("trapNum", "trap", "dogTrap")


def _nums_pp(v):
    if isinstance(v, bool):
        return []
    if isinstance(v, int):
        return [v] if 1 <= v <= 6 else []
    if isinstance(v, str):
        if re.fullmatch(r"[\s1-6,\-/]+", v):
            return [int(x) for x in re.findall(r"[1-6]", v)]
        m = _RE_PP_TXT.search(v)
        return [int(x) for x in re.findall(r"[1-6]", m.group(1))] if m else []
    if isinstance(v, dict):
        for k in _TRAP_KEYS:
            if k in v:
                return _nums_pp(v[k])
        return [n for x in v.values() for n in _nums_pp(x)]
    if isinstance(v, list):
        return [n for x in v for n in _nums_pp(x)]
    return []


def extrair_post_pick(obj):
    n1, n2, n3, n4 = [], [], [], []

    def walk(o, caminho):
        if isinstance(o, dict):
            for k, v in o.items():
                nk = re.sub(r"[^a-z]", "", str(k).lower())
                if "postpick" in nk:
                    n = _nums_pp(v)
                    if n: n1.append((n, f"{caminho}/{k}"))
                elif "pick" in nk:
                    n = _nums_pp(v)
                    if n: n3.append((n, f"{caminho}/{k}"))
                elif "tip" in nk and isinstance(v, (str, list)):
                    if isinstance(v, str) and _RE_SEQ.fullmatch(v.strip()):
                        n4.append((_nums_pp(v), f"{caminho}/{k}"))
                walk(v, f"{caminho}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{caminho}[{i}]")
        elif isinstance(o, str):
            m = _RE_PP_TXT.search(o)
            if m:
                n2.append(([int(x) for x in re.findall(r"[1-6]", m.group(1))], caminho + " (texto)"))

    walk(obj, "")
    for grupo in (n1, n2, n3, n4):
        for n, onde in grupo:
            n = list(dict.fromkeys(n))[:6]
            if n:
                return n, onde
    return [], ""


def pistas_post_pick(obj, limite=15):
    res = []

    def walk(o, caminho):
        if len(res) >= limite:
            return
        if isinstance(o, dict):
            for k, v in o.items():
                nk = re.sub(r"[^a-z]", "", str(k).lower())
                if any(x in nk for x in ("pick", "tip", "verdict", "forecast")) and not isinstance(v, (dict, list)):
                    res.append(f"{caminho}/{k} = {str(v)[:60]}")
                elif "pick" in nk:
                    res.append(f"{caminho}/{k} = {str(v)[:60]}")
                walk(v, f"{caminho}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o[:12]):
                walk(v, f"{caminho}[{i}]")
        elif isinstance(o, str) and re.search(r"post\s*pick", o, re.I):
            res.append(f"{caminho} = {o[:60]}")

    walk(obj, "")
    return res[:limite]


def _corrida_no_json(obj, race_id):
    achado = []

    def walk(o):
        if achado:
            return
        if isinstance(o, dict):
            if str(o.get("raceId", o.get("race_id", ""))) == str(race_id):
                achado.append(o)
                return
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)

    walk(obj)
    return achado[0] if achado else None


_PP_BOM = [None]


@st.cache_data(ttl=300, show_spinner=False)
def buscar_post_pick(race_id, data_str):
    diag = []
    modelos = [f"{BASE}/card/blocks.sd?race_id={{r}}&r_date={{d}}&blocks={b}"
               for b in ("card", "header%2Ccard", "card-header", "card-title",
                         "card-pager%2Ccard-header%2Ccard-tabs%2Ccard-title%2Ccard", "form")]
    modelos.append(f"{BASE}/meeting/blocks.sd?r_date={{d}}&blocks=header%2Clist")
    modelos.append(f"{BASE}/meeting/blocks.sd?r_date={{d}}&blocks=list")
    bom = _PP_BOM[0]
    if bom in modelos:                      # velocidade: começa pelo endereço que funcionou na última corrida
        modelos.remove(bom); modelos.insert(0, bom)
    for _m in modelos:
        u = _m.format(r=race_id, d=data_str)
        curto = u.replace(BASE, "")
        r = http().get(u, timeout=6)
        js = None
        if r is not None and r.status_code == 200:
            try: js = r.json()
            except Exception: pass
            
        alvo = js
        if js is not None and "/meeting/" in u:
            alvo = _corrida_no_json(js, race_id)
        nums, onde = extrair_post_pick(alvo) if alvo is not None else ([], "")
        diag.append({"Status": r.status_code if r else "Erro",
                     "Achado": f"{'-'.join(map(str, nums))} em {onde}" if nums else "",
                     "Chaves": _chaves(js) if js is not None else "",
                     "Pistas": pistas_post_pick(alvo) if alvo is not None else [],
                     "Endereço": curto})
        if nums:
            _PP_BOM[0] = _m
            return "-".join(map(str, nums)), diag
    return "", diag


def _fmt_pp(pp):
    n = re.findall(r"[1-6]", str(pp or ""))
    return "-".join(dict.fromkeys(n)) if n else ""


# ---------------------------------------------------------------- analise
def preparar(race_id, r_date, c, classe_in, dist_in, pp_in, so_antes=False, silencioso=False, cache=None):
    if cache is None:     # a thread de fundo (acompanhamento) usa um cache próprio, sem sessão do Streamlit
        cache = st.session_state.setdefault("cache_corridas", {})
    chave = f"{race_id}|{r_date}"
    if chave not in cache:
        res = _extrair_para_preparar(race_id, r_date, c, silencioso)
        if not res or not res[0]:
            return None
        cache[chave] = res
    dogs, meta, meta_info = cache[chave]
    if so_antes:
        dogs = [dict(d, runs=[r for r in d["runs"] if (r.get("date_str") or "") < r_date]) for d in dogs]
    classe = (classe_in or c.get("grade") or (meta_info or {}).get("classe") or "").strip().upper()
    dist = float(dist_in or c.get("dist") or (meta_info or {}).get("dist") or 0)
    if not dist:
        ds_all = [r["dist"] for d in dogs for r in d["runs"] if r["dist"]]
        dist = float(pd.Series(ds_all).mode().iloc[0]) if ds_all else 480.0
    pp = _fmt_pp(pp_in) or _fmt_pp((meta_info or {}).get("post_pick", ""))
    if not pp and not silencioso and time.time() > st.session_state.get("pp_pausa", 0):   # sem Post Pick no lote (8 pedidos extras por corrida)
        pp = _fmt_pp(buscar_post_pick(race_id, r_date)[0])
        if getattr(http().usuario, "ultimo_status", 200) in (580, 503, 429, 403):
            st.session_state["pp_pausa"] = time.time() + 180      # site limitando: não gasta pedidos com o Post Pick por 3 min
    ctx = {"dist": dist, "today": dib.parse_date(meta["r_date"]), "classe_n": dib.grade_num(classe),
           "post_pick": [int(x) for x in re.findall(r"\d", pp)],
           "vazias": [t for t in range(1, 7) if t not in {d["trap"] for d in dogs if d["name"] != "vacant"}],
           # [NOVO] identificacao da corrida para o log de AvBs (permite fechar o resultado depois)
           "race_id": race_id, "pista": c.get("pista", "") or (meta_info or {}).get("pista", ""),
           "hora": c.get("hora", "") or (meta_info or {}).get("hora", ""),
           "race": c.get("num", "") or (meta_info or {}).get("race", ""), "classe": classe}
    ds = [dib.analisar_galgo(d, ctx) for d in dogs]
    rank, _ = dib.finalizar(ds, ctx)
    ds.sort(key=lambda d: d["trap"])
    res = dib.montar_avbs(rank, ctx)
    s1 = res[0] if isinstance(res, tuple) else res
    return {"ds": ds, "rank": rank, "ctx": ctx, "s1": s1, "classe": classe, "dist": dist, "pp": pp}


def titulo_corrida(c, p=None, prefixo=""):
    t = f"{c['pista']} {c['hora']} (BR {hora_br(c['hora'], True)})" if c.get("hora") else ""
    extra = f" · {p['classe']} · {int(p['dist'])}m · Post Pick: {p['pp'] or '-'}" if p else \
        f" · {c.get('grade', '')} · {c.get('dist', '')}m"
    return f"### {prefixo}{t} · Race {c.get('num', '')}{extra}"


# ---------------------------------------------------------------- exportar texto
def _ov(x):
    """Overall formatado como no core (sem sinal quando a referencia e o galgo mais lento)."""
    f = getattr(dib, "_fmt_ov", None)
    return f(x) if callable(f) else f"{x:+.1f}"


def _pedir_resultado_agora(rid):
    st.session_state["_res_forcar"] = rid


_SPLIT_DIAG = {}


def _achar_linha_corrida(obj, race_id, data_str):
    """Procura, em qualquer lugar do JSON, a linha de corrida (dict) desta corrida (mesmo raceId ou mesma data) com posição final."""
    achados = []

    def walk(o):
        if achados:
            return
        if isinstance(o, dict):
            try:
                n = dib.norm_run(o)
                if n["fin"] and (str(o.get("raceId", o.get("race_id", ""))) == str(race_id) or n["date_str"] == data_str):
                    achados.append(o); return
            except Exception:
                pass
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(obj)
    return achados[0] if achados else None


def _split_por_galgo(race_id, data_str, dog_id, track_id, r_time):
    """Split do galgo nesta corrida, lido da ficha do próprio galgo (aba Resultado do site: results-dog, coluna Split)."""
    vars_ = (
        ("results", f"race_id={race_id}&dog_id={dog_id}&r_date={data_str}&track_id={track_id}&r_time={quote(str(r_time), safe='')}", "results-dog-details"),
        ("results", f"race_id={race_id}&dog_id={dog_id}&r_date={data_str}&track_id={track_id}&r_time={quote(str(r_time), safe='')}", "results-dog-header%2Cresults-dog-details"),
        ("results", f"race_id={race_id}&dog_id={dog_id}&r_date={data_str}", "results-dog-details"),
        ("results", f"dog_id={dog_id}&race_id={race_id}", "results-dog-details"),
        ("card", f"race_id={race_id}&dog_id={dog_id}&r_date={data_str}", "card-dog"),
    )
    for ctrl, qs, bl in vars_:
        u = f"{BASE}/{ctrl}/blocks.sd?{qs}&blocks={bl}"
        status, js, resposta = _testar_url(u)
        linha = _achar_linha_corrida(js, race_id, data_str) if js is not None else None
        _SPLIT_DIAG.setdefault("tent", []).append(f"{status} | {'achou linha' if linha else (str(js)[:90] if js not in (None, [], {}) else 'vazio')} | {u.replace(BASE, '')}")
        if linha:
            sp = _split_da_linha(linha, dib.norm_run(linha))
            if sp:
                return sp
    return None


def _preencher_split(real, c):
    """Resultados guardados sem 'split' (sectional): 1) Form em leitura fresca; 2) ficha de cada galgo (results-dog). No máx. 1 vez por sessão
    e corrida; o que achar é gravado de volta no acompanhamento."""
    if not real or all(l.get("split") for l in real):
        return real
    tent = st.session_state.setdefault("_split_tent", set())
    if c["id"] in tent:
        return real
    tent.add(c["id"])
    _SPLIT_DIAG["tent"] = []
    try:
        novo = {l.get("trap"): l.get("split") for l in (_resultado_do_form(c["id"], c["data"], fresco=True) or []) if l.get("split")}
    except Exception:
        novo = {}
    falta = [l for l in real if not l.get("split") and not novo.get(l.get("trap"))]
    if falta:
        ids = {d["nome"]: d["dog_id"] for d in _dogs_da_corrida(c["id"], c["data"])}
        t0 = time.time()
        for l in falta:
            did = ids.get(l.get("nome"))
            if not did or time.time() - t0 > 40:
                continue
            try:
                sp = _split_por_galgo(c["id"], c["data"], did, c.get("tid", ""), c.get("hora", ""))
            except Exception:
                sp = None
            if sp:
                novo[l.get("trap")] = sp
            elif not novo:
                break          # a 1ª ficha não deu em nenhum endereço: não insiste nas outras
    out = [({**l, "split": novo[l.get("trap")]} if (novo.get(l.get("trap")) and not l.get("split")) else l) for l in real]
    if out != real:
        try:
            dados = _aco_ler()
            ent = (dados.get(c["data"]) or {}).get(c["id"])
            if ent is not None:
                ent["real"] = out
                _aco_gravar(dados)
        except Exception:
            pass
    return out


def resultado_corrida(c, n_esp=None):
    """Resultado da corrida FINALIZADA, ou [] se ainda não terminou/não saiu. Primeiro usa o que o acompanhamento já guardou
    (sem pedir nada ao site); senão busca no Form dos galgos e, se vier incompleto, nos endereços de resultado — só depois da
    largada + ACOMP_ESPERA minutos. Resultado com sucesso fica guardado na sessão; falha tenta de novo no máximo a cada 60 s
    (ou na hora, pelo botão). O motivo da falha fica em st.session_state['_res_cache'][...]['diag'] para aparecer na tela."""
    try:
        e = (_aco_ler().get(c["data"]) or {}).get(c["id"]) or {}
        if e.get("real"):
            return _preencher_split(e["real"], c)
    except Exception:
        pass
    try:
        if not _aco_devida(c, c["data"]):
            return []
    except Exception:
        return []
    chave = f"res_{c['data']}_{c['id']}"
    cache = st.session_state.setdefault("_res_cache", {})
    ent = cache.get(chave)
    completo = bool(ent and ent.get("real") and (not n_esp or len(ent["real"]) >= n_esp))
    if completo:
        return ent["real"]
    forcar = st.session_state.get("_res_forcar") == c["id"]
    if forcar:
        st.session_state.pop("_res_forcar", None)
    # sem nada: tenta de novo a cada 60 s; com resultado parcial (só o top 3): a cada 120 s, até o site publicar as posições 4-6
    if ent and not forcar and time.time() - ent.get("ts", 0) < (1800 if ent.get("real") else 60):
        return ent.get("real") or []
    linhas, diag = [], []
    try:
        linhas = _resultado_do_form(c["id"], c["data"], fresco=True) or []
        diag.append(f"Form dos galgos: {len(linhas)} com posição")
    except Exception as ex:
        diag.append(f"Form dos galgos: erro {type(ex).__name__}")
    if len(linhas) < 3:
        try:
            l2, tent, _ = buscar_resultado(c["id"], c["data"], c.get("tid", ""), c.get("hora", ""))
            diag.append(f"Endereços de resultado: {len(l2 or [])} linhas" + (f" (status {', '.join(str(t.get('Status')) for t in (tent or [])[:4])})" if tent else ""))
            if len(l2 or []) > len(linhas):
                linhas = l2
        except Exception as ex:
            diag.append(f"Endereços de resultado: erro {type(ex).__name__}")
    real = [{"pos": l.get("pos"), "trap": l.get("trap"), "nome": l.get("nome"), "sp": l.get("sp"), "tempo": l.get("tempo"),
             "margem": l.get("margem"), "coment": l.get("coment"), "bends": l.get("bends", ""), "split": l.get("split")} for l in (linhas or []) if l.get("pos")]
    if ent and ent.get("real") and len(ent["real"]) > len(real):
        real = ent["real"]          # nunca troca um resultado maior por um menor
    cache[chave] = {"real": real, "ts": time.time(), "diag": diag}
    return real


def texto_resultado(c, p, real):
    """Seção 'Resultado' do texto exportado (corrida finalizada): ordem real, SP, tempo, margem, comentário, curvas e previsto × real."""
    if not real:
        return []
    prev = {d["trap"]: d["pos"] for d in p["rank"]}
    ov = {d["trap"]: d["overall"] for d in p["rank"]}
    real = sorted(real, key=lambda x: x.get("pos") or 99)
    t = ["**🏁 Resultado da corrida (corrida finalizada; posições que o site já publicou)**",
         "| Real | Trp | Galgo | SP | Tempo | Margem | Split | Curvas | Comentário (remarks) | Previsto | Overall |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for l in real:
        t.append(f"| {l.get('pos')}º | {l.get('trap') or '-'} | {l.get('nome')} | {l.get('sp') or '-'} | {l.get('tempo') or '-'} | {l.get('margem') or '-'} | {l.get('split') or '-'} | "
                 f"{l.get('bends') or '-'} | {(dib_ui.traduzir_comentario(l.get('coment')) + ' (' + l.get('coment') + ')') if l.get('coment') else '-'} | {prev.get(l.get('trap'), '-')}º | {_ov(ov[l['trap']]) if l.get('trap') in ov else '-'} |")
    fav, venc = p["rank"][0], real[0]
    top3_real = {l.get("trap") for l in real[:3] if l.get("trap")}
    top3_prev = {d["trap"] for d in p["rank"][:3]}
    t.append("")
    t.append(f"- 1º previsto: T{fav['trap']} {fav['name']} → " + ("✅ venceu" if fav["trap"] == venc.get("trap") else f"❌ venceu T{venc.get('trap')} {venc.get('nome')}"))
    t.append(f"- Top 3: {len(top3_real & top3_prev)} de 3 galgos previstos ficaram entre os 3 primeiros.")
    if len(real) < len(p["rank"]):
        t.append(f"- Atenção: o site ainda só publicou {len(real)} posições de {len(p['rank'])} galgos; quem não aparece ficou fora do top {len(real)} (posição exata ainda não publicada). AvB com os dois galgos sem posição fica indefinido.")
    posr = {l.get("trap"): l.get("pos") for l in real if l.get("trap")}
    if p.get("s1"):
        t.append("- AvBs aprovados:")
        for (V, D, _n, _star) in p["s1"]:
            pv_, pd_ = posr.get(V["trap"]), posr.get(D["trap"])
            ok = ("✅ acertou" if pv_ < pd_ else "❌ errou") if (pv_ and pd_) else ("✅ acertou (D fora do top 3)" if pv_ else ("❌ errou (V fora do top 3)" if pd_ else "— indefinido (os dois fora do top 3)"))
            t.append(f"  - T{V['trap']} {V['name']} × T{D['trap']} {D['name']}: V {pv_ or 'fora'}{'º' if pv_ else ''}, D {pd_ or 'fora'}{'º' if pd_ else ''} → {ok}")
    else:
        t.append("- Nenhum AvB aprovado nesta corrida.")
    t.append("")
    return t


def gerar_texto_analise(c, p):
    txt = []
    txt.append(titulo_corrida(c, p).replace("### ", ""))
    txt.append("")
    txt.append("(Modelo novo-1i: Overall = soma de 4 critérios. Velocidade 0-100 = m/s das 5 últimas corridas na MESMA distância de hoje (sem HP, Trial entra), comparada linha a linha com cada adversário · Categoria 0-20 = média da escala (1=20…11=0) só das corridas da MESMA família de classe de hoje entre as últimas 5 (A com A, D com D…; as de outra família não entram na média) ± 2 pts pela última corrida vs hoje (+2 se vem de classe menor, -2 se vem de classe maior) · Média Split 30/25/20/15/10/5 pela posição · BRT 6/5/4/3/2/1 pela posição (BRT a mais de 3 s da Média Time é descartado). Dado faltando = 0 pontos. Chance = softmax do Overall (tau 50), sem ponte de largada. Corridas oficiais = mesma família de classe da corrida de hoje (A com A, D com D…); Confiança = 20 pts por corrida oficial na distância exata (máx. 100). AvB: obrigatórios = Overall do V maior, Média Time V pelo menos 0,10 s mais rápida, Tadj V pelo menos 0,10 s mais rápido, Confiança dos dois ≥ 40% e V sem passar de 15 dias sem correr; entre Categoria V ≥ D, Cons. Split/Time, Média Split (ou Recuperação), Recuperação e D não Trombador, no máximo 1 pode falhar; todos os pares aprovados aparecem, com o nº de critérios cumpridos (10/10 ou 9/10))")
    txt.append("")

    txt.append("**Planilha de Projeção**")
    txt.append("| Trp | Galgo | Overall (pts) | Chance Vit. | Cat | Perfil | Grades | Peso | Dias | Melhor Split | Melhor Time | Cons. Split | Cons. Time | Méd. Split | Méd. Time | Tadj | Recup. Média | Conf. |")
    txt.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

    fx = lambda v, f="{:.2f}": f.format(v) if v is not None else "-"
    marca = lambda d: " ".join(x for x in (d["name"], "🚫" if d.get("bloqueado") else "", "🎯" if d.get("alvo") else "") if x)
    for d in sorted(p["ds"], key=lambda x: x["trap"]):
        if d["nd"]:
            if d["name"] == "vacant":
                txt.append(f"| {d['trap']} | vacant | " + " | ".join(["-"] * 16) + " |")
            else:
                txt.append(f"| {d['trap']} | {d['name']} 🚫 | {d['overall']:.0f} | - | " + " | ".join(["-"] * 15) + " |")
            continue
        f_pv = f"{d['p_vit']:.1f}%" if d.get("p_vit") is not None else "-"
        f_rec = f"{d['rec']:+.2f}%" if d.get("rec") is not None else "-"
        f_peso = f"{d['peso']:.1f}" if d.get("peso") else "-"
        txt.append(f"| {d['trap']} | {marca(d)} | {_ov(d['overall'])} | {f_pv} | {d['cat']:.1f} | {d['perfil']} | {dib.grades_txt(d)} | {f_peso} | {d['dias']} | "
                   f"{fx(d.get('split'))} | {fx(d.get('time'))} | {fx(d.get('cons_split'), '{:.3f}')} | {fx(d.get('cons_time'), '{:.3f}')} | {fx(d.get('msplit'))} | {fx(d.get('mtime'))} | {fx(d.get('tadj'))} | {f_rec} | {d['conf']:.0f}% |")

    txt.append("")
    txt.append("**Pontos por critério** (contribuição de cada critério no Overall 0-100 = peso × nota da magnitude dentro da corrida; Trânsito = desconto pelo trânsito previsto hoje; a trava de Recuperação já está aplicada em Largada/Splits)")
    heads = ["Trp", "Galgo"] + [c_[2] for c_ in dib.PONTOS_CRIT] + ["Total"]
    txt.append("| " + " | ".join(heads) + " |")
    txt.append("|" + "---|" * len(heads))
    for d in sorted(p["rank"], key=lambda x: x["pos"]):
        pts = d.get("pts") or {}
        txt.append(f"| {d['trap']} | {d['name']} | " + " | ".join((f"{pts[c_[0]] + 0.0:.1f}" if c_[0] in pts else "-") for c_ in dib.PONTOS_CRIT) + f" | {d['overall']:.0f} |")
    txt.append("")
    txt.append("(Melhor Split/Time = só corridas válidas na distância exata. Split suspeito (muito mais rápido que o campo ou que o próprio galgo) é ignorado = sem dado (pior nota do critério). Cons. Split = Média Split − Melhor Split e Cons. Time = Média Time − Melhor Time (menor = mais consistente). Média Time e Tadj usam corridas convertidas com fator medido; † ignoradas. "
               "* = convertida com fator medido. Sem recência: todas as corridas pesam igual. Desempate na classificação = menor Tadj. 🚫 = confiança < 40% ou sem dados.)")
    if any(d.get("split_pos") for d in p["ds"]):
        txt.append("(CORRIDA CURTA, sem split: Melhor Split = melhor posição na 1ª curva e Média Split = média das posições na 1ª curva, nas corridas válidas da mesma distância; menor = melhor.)")
    txt.append("")

    lt = p["ctx"].get("leitura")
    if lt:
        txt.append("**Leitura da corrida (largada)**")
        txt.append("| Largada | Trp | Galgo | Estilo | Nota de saída | Lidera 1ª curva | Trânsito | Chance de vitória |")
        txt.append("|---|---|---|---|---|---|---|---|")
        _en = {"trilho": "por dentro", "meio": "pelo meio", "aberto": "por fora"}
        _f1 = lambda v: f"{v:.0f}%" if v is not None else "-"
        for d in sorted([x for x in p["rank"] if x.get("leit")], key=lambda x: x["leit"]["saida_pos"]):
            l = d["leit"]
            txt.append(f"| {l['saida_pos']}º | {d['trap']} | {d['name']} | {_en.get(l.get('estilo'), 'sem marca')} | {l['saida']:.2f} | {l.get('p_lider', 0):.0f}% | {l['risco_txt']} | "
                       f"{_f1(d.get('p_vit'))} |")
        txt.append("(A leitura da largada é só informativa; a chance de vitória vem do Overall.)")
        txt.append("")

    classif = " > ".join(f"{d['pos']}º [T{d['trap']}] {d['overall']:.0f}pts" for d in p["rank"])
    txt.append(f"**Classificação:** {classif}")
    txt.append("")

    txt.append("**AVBs (obrigatórios + no máx. 1 falha)**")
    if not p["s1"]:
        txt.append("Nenhum confronto cumpriu os 6 critérios.")
    else:
        rot = {k: v for k, v in dib.AVB_CRIT}
        txt.append("| Tipo | Vencedor (Trap/Nome) | Perdedor (Trap/Nome) | Chance | Tempo concorda | Selos | Critérios | Cumpridos | Não cumpridos |")
        txt.append("|---|---|---|---|---|---|---|---|---|")
        for (V, D, n, _star) in p["s1"]:
            fl = (dib.AVB_META.get((V["name"], D["name"])) or (0, 0, 0, 0, {}))[4]
            ok_ = ", ".join(rot[k] for k, _ in dib.AVB_CRIT if fl.get(k)) or "-"
            no_ = ", ".join(rot[k] for k, _ in dib.AVB_CRIT if not fl.get(k)) or "-"
            _info = dib.avb_info(V, D)
            _selos = ", ".join(x for x in ("Cons. top 3" if fl.get("princ") else "", "sai à frente" if fl.get("c_larg") else "") if x) or "-"
            _tv, _td = (V.get("leit") or {}).get("risco_txt"), (D.get("leit") or {}).get("risco_txt")
            if _tv: _selos += f"; trânsito V {_tv} / D {_td or '-'}"
            _pt = f"{_info[3]:.0f}%" if _info[3] is not None else "-"
            txt.append(f"| {_info[1]} | {V['trap']} - {V['name']} | {D['trap']} - {D['name']} | {_info[2]:.0f}% | {_pt} | {_selos} | {n}/{dib.N_CRIT} | {ok_} | {no_} |")

    txt.append("")

    txt.append(dib.cenario_corrida(p["rank"], p["s1"], p["ctx"], plano=True))

    real = resultado_corrida(c)
    if real:
        txt.append("")
        txt += texto_resultado(c, p, real)
    else:
        txt.append("")
        txt.append("(Resultado: corrida ainda não finalizada ou resultado ainda não liberado pelo site; exporte de novo depois para incluir o resultado.)")

    return "\n".join(txt)


def badge_g(t):
    return (badge(t).replace("min-width:24px;height:24px;line-height:24px", "min-width:30px;height:30px;line-height:30px")
            .replace("font-size:16px", "font-size:17px"))


# ---------------------------------------------------------------- colunas travadas ao rolar para o lado
_JS_TRAVAR = """<script>
(function () {
  var win, doc;
  try { win = window.parent; doc = win.document; } catch (e) { return; }

  // As colunas travadas ficam no CSS (vale para TODAS as linhas, inclusive as de baixo);
  // o JavaScript so marca a tabela e mede a largura da 1a coluna.
  var NOT = ':not(.sep):not(.sep-avb)';
  var CSS =
    '.dib-table.sticky-1 td:nth-child(1)' + NOT + ',' +
    '.dib-table.sticky-2 td:nth-child(1)' + NOT + ',' +
    '.dib-table.sticky-1 th:nth-child(1),' +
    '.dib-table.sticky-2 th:nth-child(1)' +
    '{ position: sticky !important; left: 0 !important; z-index: 2 !important; }' +
    '.dib-table.sticky-2 td:nth-child(2)' + NOT + ',' +
    '.dib-table.sticky-2 th:nth-child(2)' +
    '{ position: sticky !important; left: var(--dib-left2, 0px) !important; z-index: 2 !important;' +
    '  box-shadow: 8px 0 10px -8px rgba(0,0,0,.3) !important; }' +
    '.dib-table.sticky-1 td:nth-child(1)' + NOT + ',' +
    '.dib-table.sticky-2 td:nth-child(1)' + NOT + ',' +
    '.dib-table.sticky-2 td:nth-child(2)' + NOT +
    '{ background-color: var(--dib-card, #fff) !important; }' +
    '.dib-table.sticky-1 td:nth-child(1)' + NOT + '{ box-shadow: 8px 0 10px -8px rgba(0,0,0,.3) !important; }' +
    '.dib-table.sticky-1 th:nth-child(1),' +
    '.dib-table.sticky-2 th:nth-child(1),' +
    '.dib-table.sticky-2 th:nth-child(2)' +
    '{ background-color: var(--dib-head, #f0f2f6) !important; z-index: 3 !important; }' +
    '.dib-table.sticky-1 th:nth-child(1){ box-shadow: 8px 0 10px -8px rgba(0,0,0,.3) !important; }';

  var styleId = 'dib-sticky-style-v2';
  var estilo = doc.getElementById(styleId);
  if (!estilo) {
    estilo = doc.createElement('style');
    estilo.id = styleId;
    doc.head.appendChild(estilo);
  }
  estilo.innerHTML = CSS;

  function aplicar() {
    Array.prototype.forEach.call(doc.querySelectorAll('table.dib-table'), function (t) {
      var tr0 = t.querySelector('tr');
      if (!tr0) return;
      var cab = Array.prototype.map.call(tr0.children, function (c) {
        return (c.innerText || '').trim().toLowerCase();
      });
      var n = 0;
      if (cab[0] === 'trap' && cab[1] === 'galgo') n = 2;
      else if (cab[0] === 'avb') n = 1;
      if (!n) return;
      if (n === 2 && tr0.children[0]) {
        var w = Math.floor(tr0.children[0].getBoundingClientRect().width) - 1;
        if (w > 0) t.style.setProperty('--dib-left2', w + 'px');
      }
      if (!t.classList.contains('sticky-' + n)) t.classList.add('sticky-' + n);
    });
  }
  [0, 250, 700, 1500, 3000].forEach(function (ms) { setTimeout(aplicar, ms); });
  setInterval(aplicar, 800);
})();
</script>"""


def fixar_colunas():
    components.html(_JS_TRAVAR + f"<!-- {time.time()} -->", height=0)


def _ja_correu(c, data_str):
    """True se a corrida já aconteceu. Nesse caso a análise só pode usar corridas ANTERIORES ao dia (senão o Form do galgo já
    traz a própria corrida e a análise 'enxerga' o resultado)."""
    hoje = agora_uk()
    if data_str < hoje.strftime("%Y-%m-%d"):
        return True
    return data_str == hoje.strftime("%Y-%m-%d") and str(c.get("hora", "99:99")) <= hoje.strftime("%H:%M")


def analisar(c, classe_in, dist_in, pp_in):
    p = preparar(c["id"], c["data"], c, classe_in, dist_in, pp_in, so_antes=_ja_correu(c, c["data"]))
    if not p:
        return
    st.markdown(dib_ui.cabecalho(c, p, badge_g, hora_br), unsafe_allow_html=True)
    _n_esp = len([d for d in p["ds"] if d.get("name") != "vacant"])
    _real = resultado_corrida(c, _n_esp)
    if _real:
        try:
            mostrar_replay(c)   # replay do Racing Post logo acima do resultado
        except Exception:
            pass
        st.markdown(dib_ui.bloco_resultado(p, _real, badge), unsafe_allow_html=True)   # corrida finalizada: resultado logo abaixo do Post Pick
        if not any(l.get("split") for l in _real):
            try:
                _fd = _form_fresco(c["id"], c["data"]) or []
                _lin = []
                for d_ in _fd[:2]:
                    fs = d_.get("forms", [])
                    _lin.append(f"{d_.get('dogName')}: {len(fs)} linhas; datas: " + ", ".join(str(dib.norm_run(f)['date_str']) for f in fs[:3]))
                _f0 = (_fd[0].get("forms") or [None])[0] if _fd else None
                st.caption(f"🧪 Split não encontrado. Form fresco: {len(_fd)} galgos. " + " | ".join(_lin))
                if _f0:
                    st.text_area("Linha mais recente do 1º galgo no Form:", json.dumps(_f0, ensure_ascii=False)[:1200], height=140)
                if _SPLIT_DIAG.get("tent"):
                    st.text_area("Tentativas na ficha do galgo:", "\n".join(_SPLIT_DIAG["tent"]), height=160)
            except Exception as _e:
                st.caption(f"🧪 Split não encontrado ({type(_e).__name__}).")
        if len(_real) < _n_esp:
            st.caption(f"O app só leu as {len(_real)} primeiras posições de {_n_esp} galgos. O site publica o resultado completo uns 10 a 15 minutos "
                       "depois da corrida, então o app está lendo o endereço errado (o da lista do encontro, que só tem o top 3). "
                       "Abra o diagnóstico abaixo, toque em procurar o endereço e copie o relatório para o chat.")
            with st.expander("🧪 Diagnóstico: procurar o endereço do resultado completo"):
                painel_descobrir(c, "_an")
            st.button("🔄 Buscar posições restantes", key=f"btn_res2_{c['id']}", on_click=_pedir_resultado_agora, args=(c["id"],))
    elif _aco_devida(c, c["data"]):
        _ent = (st.session_state.get("_res_cache") or {}).get(f"res_{c['data']}_{c['id']}") or {}
        st.caption("🏁 Corrida já terminou, mas o resultado ainda não veio do site. " + ("; ".join(_ent.get("diag", [])) or "")
                   + " · tento de novo sozinho a cada minuto que você mexer na tela.")
        st.button("🔄 Buscar resultado agora", key=f"btn_res_{c['id']}", on_click=_pedir_resultado_agora, args=(c["id"],))
    st.markdown(dib_ui.cards_top3(p["rank"], badge), unsafe_allow_html=True)
    st.markdown(dib_ui.cabecalho_curto(c, p, hora_br), unsafe_allow_html=True)
    st.markdown(dib_ui.cards_avb(p["s1"], badge), unsafe_allow_html=True)
    st.markdown(grafico_predictor(p["ds"]), unsafe_allow_html=True)
    with st.expander("📊 Planilha de Projeção (completa)"):
        st.markdown(dib.tabela_projecao(p["ds"]), unsafe_allow_html=True)
    if not p["pp"]:
        st.caption("Post Pick não encontrado automaticamente. Você pode digitar em ⚙️ Ajustes (ex: 1-2-5).")
        with st.expander("🔎 Diagnóstico do Post Pick (copie e cole no chat)", expanded=True):
            diag = buscar_post_pick(c["id"], c["data"])[1]
            linhas = [f"corrida {c['id']} {c['data']}"]
            for d_ in diag:
                linhas.append(f"{d_['Status']} | {d_['Endereço']} | chaves: {d_['Chaves']}")
                linhas += [f"    {x}" for x in d_["Pistas"]]
            relatorio = "\n".join(linhas)
            botao_copiar(relatorio)
            st.text_area("Relatório:", relatorio, height=200)
            st.dataframe(pd.DataFrame([{k: v for k, v in d_.items() if k != "Pistas"} for d_ in diag]),
                         use_container_width=True, hide_index=True)
    with st.expander("⚔️ Planilha de AvB (completa)"):
        dib.tabela_avb(p["s1"], "AvBs — 6 critérios de número/tempo (todos cumpridos; largada não conta; Categoria V ≥ D eliminatória)")
    if hasattr(dib, "gerar_observacoes"):
        dib.gerar_observacoes(p["rank"], p["s1"], p["ctx"])
    st.markdown(dib_ui.leitura_galgos(p["ctx"].get("leitura"), p["rank"], badge), unsafe_allow_html=True)

    st.markdown("---")
    with st.expander("📋 Exportar Análise (Copiar e Colar para o Chat)"):
        texto_gerado = gerar_texto_analise(c, p)
        botao_copiar(texto_gerado)
        st.text_area("Se o botão acima não funcionar, copie o texto aqui:", texto_gerado, height=200)
    fixar_colunas()


# ---------------------------------------------------------------- aba Form
def mostrar_form(c):
    raw = buscar_form_raw(c["id"], c["data"])
    st.markdown(titulo_corrida(c, None, "📄 Form · "))
    if not raw:
        st.warning("Não consegui carregar o Form desta corrida.")
        return
    dib.descobrir_chaves(raw)
    heads = ["Data", "Pista", "Dis", "Trp", "Split", "Bends", "Fin", "By", "Win/Sec", "Remarks",
             "WnTm", "Gng", "Wght", "SP", "Grade", "CalTm"]
    for dog in sorted(raw, key=lambda x: int(re.search(r"\d+", str(x.get("trapNum", 9))).group())
                      if re.search(r"\d+", str(x.get("trapNum", ""))) else 9):
        trap = re.search(r"\d+", str(dog.get("trapNum", "")))
        trainer = _get(dog, "trainer", EXTRA) or ""
        peso = dog.get("weight") or ""
        st.markdown(f"{badge(trap.group()) if trap else ''} **{dog.get('dogName', '?')}**"
                    f"{' · Tnr: ' + str(trainer) if trainer else ''}{' · ' + str(peso) + ' kg' if peso else ''}",
                    unsafe_allow_html=True)
        rows = []
        for f in dog.get("forms", []):
            n = dib.norm_run(f)
            g = lambda k: dib.pick_fb(f, k)
            data = n["date"].strftime("%d%b%y") if n["date"] else n["date_str"]
            rows.append([data, n["track"], f"{int(n['dist'])}m" if n["dist"] else "", n["trap"] or "",
                         g("split") or "", n["bends"], g("fin") or "", g("by") or "",
                         _get(f, "winsec", EXTRA) or "", g("remarks") or "", g("wntm") or "",
                         g("gng") or "", g("weight") or "", _get(f, "sp", EXTRA) or "",
                         n["grade"], g("caltm") or ""])
        if rows:
            tabela_html(heads, rows)
        else:
            st.caption("Sem corridas anteriores (galgo vacant ou sem histórico).")


# ---------------------------------------------------------------- resultados
def _comparar_previsto_real(c, linhas, classe_in, dist_in, pp_in):
    p = preparar(c["id"], c["data"], c, classe_in, dist_in, pp_in, so_antes=True)
    if not p or not p["rank"]:
        return
    prev = {d["trap"]: d["pos"] for d in p["rank"]}
    real = {l["trap"]: l["pos"] for l in linhas if l["trap"]}
    st.markdown("#### 🔍 Previsto × Real (projeção só com corridas anteriores)")
    tabela_html(["Real", "Galgo", "Previsto"],
                [[f"{l['pos']}º", f"{badge(l['trap'])} {l['nome']}", f"{prev.get(l['trap'], '-')}º"]
                 for l in linhas])
    fav, venc = p["rank"][0], linhas[0]
    top3_prev = {d["trap"] for d in p["rank"][:3]}
    top3_real = {l["trap"] for l in linhas[:3] if l["trap"]}
    st.markdown(f"- **Vencedor:** previsto {badge(fav['trap'])} {fav['name']} → "
                f"{'✅ acertou' if fav['trap'] == venc['trap'] else '❌ venceu ' + venc['nome']}",
                unsafe_allow_html=True)
    st.markdown(f"- **Top 3:** {len(top3_prev & top3_real)} de 3 galgos previstos entre os 3 primeiros.")
    if p["s1"]:
        st.markdown("**AVBs aprovados:**")
        for (V, D, prob, star) in p["s1"]:
            pv, pd_ = real.get(V["trap"]), real.get(D["trap"])
            ok = ("✅" if pv < pd_ else "❌") if (pv and pd_) else ("✅" if pv else ("❌" if pd_ else "—"))
            st.markdown(f"- {ok} {badge(V['trap'])} {V['name']} ({pv or '-'}º) vence "
                        f"{badge(D['trap'])} {D['name']} ({pd_ or '-'}º) · {dib.avb_info(V, D)[2]:.0f}%", unsafe_allow_html=True)
    else:
        st.markdown("- Nenhum AVB aprovado nesta corrida.")


def mostrar_resultado(c, classe_in, dist_in, pp_in):
    linhas, tent, extra = buscar_resultado(c["id"], c["data"], c.get("tid", ""), c.get("hora", ""))
    primeira = (extra or {}).get("json")
    if not c.get("clip") and (extra or {}).get("clip"):
        c = {**c, "clip": extra["clip"]}      # replay vindo do JSON do resultado
    st.markdown(titulo_corrida(c, None, "📊 Resultado · "))
    mostrar_replay(c)
    if not linhas:
        st.warning("Não consegui ler o resultado desta corrida (ela pode ainda não ter sido disputada, "
                   "ou o endereço do resultado ainda não foi descoberto). Veja o diagnóstico abaixo.")
        st.dataframe(pd.DataFrame(tent), use_container_width=True, hide_index=True)
        if primeira is not None:
            st.caption("Primeira resposta recebida:")
            st.json(primeira if len(str(primeira)) < 6000 else {"(cortado)": str(primeira)[:6000]})
        painel_descobrir(c)
        return
    try:
        resto, rel_campo = completar_campo(c["id"], c["data"], c.get("tid", ""), c.get("hora", ""),
                                           tuple(sorted(l["nome"] for l in linhas)))
    except Exception:
        resto, rel_campo = [], []
    todas = list(linhas) + sorted(resto, key=lambda x: (x["pos"] is None, x["pos"] or 0, x["trap"] or 0))
    tabela_html(["Pos", "Trap", "Galgo", "SP", "Tempo", "Margem", "Comentário"],
                [[f"{l['pos']}º" if l["pos"] else "—", badge(l["trap"]), l["nome"], l["sp"], l["tempo"], l["margem"], l["coment"]]
                 for l in todas])
    if any(l["pos"] is None for l in resto):
        st.caption("— = galgo que correu mas o site não entregou a linha dele (fora do top 3). Veja o relatório abaixo.")
        with st.expander("🔎 Relatório dos galgos que faltaram (copie e cole no chat)"):
            texto_rel = "\n".join(f"{t.get('Status')} | achou {t.get('Achados')} | {t.get('Chaves')} | {t.get('Endereço')}" for t in (tent or [])
                                  if t.get("Achados", 0) or t.get("Chaves")) + "\n" + "\n".join(rel_campo)
            botao_copiar(texto_rel)
            st.text_area("Relatório:", texto_rel, height=220)
    if len(linhas) < 4 or not any(l.get("tempo") or l.get("sp") for l in linhas):
        st.caption("⚠️ Só vieram os primeiros colocados, sem SP/tempo/margem: o endereço ainda é o da lista do encontro, "
                   "não o do resultado completo. Use o botão abaixo para procurar o endereço do resultado completo.")
        with st.expander("🧬 O que o site devolveu para esta corrida"):
            if primeira is not None:
                st.json(primeira)
        painel_descobrir(c)
    # [NOVO] fecha os AvBs desta corrida sem digitar nada (antes e depois da comparacao, que tambem registra previsoes)
    fechados = _fechar_confrontos(c["data"], linhas)
    try:
        _comparar_previsto_real(c, linhas, classe_in, dist_in, pp_in)
    except Exception as e:
        st.caption(f"Não foi possível comparar com a projeção: {e}")
    fechados += _fechar_confrontos(c["data"], linhas)
    if fechados:
        st.caption(f"✅ {fechados} confrontos de AvB fechados automaticamente com este resultado.")


# ---------------------------------------------------------------- tela
_CSS_SIDEBAR = """<style>
section[data-testid="stSidebar"]{width:21rem !important;min-width:21rem !important;max-width:21rem !important;}
section[data-testid="stSidebar"] .stButton > button{padding:.35rem .4rem;min-height:0;}
span[data-baseweb="tag"]{background-color:#2F6BFF !important;color:#fff !important;}
div[data-baseweb="slider"]{filter:hue-rotate(228deg) saturate(1.15);}
section[data-testid="stSidebar"] .stButton > button p{font-size:.95rem;line-height:1.25;}
/* seletor Corridas / Filtro: lado a lado, como botões compactos (sem a bolinha do rádio) */
section[data-testid="stSidebar"] div[role="radiogroup"]{flex-wrap:nowrap !important;gap:.3rem !important;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label{margin:0 !important;padding:.3rem .55rem !important;border:1px solid rgba(128,128,128,.4);border-radius:999px;white-space:nowrap;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child{display:none !important;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label p{font-size:.8rem !important;white-space:nowrap;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked){background:#2F6BFF;border-color:#2F6BFF;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p{color:#fff !important;}
</style>"""


# ---------------------------------------------------------------- filtro de galgos
_FIL_METRICAS = [("overall", "Overall"), ("split", "Melhor Split"), ("time", "Melhor Time"),
                 ("cons_split", "Cons. Split"), ("cons_time", "Cons. Time"),
                 ("msplit", "Média Split"), ("mtime", "Média Time"), ("tadj", "Tadj"),
                 ("rec", "Recup. média")]


def _ranks_corrida(ds):
    """Posicao (1 = melhor) de cada galgo em cada metrica, dentro da corrida."""
    out = {d["trap"]: {} for d in ds}
    for k, _ in _FIL_METRICAS:
        if k == "overall":
            for d in ds:
                if not d.get("nd") and d.get("pos"):
                    out[d["trap"]][k] = int(d["pos"])
            continue
        vals = [(d["trap"], d[k]) for d in ds if not d.get("nd") and d.get(k) is not None]
        vals.sort(key=lambda x: x[1], reverse=(k == "rec"))
        for r, (t, _) in enumerate(vals, 1):
            out[t][k] = r
    return out


_PP_OPCOES = ["1º do Post Pick", "2º do Post Pick", "3º do Post Pick", "Fora do Post Pick"]


def _passa_filtro(d, rk, f, pp=()):
    if d.get("nd"):
        return False
    sel_pp = f.get("pp")
    if sel_pp:
        if not pp:
            return False  # corrida sem Post Pick conhecido: não dá para afirmar
        if d["trap"] in pp:
            rot = f"{pp.index(d['trap']) + 1}º do Post Pick"
            if rot not in sel_pp:
                return False
        elif "Fora do Post Pick" not in sel_pp:
            return False
    for k, _ in _FIL_METRICAS:
        sel_ = f.get(k)
        if sel_ and rk.get(k) not in sel_:
            return False
    if f.get("perfil") and d.get("perfil") not in f["perfil"]:
        return False
    pmin, pmax = f.get("peso", (None, None))
    if pmin is not None and (d.get("peso") is None or d["peso"] < pmin):
        return False
    if pmax is not None and (d.get("peso") is None or d["peso"] > pmax):
        return False
    rmin, rmax = f.get("rec_faixa", (None, None))
    if rmin is not None or rmax is not None:
        if d.get("rec") is None:
            return False
        if rmin is not None and d["rec"] < rmin:
            return False
        if rmax is not None and d["rec"] > rmax:
            return False
    if (d.get("conf") or 0) < f.get("conf_min", 0):
        return False
    return True


def painel_filtro(lista, data_str, classe_in, dist_in, pp_in):
    st.markdown("### 🔎 Filtro de galgos")
    st.caption("Escolha as características (pode marcar mais de uma em cada). Os filtros se combinam (E). "
               "As posições são do galgo **dentro da própria corrida** (1º = melhor; em Recup. 1º = maior recuperação). "
               "Campo vazio = sem filtro.")
    pos = [1, 2, 3, 4, 5, 6]
    f = {}
    cols = st.columns(4)
    for i, (k, nome) in enumerate(_FIL_METRICAS):
        with cols[i % 4]:
            f[k] = st.multiselect(nome, pos, key=f"fil_{k}", format_func=lambda x: f"{x}º")
    rmin_, rmax_ = st.slider("Recup. média — margem (%)", -50, 50, (-50, 50), step=1, key="fil_rec_faixa",
                             help="Recuperação média em % (positivo = ganha posições na corrida). "
                                  "Nas pontas (-50 / 50) não há limite.")
    f["rec_faixa"] = (rmin_ if rmin_ > -50 else None, rmax_ if rmax_ < 50 else None)
    f["pp"] = st.multiselect("Post Pick", _PP_OPCOES, key="fil_pp",
                             help="Escolha 'Fora do Post Pick' para galgos que o mercado não colocou. "
                                  "Corridas sem Post Pick conhecido ficam de fora quando este filtro está ativo.")
    c1, c2, c3 = st.columns(3)
    with c1:
        f["perfil"] = st.multiselect("Perfil", ["Limpo", "Irregular", "Trombador"], key="fil_perfil")
    with c2:
        pmin, pmax = st.slider("Peso (kg)", 20.0, 40.0, (20.0, 40.0), step=0.5, key="fil_peso")
        f["peso"] = (pmin if pmin > 20.0 else None, pmax if pmax < 40.0 else None)
    with c3:
        f["conf_min"] = st.slider("Confiança mínima (%)", 0, 100, 0, step=5, key="fil_conf")

    cache = st.session_state.setdefault("fil_dados", {})
    chave = f"{data_str}|{len(lista)}|{lista[0]['id'] if lista else ''}|{classe_in}|{dist_in}|{pp_in}"
    dados = cache.get(chave)
    ja = len(dados) if dados else 0
    st.markdown("---")
    b1, b2 = st.columns([1, 3])
    with b1:
        carregar = st.button(f"⚙️ Analisar {len(lista)} corridas" if not dados else "🔄 Reanalisar", key="fil_carregar")
    with b2:
        if dados is None:
            st.caption("Primeiro analise as corridas do dia (respeita o filtro de Pistas da barra lateral). "
                       "Depois, mudar os filtros é instantâneo.")
        else:
            st.caption(f"{ja} corridas analisadas.")
    if carregar:
        dados = {}
        barra = st.progress(0.0, text="Analisando corridas...")
        for i, c in enumerate(lista):
            try:
                p = preparar(c["id"], data_str, c, classe_in, dist_in, pp_in, so_antes=_ja_correu(c, data_str))
            except Exception:
                p = None
            if p:
                dados[c["id"]] = (c, p, _ranks_corrida(p["ds"]))
            barra.progress((i + 1) / max(len(lista), 1), text=f"Analisando {i + 1}/{len(lista)}")
        barra.empty()
        cache.clear()
        cache[chave] = dados
        st.rerun()
    if not dados:
        return

    ativo = any(f.get(k) for k, _ in _FIL_METRICAS) or f["perfil"] or f["pp"] or f["peso"] != (None, None) or f["rec_faixa"] != (None, None) or f["conf_min"] > 0
    if not ativo:
        st.info("Defina pelo menos um filtro para ver as corridas.")
        return
    achadas, total = 0, 0
    blocos = []
    for c, p, rk in sorted(dados.values(), key=lambda x: (x[0]["hora"], x[0]["pista"])):
        pp_l = [int(x) for x in re.findall(r"[1-6]", str(p.get("pp") or ""))]
        bons = [d for d in sorted(p["ds"], key=lambda d: d["trap"]) if _passa_filtro(d, rk.get(d["trap"], {}), f, pp_l)]
        if not bons:
            continue
        achadas += 1
        total += len(bons)
        linhas = []
        for d in bons:
            r = rk[d["trap"]]
            linhas.append([dib.trap_label(d), dib.nome_marcado(d) + dib.brt_html(d),
                           f"{r.get('overall', '-')}º", dib.perfil_pilula(d["perfil"]),
                           (f"{pp_l.index(d['trap']) + 1}º" if d["trap"] in pp_l else ("fora" if pp_l else "-")), dib.peso_txt(d),
                           *[(f"{r[k]}º · {d[k]:.{3 if k.startswith('cons') else 2}f}" if r.get(k) and d.get(k) is not None else "-")
                             for k in ("split", "time", "cons_split", "cons_time", "msplit", "mtime", "tadj", "rec")],
                           f"{d['conf']:.0f}%"])
        tab = dib.tbl(["Trap", "Galgo", "Overall", "Perfil", "Post<br>Pick", "Peso", "Melhor<br>Split", "Melhor<br>Time",
                       "Cons.<br>Split", "Cons.<br>Time", "Média<br>Split", "Média<br>Time", "Tadj", "Recup.<br>Média", "Conf."],
                      linhas, sticky=2, w1=64, w2=125)
        blocos.append((c, p, tab))
    st.success(f"{total} galgos em {achadas} corridas (de {len(dados)} analisadas).")
    for c, p, tab in blocos:
        st.markdown(f"**{c['pista']} {c['hora']} (BR {hora_br(c['hora'], True)}) · Race {c.get('num', '')} · "
                    f"{p['classe']} · {int(p['dist'])}m**")
        st.markdown(tab, unsafe_allow_html=True)
    fixar_colunas()


# ====================================================================== SITE NOVO (dez/2026)
# O Racing Post refez o site (Next.js). Estas definições SUBSTITUEM as antigas (blocks.sd) e usam dib_site.py.
import dib_site
import copy as _copy


def _gt(u, t=20):
    return http().get(u, timeout=t)


_SLUGS = {}          # data -> {id da corrida: slug da pista}
_LISTA_C = {}        # data -> (hora, (corridas, tentativas, primeira))
_META_DIA = {}       # data -> {(slug, hora): (classe, distancia)}
_CARTAO_C = {}       # "id|data" -> (hora, resultado do extrair)


def _achar_slug(race_id, data_str):
    if str(race_id) not in _SLUGS.get(data_str, {}):
        try:
            buscar_lista(data_str, "")
        except Exception:
            pass
    return _SLUGS.get(data_str, {}).get(str(race_id), "")


def buscar_lista(data_str, url_custom=""):
    ent = _LISTA_C.get(data_str)
    if ent and time.time() - ent[0] < 60 and ent[1][0]:
        return _copy.deepcopy(ent[1])
    corridas, tent, prim = dib_site.lista_dia(data_str, _gt)
    if corridas:
        _SLUGS[data_str] = {c["id"]: c["slug"] for c in corridas}
        meta = _META_DIA.setdefault(data_str, {})
        t0 = time.time()
        for slug in sorted({c["slug"] for c in corridas}):
            if any((slug, c["hora"]) in meta for c in corridas if c["slug"] == slug):
                continue
            if time.time() - t0 > 25:
                break
            try:
                dib_site.completar_meta_pista(corridas, data_str, slug, _gt)
            except Exception:
                pass
            for c in corridas:
                if c["slug"] == slug and c["grade"]:
                    meta[(slug, c["hora"])] = (c["grade"], c["dist"])
        for c in corridas:
            g = meta.get((c["slug"], c["hora"]))
            if g and not c["grade"]:
                c["grade"], c["dist"] = g
        _LISTA_C[data_str] = (time.time(), (corridas, tent, prim))
    return _copy.deepcopy((corridas, tent, prim))


def _extrair_cartao(race_id, r_date, slug=""):
    """Cartão + ficha de cada galgo (guardado 5 min). Levanta erro com o motivo se falhar."""
    chave = f"{race_id}|{r_date}"
    ent = _CARTAO_C.get(chave)
    if ent and time.time() - ent[0] < 300:
        return ent[1]
    slug = slug or _achar_slug(race_id, r_date)
    if not slug:
        raise RuntimeError("não achei a pista desta corrida na lista do dia")
    res = dib_site.extrair_novo(race_id, r_date, slug, _gt)
    _CARTAO_C[chave] = (time.time(), res)
    return res


def _extrair_para_preparar(race_id, r_date, c, silencioso=False):
    try:
        return _extrair_cartao(race_id, r_date, (c or {}).get("slug", ""))
    except Exception as e:
        dib.ULTIMO_ERRO_EXTRAIR[0] = f"{type(e).__name__}: {e}"
        if not silencioso:
            st.error(f"Erro ao ler a corrida no site novo: {e}")
        return None


def _resultado_do_form(race_id, data_str, fresco=False):
    slug = _achar_slug(race_id, data_str)
    if not slug:
        return []
    try:
        return dib_site.resultado_novo(race_id, data_str, slug, _gt)[0]
    except Exception:
        return []


def buscar_resultado(race_id, data_str, track_id="", r_time=""):
    slug = _achar_slug(race_id, data_str)
    linhas, det = ([], "sem pista") if not slug else dib_site.resultado_novo(race_id, data_str, slug, _gt)
    tent = [{"Status": det, "Galgos": len(linhas), "Endereço": f"/results/{data_str}/{slug}/{race_id}"}]
    return linhas, tent, {"json": "", "clip": ""}


def _preencher_split(real, c):
    return real       # o resultado do site novo já traz o split (coluna Sect)


def buscar_post_pick(race_id, data_str):
    return "", []     # o Post Pick do site antigo não existe mais; o site novo ainda não foi mapeado


def _dogs_da_corrida(race_id, data_str):
    try:
        dogs = _extrair_cartao(race_id, data_str)[0]
    except Exception:
        return []
    return [{"trap": d["trap"], "nome": d["name"], "dog_id": ""} for d in dogs if d["name"] != "vacant"]


@st.cache_data(ttl=120, show_spinner=False)
def buscar_replay(clip, race_id, data_str, track_id="", r_time=""):
    url, det = dib_site.replay_novo(race_id, _gt)
    return url, [{"Status": "-", "Amostra": det, "Endereço": f"/api/replay/{race_id}"}]


def mostrar_form(c):
    st.markdown(titulo_corrida(c, None, "📄 Form · "))
    try:
        dogs = _extrair_cartao(c["id"], c["data"], c.get("slug", ""))[0]
    except Exception as e:
        st.warning(f"Não consegui carregar o Form desta corrida: {e}")
        return
    heads = ["Data", "Pista", "Dis", "Trp", "Split", "Bends", "Fin", "By", "Win/Sec", "Remarks", "WnTm", "Gng", "Wght", "SP", "Grade", "CalTm"]
    for dog in dogs:
        if dog["name"] == "vacant":
            continue
        st.markdown(f"{badge(dog['trap'])} **{dog['name']}**" + (f" · {dog['brt_txt']}" if dog.get("brt_txt") else ""), unsafe_allow_html=True)
        rows = []
        for n in dog["runs"]:
            rows.append([n.get("data_txt") or n["date_str"], n["track"], f"{int(n['dist'])}m" if n["dist"] else "", n["trap"] or "",
                         n["split"] or "", n["bends"], n.get("pos_txt", ""), n.get("by_txt", ""), n.get("winsec", ""), n["remarks"],
                         n["wntm"] or "", n["gng"], n["weight"] or "", n.get("sp", ""), n["grade"], n["caltm"] or ""])
        if rows:
            tabela_html(heads, rows)
        else:
            st.caption("Sem corridas anteriores.")


def autoteste_site_novo(data_str):
    """Roda o leitor novo ao vivo e mostra o que ele entendeu (e trechos do site quando não entende)."""
    L, t0 = [], time.time()
    corridas, tent, _ = dib_site.lista_dia(data_str, _gt)
    L.append(f"LISTA: {len(corridas)} corridas, {len({c['slug'] for c in corridas})} pistas | status {tent[0]['Status']}")
    for c in corridas[:3]:
        L.append("  " + str(c))
    if not corridas:
        return "\n".join(L)
    slug0 = corridas[0]["slug"]
    r = _gt(f"{BASE}/racecards/{data_str}/{slug0}")
    if r is not None:
        T = dib_site.texto(r.text)
        n = dib_site.completar_meta_pista(corridas, data_str, slug0, _gt)
        L.append(f"PAGINA DA PISTA /racecards/{data_str}/{slug0}: status {r.status_code}, {len(r.text)} bytes, classe/distância lidas: {n}")
        j = T.find("Grade")
        L.append("  TEXTO (trecho com 'Grade'): " + (T[max(0, j - 250):j + 450] if j >= 0 else T[900:1700]))
        L.append("  ex.: " + str([c for c in corridas if c["slug"] == slug0][:2]))
    cartao = next((c for c in corridas if not c["feita"]), None)
    feita = next((c for c in corridas if c["feita"]), None)
    if cartao:
        try:
            dogs, meta, mi = dib_site.extrair_novo(cartao["id"], data_str, cartao["slug"], _gt)
            L.append(f"CARTAO {cartao['pista']} {cartao['hora']} ({cartao['id']}): meta {mi}")
            for d in dogs:
                if d["name"] != "vacant":
                    ult = d["runs"][0] if d["runs"] else {}
                    L.append(f"  T{d['trap']} {d['name']} | {len(d['runs'])} corridas | BRT {d['brt']} {d['brt_txt']} | odds {d['odds_pre']} | última: "
                             f"{ {k: ult.get(k) for k in ('date_str', 'track', 'dist', 'grade', 'split', 'bends', 'fin', 'caltm', 'remarks')} }")
        except Exception as e:
            L.append(f"CARTAO {cartao['id']}: ERRO {type(e).__name__}: {e}")
    if feita:
        try:
            lin, det = dib_site.resultado_novo(feita["id"], data_str, feita["slug"], _gt)
            L.append(f"RESULTADO {feita['pista']} {feita['hora']} ({feita['id']}): {len(lin)} linhas ({det})")
            for x in lin:
                L.append("  " + str(x))
            if not lin:
                rr = _gt(f"{BASE}/results/{data_str}/{feita['slug']}/{feita['id']}")
                T = dib_site.texto(rr.text) if rr is not None else ""
                j = T.find("Finishing order")
                L.append("  TEXTO: " + T[j:j + 1500])
                trs = re.findall(r"<tr\b.*?</tr>", rr.text or "", re.S)[:3] if rr is not None else []
                for tr in trs:
                    L.append("  <tr>: " + re.sub(r"\s+", " ", tr)[:700])
            L.append("REPLAY: " + str(dib_site.replay_novo(feita["id"], _gt))[:200])
        except Exception as e:
            L.append(f"RESULTADO: ERRO {type(e).__name__}: {e}")
    L.append(f"(duração {time.time() - t0:.0f}s)")
    return "\n".join(L)
# ====================================================================== FIM SITE NOVO


def main():
    worker_acomp()          # inicia o acompanhamento em segundo plano (uma vez por servidor)
    dib_ui.aplicar_tema()
    st.markdown(_CSS_SIDEBAR, unsafe_allow_html=True)
    # a página principal começa direto na análise (o logo agora fica no topo do menu lateral; o espaço do topo já é pequeno em dib_ui)
    with st.sidebar:
        dib.mostrar_logo()  # logo no topo do menu lateral (fundo branco no tema claro, preto no escuro; assets/logo_*.jpg)
        st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)   # respiro: sem isso o logo cobre a primeira linha do menu
        modo_txt = st.radio("Ver", ["🏁 Corridas", "🔎 Filtro"], horizontal=True, label_visibility="collapsed")
        modo = "fil" if "Filtro" in modo_txt else "ana"
    with st.sidebar:
        data = st.date_input("Data", value=agora_uk().date())
        data_str = data.strftime("%Y-%m-%d")
        ocultar = st.checkbox("Ocultar corridas já realizadas", value=True) if modo == "ana" else False
        with st.expander("⚙️ Ajustes (opcional)"):
            classe_in = st.text_input("Classe (vazio = da lista)", value="")
            dist_in = st.number_input("Distância (m) - 0 = da lista", value=0, step=10)
            pp_in = st.text_input("Post Pick (ex: 1-2-3)", value="")
            url_custom = st.text_input("Endereço da lista (use {data})", value="")
        corridas, tentativas, primeira = buscar_lista(data_str, url_custom)
        memoria = st.session_state.setdefault("lista_ok", {})
        if corridas:
            memoria[data_str] = corridas
        elif data_str in memoria:
            corridas = memoria[data_str]
            st.caption("⚠️ Usando a última lista carregada (o site não respondeu agora).")
        if not corridas and any(t.get("Status") in (403, 406) for t in tentativas):
            st.error("O site recusou o acesso (bloqueio Anti-Bot). Costuma ser bloqueio temporário. "
                     "Espere alguns minutos, escolha o dia anterior ou toque em Tentar de novo.")
        if st.button("🔄 Recarregar lista"):
            buscar_lista.clear()
            st.rerun()
        sel = st.session_state.get("sel")
        if not corridas:
            st.warning("Não consegui carregar a lista. Veja o diagnóstico abaixo.")
        if corridas:
            pistas = sorted({c["pista"] for c in corridas})
            filtro = st.multiselect("Pistas (vazio = todas)" if modo != "fil" else "Limitar a pistas (opcional)", pistas, key="pistas_sel")
            if modo == "fil":
                st.caption("👉 Os filtros de galgos ficam na tela principal. Feche este menu (setas «) para vê-los.")
            lista = [c for c in corridas if not filtro or c["pista"] in filtro]
            hoje = data == agora_uk().date()
            limite = agora_uk().strftime("%H:%M")
            if modo == "ana" and ocultar and hoje:
                lista = [c for c in lista if c["hora"] >= limite]
            st.caption(f"{len(lista)} corridas · horário da pista (Brasil = −3h)")
            for c in ([] if modo == "fil" else lista):
                ativo = bool(sel and sel.get("id") == c["id"] and sel.get("modo") == modo)
                rotulo = f"{'▶ ' if ativo else ''}{c['hora']} (BR {hora_br(c['hora'], True)}) · {c['pista']} R{c['num'] or '?'} · " \
                         f"{c['grade'] or '?'} · {c['dist'] or '?'}m"
                st.button(rotulo, key=f"{modo}_{c['id']}", use_container_width=True,
                          on_click=escolher, args=(c, data_str, modo))

        with st.expander("🔎 Diagnóstico da lista"):
            st.dataframe(pd.DataFrame(tentativas), use_container_width=True, hide_index=True)
            if not corridas and primeira is not None:
                st.caption("Resposta recebida:")
                st.json(primeira if len(str(primeira)) < 6000 else {"(cortado)": str(primeira)[:6000]})
        with st.expander("🔬 Site novo: testar o leitor"):
            st.caption("O Racing Post refez o site. Toque no botão, espere cerca de 1 minuto e copie o relatório para o chat.")
            if st.button("🔬 Testar agora", key="btn_site_novo"):
                with st.spinner("Testando o leitor do site novo..."):
                    st.session_state["rel_site_novo"] = autoteste_site_novo(data_str)
            if st.session_state.get("rel_site_novo"):
                st.code(st.session_state["rel_site_novo"], language=None)
        with st.expander("🔗 Usar link manual"):
            link = st.text_input("Link da corrida", placeholder="Cole o link aqui...")
            if st.button("Analisar link") and link:
                rid = re.search(r"race_id=(\d+)", link)
                rd = re.search(r"r_date=([\d-]+)", link)
                _mn = re.search(r"/(?:racecards|results)/(\d{4}-\d{2}-\d{2})/([a-z0-9-]+)/(\d+)", link)
                if _mn:
                    rid, rd = re.search(r"(\d+)$", _mn.group(3)), re.search(r"([\d-]+)", _mn.group(1))
                tid_m = re.search(r"track_id=(\d+)", link)
                rt_m = re.search(r"r_time=(\d{1,2}(?::|%3A)\d{2})", link)
                if rid and rd:
                    escolher({"id": rid.group(1), "hora": (rt_m.group(1).replace("%3A", ":") if rt_m else ""),
                              "pista": "", "num": "", "grade": "", "dist": 0,
                              "tid": (tid_m.group(1) if tid_m else ""), "slug": (_mn.group(2) if _mn else "")},
                             rd.group(1), "ana")
                    st.rerun()
                else:
                    st.error("Link inválido: precisa ter race_id e r_date.")

    worker_acomp()["uso"] = time.time()     # você está usando o app: a thread de fundo espera para não competir pelo site
    if modo != "fil":
        st.session_state["modo_ant"] = modo
    if modo == "fil":
        if st.session_state.get("modo_ant") != "fil":
            fechar_sidebar()  # no celular o menu cobre a tela: fecha para mostrar os filtros
        st.session_state["modo_ant"] = "fil"
        painel_filtro(lista if corridas else [], data_str, classe_in, dist_in, pp_in)
        return

    sel = st.session_state.get("sel")
    if sel:
        if st.session_state.pop("fechar", False):
            fechar_sidebar()   # recolhe o menu já, antes da análise carregar, para a tela abrir direto na corrida
        # só a vista escolhida é executada (com abas, a Análise e o Form rodavam juntos e o Form pedia o site de novo)
        _nomes = ["📋 Análise", "📄 Form"]
        _vista = st.radio("Vista", _nomes, horizontal=True, key="vista_ana", label_visibility="collapsed")
        if _vista == _nomes[1]:
            mostrar_form(sel)
        else:
            analisar(sel, classe_in, dist_in, pp_in)


if not _HEADLESS:
    main()

