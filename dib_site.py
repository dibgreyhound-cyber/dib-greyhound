# -*- coding: utf-8 -*-
"""Leitor do Racing Post Greyhound Bet (Next.js) - v12.4 (Decodo Web Data API).

- v12.4: completar_meta_pista REAL + semáforo configurável (default 4; use env DIB_DECODO_CONC p/ ajustar).
- Corrige a extração de classe (grade) e distância no cartão da corrida.
- Não preenche grade com '?' na lista (evita quebrar o filtro de classe no dib_core).
"""
import os as _os
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import re, json, time, html as _html, threading
from datetime import datetime
from html.parser import HTMLParser
import requests as _requests

BASE = "https://greyhoundbet.racingpost.com"
DECODO_URL = "https://data.decodo.com/v1/scrape"

_MES = {m: i + 1 for i, m in enumerate(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])}
_MES_N = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

_CHAVE_FALLBACK = "4dd04f64978897cae957edb049c65356ee84e093add48f164c3fc44086051b31"


def _ler_decodo_key():
    try:
        import streamlit as _st
        k = str(_st.secrets.get("DECODO_API_KEY", "") or "").strip()
        if k:
            return k
    except Exception:
        pass
    k = (_os.environ.get("DECODO_API_KEY") or "").strip()
    if k:
        return k
    base = _os.path.dirname(_os.path.abspath(__file__))
    for p in (
        _os.path.join(base, ".decodo_key"),
        _os.path.join(_os.getcwd(), ".decodo_key"),
        "/workspaces/dib-greyhound/.decodo_key",
    ):
        try:
            if _os.path.isfile(p):
                t = open(p, encoding="utf-8").read().strip()
                if t:
                    return t
        except Exception:
            pass
    return _CHAVE_FALLBACK

_DECODO_KEY = _ler_decodo_key()
FASTLY_STATUS = {
    "ok": bool(_DECODO_KEY),
    "cookies": 0,
    "ts": time.time(),
    "erro": "" if _DECODO_KEY else "DECODO_API_KEY ausente",
    "pw_path": "decodo",
    "mode": "decodo-webdata",
}

# v12.4: semáforo configurável. Antes era fixo em 2 (gargalo). Default 4.
# Ajuste via env DIB_DECODO_CONC se o plano do Decodo permitir mais (ex.: "6").
_SEM_DECODO = threading.Semaphore(int(_os.environ.get("DIB_DECODO_CONC", "4")))


class _Resp:
    def __init__(self, status_code, text=""):
        self.status_code = status_code
        self.text = text or ""
        self.content = self.text.encode("utf-8", "ignore")
        self.headers = {}

    def json(self):
        return json.loads(self.text)


class _DecodoGet:
    _is_decodo_wrapped = True

    def __init__(self, orig=None):
        self.orig = orig

    def __call__(self, url, **kw):
        if not url.startswith(BASE):
            return self.orig(url, **kw) if self.orig else _Resp(0, "")
        chave = _DECODO_KEY or _ler_decodo_key()
        if not chave:
            FASTLY_STATUS.update({"ok": False, "erro": "DECODO_API_KEY ausente"})
            return _Resp(0, "DECODO_API_KEY ausente")
        timeout = kw.get("timeout", 90)
        body = {"url": url}
        if "/api/" not in url:
            body["headless"] = "html"
        headers = {
            "Authorization": "Bearer " + chave,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        try:
            with _SEM_DECODO:
                r = _requests.post(DECODO_URL, headers=headers, json=body, timeout=timeout)
            if r.status_code != 200:
                FASTLY_STATUS.update({"ok": False, "ts": time.time(), "erro": f"Decodo HTTP {r.status_code}: {r.text[:160]}"})
                return _Resp(r.status_code, r.text)
            try:
                js = r.json()
            except Exception:
                js = {}
            res = (js.get("results") or [{}])[0]
            content = res.get("content") or ""
            st = res.get("status_code") or 200
            if "client challenge" in content[:3000].lower():
                FASTLY_STATUS.update({"ok": False, "ts": time.time(), "erro": "Decodo devolveu Client Challenge"})
            else:
                FASTLY_STATUS.update({"ok": True, "cookies": 1, "ts": time.time(), "erro": ""})
            return _Resp(int(st), content)
        except Exception as e:
            FASTLY_STATUS.update({"ok": False, "ts": time.time(), "erro": f"{type(e).__name__}: {e}"})
            return _Resp(0, str(e))


def _wrap_get(get=None):
    if get is not None and getattr(get, "_is_decodo_wrapped", False):
        return get
    return _DecodoGet(get)


def texto(h):
    h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", h or "")
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", _html.unescape(h)).strip()


def payload(h):
    partes = []
    for m in re.finditer(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', h or "", re.S):
        raw = m.group(1)
        try:
            partes.append(json.loads('"' + raw + '"'))
        except Exception:
            try:
                partes.append(raw.encode("utf-8", "ignore").decode("unicode_escape"))
            except Exception:
                pass
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h or "", re.S)
    if m:
        partes.append(m.group(1))
    return "".join(partes)


def array_apos(p, chave, inicio=0):
    m = re.search(r'"%s"\s*:\s*\[' % re.escape(chave), p[inicio:])
    if not m:
        return None
    i = inicio + m.start()
    j = p.index("[", i)
    d, k, em_txt, esc = 0, j, False, False
    while k < len(p):
        c = p[k]
        if em_txt:
            if esc: esc = False
            elif c == "\\": esc = True
            elif c == '"': em_txt = False
        else:
            if c == '"': em_txt = True
            elif c == "[": d += 1
            elif c == "]":
                d -= 1
                if d == 0: break
        k += 1
    try:
        return json.loads(p[j:k + 1])
    except Exception:
        return None


def todos_arrays(p, chave):
    out, i = [], 0
    while True:
        m = re.search(r'"%s"\s*:\s*\[' % re.escape(chave), p[i:])
        if not m:
            break
        pos = i + m.start()
        a = array_apos(p, chave, pos)
        if isinstance(a, list):
            out.append(a)
        i = pos + 1
    return out


N_RUNS_MODELO = 5
NOME_DIAG = []


def _nome_galgo(rn, p):
    n = rn.get("dogName") or rn.get("name")
    if isinstance(rn.get("dog"), dict):
        n = n or rn["dog"].get("name") or rn["dog"].get
