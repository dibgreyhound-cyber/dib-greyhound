# =============================================================================
# DIB Greyhound — Core Engine
# Versão: 5.2-Ajustada | Data: 2026-12-07
# Base de calibração: 448 corridas reais
# =============================================================================

import math
import json
from typing import Dict, List, Tuple, Optional

# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÕES PRINCIPAIS — PESOS E REGRAS AJUSTADOS
# ═══════════════════════════════════════════════════════════════════════════

CONFIG = {
    "versao": "DIB 5.2-Ajustada",
    "tau": 38.0,  # ✅ Corrigido: reduz superconfiança
    
    # ✅ PESOS RECALIBRADOS com dados reais de 448 corridas
    "pesos": {
        "tadj": 30,      # 🏆 Melhor preditor — aumentado significativamente
        "mtime": 20,     # 🥈 Segundo melhor — reforçado
        "time": 8,       # Mantém valorização
        "rec": 12,       # Recuperação na reta final
        "largada": 7,    # Posição de saída
        "msplit": 6,     # Melhor setor médio
        "split": 3,      # Setor médio atual — pouco impacto real
        "cons_time": 4,  # Consistência de tempo
        "cat": 9,        # Força da categoria
        "cons_split": 1, # Consistência de setor — quase inútil nos dados
        "transito": 0    # ❌ REMOVIDO — não separou vencedores nos seus dados
    },
    # Soma verificada: 30+20+8+12+7+6+3+4+9+1+0 = 100 ✅
    
    # 🛡️ REGRAS DE AVB — mais rigorosas
    "AVB": {
        "min_criterios": 6,
        "prob_min": 62.0,           # 58 → 62 — só aprovar com confiança real
        "overall_dif_min": 12.0,    # 10 → 12 — precisa de clareza no topo
        "tempo_dif_min": 0.15,      # Diferença mínima de tempo
        "dias_max": 14,             # Limite de dias sem corrida
        
        # ✅ Pistas com histórico comprovadamente baixo de acerto
        "pistas_proibidas": [
            "Thurles", "Dunstall Park", "Kinsley",
            "Newcastle", "Valley", "Sunderland"
        ],
        
        # ✅ Faixa de distância confiável
        "distancia_min": 238,
        "distancia_max": 600,
    },
    
    # Critérios de pontuação
    "crit_ordem": ["tadj", "mtime", "time", "largada", "msplit",
                   "split", "cons_time", "cons_split", "rec", "cat", "transito"],
}

# ═══════════════════════════════════════════════════════════════════════════
# FUNÇÃO DE VERIFICAÇÃO — NO BET AUTOMÁTICO
# ═══════════════════════════════════════════════════════════════════════════

def verificar_corrida_apta(eligiveis: List[Dict], nome_pista: str, 
                           distancia_m: Optional[float] = None) -> Tuple[bool, str]:
    """
    Verifica se a corrida deve ser analisada ou pulada.
    Retorna: (apta: bool, motivo: str)
    """
    # ❌ Pistas com histórico comprovadamente ruim
    pistas_ruins = {
        "Thurles": "Taxa de acerto muito baixa",
        "Dunstall Park": "Histórico negativo",
        "Kinsley": "Pouca precisão",
        "Newcastle": "Inconsistência",
        "Valley": "Pista irregular",
        "Sunderland": "Baixa confiabilidade"
    }
    
    if nome_pista in pistas_ruins:
        return False, f"NO BET — {pistas_ruins[nome_pista]}: {nome_pista}"
    
    # ❌ Verificar distância
    if distancia_m is not None:
        if distancia_m < CONFIG["AVB"]["distancia_min"] or distancia_m > CONFIG["AVB"]["distancia_max"]:
            return False, f"NO BET — Distância fora da faixa confiável: {distancia_m}m"
    
    # ❌ Poucos competidores
    if len(eligiveis) < 5:
        return False, f"NO BET — Apenas {len(eligiveis)} galgos na corrida"
    
    # ❌ Topo muito empatado
    if len(eligiveis) >= 2:
        dif_top = eligiveis[0]["overall"] - eligiveis[1]["overall"]
        if dif_top < 8:
            return False, f"NO BET — Topo muito empatado (dif: {dif_top:.1f} pts)"
    
    # ❌ Campo muito compacto
    max_ov = max(g["overall"] for g in eligiveis)
    min_ov = min(g["overall"] for g in eligiveis)
    if max_ov - min_ov < 12:
        return False, "NO BET — Campo muito compacto, sem favorito claro"
    
    # ✅ Corrida apta
    return True, "✅ Corrida apta para análise"

# ═══════════════════════════════════════════════════════════════════════════
# CÁLCULO DO OVERALL — PONTUAÇÃO PONDERADA
# ═══════════════════════════════════════════════════════════════════════════

def calcular_overall(dados_galgos: List[Dict]) -> List[Dict]:
    """
    Calcula a pontuação final (Overall) de cada galgo.
    Entra: lista com todos os critérios normalizados
    Sai: mesma lista com 'overall' calculado e ordenada por pontuação
    """
    pesos = CONFIG["pesos"]
    
    for galgo in dados_galgos:
        pontuacao_total = 0.0
        peso_aplicado = 0
        
        for criterio in CONFIG["crit_ordem"]:
            peso = pesos.get(criterio, 0)
            if peso > 0 and criterio in galgo:
                pontuacao_total += galgo[criterio] * peso
                peso_aplicado += peso
        
        # Garantir divisão correta
        galgo["overall"] = pontuacao_total / peso_aplicado if peso_aplicado > 0 else 0.0
    
    # Ordenar por pontuação (maior primeiro)
    dados_ordenados = sorted(dados_galgos, key=lambda x: x["overall"], reverse=True)
    return dados_ordenados

# ═══════════════════════════════════════════════════════════════════════════
# CÁLCULO DE PROBABILIDADES — SOFTMAX COM TAU AJUSTADO
# ═══════════════════════════════════════════════════════════════════════════

def calcular_probabilidades(eligiveis: List[Dict]) -> List[Dict]:
    """
    Converte pontuação overall em probabilidade de vitória (Softmax).
    Tau ajustado reduz superconfiança do modelo.
    """
    tau = CONFIG["tau"]
    
    # Extrair pontuações
    pontuacoes = [g["overall"] for g in eligiveis]
    max_pont = max(pontuacoes)  # Estabilizador numérico
    
    # Softmax com temperatura
    exp_valores = [math.exp((p - max_pont) / tau) for p in pontuacoes]
    soma_exp = sum(exp_valores)
    
    for i, galgo in enumerate(eligiveis):
        galgo["chance"] = round((exp_valores[i] / soma_exp) * 100, 1)
    
    return eligiveis

# ═══════════════════════════════════════════════════════════════════════════
# AVALIAÇÃO DE AVB — VERIFICAÇÃO DE CRITÉRIOS
# ═══════════════════════════════════════════════════════════════════════════

def avaliar_avb(eligiveis: List[Dict], dados_corrida: Dict) -> Dict:
    """
    Avalia se a corrida tem AVB aprovado ou não.
    Retorna dicionário com resultado completo.
    """
    avb_cfg = CONFIG["AVB"]
    nome_pista = dados_corrida.get("pista", "")
    distancia = dados_corrida.get("distancia")
    
    # Primeiro: verificar se a corrida é apta
    apta, motivo = verificar_corrida_apta(eligiveis, nome_pista, distancia)
    if not apta:
        return {
            "tipo": "NO_BET",
            "status": "REJEITADO",
            "motivo": motivo,
            "favorito": None,
            "desafiante": None,
            "diferenca_overall": None,
            "diferenca_tempo": None,
            "chance_favorito": None,
            "critérios_cumpridos": 0
        }
    
    if len(eligiveis) < 2:
        return {
            "tipo": "NO_BET",
            "status": "REJEITADO",
            "motivo": "Menos de 2 galgos elegíveis",
            "favorito": None,
            "desafiante": None,
            "diferenca_overall": None,
            "diferenca_tempo": None,
            "chance_favorito": None,
            "critérios_cumpridos": 0
        }
    
    # Selecionar favorito e desafiante
    fav = eligiveis[0]
    desaf = eligiveis[1]
    
    # Calcular diferenças
    dif_overall = fav["overall"] - desaf["overall"]
    dif_tempo = fav.get("tadj", 0) - desaf.get("tadj", 0)
    chance_fav = fav.get("chance", 0)
    
    # Contar critérios cumpridos
    criterios_cumpridos = 0
    criterios_cumpridos += 1 if chance_fav >= avb_cfg["prob_min"] else 0
    criterios_cumpridos += 1 if dif_overall >= avb_cfg["overall_dif_min"] else 0
    criterios_cumpridos += 1 if abs(dif_tempo) >= avb_cfg["tempo_dif_min"] else 0
    criterios_cumpridos += 1 if fav.get("dias_corrida", 0) <= avb_cfg["dias_max"] else 0
    
    # Determinar tipo de AVB
    if (criterios_cumpridos >= avb_cfg["min_criterios"] and
        chance_fav >= avb_cfg["prob_min"] and
        dif_overall >= avb_cfg["overall_dif_min"]):
        
        tipo = "⭐ FORTE" if dif_overall >= 15 and chance_fav >= 70 else "PADRÃO"
        status = "APROVADO"
        motivo = f"AVB {tipo} — {criterios_cumpridos}/{avb_cfg['min_criterios']} critérios"
    else:
        tipo = "INDEFINIDO"
        status = "REJEITADO"
        motivo = f"Não cumpre critérios mínimos ({criterios_cumpridos}/{avb_cfg['min_criterios']})"
    
    return {
        "tipo": tipo,
        "status": status,
        "motivo": motivo,
        "favorito": fav,
        "desafiante": desaf,
        "diferenca_overall": round(dif_overall, 2),
        "diferenca_tempo": round(dif_tempo, 3),
        "chance_favorito": round(chance_fav, 1),
        "critérios_cumpridos": criterios_cumpridos
    }

# ═══════════════════════════════════════════════════════════════════════════
# FUNÇÃO PRINCIPAL — PROCESSAR CORRIDA COMPLETA
# ═══════════════════════════════════════════════════════════════════════════

def processar_corrida(dados_galgos: List[Dict], dados_corrida: Dict) -> Dict:
    """
    Fluxo completo de processamento de uma corrida:
    1. Calcular Overall → 2. Calcular probabilidades → 3. Avaliar AVB
    """
    # Passo 1: Pontuação ponderada
    classificados = calcular_overall(dados_galgos)
    
    # Passo 2: Probabilidades de vitória
    classificados = calcular_probabilidades(classificados)
    
    # Passo 3: Avaliação de AVB
    resultado_avb = avaliar_avb(classificados, dados_corrida)
    
    return {
        "versao_modelo": CONFIG["versao"],
        "total_galgos": len(classificados),
        "classificacao": classificados,
        "avb": resultado_avb
    }

# ═══════════════════════════════════════════════════════════════════════════
# FIM DO ARQUIVO
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(f"✅ DIB Core Engine — Versão {CONFIG['versao']} carregada com sucesso!")
    print(f"📊 Tau: {CONFIG['tau']}")
    print(f"⚖️ Pesos ativos: {CONFIG['pesos']}")
