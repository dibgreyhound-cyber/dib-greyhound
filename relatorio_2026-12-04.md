# Relatório do dia 2026-12-04 — modelo unico-8
Corridas analisadas: 2 · com resultado: 2 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **1/2 (50%)**
- Vencedor real estava no nosso top 3: **1/2 (50%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.50 de 3**
- Chance média que demos ao vencedor real: 16.2% (ao acaso seria ~17%) · log-loss 4.018 · Brier 0.897 (por corrida)
- Posição prevista do vencedor real: 1º: 1 · 6º: 1

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 2 | 9.1% | 0 | 0% |
| 10–15% | 3 | 13.5% | 0 | 0% |
| 15–20% | 3 | 16.5% | 0 | 0% |
| 20–30% | 1 | 24.2% | 0 | 0% |
| 30–100% | 2 | 33.9% | 1 | 50% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| transito | 0.00 | 0.00 | +0.00 | 0.00 | 0.00 |
| largada | 6.05 | 6.27 | -0.21 | 5.81 | 6.73 |
| split | 3.27 | 3.58 | -0.31 | 3.30 | 3.86 |
| time | 1.22 | 1.83 | -0.62 | 1.54 | 2.13 |
| cons_time | 1.10 | 1.83 | -0.73 | 1.81 | 1.86 |
| mtime | 4.11 | 5.50 | -1.39 | 4.78 | 6.22 |
| msplit | 4.00 | 5.41 | -1.41 | 4.85 | 5.96 |
| cons_split | 0.35 | 1.83 | -1.47 | 1.58 | 2.08 |
| cat | 3.00 | 5.50 | -2.50 | 5.00 | 6.00 |
| tadj | 4.54 | 7.33 | -2.79 | 6.11 | 8.55 |
| rec | 2.35 | 6.42 | -4.07 | 6.33 | 6.50 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 1 | 1 (100%) | 1 (100%) |
| Irregular | 1 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 1 | 2 | 0 | 33% |
| Padrão | 0 | 1 | 0 | 0% |
| Pontos + Tempo concordam | 1 | 3 | 0 | 25% |
| Todos | 1 | 3 | 0 | 25% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 1 | 2 | 0 |
| 7 | 0 | 1 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | ⭐ Forte | 1 Hes Always Right | 3 Minnies Daria | 80% | 8 | 2º | 3º | ✅ acertou |
| 10:32 Harlow | ⭐ Forte | 2 Foxrock Buddy | 3 Minnies Daria | 79% | 8 | fora top3 | 3º | ❌ errou |
| 10:32 Harlow | ⭐ Forte | 5 Cofam Tiger | 3 Minnies Daria | 76% | 8 | fora top3 | 3º | ❌ errou |
| 10:48 Harlow | Padrão | 1 Harriestown Kate | 6 Royston Rubble | 66% | 7 | fora top3 | 3º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 0/2

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Harlow | 2 | 1 (50%) | 1 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 415 | 2 | 1 (50%) | 1 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 2 (0%)
  - médio: 0 de 3 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | A7 415m | 4 Rathmeehan Judi 60p 32% > 1 Hes Always Right 52p 15% > 2 Foxrock Buddy 51p 15% | 4 Rathmeehan Judi 2/1 > 1 Hes Always Right 13/8 > 3 Minnies Daria 7/1 | ✅ | ✅ |
| 10:48 Harlow R2 | A7 415m | 1 Harriestown Kate 61p 35% > 6 Royston Rubble 53p 24% > 5 Brindle Bomber 50p 19% | 2 Fenview Luca 11/4 > 3 Hatmore Stockey 7/2 > 6 Royston Rubble 9/4 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:48 Harlow: previsto 1 Harriestown Kate (61p, perfil Irregular) · venceu 2 Fenview Luca · ""
