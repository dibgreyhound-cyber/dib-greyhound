from curl_cffi import requests as creq

url = "https://www.racingpost.com/racecards/2026-12-27"

for imp in ["chrome124", "chrome120", "chrome110"]:
    try:
        r = creq.get(url, impersonate=imp, timeout=30)
        print(f"[{imp}] status={r.status_code} tamanho={len(r.text)}")
        print("Início:", r.text[:200].replace("\n", " "))
    except Exception as e:
        print(f"[{imp}] ERRO: {e}")
