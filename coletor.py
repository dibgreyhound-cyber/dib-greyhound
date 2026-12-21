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
dib.CFG["PRE_FILE"] = P("pre_corrida.json")      # o dib_core lê aqui o que foi guardado antes da largada

# a conexão "de fundo" do app (sessão própria) é a que vale aqui: o nome da thread decide qual sessão o Roteador usa
import threading            # noqa: E402
threading.current_thread().name = "acompanhamento"

LOG = []
def log(msg):
    linha = f"{time.strftime('%H:%M:%S')} {msg}"
    print(linha, flush=True)
    LOG.append(linha)


def status(n_an=None, n_re=None):
    if n_an is None:
        dados = app._aco_ler()
        n_an = sum(1 for d in dados.values() for e in d.values() if e.get("rank"))
        n_re = sum(1 for d in dados.values() for e in d.values() if e.get("real"))
    with open(P("STATUS.txt"), "w", encoding="utf-8") as f:
        f.write(f"Última atualização: {time.strftime('%Y-%m-%d %H:%M:%S')} UTC\n{n_an} analisadas · {n_re} com resultado\n\n")
        f.write("\n".join(LOG[-60:]) + "\n\nÚltimas respostas do site:\n")
        f.write("\n".join(f"{time.strftime('%H:%M:%S', time.localtime(t))} {u} -> {c}" for t, u, c in getattr(dib, "HTTP_LOG", [])[-25:]))


def enviar():
    """No GitHub Actions: salva os dados na branch já durante a rodada (assim o STATUS aparece sem esperar o fim)."""
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    import subprocess
    try:
        for cmd in (["git", "add", "-A"], ["git", "commit", "-qm", "Dados parciais " + time.strftime("%Y-%m-%d %H:%M") + " UTC"],
                    ["git", "push", "-q", "origin", "dados"]):
            subprocess.run(cmd, cwd=pasta, timeout=120, capture_output=True)
    except Exception:
        pass


def rodar(datas, t_fim):
    """Fica no ar até acabar o tempo: alterna entre os dias, espera o site liberar depois de um 580 e tenta de novo."""
    est = {d: {"corridas": None, "cache": {}, "fim": False} for d in datas}
    falhas, t_status = 0, time.time()
    while time.time() < t_fim:
        fez = False
        for d in datas:
            e = est[d]
            if e["fim"] or time.time() >= t_fim:
                continue
            if e["corridas"] is None:
                try:
                    e["corridas"] = app.buscar_lista(d, "")[0] or None
                except Exception:
                    e["corridas"] = None
                if e["corridas"] is None:
                    log(f"{d}: lista de corridas indisponível; tento de novo mais tarde.")
                    falhas += 1
                    continue
                log(f"{d}: {len(e['corridas'])} corridas na lista.")
            if time.time() >= e.get("pre_ate", 0):        # passo pré-corrida: guarda odds, treinador e Smart View das corridas que largam em até 30 min
                try:
                    rp = app.pre_passo(e["corridas"], d, P("pre_corrida.json"))
                    if rp.get("msg"):
                        log(rp["msg"])
                    if rp.get("freio"):
                        e["pre_ate"] = time.time() + 900      # o site recusou: o passo pré-corrida descansa 15 min (a análise segue)
                        log("pré-corrida: o site recusou; pauso só este passo por 15 minutos.")
                except Exception as ex:
                    log(f"pré-corrida: erro {type(ex).__name__}")
            r = app.acomp_passo(e["corridas"], d, e["cache"])
            log(r["msg"])
            if r.get("espera") is None:
                e["fim"] = True
                continue
            if r.get("falha"):
                falhas += 1
                break                          # a pausa vem logo abaixo
            if ": analisada" in r["msg"]:
                falhas = 0
                fez = True
                time.sleep(75)                 # ritmo bem gentil: em rajada o site bloqueia por ~1 hora
        if all(v["fim"] for v in est.values()):
            # o dia já está concluído: aproveita o tempo para completar as posições 4º-6º de corridas de 3 a 12 dias atrás
            try:
                rb = app.acomp_backfill()
            except Exception as ex:
                rb = None
                log(f"backfill: erro {type(ex).__name__}")
            if rb:
                log(rb["msg"])
                time.sleep(75)
                continue
            break
        if time.time() - t_status > 600:
            status(); enviar(); t_status = time.time()
        if falhas >= 2:
            log("O site está limitando (580): pauso 40 minutos sem fazer nenhum pedido e tento de novo.")
            status(); enviar(); t_status = time.time()
            time.sleep(min(2400, max(0, t_fim - time.time())))
            falhas = 0
            for v in est.values():
                if v["corridas"] is None:
                    pass
        elif not fez:
            time.sleep(60)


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
    try:
        rodar(datas, t_fim)
    except Exception as ex:
        log(f"erro inesperado: {ex}")
    n_an, n_re = relatorios(datas)
    log(f"Total guardado: {n_an} corridas analisadas, {n_re} com resultado.")
    status(n_an, n_re)

if __name__ == "__main__":
    main()
