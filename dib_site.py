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
            with _sync_playwright() as p:
                browser = p.chromium.launch(
                    headless=True,
                    args=["--no-sandbox", "--disable-dev-shm-usage",
                          "--disable-blink-features=AutomationControlled",
                          "--window-size=1366,768"]
                )
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    locale="en-GB",
                    viewport={"width": 1366, "height": 768},
                )
                context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                page = context.new_page()

                is_api = (".sd?" in url or "/api/" in url or url.endswith(".json"))
                if is_api:
                    page.goto(BASE + "/", wait_until="domcontentloaded", timeout=timeout * 1000)
                    for i in range(20):
                        page.wait_for_timeout(1500)
                        c_ = page.content()
                        if len(c_) > 5000 and not _parece_desafio(_Resp(200, c_)):
                            print(f"[PW] home ok após {i*1.5:.1f}s, len={len(c_)}", flush=True)
                            break
                    hdrs = dict(headers or {})
                    txt = page.evaluate("""async ([u, h]) => {
                        const r = await fetch(u, {headers: h, credentials: 'include'});
                        return await r.text();
                    }""", [url, hdrs])
                else:
                    page.goto(url, wait_until="domcontentloaded", timeout=timeout * 1000)
                    txt = ""
                    for i in range(20):
                        page.wait_for_timeout(1500)
                        txt = page.content()
                        if not _parece_desafio(_Resp(200, txt)):
                            print(f"[PW] página ok após {i*1.5:.1f}s, len={len(txt)}", flush=True)
                            break
                    if _parece_desafio(_Resp(200, txt)):
                        print(f"[PW] ainda desafio após 30s, len={len(txt)} título={re.search(r'<title[^>]*>(.*?)</title>', txt, re.I)}", flush=True)

                cookies = context.cookies()
                print(f"[PW] cookies obtidos: {len(cookies)} -> {[c['name'] for c in cookies]}", flush=True)
                browser.close()

                if cookies:
                    _PW_COOKIES = cookies
                    _PW_COOKIES_TS = time.time()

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
