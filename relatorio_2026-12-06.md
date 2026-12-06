# Relatório do dia 2026-12-06 — modelo unico-8
Corridas analisadas: 6 · com resultado: 6 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **2/6 (33%)**
- Vencedor real estava no nosso top 3: **6/6 (100%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **2.50 de 3**
- Chance média que demos ao vencedor real: 24.7% (ao acaso seria ~17%) · log-loss 1.441 · Brier 0.870 (por corrida)
- Posição prevista do vencedor real: 1º: 2 · 2º: 1 · 3º: 3

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 4 | 5.5% | 0 | 0% |
| 10–15% | 6 | 13.1% | 0 | 0% |
| 15–20% | 10 | 17.4% | 2 | 20% |
| 20–30% | 7 | 24.8% | 2 | 29% |
| 30–100% | 4 | 38.0% | 2 | 50% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 10.59 | 8.00 | +2.59 | 9.42 | 6.03 |
| mtime | 7.79 | 6.00 | +1.79 | 6.92 | 4.73 |
| cat | 7.63 | 6.00 | +1.63 | 6.94 | 4.70 |
| time | 2.36 | 2.00 | +0.36 | 2.25 | 1.65 |
| cons_split | 2.10 | 2.00 | +0.10 | 1.96 | 2.06 |
| cons_time | 2.00 | 2.00 | +0.00 | 1.95 | 2.07 |
| rec | 7.00 | 7.00 | -0.00 | 7.15 | 6.79 |
| transito | -0.20 | -0.15 | -0.05 | -0.27 | 0.00 |
| msplit | 5.85 | 5.91 | -0.05 | 5.82 | 6.03 |
| largada | 6.69 | 6.77 | -0.08 | 6.60 | 7.02 |
| split | 3.75 | 3.95 | -0.20 | 3.99 | 3.90 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 5 | 1 (20%) | 4 (80%) |
| Irregular | 1 | 1 (100%) | 1 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 5 | 3 | 1 | 62% |
| Padrão | 7 | 0 | 0 | 100% |
| Pontos + Tempo concordam | 7 | 3 | 1 | 70% |
| Todos | 12 | 3 | 1 | 80% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 1 | 1 |
| 8 | 1 | 1 | 0 |
| 7 | 3 | 1 | 0 |
| 6 | 5 | 0 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:11 Valley | ⭐ Forte | 6 Affleck Airborne | 2 Knockroe Ace | 90% | 9 | 3º | fora top3 | ✅ acertou |
| 10:11 Valley | ⭐ Forte | 1 Spice Bag | 2 Knockroe Ace | 88% | 9 | fora top3 | fora top3 | — |
| 10:11 Valley | Padrão | 3 Slid John | 2 Knockroe Ace | 82% | 8 | 2º | fora top3 | ✅ acertou |
| 10:32 Doncaster | ⭐ Forte | 1 Cockneys Gals | 3 Ferryforth Axel | 82% | 6 | 1º | fora top3 | ✅ acertou |
| 10:32 Doncaster | Padrão | 1 Cockneys Gals | 2 Have You Heard | 72% | 7 | 1º | 3º | ✅ acertou |
| 10:41 Valley | ⭐ Forte | 3 Trionas Tangle | 2 Burgess Julie | 92% | 9 | 2º | fora top3 | ✅ acertou |
| 10:41 Valley | Padrão | 3 Trionas Tangle | 5 Gavins Cake | 73% | 6 | 2º | fora top3 | ✅ acertou |
| 10:48 Doncaster | ⭐ Forte | 5 Redbrick Beckham | 4 Rebel Vienna | 77% | 7 | 1º | 2º | ✅ acertou |
| 10:48 Doncaster | Padrão | 5 Redbrick Beckham | 1 Duggies Flyboy | 74% | 6 | 1º | 3º | ✅ acertou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 1 Grovenor Anna | 93% | 9 | fora top3 | 2º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 3 Baggios Raha | 92% | 8 | fora top3 | 3º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 2 Baggios Wildcat | 82% | 7 | fora top3 | 1º | ❌ errou |
| 10:57 Valley | Padrão | 2 Baggios Wildcat | 3 Baggios Raha | 73% | 6 | 1º | 3º | ✅ acertou |
| 11:01 Yarmouth | ⭐ Forte | 5 Brendas Bluebell | 6 Kilara Rodrigo | 91% | 9 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 5 Brendas Bluebell | 3 Somersham Lexie | 84% | 7 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 2 Chelms Charmer | 3 Somersham Lexie | 79% | 6 | 1º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 0/6

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 2 | 2 (100%) | 2 (100%) |
| Valley | 3 | 0 (0%) | 3 (100%) |
| Yarmouth | 1 | 0 (0%) | 1 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 450 | 2 | 2 (100%) | 2 (100%) |
| 460 | 2 | 0 (0%) | 2 (100%) |
| 462 | 1 | 0 (0%) | 1 (100%) |
| 645 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 10 (0%)
  - médio: 0 de 7 (0%)
  - alto: 0 de 1 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:11 Valley R1 | A6 460m | 6 Affleck Airborne 57p 24% > 1 Spice Bag 56p 20% > 4 Arrigle Buster 53p 20% | 4 Arrigle Buster 5/2 > 3 Slid John 6/1 > 6 Affleck Airborne 11/4 | ❌ | ✅ |
| 10:32 Doncaster R1 | B2 450m | 1 Cockneys Gals 60p 35% > 4 Real Gone Kid 51p 18% > 2 Have You Heard 49p 16% | 1 Cockneys Gals 6/4 > 4 Real Gone Kid 10/3 > 2 Have You Heard 11/4 | ✅ | ✅ |
| 10:41 Valley R3 | A5 460m | 3 Trionas Tangle 60p 29% > 6 Hawkfield Jazz 58p 28% > 4 Gizmo Cashout 51p 21% | 4 Gizmo Cashout 8/15 > 3 Trionas Tangle 5/2 > 6 Hawkfield Jazz 3/1 | ❌ | ✅ |
| 10:48 Doncaster R2 | B2 450m | 5 Redbrick Beckham 61p 34% > 1 Duggies Flyboy 49p 20% > 4 Rebel Vienna 47p 17% | 5 Redbrick Beckham 11/8 > 4 Rebel Vienna 15/8 > 1 Duggies Flyboy 7/1 | ✅ | ✅ |
| 10:57 Valley RValley Stayers Open | OR 645m | 5 Droopys Fearless 69p 51% > 2 Baggios Wildcat 51p 16% > 6 Ashway Joe 45p 13% | 2 Baggios Wildcat 5/6 > 1 Grovenor Anna 7/1 > 3 Baggios Raha 25/1 | ❌ | ✅ |
| 11:01 Yarmouth R1 | A2 462m | 5 Brendas Bluebell 60p 31% > 4 Backing It Up 60p 28% > 2 Chelms Charmer 56p 23% | 2 Chelms Charmer 6/4 > 4 Backing It Up 11/8 > 5 Brendas Bluebell 9/4 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:57 Valley: previsto 5 Droopys Fearless (69p, perfil Limpo) · venceu 2 Baggios Wildcat · ""
