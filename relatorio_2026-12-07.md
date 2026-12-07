# Relatório do dia 2026-12-07 — modelo unico-12
Corridas analisadas: 4 · com resultado: 4 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **1/4 (25%)**
- Vencedor real estava no nosso top 3: **3/4 (75%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **2.00 de 3**
- Chance média que demos ao vencedor real: 21.2% (ao acaso seria ~17%) · log-loss 1.563 · Brier 0.766 (por corrida)
- Posição prevista do vencedor real: 1º: 1 · 2º: 2 · 5º: 1

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 2 | 8.4% | 0 | 0% |
| 10–15% | 4 | 12.5% | 0 | 0% |
| 15–20% | 12 | 17.5% | 2 | 17% |
| 20–30% | 4 | 23.0% | 2 | 50% |
| 30–100% | 1 | 31.8% | 0 | 0% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 13.26 | 10.06 | +3.20 | 11.58 | 8.55 |
| mtime | 10.30 | 7.67 | +2.64 | 8.85 | 6.48 |
| cat | 6.85 | 5.75 | +1.10 | 6.31 | 5.19 |
| msplit | 5.08 | 4.22 | +0.87 | 4.03 | 4.40 |
| split | 3.90 | 3.29 | +0.61 | 3.10 | 3.49 |
| time | 2.52 | 1.92 | +0.61 | 2.15 | 1.68 |
| largada | 4.29 | 3.73 | +0.56 | 3.55 | 3.90 |
| cons_split | 2.21 | 1.92 | +0.30 | 1.97 | 1.86 |
| cons_time | 2.16 | 1.92 | +0.24 | 2.19 | 1.64 |
| transito | 0.00 | 0.00 | +0.00 | 0.00 | 0.00 |
| rec | 7.10 | 7.19 | -0.09 | 8.15 | 6.23 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 2 | 0 (0%) | 0 (0%) |
| Limpo | 2 | 1 (50%) | 2 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 3 | 2 | 0 | 60% |
| Pontos + Tempo concordam | 1 | 2 | 0 | 33% |
| Todos | 3 | 2 | 0 | 60% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 6 | 3 | 2 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | Padrão | 2 Soldeu | 6 Westfield Aida | 72% | 6 | fora top3 | 3º | ❌ errou |
| 10:32 Harlow | Padrão | 1 Salems Gladiator | 6 Westfield Aida | 69% | 6 | 2º | 3º | ✅ acertou |
| 10:32 Harlow | Padrão | 3 Campside Nelly | 6 Westfield Aida | 68% | 6 | fora top3 | 3º | ❌ errou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 2 Whitty Mac | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 5 Jovial Jason | 66% | 6 | 1º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 2/4

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Dunstall Park | 1 | 0 (0%) | 1 (100%) |
| Harlow | 1 | 0 (0%) | 0 (0%) |
| Youghal | 2 | 1 (50%) | 2 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 1 | 0 (0%) | 0 (0%) |
| 270 | 1 | 0 (0%) | 1 (100%) |
| 480 | 2 | 1 (50%) | 2 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 9 (0%)
  - médio: 0 de 2 (0%)
  - alto: 0 de 1 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | D5 238m | 2 Soldeu 58p 20% > 1 Salems Gladiator 54p 19% > 3 Campside Nelly 52p 18% | 4 Tullymurry Croft 15/8 > 1 Salems Gladiator 5/4 > 6 Westfield Aida 5/1 | ❌ | ❌ |
| 11:01 Dunstall Park R1 | D2 270m | 4 Timahoe Rocky 66p 32% > 6 Elsies Aoife 60p 25% > 2 Belindas Royal 44p 15% | 6 Elsies Aoife 15/8 > 2 Belindas Royal 17/2 > 5 Quivers Jazz 4/1 | ❌ | ✅ |
| 11:13 Youghal R1 | A6 480m | 4 Witches Giza 63p 23% > 6 Lady Bing 60p 20% > 3 Carefree Raven 54p 19% | 6 Lady Bing 5/2 > 4 Witches Giza 9/2 > 1 Band Of Velvet 9/2 | ❌ | ✅ |
| 12:04 Youghal R4 | A3 480m | 2 Slaneyside Rian 60p 23% > 4 Corrin Dorothy 59p 19% > 1 Shanbally Gem 53p 17% | 2 Slaneyside Rian 13/8 > 4 Corrin Dorothy 11/2 > 1 Shanbally Gem 9/4 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Harlow: previsto 2 Soldeu (58p, perfil Trombador) · venceu 4 Tullymurry Croft · ""
- 11:01 Dunstall Park: previsto 4 Timahoe Rocky (66p, perfil Trombador) · venceu 6 Elsies Aoife · ""
