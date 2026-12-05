"""
coletor.py - coleta o Acompanhamento SEM abrir o app (roda no GitHub Actions, ver .github/workflows/coletar.yml).

Para cada corrida do dia (e do dia anterior, se ficou algo pendente): analisa só com corridas anteriores ao dia, busca o resultado no Form
do Racing Post e guarda tudo em <pasta>/acompanhamento.json (+ os CSV de AvB/Overall e os relatórios .md).
Uso:  python coletor.py <pasta_dos_dados> [minutos_maximos]
"""
import os, sys, time, types, json
from datetime import timedelta

os.environ["DIB_HEADLESS"] = "1"


class _St(types.ModuleType):
    """Streamlit de mentira: o app.py e o dib_core importam streamlit, mas aqui não há tela."""
    def __getattr__(self, n):
        return lambda *a, **k: None


def _deco(*a, **k):
    if len(a) == 1 and callable(a[0]) and not k:
        return a[0]
    return lambda f: f


_st = _St("streamlit")
_st.cache_resource = _deco
_st.cache_data = _deco
_st.session_state = {}
_cmp = types.ModuleType("streamlit.components"); _cmp1 = types.ModuleType("streamlit.components.v1"); _cmp1.html = lambda *a, **k: None
_st.components = _cmp
sys.modules.update({"streamlit": _st, "streamlit.components": _cmp, "streamlit.components.v1": _cmp1})

pasta = sys.argv[1] if len(sys.argv) > 1 else "dados"
orcamento = float(sys.argv[2]) if len(sys.argv) > 2 else 90.0       # minutos
os.makedirs(pasta, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import app            # noqa: E402  (importa as funções do app sem desenhar a tela)
import dib_core as dib   # noqa: E402
import dib_rel        # noqa: E402

P = lambda nome: os.path.join(pasta, nome)
app.ACOMP_ARQ = P("acompanhamento.json")
app.RES_PADRAO_ARQ = P("endereco_resultado.json")
for k in ("AVB_FILE", "OVERALL_FILE", "CALIB_FILE"):
    dib.CFG[k] = P(os.path.basename(dib.CFG[k]))
dib.aplicar_preset("flex")

# a conexão "de fundo" do app (sessão própria) é a que vale aqui: o nome da thread decide qual sessão o Roteador usa
import threading            # noqa: E402
threading.current_thread().name = "acompanhamento"

LOG = []
def log(msg):
    linha = f"{time.strftime('%H:%M:%S')} {msg}"
    print(linha, flush=True)
    LOG.append(linha)


def processar(data_str, t_fim):
    corridas = app.buscar_lista(data_str, "")[0] or []
    if not corridas:
        log(f"{data_str}: lista de corridas indisponível (veja as respostas do site no status).")
        return
    log(f"{data_str}: {len(corridas)} corridas na lista.")
    cache, falhas = {}, 0
    while time.time() < t_fim:
        r = app.acomp_passo(corridas, data_str, cache)
        log(r["msg"])
        if r.get("espera") is None:
            break
        if r.get("falha"):
            falhas += 1
            if falhas >= 4:
                log("O site recusou 4 vezes seguidas: encerro esta rodada (a próxima tenta de novo).")
                break
            time.sleep(45)
            continue
        falhas = 0
        if ": analisada" not in r["msg"]:
            break                      # nada pronto agora (corridas futuras ou esperando o resultado)
        time.sleep(6)                  # ritmo gentil com o site


def relatorios(datas):
    dados = app._aco_ler()
    ver = dib.CFG.get("VERSAO", "")
    todas = []
    for dia in sorted(dados):
        ents = [e for e in dados[dia].values() if e.get("rank") and e.get("real")]
        ents.sort(key=lambda e: (e.get("hora", ""), e.get("pista", "")))
        todas += ents
        if dia in datas and ents:
            with open(P(f"relatorio_{dia}.md"), "w", encoding="utf-8") as f:
                f.write(dib_rel.gerar(ents, dia, ver))
    if todas:
        with open(P("relatorio_acumulado.md"), "w", encoding="utf-8") as f:
            f.write(dib_rel.gerar(todas, "acumulado", ver))
    n_an = sum(1 for d in dados.values() for e in d.values() if e.get("rank"))
    n_re = sum(1 for d in dados.values() for e in d.values() if e.get("real"))
    return n_an, n_re


def main():
    t_fim = time.time() + orcamento * 60
    hoje = app.agora_uk()
    datas = [(hoje - timedelta(days=1)).strftime("%Y-%m-%d"), hoje.strftime("%Y-%m-%d")]
    for d in datas:
        try:
            processar(d, t_fim)
        except Exception as ex:
            log(f"{d}: erro inesperado: {ex}")
    n_an, n_re = relatorios(datas)
    log(f"Total guardado: {n_an} corridas analisadas, {n_re} com resultado.")
    with open(P("STATUS.txt"), "w", encoding="utf-8") as f:
        f.write(f"Última rodada: {time.strftime('%Y-%m-%d %H:%M:%S')} UTC\n{n_an} analisadas · {n_re} com resultado\n\n")
        f.write("\n".join(LOG[-60:]) + "\n\nÚltimas respostas do site:\n")
        f.write("\n".join(f"{time.strftime('%H:%M:%S', time.localtime(t))} {u} -> {c}" for t, u, c in getattr(dib, "HTTP_LOG", [])[-25:]))


if __name__ == "__main__":
    main()
