# -*- coding: utf-8 -*-
"""prefetch.py - Baixa todos os cartões do dia atual (hora UK) e salva em JSON.
Roda no GitHub Actions (cron 00:01 UTC = 21:01 BRT, quando no UK já é 00:01 do dia seguinte).
Usa curl_cffi direto (chrome124) com fallback automático Playwright via dib_site.
O JSON gerado (prefetch_<data>.json) fica no branch "dados" e é lido pelo app.
"""
import os, sys, json, time
from datetime import datetime
import dib_site


def _data_alvo():
    d = (os.environ.get("DATA_ALVO") or "").strip()
    if d:
        return d
    try:
        from zoneinfo import ZoneInfo
        uk = datetime.now(ZoneInfo("Europe/London"))
    except Exception:
        uk = datetime.utcnow()
    return uk.strftime("%Y-%m-%d")


def _para_json(dogs):
    out = []
    for d in dogs:
        d2 = dict(d)
        runs = []
        for r in d.get("runs", []):
            r2 = dict(r)
            if isinstance(r2.get("date"), datetime):
                r2["date"] = r2["date"].isoformat()
            runs.append(r2)
        d2["runs"] = runs
        out.append(d2)
    return out


def main():
    data_str = _data_alvo()
    print(f"=== prefetch {data_str} ===", flush=True)
    print(f"curl_cffi={dib_site._curl_requests is not None} playwright={dib_site._TEM_PLAYWRIGHT}", flush=True)
    get = dib_site._wrap_get()
    corridas, tent, _ = dib_site.lista_dia(data_str, get)
    print(f"lista_dia: {len(corridas)} corridas | tentativas: {tent}", flush=True)
    if not corridas:
        print(f"FASTLY_STATUS: {dib_site.FASTLY_STATUS}", flush=True)
        print("ERRO: lista vazia. abortando.", flush=True)
        return 1

    slugs = sorted({c["slug"] for c in corridas})
    for slug in slugs:
        try:
            dib_site.completar_meta_pista(corridas, data_str, slug, get)
        except Exception as e:
            print(f"  meta {slug}: {e}", flush=True)

    saida, erros = {}, 0
    t0 = time.time()
    for i, c in enumerate(corridas, 1):
        rid = c["id"]
        try:
            dogs, meta, meta_info = dib_site.extrair_novo(rid, data_str, c.get("slug", ""), get)
            saida[rid] = {
                "dogs": _para_json(dogs),
                "meta": meta,
                "meta_info": meta_info,
                "slug": c.get("slug", ""),
            }
            n = len([d for d in dogs if d.get("name") != "vacant"])
            print(f"  [{i}/{len(corridas)}] ok {rid} {c.get('pista')} {c.get('hora')}: {n} galgos", flush=True)
        except Exception as e:
            erros += 1
            print(f"  [{i}/{len(corridas)}] ERRO {rid}: {e}", flush=True)

    out = f"prefetch_{data_str}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False)
    dt = int(time.time() - t0)
    print(f"=== salvo em {out}: {len(saida)} corridas, {erros} erros, {dt}s ===", flush=True)
    return 0 if len(saida) > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
