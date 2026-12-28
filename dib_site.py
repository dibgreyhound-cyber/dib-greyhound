# -*- coding: utf-8 -*-
"""Leitor do Racing Post Greyhound Bet (Next.js) - v14.4 (curl_cffi + Playwright + proxy opcional + fallback HTML no .sd).

- v14.4: Playwright espera domcontentloaded + retry em page.content() (corrige erro de navegação/redirect);
         lista_dia também extrai corridas do payload quando meeting/blocks.sd devolve HTML em vez de JSON.
- v14.3: suporte opcional a proxy via env DIB_PROXY_URL; trata erro 406 no Playwright sem travar.
- v14.2: Post Pick no cartão/reunião.
- v14.1: Playwright headed sob xvfb com logs [PW].
- v14.0: curl_cffi + fallback Playwright.
"""
import os as _os
import queue
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import re, json, time, html as _html, threading
from datetime import datetime
from html.parser import HTMLParser

try:
    from curl_cffi import requests as _curl_requests
except Exception:
    _curl_requests = None

try:
    from playwright.sync_api import sync_playwright as _sync_playwright
    _TEM_PLAYWRIGHT = True
except Exception:
    _TEM_PLAYWRIGHT = False

BASE = "https://greyhoundbet.racingpost.com"

_MES = {m: i + 1 for i, m in enumerate(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])}
_MES_N = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

_SEM_CURL = threading.Semaphore(int(_os.environ.get("DIB_CURL_CONC", "10")))

_PW_COOKIES = None
_PW_COOKIES_TS = 0.0
_PW_LOCK = threading.Lock()

FASTLY_STATUS = {
    "ok": True, "cookies": 0, "ts": time.time(), "erro": "",
    "pw_path": "curl_cffi", "mode": "curl_cffi-direct",
    "ultima_ms": None, "ultimo_url": "", "ultimo_status": None, "ultimo_texto": "",
}


class _Resp:
    def __init__(self, status_code, text="", headers=None):
        self.status_code = status_code
        self.text = text or ""
        self.content = self.text.encode("utf-8", "ignore")
        self.headers = headers or {}

    def json(self):
        return json.loads(self.text)


def _proxy_url():
    return (_os.environ.get("DIB_PROXY_URL") or "").strip()


def _parece_desafio(r):
    if r is None:
        return True
    st = getattr(r, "status_code", 0)
    if st in (403, 406, 429, 580, 503) or st == 0:
        return True
    txt = r.text or ""
    tl = txt.lstrip()
    if tl.startswith("{") or tl.startswith("["):
        return False
    if "__next_f" in txt or "__NEXT_DATA__" in txt:
        return False
    head = txt[:4000]
    if re.search(r"(?i)<title[^>]*>\s*(Client Challenge|403|Forbidden|Blocked|Access Denied|Attention Required|Just a moment|Fastly)\s*</title>", head):
        return True
    if "cf-chl" in txt or "challenge-platform" in txt.lower() or "client challenge" in head.lower():
        return True
    if "Content-Security-Policy" in head and "sha256-" in head and len(txt) < 5000:
        return True
    if len(txt) < 1500:
        return True
    tl_l = txt.lower()
    if ("<html" in tl_l or "<body" in tl_l) and ("racingpost" in tl_l or "greyhound" in tl_l or "racecard" in tl_l):
        return False
    if len(txt) >= 5000:
        return False
    return True


def _ler_conteudo_pw(page, tentativas=5):
    """Lê page.content() aguardando o DOM/navegação assentar (evita erro 'page is navigating')."""
    txt = ""
    for t in range(tentativas):
        try:
            page.wait_for_load_state("domcontentloaded", timeout=10000)
        except Exception:
            pass
        page.wait_for_timeout(1200 + t * 800)
        try:
            txt = page.content()
            if txt and not _parece_desafio(_Resp(200, txt)):
                return txt
        except Exception as e:
            print(f"[PW] content() tentativa {t+1} falhou: {type(e).__name__}", flush=True)
    return txt


def _resolver_com_playwright(url, headers=None, timeout=60):
    global _PW_COOKIES, _PW_COOKIES_TS
    if not _TEM_PLAYWRIGHT:
        print("[PW] Playwright não instalado", flush=True)
        return None
    with _PW_LOCK:
        if _PW_COOKIES and time.time() - _PW_COOKIES_TS < 10:
            print("[PW] cookies recentes, pulando", flush=True)
            return None
        try:
            print(f"[PW] iniciando para {url}", flush=True)
            env_hl = _os.environ.get("DIB_PW_HEADLESS")
            headless = (env_hl == "1") if env_hl is not None else not bool(_os.environ.get("DISPLAY"))
            print(f"[PW] headless={headless} DISPLAY={_os.environ.get('DISPLAY', '')!r}", flush=True)

            proxy = _proxy_url()
            launch_kwargs = {
                "headless": headless,
                "args": [
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--disable-gpu",
                    "--disable-blink-features=AutomationControlled",
                    "--window-size=1366,768",
                ],
            }
            if proxy:
                launch_kwargs["proxy"] = {"server": proxy}
                print(f"[PW] usando proxy {proxy[:40]}...", flush=True)

            with _sync_playwright() as p:
                browser = p.chromium.launch(**launch_kwargs)
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    locale="en-GB",
                    viewport={"width": 1366, "height": 768},
                )
                context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                page = context.new_page()

                is_api = (".sd?" in url or "/api/" in url or url.endswith(".json"))
                txt = ""
                try:
                    if is_api:
                        page.goto(BASE + "/", wait_until="domcontentloaded", timeout=timeout * 1000)
                        c_ = _ler_conteudo_pw(page, tentativas=6)
                        print(f"[PW] home len={len(c_)}", flush=True)
                        hdrs = dict(headers or {})
                        txt = page.evaluate("""async ([u, h]) => {
                            const r = await fetch(u, {headers: h, credentials: 'include'});
                            return await r.text();
                        }""", [url, hdrs])
                        if _parece_desafio(_Resp(200, txt)):
                            print(f"[PW] fetch API ainda desafio, len={len(txt)}", flush=True)
                        else:
                            print(f"[PW] fetch API ok, len={len(txt)}", flush=True)
                    else:
                        page.goto(url, wait_until="domcontentloaded", timeout=timeout * 1000)
                        txt = _ler_conteudo_pw(page, tentativas=6)
                        if _parece_desafio(_Resp(200, txt)):
                            tit = re.search(r"<title[^>]*>(.*?)</title>", txt, re.I)
                            print(f"[PW] ainda desafio, len={len(txt)} titulo={tit.group(1) if tit else ''}", flush=True)
                        else:
                            print(f"[PW] página ok, len={len(txt)}", flush=True)
                except Exception as nav_e:
                    print(f"[PW] erro de navegação (ignorado): {type(nav_e).__name__}: {str(nav_e)[:120]}", flush=True)
                    try:
                        txt = _ler_conteudo_pw(page, tentativas=2)
                    except Exception:
                        txt = ""

                cookies = context.cookies()
                print(f"[PW] cookies obtidos: {len(cookies)} -> {[c['name'] for c in cookies]}", flush=True)
                browser.close()

                if cookies:
                    _PW_COOKIES = cookies
                    _PW_COOKIES_TS = time.time()

                if not txt or _parece_desafio(_Resp(200, txt)):
                    FASTLY_STATUS.update({
                        "ok": False, "cookies": len(cookies), "ts": time.time(),
                        "erro": f"playwright: sem conteúdo válido (len={len(txt)})",
                        "pw_path": "playwright", "mode": "playwright-desafio",
                        "ultima_ms": None, "ultimo_url": url.replace(BASE, ""),
                        "ultimo_status": 200, "ultimo_texto": (txt or "")[:300].replace("\n", " "),
                    })
                    return None

                FASTLY_STATUS.update({
                    "ok": True, "cookies": len(cookies), "ts": time.time(), "erro": "",
                    "pw_path": "playwright", "mode": "playwright-chromium",
                    "ultima_ms": None, "ultimo_url": url.replace(BASE, ""),
                    "ultimo_status": 200, "ultimo_texto": (txt or "")[:300].replace("\n", " "),
                })
                return _Resp(200, txt)
        except Exception as e:
            print(f"[PW] ERRO: {type(e).__name__}: {e}", flush=True)
            FASTLY_STATUS.update({
                "ok": False, "ts": time.time(),
                "erro": f"playwright: {type(e).__name__}: {str(e)[:120]}",
                "pw_path": "playwright", "mode": "playwright-erro",
            })
            return None


class _CurlCffiGet:
    _is_decodo_wrapped = True
    MAX_RESERVA = 8

    def __init__(self, fallback=None, impersonate="chrome124"):
        self.fallback = fallback
        self.impersonate = impersonate
        self.pool = queue.LifoQueue()
        self.lock = threading.Lock()
        self.ult_pedido = 0.0
        self.rate = float(_os.environ.get("DIB_CURL_RATE", "0.35"))
        s = self._novo_session()
        if s is not None:
            self.pool.put(s)

    def _aplicar_cookies(self, s):
        if not _PW_COOKIES:
            return
        for c in _PW_COOKIES:
            try:
                s.cookies.set(c["name"], c["value"], domain=c.get("domain", ""), path=c.get("path", "/"))
            except Exception:
                try:
                    s.cookies.set(c["name"], c["value"])
                except Exception:
                    pass
        try:
            s._pw_ts = _PW_COOKIES_TS
        except Exception:
            pass

    def _novo_session(self):
        if _curl_requests is None:
            return None
        try:
            s = _curl_requests.Session(impersonate=self.impersonate)
            proxy = _proxy_url()
            if proxy:
                s.proxies = {"http": proxy, "https": proxy}
            self._aplicar_cookies(s)
            return s
        except Exception as e:
            FASTLY_STATUS.update({"ok": False, "ts": time.time(),
                                  "erro": f"curl_cffi init: {type(e).__name__}: {str(e)[:90]}"})
            return None

    def _emprestar(self):
        try:
            s = self.pool.get_nowait()
        except queue.Empty:
            return self._novo_session()
        if s is None:
            return self._novo_session()
        if _PW_COOKIES and getattr(s, "_pw_ts", 0) != _PW_COOKIES_TS:
            self._aplicar_cookies(s)
        return s

    def _devolver(self, s):
        if s is None:
            return
        try:
            if self.pool.qsize() < self.MAX_RESERVA:
                self.pool.put(s)
        except Exception:
            pass

    def _limpar_pool(self):
        try:
            while True:
                self.pool.get_nowait()
        except queue.Empty:
            pass
        s = self._novo_session()
        if s is not None:
            self.pool.put(s)

    def _request(self, url, headers=None, timeout=30):
        s = self._emprestar()
        if s is None:
            return _Resp(0, "curl_cffi indisponível")
        try:
            with _SEM_CURL:
                resp = s.get(url, headers=headers, timeout=timeout)
            return _Resp(getattr(resp, "status_code", 0), resp.text or "", dict(getattr(resp, "headers", {}) or {}))
        except Exception as e:
            return _Resp(0, f"{type(e).__name__}: {e}")
        finally:
            self._devolver(s)

    def _atualizar_status(self, r, url, t0):
        status = getattr(r, "status_code", 0)
        txt = getattr(r, "text", "") or ""
        dur_ms = int((time.time() - t0) * 1000)
        ok = not _parece_desafio(r)
        FASTLY_STATUS.update({
            "ok": ok, "cookies": len(_PW_COOKIES or []), "ts": time.time(),
            "erro": "" if ok else f"HTTP {status} (curl_cffi)",
            "pw_path": "curl_cffi", "mode": "curl_cffi-direct",
            "ultima_ms": dur_ms, "ultimo_url": url.replace(BASE, ""),
            "ultimo_status": status, "ultimo_texto": txt[:300].replace("\n", " "),
        })

    def __call__(self, url, headers=None, timeout=30, **kw):
        if not url.startswith(BASE):
            return self.fallback(url, headers=headers, timeout=timeout, **kw) if self.fallback else _Resp(0, "")
        with self.lock:
            esp = self.rate - (time.time() - self.ult_pedido)
            if esp > 0:
                time.sleep(esp)
            self.ult_pedido = time.time()

        t0 = time.time()
        r = self._request(url, headers=headers, timeout=timeout)
        if not _parece_desafio(r):
            self._atualizar_status(r, url, t0)
            return r

        print(f"[CURL] desafio em {url.replace(BASE, '')} (status={r.status_code}, len={len(r.text)}), chamando Playwright...", flush=True)
        r_pw = _resolver_com_playwright(url, headers=headers, timeout=max(timeout, 60))
        if r_pw is not None and not _parece_desafio(r_pw):
            self._limpar_pool()
            self._atualizar_status(r_pw, url, t0)
            return r_pw

        if _PW_COOKIES and time.time() - _PW_COOKIES_TS < 15:
            self._limpar_pool()
            r = self._request(url, headers=headers, timeout=timeout)
            if not _parece_desafio(r):
                self._atualizar_status(r, url, t0)
                return r

        for espera in (2.0, 5.0):
            time.sleep(espera)
            self._limpar_pool()
            r = self._request(url, headers=headers, timeout=timeout)
            if not _parece_desafio(r):
                self._atualizar_status(r, url, t0)
                return r

        self._atualizar_status(r, url, t0)
        return r


_CURL_DEFAULT = None


def _wrap_get(get=None):
    if get is not None and getattr(get, "_is_decodo_wrapped", False):
        return get
    if get is None:
        global _CURL_DEFAULT
        if _CURL_DEFAULT is None:
            _CURL_DEFAULT = _CurlCffiGet()
        return _CURL_DEFAULT
    return _CurlCffiGet(fallback=get)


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


N_RUNS_MODELO = 15   # guarda mais corridas: o modelo filtra (classe, distância) e só então usa as 5 últimas
NOME_DIAG = []


def _nome_galgo(rn, p):
    n = rn.get("dogName") or rn.get("name")
    if isinstance(rn.get("dog"), dict):
        n = n or rn["dog"].get("name") or rn["dog"].get("dogName")
    if n: return str(n), "direto"
    did = str(rn.get("dogId") or "")
    if did:
        m = re.search(r'"dogId"\s*:\s*"?%s"?[^{}]{0,400}?"(?:dogName|name)"\s*:\s*"([^"]+)"' % re.escape(did), p) or \
            re.search(r'"(?:dogName|name)"\s*:\s*"([^"]+)"[^{}]{0,400}?"dogId"\s*:\s*"?%s"?' % re.escape(did), p)
        if m: return m.group(1), "payload"
    sl = str(rn.get("dogSlug") or "")
    if sl: return " ".join(w.capitalize() for w in sl.split("-")), "slug"
    return "Desconhecido", "nenhum"


class _Tabelas(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tabelas, self._t, self._lin, self._cel, self._eh = [], None, None, None, False
    def handle_starttag(self, tag, attrs):
        if tag == "table": self._t = {"head": [], "rows": []}
        elif tag == "tr" and self._t is not None: self._lin = {"th": [], "td": []}
        elif tag in ("td", "th") and self._lin is not None: self._cel, self._eh = [], (tag == "th")
        elif tag in ("br", "p", "div") and self._cel is not None: self._cel.append(" ")
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._cel is not None and self._lin is not None:
            t = re.sub(r"\s+", " ", "".join(self._cel)).strip()
            self._lin["th" if self._eh else "td"].append(t)
            self._cel = None
        elif tag == "tr" and self._lin is not None and self._t is not None:
            if self._lin["th"] and not self._lin["td"]: self._t["head"] = self._lin["th"]
            elif self._lin["td"]: self._t["rows"].append(self._lin["td"] if not self._lin["th"] else self._lin["th"] + self._lin["td"])
            self._lin = None
        elif tag == "table" and self._t is not None:
            self.tabelas.append(self._t)
            self._t = None
    def handle_data(self, data):
        if self._cel is not None: self._cel.append(data)


def tabelas(h):
    p = _Tabelas()
    try: p.feed(h or "")
    except Exception: pass
    return p.tabelas


def _f(x):
    try:
        s = re.sub(r"[^\d.\-+]", "", str(x).strip().replace(",", "."))
        return float(s) if s not in ("", "+", "-", ".") else None
    except Exception: return None


def _int(x):
    m = re.search(r"\d+", str(x or ""))
    return int(m.group()) if m else None


def _hhmm(v):
    m = re.search(r"(\d{1,2}):(\d{2})", str(v or ""))
    return f"{int(m.group(1)):02d}:{m.group(2)}" if m else None


def _lengths(x):
    if x in (None, ""): return None
    s = str(x).strip().lower()
    words = {"shd": 0.1, "hd": 0.2, "nk": 0.3, "dist": 30.0, "dis": 30.0}
    if s in words: return words[s]
    s = s.replace("¼", ".25").replace("½", ".5").replace("¾", ".75")
    try: return float(s)
    except Exception: return None


AVISOS = []


def _data_iso(s):
    txt = str(s or "")
    m0 = re.search(r"(\d{2})/(\d{2})(\d{1,2})\s+([A-Za-z]{3})[a-z]*\s+(\d{4})", txt)
    if m0:
        mes0 = _MES.get(m0.group(4).title())
        if mes0 and int(m0.group(2)) == mes0:
            try:
                datetime(int(m0.group(5)), mes0, int(m0.group(1)))
                return f"{int(m0.group(5)):04d}-{mes0:02d}-{int(m0.group(1)):02d}"
            except ValueError: pass
    for m in re.finditer(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\s+(\d{4})", txt):
        mes = _MES.get(m.group(2).title())
        if not mes: continue
        dia, ano = int(m.group(1)), int(m.group(3))
        if dia > 31 or dia < 1:
            AVISOS.append(txt[:60]); dia = dia % 10
        try: datetime(ano, mes, dia)
        except ValueError:
            AVISOS.append(txt[:60]); continue
        return f"{ano:04d}-{mes:02d}-{dia:02d}"
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", txt)
    if m:
        try:
            datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            return m.group(0)
        except ValueError: pass
    return ""


def _grade_valido(g):
    if not g: return False
    g = str(g).strip().upper()
    if not g or g in ("?", "-", "N/A", "NA", "NULL", "NONE", "RACE", "TRIAL"):
        return False
    return bool(re.fullmatch(r'(?:A(?:1[0-1]|[1-9])|D[1-6]|S(?:10|[1-9])|T[1-4]|OR|HP|OPEN|MAIDEN|NOVICE|PUPPY|SPRINT|STANDARD|BITCHES|[A-Z]{1,2}[0-9]{1,2})', g))


def _grade_do_texto(t):
    if not t: return ""
    for pat in (r"Grade\s*[:\-]?\s*([A-Za-z0-9]{1,10})", r"\b(A(?:1[0-1]|[1-9])|D[1-6]|S(?:10|[1-9])|T[1-4]|OR|HP|Open|Maiden|Puppy|Sprint|Standard|Bitches)\b"):
        for m in re.finditer(pat, t, re.I):
            v = m.group(1).strip().upper()
            if _grade_valido(v):
                return v
    return ""


def _dist_do_texto(t):
    if not t: return 0
    for m in re.finditer(r"(\d{3,4})\s*m\b", t, re.I):
        d = int(m.group(1))
        if 200 <= d <= 1200:
            return d
    return 0


def _grade_do_payload(p):
    if not p: return ""
    for m in re.finditer(r'"([a-zA-Z0-9_\-]*(?:grade|class)[a-zA-Z0-9_\-]*)"\s*:\s*"([^"]+)"', p, re.I):
        v = m.group(2).strip().upper()
        if _grade_valido(v):
            return v
    for m in re.finditer(r"Grade\s*[:\-]?\s*([A-Za-z0-9]{1,10})", p, re.I):
        v = m.group(1).strip().upper()
        if _grade_valido(v):
            return v
    return ""


def _dist_do_payload(p):
    if not p: return 0
    for m in re.finditer(r'"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})', p, re.I):
        d = int(m.group(1))
        if 200 <= d <= 1200:
            return d
    return 0


def _hora_em_trecho(trecho):
    m = re.search(r"(?<!\d)([01]?\d|2[0-3]):([0-5]\d)(?!\d)", trecho or "")
    return f"{int(m.group(1)):02d}:{m.group(2)}" if m else ""


def _achar_corridas(h, data_str):
    achados = {}
    dt = re.escape(data_str)
    for m in re.finditer(r"<a\b([^>]*)>(.*?)</a>", h or "", re.S):
        attrs, inner = m.group(1), m.group(2)
        mh = re.search(r"href=[\"']/?(racecards|results)/%s/([a-z0-9-]+)/(\d+)" % dt, attrs)
        if not mh:
            continue
        kind, slug, rid = mh.group(1), mh.group(2), mh.group(3)
        al = re.search(r'aria-label="([^"]*)"', attrs)
        hora = _hhmm(al.group(1)) if al else ""
        if not hora:
            hora = _hora_em_trecho(re.sub(r"<[^>]+>", " ", inner))
        if not hora:
            ini = max(0, m.start() - 700)
            fim = min(len(h), m.end() + 700)
            hora = _hora_em_trecho(re.sub(r"<[^>]+>", " ", h[ini:fim]))
        if not hora:
            continue
        e = achados.setdefault(rid, {"id": rid, "hora": hora, "slug": slug, "feita": kind == "results"})
        if kind == "results":
            e["feita"] = True
    if achados:
        return achados
    bruto = (h or "").replace("\\/", "/").replace("\\u002F", "/")
    for m in re.finditer(r"(racecards|results)/%s/([a-z0-9-]+)/(\d{5,9})" % dt, bruto):
        kind, slug, rid = m.group(1), m.group(2), m.group(3)
        if rid in achados:
            achados[rid]["feita"] = achados[rid]["feita"] or kind == "results"
            continue
        ini = max(0, m.start() - 700)
        trecho = bruto[ini:m.end() + 700]
        hh = _hora_em_trecho(re.sub(r"<[^>]+>", " ", trecho))
        if not hh:
            continue
        achados[rid] = {"id": rid, "hora": hh, "slug": slug, "feita": kind == "results"}
    return achados


def _corridas_do_json(js, data_str):
    corridas = {}
    def walk(o, ctx):
        if isinstance(o, dict):
            pista = o.get("trackName") or o.get("track") or o.get("meetingName") or o.get("venue") or ctx.get("pista") or ""
            tid = o.get("trackId") or o.get("track_id") or o.get("trackID") or ctx.get("tid") or ""
            slug = o.get("trackSlug") or o.get("slug") or (str(pista).lower().replace(" ", "-") if pista else ctx.get("slug") or "")
            rid = o.get("raceId") or o.get("race_id") or o.get("rid")
            if rid and re.fullmatch(r"\d{4,9}", str(rid)):
                rid_s = str(rid)
                if rid_s not in corridas:
                    hora_raw = (o.get("raceDate") or o.get("offTime") or o.get("scheduledTime") or o.get("startsAt") or
                                o.get("raceTime") or o.get("time") or o.get("startTime") or "")
                    hora = _hhmm(hora_raw) or ""
                    num_raw = o.get("raceTitle") or o.get("raceNum") or o.get("raceNumber") or o.get("rNum") or o.get("number") or ""
                    num = re.search(r"\d+", str(num_raw))
                    num_s = num.group() if num else str(num_raw or "").strip()
                    grade = str(o.get("raceGrade") or o.get("raceClass") or o.get("grade") or o.get("class") or "").strip().upper()
                    if not _grade_valido(grade):
                        grade = ""
                    dist = _int(o.get("distMetres") or o.get("distMeters") or o.get("distance") or o.get("dist") or 0) or 0
                    clip = str(o.get("clipId") or o.get("clip_id") or "")
                    feita = bool(o.get("feita") or o.get("finished") or ctx.get("feita") or False)
                    if hora:
                        corridas[rid_s] = {"id": rid_s, "hora": hora, "pista": str(pista).strip(), "num": num_s,
                                           "grade": grade, "dist": int(dist), "clip": clip, "tid": str(tid),
                                           "slug": str(slug).strip(), "feita": feita}
            new_ctx = dict(ctx)
            if pista: new_ctx["pista"] = str(pista).strip()
            if tid: new_ctx["tid"] = str(tid)
            if slug: new_ctx["slug"] = str(slug).strip()
            for v in o.values():
                walk(v, new_ctx)
        elif isinstance(o, list):
            for v in o:
                walk(v, ctx)
    walk(js, {})
    return sorted(corridas.values(), key=lambda c: (c["hora"], c["pista"]))


def _corridas_do_payload_texto(p, data_str):
    if not p:
        return []
    bruto = p.replace("\\/", "/").replace("\\u002F", "/")
    achados = {}
    for m in re.finditer(r'"(?:raceId|race_id|rid)"\s*:\s*"?(\d{5,9})"?', bruto):
        rid = m.group(1)
        if rid in achados:
            continue
        ini = max(0, m.start() - 900)
        fim = min(len(bruto), m.end() + 900)
        w = bruto[ini:fim]
        hh = ""
        for pat in (r'"(?:raceDate|offTime|scheduledTime|startsAt|raceTime|time|startTime)"\s*:\s*"([^"]+)"',
                    r'"(?:raceDate|offTime|scheduledTime|startsAt|raceTime|time|startTime)"\s*:\s*(\d{1,2}:\d{2})'):
            mh = re.search(pat, w)
            if mh:
                hh = _hhmm(mh.group(1)) or ""
                if hh:
                    break
        if not hh:
            hh = _hora_em_trecho(w)
        if not hh:
            continue
        pista = ""
        for pat in (r'"trackName"\s*:\s*"([^"]+)"', r'"track"\s*:\s*"([^"]+)"', r'"meetingName"\s*:\s*"([^"]+)"'):
            mp = re.search(pat, w)
            if mp:
                pista = mp.group(1)
                break
        slug = ""
        for pat in (r'"trackSlug"\s*:\s*"([^"]+)"', r'"slug"\s*:\s*"([^"]+)"'):
            ms = re.search(pat, w)
            if ms:
                slug = ms.group(1)
                break
        if not slug and pista:
            slug = re.sub(r"\s+", "-", pista.strip().lower())
        num = ""
        mn = re.search(r'"(?:raceTitle|raceNum|raceNumber|rNum|number)"\s*:\s*"?(\d+)"?', w)
        if mn:
            num = mn.group(1)
        grade = ""
        mg = re.search(r'"(?:raceGrade|grade|raceClass)"\s*:\s*"([^"]+)"', w, re.I)
        if mg and _grade_valido(mg.group(1).upper()):
            grade = mg.group(1).upper()
        dist = 0
        md = re.search(r'"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})', w, re.I)
        if md:
            dist = int(md.group(1))
        tid = ""
        mt = re.search(r'"(?:trackId|track_id|trackID)"\s*:\s*"?(\d+)"?', w)
        if mt:
            tid = mt.group(1)
        achados[rid] = {"id": rid, "hora": hh, "pista": pista, "num": num, "grade": grade, "dist": dist,
                        "clip": "", "tid": tid, "slug": slug, "feita": False}
    return sorted(achados.values(), key=lambda c: (c["hora"], c["pista"]))


def _diag_pagina(h, data_str, url):
    tit = re.search(r"(?is)<title[^>]*>(.*?)</title>", h or "")
    txt = texto(h)
    bruto = (h or "").replace("\\/", "/")
    return {"endereco": url.replace(BASE, ""), "tamanho": len(h or ""),
            "titulo": _html.unescape(tit.group(1)).strip()[:120] if tit else "",
            "links_racecards_da_data": len(re.findall(r"racecards/%s/" % re.escape(data_str), bruto)),
            "links_racecards_qualquer_data": len(re.findall(r"racecards/\d{4}-\d{2}-\d{2}/", bruto)),
            "links_results_da_data": len(re.findall(r"results/%s/" % re.escape(data_str), bruto)),
            "datas_nos_links": sorted(set(re.findall(r"racecards/(\d{4}-\d{2}-\d{2})/", bruto)))[:6],
            "parece_bloqueio": bool(re.search(r"(?i)just a moment|cf-chl|captcha|access denied|enable javascript|attention required", (h or "")[:3000])),
            "texto_inicio": txt[:500]}


def lista_dia(data_str, get):
    get = _wrap_get(get)

    # 1) HTML oficial /racecards/{data}
    url = f"{BASE}/racecards/{data_str}"
    r = get(url)
    status = r.status_code if r is not None else "Erro"
    tent = [{"Status": status, "Achados": 0, "Chaves": "", "Resposta": "", "Endereço": url.replace(BASE, "")}]

    if r is not None and r.status_code == 200:
        h = r.text or ""
        achados = _achar_corridas(h, data_str)
        if achados:
            por_pista = {}
            for e in achados.values():
                por_pista.setdefault(e["slug"], []).append(e)
            corridas = []
            for slug, lst in por_pista.items():
                lst.sort(key=lambda x: x["hora"])
                for i, e in enumerate(lst, 1):
                    corridas.append({"id": e["id"], "hora": e["hora"], "pista": slug.replace("-", " ").title(),
                                     "num": str(i), "grade": "", "dist": 0, "clip": "", "tid": "", "slug": slug, "feita": e["feita"]})
            corridas.sort(key=lambda c: (c["hora"], c["pista"]))
            for _c in corridas:
                PISTAS_CONHECIDAS.add(str(_c["pista"]).upper())
            tent[0]["Achados"] = len(corridas)
            tent[0]["fastly"] = dict(FASTLY_STATUS)
            return corridas, tent, {"corridas": len(corridas), "pistas": len(por_pista), "fastly": dict(FASTLY_STATUS)}

        p_txt = payload(h)
        if p_txt:
            c_js = _corridas_do_payload_texto(p_txt, data_str)
            if c_js:
                por_pista = {}
                for e in c_js:
                    por_pista.setdefault(e["slug"] or "?", []).append(e)
                corridas = []
                for slug, lst in por_pista.items():
                    lst.sort(key=lambda x: x["hora"])
                    for i, e in enumerate(lst, 1):
                        corridas.append({"id": e["id"], "hora": e["hora"], "pista": e.get("pista") or slug.replace("-", " ").title(),
                                         "num": e.get("num") or str(i), "grade": e.get("grade", ""), "dist": e.get("dist", 0),
                                         "clip": e.get("clip", ""), "tid": e.get("tid", ""), "slug": slug, "feita": e.get("feita", False)})
                corridas.sort(key=lambda c: (c["hora"], c["pista"]))
                for _c in corridas:
                    PISTAS_CONHECIDAS.add(str(_c["pista"]).upper())
                tent[0]["Achados"] = len(corridas)
                tent[0]["fastly"] = dict(FASTLY_STATUS)
                return corridas, tent, {"corridas": len(corridas), "pistas": len(por_pista), "fastly": dict(FASTLY_STATUS)}

    # 2) Endpoint JSON meeting/blocks.sd (com fallback para HTML/payload)
    url_json = f"{BASE}/meeting/blocks.sd?r_date={data_str}&view=meetings&blocks=header%2Clist"
    r2 = get(url_json, headers={"Accept": "application/json"})
    status2 = r2.status_code if r2 is not None else "Erro"
    tent.append({"Status": status2, "Achados": 0, "Chaves": "", "Resposta": "", "Endereço": url_json.replace(BASE, "")})
    if r2 is not None and r2.status_code == 200:
        corridas = []
        try:
            js = r2.json()
            corridas = _corridas_do_json(js, data_str)
        except Exception:
            pass
        if not corridas:
            p_txt = payload(r2.text or "")
            if p_txt:
                corridas = _corridas_do_payload_texto(p_txt, data_str)
        if corridas:
            corridas.sort(key=lambda c: (c["hora"], c["pista"]))
            for _c in corridas:
                PISTAS_CONHECIDAS.add(str(_c["pista"]).upper())
            tent[-1]["Achados"] = len(corridas)
            tent[-1]["fastly"] = dict(FASTLY_STATUS)
            return corridas, tent, {"corridas": len(corridas), "pistas": len({c["pista"] for c in corridas}), "fastly": dict(FASTLY_STATUS)}

    tent[-1]["fastly"] = dict(FASTLY_STATUS)
    return [], tent, {"corridas": 0, "pistas": 0, "diagnostico": [{"endereco": url.replace(BASE, ""), "status": status, "fastly": dict(FASTLY_STATUS)}]}


_RE_META = re.compile(r"Race\s+(\d+)\s+Grade\s+([A-Za-z0-9]+)\s+Distance\s+(\d{3,4})\s*m", re.I)


def meta_do_texto(t):
    m = _RE_META.search(t or "")
    if not m: return None
    return {"num": m.group(1), "grade": m.group(2).upper(), "dist": int(m.group(3))}


def _meta_do_payload(p, race_id=None):
    if not p: return None
    g = _grade_do_payload(p)
    d = _dist_do_payload(p)
    if g or d:
        return {"grade": g, "dist": d}
    return None


_CACHE_REUNIAO = {}


def texto_reuniao(data_str, slug, get, ttl=300):
    get = _wrap_get(get)
    ch = (data_str, slug)
    c = _CACHE_REUNIAO.get(ch)
    if c and time.time() - c[0] < ttl: return c[1]
    r = get(f"{BASE}/racecards/{data_str}/{slug}")
    if r is None or r.status_code != 200: return None
    raw = r.text or ""
    t = texto(raw) + " \n " + texto(payload(raw))
    _CACHE_REUNIAO[ch] = (time.time(), t)
    return t


def completar_meta_pista(corridas, data_str, slug, get):
    get = _wrap_get(get)
    t = texto_reuniao(data_str, slug, get)
    if not t:
        return 0
    marcas = list(re.finditer(r"(\d{1,2}:\d{2})\s+Race\s+(\d+)", t))
    por_hora, por_num = {}, {}
    for i, m in enumerate(marcas):
        hh = _hhmm(m.group(1))
        rnum = m.group(2)
        seg = t[m.end(): marcas[i + 1].start() if i + 1 < len(marcas) else len(t)]
        g, d = "", 0
        mg = re.search(r"(?:Grade|Class)\s*[:\-]?\s*([A-Za-z0-9]{1,10})", seg, re.I)
        if mg and _grade_valido(mg.group(1).upper()):
            g = mg.group(1).upper()
        if not g:
            for mg in re.finditer(r"\b(A(?:1[0-1]|[1-9])|D[1-6]|S(?:10|[1-9])|T[1-4]|OR|HP)\b", seg):
                if _grade_valido(mg.group(1).upper()):
                    g = mg.group(1).upper()
                    break
        for md in re.finditer(r"\b(\d{3,4})\s*m\b", seg, re.I):
            v = int(md.group(1))
            if 200 <= v <= 1200:
                d = v
                break
        if g or d:
            if hh: por_hora[hh] = (g, d)
            if rnum: por_num[rnum] = (g, d)
    preenchidas = 0
    for c in corridas:
        if c.get("slug") != slug:
            continue
        if c.get("grade") and c.get("dist"):
            continue
        hh = c.get("hora")
        num = str(c.get("num") or "")
        g, d = por_hora.get(hh, ("", 0))
        if (not g or not d) and num in por_num:
            g2, d2 = por_num[num]
            g = g or g2
            d = d or d2
        if g and not c.get("grade"):
            c["grade"] = g
        if d and not c.get("dist"):
            c["dist"] = d
        if g or d:
            preenchidas += 1
    return preenchidas


_CACHE_PP = {}


def post_pick_pista(data_str, slug, get, ttl=300):
    get = _wrap_get(get)
    ch = (data_str, slug)
    c = _CACHE_PP.get(ch)
    if c and time.time() - c[0] < ttl: return c[1]
    t = texto_reuniao(data_str, slug, get, ttl)
    out = {}
    if t is not None:
        marcas = list(re.finditer(r"(\d{1,2}:\d{2})\s+Race\s+\d+", t))
        for i, m in enumerate(marcas):
            hh = _hhmm(m.group(1))
            seg = t[m.end(): marcas[i + 1].start() if i + 1 < len(marcas) else len(t)]
            pp = ""
            for pat in (
                r"Post\s*pick\s*:?\s*(?:traps?\s*)?([1-6])\s*[,\-/ ]\s*([1-6])\s*[,\-/ ]\s*([1-6])",
                r"Post\s*pick[^0-9]{0,80}?([1-6])[^\d]{1,6}([1-6])[^\d]{1,6}([1-6])",
            ):
                mp = re.search(pat, seg, re.I)
                if mp:
                    pp = "-".join(mp.groups())
                    break
            if pp and hh:
                out[hh] = pp
        if out:
            _CACHE_PP[ch] = (time.time(), out)
    return out


_CACHE_FICHA = {}
_CACHE_CARTAO_HTML = {}
_CACHE_SV = {}


def _fmt_brt_data(iso):
    try: return f"{int(iso[8:10])}{_MES_N[int(iso[5:7]) - 1]}{iso[2:4]}"
    except Exception: return ""


FICHA_DIAG = {}

PISTAS_CONHECIDAS = {
    "CENTRAL PARK", "CLONMEL", "CORK", "DERRY", "DONCASTER", "DRUMBO PARK", "DUNDALK", "DUNSTALL PARK", "ENNISCORTHY", "GALWAY",
    "HARLOW", "HOVE", "KILKENNY", "KINSLEY", "LIFFORD", "LIMERICK", "MONMORE", "MULLINGAR", "NEWBRIDGE", "NEWCASTLE", "NOTTINGHAM",
    "ROMFORD", "SHEFFIELD", "SHELBOURNE PARK", "STAR PELAW", "SUNDERLAND", "THURLES", "TOWCESTER", "TRALEE", "VALLEY", "WATERFORD",
    "YARMOUTH", "YOUGHAL", "PERRY BARR", "SWINDON", "PETERBOROUGH", "POOLE", "CRAYFORD", "HENLOW", "PELAW GRANGE", "BELLE VUE",
    "OXFORD", "HALL GREEN", "MILDENHALL", "SUFFOLK DOWNS", "BRIGHTON", "CURRAGH", "HAROLDS CROSS", "LONGFORD", "ROSCOMMON", "KINSALE",
    "TIPPERARY", "BRIDGEND", "OWLERTON", "PORTLAOISE", "ARDFERT", "BRIGHTON & HOVE"}
_ALIAS_PISTA = {"NOTTS": "NOTTINGHAM", "SLAND": "SUNDERLAND", "WFORD": "WATERFORD", "CENPK": "CENTRAL PARK", "CPARK": "CENTRAL PARK",
                "SPELAW": "STAR PELAW", "SHELPK": "SHELBOURNE PARK", "DUNPK": "DUNSTALL PARK", "DRUMBO": "DRUMBO PARK", "SHELB": "SHELBOURNE PARK",
                "DUNST": "DUNSTALL PARK", "PBORO": "PETERBOROUGH", "PERB": "PERRY BARR", "OWLERTON": "SHEFFIELD", "BELLEV": "BELLE VUE"}
PISTAS_SEM_MAPA = set()


def _sem_dup(txt):
    t = str(txt or "").strip()
    m = re.match(r"^([A-Za-z]{3})(\1[A-Za-z]*)(.*)$", t, flags=re.I)
    return (m.group(2) + m.group(3)).strip() if m else t


def pista_completa(txt):
    raw = re.sub(r"\s*\(T\)\s*$", "", str(txt or "").strip(), flags=re.I)
    k = re.sub(r"[^A-Za-z]", "", raw).upper()
    if not k: return ""
    if k in _ALIAS_PISTA: return _ALIAS_PISTA[k]
    conhecidas = {re.sub(r"[^A-Z]", "", p): p for p in PISTAS_CONHECIDAS}
    if k in conhecidas: return conhecidas[k]
    pref = [p for kk, p in conhecidas.items() if kk.startswith(k)]
    if len(pref) == 1: return pref[0]
    sub = []
    for kk, p in conhecidas.items():
        if kk[0] != k[0]: continue
        i = 0
        for ch in kk:
            if i < len(k) and ch == k[i]: i += 1
        if i == len(k): sub.append(p)
    if len(sub) == 1: return sub[0]
    PISTAS_SEM_MAPA.add(raw)
    return raw.upper()


def ler_ficha(h, dist_ref=None):
    runs = []
    FICHA_DIAG.clear()
    for tb in tabelas(h):
        head = [x.strip() for x in tb["head"]]
        hl = [x.lower() for x in head]
        if "caltm" not in hl or "remarks" not in hl: continue
        FICHA_DIAG["head"] = head
        FICHA_DIAG["linhas"] = [r for r in tb["rows"][:3]]
        FICHA_DIAG["n_linhas"] = len(tb["rows"])
        for row in tb["rows"]:
            if len(row) < 15: continue
            d = {"date": row[0], "track": _sem_dup(row[1]), "dist": row[2], "trp": row[3], "split": row[4], "bends": row[5], "pos": row[6],
                 "by": row[7], "winsec": " ".join(row[8:-7]), "remarks": row[-7], "wntm": row[-6], "gng": row[-5],
                 "wght": row[-4], "sp": row[-3], "grade": row[-2], "caltm": row[-1]}
            iso = _data_iso(d["date"])
            if not iso: continue
            if _f(d["dist"]) is None:
                FICHA_DIAG["sem_dist"] = FICHA_DIAG.get("sem_dist", 0) + 1
                for _c in row[1:]:
                    _m = re.fullmatch(r"(\d{3,4})\s*m?", _c.strip())
                    if _m and 250 <= int(_m.group(1)) <= 1000: d["dist"] = _m.group(1); break
                _ct = _f(d["caltm"])
                if _f(d["dist"]) is None and dist_ref and _ct and 14.8 <= dist_ref / _ct <= 17.8:
                    d["dist"] = str(int(dist_ref)); FICHA_DIAG["dist_inferida"] = FICHA_DIAG.get("dist_inferida", 0) + 1
            runs.append({
                "date": datetime(int(iso[:4]), int(iso[5:7]), int(iso[8:10])), "date_str": iso, "track": pista_completa(d["track"]), "track_txt": d["track"],
                "dist": _f(d["dist"]), "grade": d["grade"].strip().upper(), "trap": _int(d["trp"]),
                "split": _f(d["split"]), "bends": re.sub(r"\D", "", d["bends"]),
                "fin": _int(d["pos"]), "by": _lengths(d["by"]), "wntm": _f(d["wntm"]),
                "gng": d["gng"], "weight": _f(d["wght"]), "remarks": d["remarks"],
                "caltm": _f(d["caltm"]), "sp": d["sp"],
                "pos_txt": d["pos"], "by_txt": d["by"], "winsec": d["winsec"],
                "data_txt": _fmt_brt_data(iso) or d["date"],
            })
        break
    FICHA_DIAG["n_runs"] = len(runs)
    return runs


def ficha_do_galgo(dog_id, slug, get, ttl=900, dist_ref=None):
    get = _wrap_get(get)
    chave = f"{dog_id}:{int(dist_ref or 0)}"
    c = _CACHE_FICHA.get(chave)
    if c and time.time() - c[0] < ttl: return c[1]
    r = get(f"{BASE}/dogs/{dog_id}/{slug or 'dog'}")
    if r is None or r.status_code != 200: r = get(f"{BASE}/dogs/{dog_id}")
    runs = ler_ficha(r.text, dist_ref) if (r is not None and r.status_code == 200) else []
    if runs: _CACHE_FICHA[chave] = (time.time(), runs)
    return runs


_SV_CATS = {"ability": "hab", "course": "curso", "distance": "dist", "early pace": "pace", "form": "form", "profit": "profit", "trainer": "trainer", "trap": "trap"}
_RE_SV_SCORE = re.compile(r'aria-label="Smart View Score:\s*(\d+)\s*,\s*([^"]*)"')
_RE_SV_NOME = re.compile(r"(?<![\d.])([1-6])\s+([A-Z][^<>]{1,60}?)\s+T:\s")


def _idade_meses(t):
    m = re.match(r"\s*(?:(\d+)\s*y)?\s*(?:(\d+)\s*m)?\s*$", str(t or ""))
    if not m or not (m.group(1) or m.group(2)): return None
    return int(m.group(1) or 0) * 12 + int(m.group(2) or 0)


def smart_view_parse(h):
    out, ini = {}, 0
    for m in _RE_SV_SCORE.finditer(h or ""):
        seg = h[ini:m.start()]; ini = m.end()
        txt = re.sub(r"<[^>]+>", " ", seg)
        nomes = _RE_SV_NOME.findall(re.sub(r"\s+", " ", txt))
        if not nomes: continue
        trap = int(nomes[-1][0])
        if trap in out: continue
        d = {"score": int(m.group(1)), "rotulo": m.group(2).strip(), "nome": nomes[-1][1].strip()}
        for li in re.findall(r"<li\b[^>]*>(.*?)</li>", seg, re.S):
            rot = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", li)).strip().lower()
            k = _SV_CATS.get(rot)
            if k and k not in d and li.count("h-2 flex-1") >= 4:
                d[k] = len(re.findall(r'style="[^"]*--sv-', li))
        out[trap] = d
    return out


def smart_view_novo(race_id, r_date, slug, get, ttl=600):
    get = _wrap_get(get)
    ch = str(race_id)
    c = _CACHE_SV.get(ch)
    if c and time.time() - c[0] < ttl:
        return c[1]
    try:
        r = get(f"{BASE}/racecards/{r_date}/{slug}/{race_id}/smart-view")
        if r is None or r.status_code != 200: return {}
        out = smart_view_parse(r.text or "")
        if out:
            _CACHE_SV[ch] = (time.time(), out)
        return out
    except Exception:
        return {}


def _baixar_cartao(race_id, r_date, slug, get, ttl=600):
    get = _wrap_get(get)
    ch = f"{race_id}|{r_date}"
    c = _CACHE_CARTAO_HTML.get(ch)
    if c and time.time() - c[0] < ttl:
        return c[1], c[2]
    try:
        r = get(f"{BASE}/racecards/{r_date}/{slug}/{race_id}")
        if r is None:
            return None, 0
        st = r.status_code
        h = r.text or ""
        if st == 200:
            _CACHE_CARTAO_HTML[ch] = (time.time(), h, st)
        return h, st
    except Exception:
        return None, 0


def _extrair_post_pick_card(p, t):
    pp_card = ""
    for pat in (
        r'"(?:postPick|post_pick|postPickTraps|postPickSelection)"\s*:\s*(?:"([^"]+)"|\[([^\]]+)\])',
        r"Post\s*pick\s*:?\s*(?:traps?\s*)?([1-6])\s*[,\-/ ]\s*([1-6])\s*[,\-/ ]\s*([1-6])",
    ):
        mp = re.search(pat, p or "", re.I)
        if mp:
            vals = [x for x in mp.groups() if x]
            if not vals:
                continue
            raw = " ".join(vals)   # o padrao "Post pick 5-2-1" tem 3 grupos: usa todos
            nums = re.findall(r"[1-6]", raw)
            if len(nums) >= 3:
                return "-".join(nums[:3])
            pp_card = raw
            break
    if not pp_card:
        tp = (texto(p) + " " + (t or ""))
        mp = re.search(r"Post\s*pick[^0-9]{0,80}?([1-6])[^\d]{1,6}([1-6])[^\d]{1,6}([1-6])", tp, re.I)
        if mp:
            pp_card = "-".join(mp.groups())
    return pp_card


def extrair_novo(race_id, r_date, slug, get, silencioso=False):
    get = _wrap_get(get)
    h, st = _baixar_cartao(race_id, r_date, slug, get)
    if st != 200:
        raise RuntimeError(f"cartão da corrida: status {st or 'sem resposta'} | {(h[:160] if h else '')}")
    p = payload(h)
    cand = []
    for chave in ("runners", "dogs", "entries", "contestants", "dogList", "raceRunners"):
        cand = [a for a in todos_arrays(p, chave) if a and isinstance(a[0], dict)]
        if cand: break
    if not cand and p:
        for m in re.finditer(r'"([a-zA-Z0-9_]+)"\s*:\s*\[', p):
            arr = array_apos(p, m.group(1), m.start())
            if isinstance(arr, list) and arr and isinstance(arr[0], dict) and (arr[0].get("dogName") or arr[0].get("trap")):
                cand.append(arr)
    if not cand:
        chaves = sorted(set(re.findall(r'"([a-zA-Z0-9_]+)"\s*:\s*\[', p)))[:25]
        raise RuntimeError(f"cartão sem lista de galgos (runners) [len={len(h)} p_len={len(p)} keys={chaves}]")
    runners = max(cand, key=lambda a: (sum(1 for x in a if isinstance(x, dict) and x.get("dogName")),
                                       sum(1 for x in a if isinstance(x, dict) and x.get("bestTime")), len(a)))
    NOME_DIAG.clear()
    t = texto(h)
    meta = meta_do_texto(t) or meta_do_texto(texto(p)) or _meta_do_payload(p, race_id) or {}
    g_ok = str(meta.get("grade") or "").strip().upper()
    if not _grade_valido(g_ok):
        g_ok = _grade_do_payload(p) or _grade_do_texto(t)
    d_ok = int(meta.get("dist") or 0)
    if not d_ok:
        d_ok = _dist_do_payload(p) or _dist_do_texto(t)
    out = []
    _dref = float(d_ok or 0) or None
    _validos = [rn for rn in runners if isinstance(rn, dict) and not rn.get("vacant") and rn.get("dogId")]
    _fichas, _sv = {}, {}
    if _validos:
        with ThreadPoolExecutor(max_workers=min(8, len(_validos) + 2)) as _ex:
            _sv_fut = _ex.submit(smart_view_novo, race_id, r_date, slug, get)
            _fut = {rn.get("dogId"): _ex.submit(ficha_do_galgo, rn.get("dogId"), rn.get("dogSlug"), get, 900, _dref) for rn in _validos}
            for _id, _f_ in _fut.items():
                try: _fichas[_id] = _f_.result(timeout=180)
                except Exception: _fichas[_id] = []
            try: _sv = _sv_fut.result(timeout=180)
            except Exception: _sv = {}
    if not _grade_valido(g_ok):
        gs = [r.get("grade") for runs in _fichas.values() for r in runs if _grade_valido(r.get("grade"))]
        if gs:
            g_ok = Counter(gs).most_common(1)[0][0]
    for rn in runners:
        if not isinstance(rn, dict): continue
        trap = _int(rn.get("trap")) or 0
        if rn.get("vacant") or not rn.get("dogId"): continue
        runs_todas = _fichas.get(rn.get("dogId"), [])
        runs_todas = sorted(runs_todas, key=lambda x: x.get("date_str") or "", reverse=True)
        runs = runs_todas[:N_RUNS_MODELO]
        brt = _f(rn.get("bestTime"))
        brt_txt = ""
        if brt:
            for x in runs_todas:
                if x.get("caltm") and abs(x["caltm"] - brt) < 0.005:
                    brt_txt = f"BRT: {brt:.2f} {x.get('grade', '')} ({_fmt_brt_data(x['date_str'])})"; break
        _nome, _orig = _nome_galgo(rn, p)
        if _orig != "direto": NOME_DIAG.append(f"T{trap}: {_nome} ({_orig})")
        out.append({"name": _nome, "trap": trap, "peso_atual": None, "runs": runs,
                    "brt": brt, "brt_txt": brt_txt, "odds_pre": str(rn.get("forecast") or ""),
                    "trainer": str(rn.get("trainer") or rn.get("trainerName") or ""),
                    "topspeed": _f(rn.get("topspeed") if rn.get("topspeed") is not None else rn.get("topSpeed")),
                    "form_str": str(rn.get("form") or rn.get("formFigs") or ""), "sv": _sv.get(trap) or {},
                    "idade_m": _idade_meses(rn.get("age")), "carr_vit": _int(rn.get("wins")), "carr_corr": _int(rn.get("runs")),
                    "rating_rp": _f(rn.get("rating")), "stars_rp": _int(rn.get("stars")),
                    "reserva": bool(rn.get("reserve") or rn.get("spare"))})
    if not out: raise RuntimeError("cartão sem galgos (todas as pistas vagas)")
    existentes = {d["trap"] for d in out}
    for tp in range(1, 7):
        if tp not in existentes: out.append({"name": "vacant", "trap": tp, "peso_atual": None, "runs": []})
    out.sort(key=lambda x: x["trap"])
    pista = ""
    m = re.search(r'"trackName"\s*:\s*"([^"]+)"', p)
    if m: pista = m.group(1)
    hora = ""
    m = re.search(r'"startsAt"\s*:\s*"[^"]*?(\d{2}:\d{2})', p) or re.search(r'"off"\s*:\s*"(\d{1,2}:\d{2})"', p)
    if m: hora = m.group(1)
    pp_card = _extrair_post_pick_card(p, t)
    meta_info = {"pista": pista, "hora": _hhmm(hora) or "", "race": meta.get("num", ""), "classe": g_ok,
                 "post_pick": pp_card, "going": "NORMAL", "dist": float(d_ok or 0)}
    return out, {"r_date": r_date, "raw_first": runners[0]}, meta_info


def pre_corrida_novo(race_id, r_date, slug, get):
    get = _wrap_get(get)
    h, st = _baixar_cartao(race_id, r_date, slug, get)
    if st != 200:
        raise RuntimeError(f"cartão: status {st or 'sem resposta'}")
    p = payload(h)
    cand = []
    for chave in ("runners", "dogs", "entries", "contestants"):
        cand = [a for a in todos_arrays(p, chave) if a and isinstance(a[0], dict)]
        if cand: break
    if not cand: raise RuntimeError("cartão sem lista de galgos (runners)")
    runners = max(cand, key=lambda a: (sum(1 for x in a if isinstance(x, dict) and x.get("dogName")),
                                       sum(1 for x in a if isinstance(x, dict) and x.get("bestTime")), len(a)))
    sv = smart_view_novo(race_id, r_date, slug, get)
    out = {}
    for rn in runners:
        if not isinstance(rn, dict) or rn.get("vacant") or not rn.get("dogId"): continue
        trap = _int(rn.get("trap")) or 0
        if not trap: continue
        out[str(trap)] = {"nome": str(rn.get("dogName") or ""), "odds_pre": str(rn.get("forecast") or ""),
                          "treinador": str(rn.get("trainer") or rn.get("trainerName") or ""),
                          "topspeed": _f(rn.get("topspeed") if rn.get("topspeed") is not None else rn.get("topSpeed")),
                          "form_str": str(rn.get("form") or rn.get("formFigs") or ""), "idade_m": _idade_meses(rn.get("age")),
                          "carr_vit": _int(rn.get("wins")), "carr_corr": _int(rn.get("runs")),
                          "rating_rp": _f(rn.get("rating")), "stars_rp": _int(rn.get("stars")), "sv": sv.get(trap) or {}}
    if not out: raise RuntimeError("cartão sem galgos")
    return out


_RE_LINHA = re.compile(
    r"^(\d{1,2})(?:st|nd|rd|th)\s+([1-6])\s+(.+?)\s+((?:\d+/\d+|\d+\.\d+|evens?|evs)[A-Za-z]{0,2})\s+(?:(\S+)\s+)?(\d{2}\.\d{2})\s+(\d\.\d{2})\s*(.*)$",
    re.I)
_RE_LINHA_MIN = re.compile(r"^(\d{1,2})(?:st|nd|rd|th)\s+([1-6])\s+(.+?)\s+((?:\d+/\d+|\d+\.\d+|evens?|evs)[A-Za-z]{0,2})\b(.*)$", re.I)


def ler_resultado(h):
    t = texto(h)
    i = t.find("Finishing order")
    seg = t[i:] if i >= 0 else t
    pedacos = re.split(r"(?=\b\d{1,2}(?:st|nd|rd|th)\s+[1-6]\s+[A-Za-z])", seg)
    linhas, vistos = [], set()
    for ped in pedacos:
        ped = ped.strip()
        m = _RE_LINHA.match(ped)
        if m:
            pos, trap, nome, sp, dist, calc, sect, resto = m.groups()
            rem = ""
            mr = re.search(r"Sect\s+\d\.\d{2}\s+(.*)$", resto)
            if mr: rem = re.split(r"\s(?:Tricast|Forecast|Trifecta|Smart View|Race comments)\b", mr.group(1))[0].strip()[:170]
            lin = {"pos": int(pos), "trap": int(trap), "nome": nome.strip(), "sp": sp.upper() if sp[-1:].islower() else sp,
                   "tempo": float(calc), "margem": (dist or "").strip(), "coment": rem, "bends": "", "split": float(sect)}
        else:
            m2 = _RE_LINHA_MIN.match(ped)
            if not m2: continue
            pos, trap, nome, sp, resto = m2.groups()
            lin = {"pos": int(pos), "trap": int(trap), "nome": nome.strip(), "sp": sp, "tempo": None, "margem": "",
                   "coment": "", "bends": "", "split": None}
        if lin["trap"] in vistos: continue
        vistos.add(lin["trap"]); linhas.append(lin)
    linhas.sort(key=lambda x: x["pos"])
    return linhas


def resultado_novo(race_id, r_date, slug, get):
    get = _wrap_get(get)
    r = get(f"{BASE}/results/{r_date}/{slug}/{race_id}")
    if r is None or r.status_code != 200: return [], f"status {r.status_code if r is not None else 'sem resposta'}"
    h = r.text or ""
    return ler_resultado(h), "ok"


def replay_novo(race_id, get):
    get = _wrap_get(get)
    r = get(f"{BASE}/api/replay/{race_id}")
    if r is None: return "", "sem resposta"
    try:
        js = r.json(); return (js.get("url") or "", f"status {r.status_code} {str(js)[:120] if not js.get('url') else ''}")
    except Exception: return "", f"status {r.status_code}"


def testar_conexoes(url=None):
    url = url or f"{BASE}/racecards/2026-12-24"
    res = []

    def _add(modo, status, ms, txt, extra=""):
        is_ch = _parece_desafio(_Resp(status or 0, txt or ""))
        title = ""
        m = re.search(r"<title[^>]*>(.*?)</title>", txt or "", re.I)
        if m: title = m.group(1).strip()[:60]
        res.append({
            "modo": modo, "status": status, "ms": ms,
            "desafio": "SIM" if is_ch else "não",
            "title": title, "tam": len(txt or ""),
            "erro": extra,
        })

    if _curl_requests is None:
        _add("curl_cffi", 0, 0, "", "curl_cffi não instalado")
        return res
    for imp in ("chrome124", "chrome120", "chrome110"):
        t0 = time.time()
        try:
            r = _curl_requests.get(url, impersonate=imp, timeout=15)
            dt = int((time.time() - t0) * 1000)
            _add(f"curl_cffi/{imp}", r.status_code, dt, r.text or "")
        except Exception as e:
            _add(f"curl_cffi/{imp}", 0, int((time.time() - t0) * 1000), "", str(e)[:80])
    return res
