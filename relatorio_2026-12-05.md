# Relatório do dia 2026-12-05 — modelo unico-8
Corridas analisadas: 5 · com resultado: 5 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **3/5 (60%)**
- Vencedor real estava no nosso top 3: **4/5 (80%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.60 de 3**
- Chance média que demos ao vencedor real: 25.4% (ao acaso seria ~17%) · log-loss 1.430 · Brier 0.789 (por corrida)
- Posição prevista do vencedor real: 1º: 3 · 2º: 1 · 4º: 1

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 3 | 9.2% | 0 | 0% |
| 10–15% | 7 | 11.9% | 1 | 14% |
| 15–20% | 7 | 17.2% | 0 | 0% |
| 20–30% | 7 | 23.0% | 2 | 29% |
| 30–100% | 3 | 35.5% | 2 | 67% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| mtime | 7.60 | 6.00 | +1.60 | 6.27 | 5.66 |
| tadj | 9.06 | 8.00 | +1.06 | 8.31 | 7.61 |
| cat | 6.59 | 6.00 | +0.59 | 5.84 | 6.20 |
| rec | 7.54 | 7.00 | +0.54 | 7.32 | 6.60 |
| time | 2.42 | 2.00 | +0.42 | 2.18 | 1.77 |
| cons_split | 2.22 | 2.00 | +0.22 | 1.93 | 2.08 |
| msplit | 6.10 | 5.90 | +0.20 | 5.76 | 6.08 |
| largada | 7.00 | 6.84 | +0.16 | 6.75 | 6.94 |
| transito | 0.00 | -0.07 | +0.07 | -0.13 | 0.00 |
| split | 3.91 | 3.93 | -0.03 | 3.93 | 3.93 |
| cons_time | 1.91 | 2.00 | -0.09 | 1.80 | 2.25 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 3 | 3 (100%) | 3 (100%) |
| Irregular | 2 | 0 (0%) | 1 (50%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 1 | 0 | 0 | 100% |
| Padrão | 0 | 1 | 0 | 0% |
| Pontos + Tempo concordam | 1 | 0 | 0 | 100% |
| Todos | 1 | 1 | 0 | 50% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 6 | 1 | 1 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Doncaster | ⭐ Forte | 2 Abigails Marina | 6 Keefill Bandit | 80% | 6 | 1º | 3º | ✅ acertou |
| 10:32 Doncaster | Padrão | 4 Busy Cailin | 6 Keefill Bandit | 70% | 6 | fora top3 | 3º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 4/5

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 3 | 2 (67%) | 3 (100%) |
| Monmore | 1 | 0 (0%) | 0 (0%) |
| Romford | 1 | 1 (100%) | 1 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 275 | 1 | 1 (100%) | 1 (100%) |
| 400 | 1 | 1 (100%) | 1 (100%) |
| 450 | 2 | 1 (50%) | 2 (100%) |
| 480 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 8 (0%)
  - médio: 0 de 6 (0%)
  - alto: 0 de 1 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Doncaster R1 | B2 450m | 2 Abigails Marina 61p 37% > 4 Busy Cailin 54p 20% > 1 Redbrick Iceman 47p 17% | 2 Abigails Marina 15/8 > 1 Redbrick Iceman 7/2 > 6 Keefill Bandit 7/4 | ✅ | ✅ |
| 10:48 Doncaster R2 | B3 450m | 3 Redbrick Beyonce 60p 37% > 6 Redbrick Nuke 54p 20% > 4 Zari Hunter 47p 16% | 6 Redbrick Nuke 7/4 > 1 Droopys Trendy 7/1 > 2 Water Diviner 4/1 | ❌ | ✅ |
| 11:01 Monmore R1 | A7 480m | 2 Aero Crumpet 59p 28% > 4 Bloos Ladysandra 55p 22% > 3 Afternoondelight 51p 18% | 1 Shes Back 7/2 > 3 Afternoondelight 4/1 > 2 Aero Crumpet 6/4 | ❌ | ❌ |
| 11:04 Doncaster R3 | D2 275m | 5 Sullane Danny 58p 33% > 4 Private Soul 54p 24% > 3 Grouchos Joe 50p 22% | 5 Sullane Danny 15/8 > 4 Private Soul 2/1 > 2 Knockrour Fly 3/1 | ✅ | ✅ |
| 11:09 Romford R1 | A7 400m | 4 Carlow Road 54p 24% > 3 Droopys Onenonly 52p 19% > 2 London Lights 52p 19% | 4 Carlow Road 7/2 > 6 Da Capsule 6/1 > 1 Aero Megan 13/2 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:48 Doncaster: previsto 3 Redbrick Beyonce (60p, perfil Irregular) · venceu 6 Redbrick Nuke · ""
