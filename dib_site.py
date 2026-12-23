# -*- coding: utf-8 -*-
"""Leitor do site NOVO do Racing Post Greyhound Bet (Next.js) - v11 limpo.

- Sem ScraperAPI / sem chaves.
- Encontra o Chromium completo (binario 'chrome') em qualquer pasta do Codespace/appuser.
- Lanca com --headless=new via executable_path (evita o chrome-headless-shell que o Fastly detecta).
- Faz fetch() dentro da propria pagina ja autenticada no Fastly.
"""
import os as _os
import glob as _glob
from concurrent.futures import ThreadPoolExecutor
import re, json, time, html as _html, threading, queue
from datetime import datetime
from html.parser import HTMLParser

BASE = "https://greyhoundbet.racingpost.com"
_MES = {m: i + 1 for i, m in enumerate(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])}
_MES_N = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
FASTLY_STATUS = {"ok": False, "cookies": 0, "ts": time.time(), "erro": "", "pw_path": "", "mode": "chromium-new-headless", "chrome_exe": ""}


class _Resp:
    def __init__(self, status_code, text=""):
        self.status_code = status_code
        self.text = text or ""
        self.content = self.text.encode("utf-8", "ignore")
        self.headers = {}
    def json(self):
        return json.loads(self.text)


def _is_challenge_text(txt):
    h = (txt or "")[:4000].lower()
    return ("client challenge" in h) or ("just a moment" in h) or ("enable javascript" in h and len(txt or "") < 12000)


_STEALTH_JS = """
Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
window.chrome = { runtime: {} };
Object.defineProperty(navigator, 'languages', {get: () => ['en-GB', 'en', 'en-US']});
Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]});
try {
  const getParameter = WebGLRenderingContext.prototype.getParameter;
  WebGLRenderingContext.prototype.getParameter = function(parameter) {
    if (parameter === 37445) return 'Intel Inc.';
    if (parameter === 37446) return 'ANGLE (Intel, Intel(R) UHD Graphics 620 Direct3D11 vs_5_0 ps_5_0, D3D11)';
    return getParameter.apply(this, arguments);
  };
} catch (e) {}
"""

_JS_FETCH = """async (u) => {
    try {
        const r = await fetch(u, {credentials: 'include', headers: {'Accept': 'text/html,application/json,*/*'}});
        const text = await r.text();
        return {status: r.status, text: text};
    } catch (e) {
        return {status: 0, text: String(e)};
    }
}"""


def _achar_chrome_exe():
    bases = []
    env_pw = _os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    if env_pw:
        bases.append(env_pw)
    bases += [
        _os.path.expanduser("~/.cache/ms-playwright"),
        "/home/vscode/.cache/ms-playwright",
        "/home/codespace/.cache/ms-playwright",
        "/home/appuser/.cache/ms-playwright",
        "/root/.cache/ms-playwright",
        "/tmp/pw",
        "/tmp/ms-playwright",
        "/ms-playwright",
    ]
    vistos = set()
    for b in bases:
        if not b or b in vistos or not _os.path.isdir(b):
            continue
        vistos.add(b)
        for root, dirs, files in _os.walk(b):
            if "chrome" in files and ("chrome-linux" in root or "chrome-linux64" in root):
                p = _os.path.join(root, "chrome")
                if _os.access(p, _os.X_OK):
                    return p
    for b in bases:
        if not b or not _os.path.isdir(b):
            continue
        for root, dirs, files in _os.walk(b):
            if "chrome-headless-shell" in files:
                p = _os.path.join(root, "chrome-headless-shell")
                if _os.access(p, _os.X_OK):
                    return p
    return ""


def _launch_full_chromium(pw):
    exe = _achar_chrome_exe()
    FASTLY_STATUS["chrome_exe"] = exe
    FASTLY_STATUS["pw_path"] = exe
    args = [
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-blink-features=AutomationControlled",
        "--window-size=1366,768",
        "--disable-features=IsolateOrigins,site-per-process",
        "--disable-gpu",
    ]
    if exe and "chrome-headless-shell" not in exe:
        try:
            return pw.chromium.launch(headless=False, executable_path=exe, args=args + ["--headless=new"])
        except Exception as e1:
            FASTLY_STATUS["try1"] = f"{type(e1).__name__}: {e1}"[:200]
        try:
            return pw.chromium.launch(headless=True, executable_path=exe, args=args)
        except Exception as e2:
            FASTLY_STATUS["try2"] = f"{type(e2).__name__}: {e2}"[:200]
    elif exe:
        try:
            return pw.chromium.launch(headless=True, executable_path=exe, args=args)
        except Exception as e3:
            FASTLY_STATUS["try3"] = f"{type(e3).__name__}: {e3}"[:200]
    try:
        return pw.chromium.launch(headless=True, channel="chromium", args=args)
    except Exception as e4:
        FASTLY_STATUS["try4"] = f"{type(e4).__name__}: {e4}"[:200]
    return pw.chromium.launch(headless=True, args=args)


class _BrowserWorker:
    def __init__(self):
        self._q = queue.Queue()
        self._started = False
        self._lock = threading.Lock()
        self._last_fail = 0.0
        self._last_err = ""

    def start(self):
        with self._lock:
            if self._started:
                return
            self._started = True
            threading.Thread(target=self._run, daemon=True, name="dib_playwright_worker").start()

    def _drain(self, status=0, err=""):
        while True:
            try:
                item = self._q.get_nowait()
            except queue.Empty:
                break
            if item:
                _, ev, holder = item
                holder["resp"] = _Resp(status, err)
                ev.set()

    def fetch(self, url, timeout=45):
        if time.time() - self._last_fail < 3.0:
            return _Resp(0, "ERRO_PLAYWRIGHT: " + (self._last_err or "worker em falha recente"))
        self.start()
        ev = threading.Event()
        holder = {}
        self._q.put((url, ev, holder))
        if not ev.wait(timeout=timeout + 20):
            return _Resp(0, "ERRO_PLAYWRIGHT: timeout na fila/fetch")
        return holder.get("resp") or _Resp(0, "ERRO_PLAYWRIGHT: sem resposta")

    def _bootstrap(self, page, ctx):
        page.set_default_timeout(30000)
        page.goto(BASE + "/racecards", wait_until="domcontentloaded", timeout=35000)
        ok = False
        for _ in range(60):
            try:
                tit = (page.title() or "").lower()
                body = page.evaluate("() => document.body ? document.body.innerText.slice(0, 3000) : ''") or ""
                bl = body.lower()
                if ("client challenge" not in tit and "client challenge" not in bl
                        and "enable javascript" not in bl and len(body.strip()) > 80):
                    ok = True
                    break
            except Exception:
                pass
            time.sleep(0.5)
        if not ok:
            try:
                page.reload(wait_until="domcontentloaded", timeout=30000)
                for _ in range(40):
                    tit = (page.title() or "").lower()
                    body = page.evaluate("() => document.body ? document.body.innerText.slice(0, 3000) : ''") or ""
                    bl = body.lower()
                    if ("client challenge" not in tit and "client challenge" not in bl
                            and "enable javascript" not in bl and len(body.strip()) > 80):
                        ok = True
                        break
                    time.sleep(0.5)
            except Exception:
                pass
        time.sleep(1.0)
        try:
            ck = ctx.cookies()
            FASTLY_STATUS.update({
                "ok": ok,
                "cookies": len(ck),
                "ts": time.time(),
                "erro": "" if ok else "desafio Fastly nao resolvido (Client Challenge)",
            })
        except Exception as e:
            FASTLY_STATUS.update({"ok": ok, "erro": f"cookies: {e}", "ts": time.time()})
        return ok

    def _run(self):
        try:
            from playwright.sync_api import sync_playwright
        except Exception as e:
            self._last_err = f"import playwright: {e}"
            FASTLY_STATUS.update({"ok": False, "erro": self._last_err, "ts": time.time()})
            self._last_fail = time.time()
            self._drain(0, "ERRO_PLAYWRIGHT: " + self._last_err)
            return

        while True:
            try:
                with sync_playwright() as pw:
                    browser = _launch_full_chromium(pw)
                    ctx = browser.new_context(
                        user_agent=_UA,
                        locale="en-GB",
                        timezone_id="Europe/London",
                        viewport={"width": 1366, "height": 768},
                        extra_http_headers={"Accept-Language": "en-GB,en;q=0.9"},
                    )
                    ctx.add_init_script(_STEALTH_JS)
                    page = ctx.new_page()
                    self._bootstrap(page, ctx)
                    while True:
                        try:
                            item = self._q.get(timeout=600)
                        except queue.Empty:
                            try: browser.close()
                            except Exception: pass
                            break
                        if item is None:
                            try: browser.close()
                            except Exception: pass
                            return
                        url, ev, holder = item
                        try:
                            res = page.evaluate(_JS_FETCH, url)
                            st = int(res.get("status") or 0)
                            tx = res.get("text") or ""
                            if st == 0 or st in (403, 429, 503) or _is_challenge_text(tx):
                                self._bootstrap(page, ctx)
                                res = page.evaluate(_JS_FETCH, url)
                                st = int(res.get("status") or 0)
                                tx = res.get("text") or ""
                            holder["resp"] = _Resp(st, tx)
                        except Exception as e:
                            holder["resp"] = _Resp(0, f"ERRO_PLAYWRIGHT: fetch {type(e).__name__}: {e}")
                            FASTLY_STATUS.update({"ok": False, "erro": f"fetch: {type(e).__name__}: {e}", "ts": time.time()})
                        finally:
                            ev.set()
            except Exception as e:
                self._last_err = f"worker: {type(e).__name__}: {e}"
                FASTLY_STATUS.update({"ok": False, "erro": self._last_err, "ts": time.time()})
                self._last_fail = time.time()
                self._drain(0, "ERRO_PLAYWRIGHT: " + self._last_err)
                time.sleep(2.0)


_BW = _BrowserWorker()


class _FastlyGet:
    _is_fastly_wrapped = True
    def __init__(self, orig):
        self.orig = orig
    def __call__(self, url, **kw):
        if url.startswith(BASE):
            return _BW.fetch(url, timeout=kw.get("timeout", 45))
        return self.orig(url, **kw) if self.orig else _Resp(0, "")


def _wrap_get(get):
    if get is None or getattr(get, "_is_fastly_wrapped", False):
        return get
    return _FastlyGet(get)


# ---------------------------------------------------------------- utilidades
def texto(h):
    h = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", h or "")
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", _html.unescape(h)).strip()


def payload(h):
    partes = []
    for m in re.finditer(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', h or "", re.S):
        raw = m.group(1)
        try: partes.append(json.loads('"' + raw + '"'))
        except Exception:
            try: partes.append(raw.encode("utf-8", "ignore").decode("unicode_escape"))
            except Exception: pass
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h or "", re.S)
    if m: partes.append(m.group(1))
    return "".join(partes)


def array_apos(p, chave, inicio=0):
    m = re.search(r'"%s"\s*:\s*\[' % re.escape(chave), p[inicio:])
    if not m: return None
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
    try: return json.loads(p[j:k + 1])
    except Exception: return None


def todos_arrays(p, chave):
    out, i = [], 0
    while True:
        m = re.search(r'"%s"\s*:\s*\[' % re.escape(chave), p[i:])
        if not m: break
        pos = i + m.start()
        a = array_apos(p, chave, pos)
        if isinstance(a, list): out.append(a)
        i = pos + 1
    return out


N_RUNS_MODELO = 5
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


# ---------------------------------------------------------------- lista do dia
def _achar_corridas(h, data_str):
    achados = {}
    dt = re.escape(data_str)
    for m in re.finditer(r"<a\b([^>]*)>(.*?)</a>", h, re.S):
        attrs, inner = m.group(1), m.group(2)
        mh = re.search(r"href=[\"']/?(racecards|results)/%s/([a-z0-9-]+)/(\d+)" % dt, attrs)
        if not mh: continue
        kind, slug, rid = mh.group(1), mh.group(2), mh.group(3)
        al = re.search(r'aria-label="([^"]*)"', attrs)
        hora = _hhmm(al.group(1)) if al else None
        if not hora: hora = _hhmm(re.sub(r"<[^>]+>", " ", inner))
        if not hora: continue
        e = achados.setdefault(rid, {"id": rid, "hora": hora, "slug": slug, "feita": kind == "results"})
        if kind == "results": e["feita"] = True
    if achados: return achados
    bruto = h.replace("\\/", "/").replace("\\u002F", "/")
    for m in re.finditer(r"(racecards|results)/%s/([a-z0-9-]+)/(\d{5,9})" % dt, bruto):
        kind, slug, rid = m.group(1), m.group(2), m.group(3)
        if rid in achados:
            achados[rid]["feita"] = achados[rid]["feita"] or kind == "results"
            continue
        ini = max(0, m.start() - 260)
        trecho = bruto[ini:m.end() + 260]
        hh = re.findall(r"(?<!\d)([01]?\d|2[0-3]):([0-5]\d)(?!\d)", trecho)
        if not hh: continue
        melhor = None
        for mm in re.finditer(r"(?<!\d)([01]?\d|2[0-3]):([0-5]\d)(?!\d)", trecho):
            dist = abs(mm.start() - (m.start() - ini))
            if melhor is None or dist < melhor[0]:
                melhor = (dist, f"{int(mm.group(1)):02d}:{mm.group(2)}")
        achados[rid] = {"id": rid, "hora": melhor[1], "slug": slug, "feita": kind == "results"}
    return achados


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
            "parece_bloqueio": bool(re.search(r"(?i)just a moment|cf-chl|captcha|access denied|enable javascript|attention required", h or "")),
            "texto_inicio": txt[:500]}


def lista_dia(data_str, get):
    get = _wrap_get(get)
    url = f"{BASE}/racecards/{data_str}"
    r = get(url)
    status = r.status_code if r is not None else "Erro"
    tent = [{"Status": status, "Achados": 0, "Chaves": "", "Resposta": "", "Endereço": url.replace(BASE, "")}]
    if r is None or r.status_code != 200:
        tent[0]["fastly"] = dict(FASTLY_STATUS)
        return [], tent, {"corridas": 0, "pistas": 0, "diagnostico": [{"endereco": url.replace(BASE, ""), "status": status, "fastly": dict(FASTLY_STATUS), "texto_inicio": (r.text[:300] if r is not None else "")}]}
    h = r.text or ""
    nomes = {}
    for m in re.finditer(r'href="/racecards/%s/([a-z0-9-]+)"[^>]*>\s*([^<]{2,40}?)\s*</a>' % re.escape(data_str), h):
        nomes.setdefault(m.group(1), _html.unescape(m.group(2)).strip())
    achados = _achar_corridas(h, data_str)
    diag = None
    if not achados:
        diag = [_diag_pagina(h, data_str, url)]
        for extra in (f"{BASE}/results/{data_str}", f"{BASE}/racecards"):
            try: r2 = get(extra)
            except Exception: r2 = None
            if r2 is None or r2.status_code != 200:
                diag.append({"endereco": extra.replace(BASE, ""), "status": (r2.status_code if r2 is not None else "Erro")})
                continue
            h2 = r2.text or ""
            for m in re.finditer(r'href="/(?:racecards|results)/%s/([a-z0-9-]+)"[^>]*>\s*([^<]{2,40}?)\s*</a>' % re.escape(data_str), h2):
                nomes.setdefault(m.group(1), _html.unescape(m.group(2)).strip())
            a2 = _achar_corridas(h2, data_str)
            diag.append(_diag_pagina(h2, data_str, extra) | {"achados": len(a2)})
            for k, v in a2.items(): achados.setdefault(k, v)
    por_pista = {}
    for e in achados.values(): por_pista.setdefault(e["slug"], []).append(e)
    corridas = []
    for slug, lst in por_pista.items():
        lst.sort(key=lambda x: x["hora"])
        for i, e in enumerate(lst, 1):
            corridas.append({"id": e["id"], "hora": e["hora"], "pista": nomes.get(slug) or slug.replace("-", " ").title(),
                             "num": str(i), "grade": "", "dist": 0, "clip": "", "tid": "", "slug": slug, "feita": e["feita"]})
    corridas.sort(key=lambda c: (c["hora"], c["pista"]))
    for _c in corridas: PISTAS_CONHECIDAS.add(str(_c["pista"]).upper())
    tent[0]["Achados"] = len(corridas)
    if not corridas and diag:
        if diag and isinstance(diag[0], dict): diag[0]["fastly"] = dict(FASTLY_STATUS)
        return corridas, tent, {"corridas": 0, "pistas": 0, "diagnostico": diag}
    return corridas, tent, {"corridas": len(corridas), "pistas": len(por_pista)}


_RE_META = re.compile(r"Race\s+(\d+)\s+Grade\s+([A-Za-z0-9]+)\s+Distance\s+(\d{3,4})\s*m", re.I)


def meta_do_texto(t):
    m = _RE_META.search(t or "")
    if not m: return None
    return {"num": m.group(1), "grade": m.group(2).upper(), "dist": int(m.group(3))}


def _meta_do_payload(p, race_id=None):
    if not p: return None
    m = re.search(r'"raceClass"\s*:\s*"([^"]+)"[^{}]{0,600}?"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})', p, re.I)
    if m: return {"grade": m.group(1).strip().upper(), "dist": int(m.group(2))}
    m = re.search(r'"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})[^{}]{0,600}?"raceClass"\s*:\s*"([^"]+)"', p, re.I)
    if m: return {"grade": m.group(2).strip().upper(), "dist": int(m.group(1))}
    if race_id:
        m = re.search(r'"raceId"\s*:\s*"?%s"?[^{}]{0,1200}?"(?:grade|raceGrade|raceClass)"\s*:\s*"([^"]+)"' % re.escape(str(race_id)), p, re.I)
        md = re.search(r'"raceId"\s*:\s*"?%s"?[^{}]{0,1200}?"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})' % re.escape(str(race_id)), p, re.I)
        if m or md: return {"grade": (m.group(1).strip().upper() if m else ""), "dist": (int(md.group(1)) if md else 0)}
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
    r = get(f"{BASE}/racecards/{data_str}/{slug}")
    if r is None or r.status_code != 200: return 0
    raw = r.text or ""
    t = texto(raw); pl = payload(raw); tp = texto(pl); n = 0
    por_hora = {c["hora"]: c for c in corridas if c.get("slug") == slug}
    for fonte in (t, tp):
        if not fonte: continue
        for m in re.finditer(r"(\d{1,2}:\d{2})\b(.{0,180}?)Grade\s+([A-Za-z0-9]+)(.{0,100}?)(\d{3,4})\s*m\b", fonte, re.I):
            c = por_hora.get(_hhmm(m.group(1)))
            if c and not c["grade"]:
                c["grade"], c["dist"] = m.group(3).upper(), int(m.group(5)); n += 1
    if n == 0 and pl:
        for m in re.finditer(r'"startsAt"\s*:\s*"[^"]*?(\d{2}:\d{2})[^"]*"', pl):
            h = _hhmm(m.group(1)); ini = max(0, m.start() - 500); fim = min(len(pl), m.end() + 2500)
            bloco = pl[ini:fim]
            mg = re.search(r'"raceClass"\s*:\s*"([^"]+)"', bloco, re.I) or re.search(r'"(?:grade|raceGrade)"\s*:\s*"([^"]+)"', bloco, re.I)
            md = re.search(r'"(?:distMetres|distMeters|distance|dist)"\s*:\s*(\d{3,4})', bloco, re.I)
            c = por_hora.get(h)
            if c and not c["grade"] and (mg or md):
                if mg: c["grade"] = mg.group(1).strip().upper()
                if md: c["dist"] = int(md.group(1))
                n += 1
    if n == 0:
        md = _meta_do_payload(pl)
        if md:
            for c in por_hora.values():
                if not c["grade"]:
                    c["grade"] = md.get("grade", ""); c["dist"] = md.get("dist", 0); n += 1
    _CACHE_REUNIAO[(data_str, slug)] = (time.time(), t + " \n " + tp)
    return n


# ---------------------------------------------------------------- Post Pick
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
            seg = t[m.end(): marcas[i + 1].start() if i + 1 < len(marcas) else len(t)]
            p = re.search(r"Post pick:?\s*traps\s+([1-6])\s*,\s*([1-6])\s*,\s*([1-6])", seg, re.I)
            if p: out[_hhmm(m.group(1))] = "-".join(p.groups())
        if out: _CACHE_PP[ch] = (time.time(), out)
    return out


# ---------------------------------------------------------------- ficha do galgo
_CACHE_FICHA = {}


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
                "pos_txt": d["pos"], "by_txt": d["by"], "winsec": d["winsec"], "data_txt": d["date"],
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


# ---------------------------------------------------------------- Smart View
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


def smart_view_novo(race_id, r_date, slug, get):
    get = _wrap_get(get)
    try:
        r = get(f"{BASE}/racecards/{r_date}/{slug}/{race_id}/smart-view")
        if r is None or r.status_code != 200: return {}
        return smart_view_parse(r.text or "")
    except Exception: return {}


# ---------------------------------------------------------------- cartão
def extrair_novo(race_id, r_date, slug, get, silencioso=False):
    get = _wrap_get(get)
    r = get(f"{BASE}/racecards/{r_date}/{slug}/{race_id}")
    if r is None or r.status_code != 200:
        raise RuntimeError(f"cartão da corrida: status {r.status_code if r is not None else 'sem resposta'} | {(r.text[:160] if r is not None else '')}")
    h = r.text or ""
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
    out = []
    _dref = float(meta.get("dist") or 0) or None
    _validos = [rn for rn in runners if isinstance(rn, dict) and not rn.get("vacant") and rn.get("dogId")]
    _fichas, _sv = {}, {}
    if _validos:
        with ThreadPoolExecutor(max_workers=min(7, len(_validos) + 1)) as _ex:
            _sv_fut = _ex.submit(smart_view_novo, race_id, r_date, slug, get)
            _fut = {rn.get("dogId"): _ex.submit(ficha_do_galgo, rn.get("dogId"), rn.get("dogSlug"), get, 900, _dref) for rn in _validos}
            for _id, _f_ in _fut.items():
                try: _fichas[_id] = _f_.result(timeout=90)
                except Exception: _fichas[_id] = []
            try: _sv = _sv_fut.result(timeout=90)
            except Exception: _sv = {}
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
    meta_info = {"pista": pista, "hora": _hhmm(hora) or "", "race": meta.get("num", ""), "classe": meta.get("grade", ""),
                 "post_pick": "", "going": "NORMAL", "dist": float(meta.get("dist") or 0)}
    return out, {"r_date": r_date, "raw_first": runners[0]}, meta_info


# ---------------------------------------------------------------- pré-corrida
def pre_corrida_novo(race_id, r_date, slug, get):
    get = _wrap_get(get)
    r = get(f"{BASE}/racecards/{r_date}/{slug}/{race_id}")
    if r is None or r.status_code != 200: raise RuntimeError(f"cartão: status {r.status_code if r is not None else 'sem resposta'}")
    h = r.text or ""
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


# ---------------------------------------------------------------- resultado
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


# ---------------------------------------------------------------- replay
def replay_novo(race_id, get):
    get = _wrap_get(get)
    r = get(f"{BASE}/api/replay/{race_id}")
    if r is None: return "", "sem resposta"
    try:
        js = r.json(); return (js.get("url") or "", f"status {r.status_code} {str(js)[:120] if not js.get('url') else ''}")
    except Exception: return "", f"status {r.status_code}"
