# Relatório do dia 2026-12-08 — modelo novo-1b
Corridas analisadas: 2 · com resultado: 2 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **1/2 (50%)**
- Vencedor real estava no nosso top 3: **1/2 (50%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.50 de 3**
- Chance média que demos ao vencedor real: 28.5% (ao acaso seria ~17%) · log-loss 1.788 · Brier 0.773 (por corrida)
- Posição prevista do vencedor real: 1º: 1 · 6º: 1

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 3 | 8.0% | 1 | 33% |
| 10–15% | 1 | 14.3% | 0 | 0% |
| 15–20% | 2 | 17.4% | 0 | 0% |
| 20–30% | 3 | 25.1% | 0 | 0% |
| 30–100% | 1 | 51.6% | 1 | 100% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 50.00 | 46.06 | +3.94 | 44.63 | 47.78 |
| mspt | 12.50 | 9.55 | +2.95 | 8.33 | 11.00 |
| brtpt | 3.00 | 3.55 | -0.55 | 3.17 | 4.00 |
| catpt | 1.40 | 4.58 | -3.18 | 3.90 | 5.40 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 2 | 1 (50%) | 2 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 1 | 0 | 0 | 100% |
| Pontos + Tempo concordam | 1 | 0 | 0 | 100% |
| Todos | 1 | 0 | 0 | 100% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 1 | 0 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 11:01 Sheffield | Padrão | 5 Timeless Truth | 6 Supa Mizzy | 63% | 8 | 3º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 1/2

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Sheffield | 2 | 1 (50%) | 1 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 500 | 2 | 1 (50%) | 1 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 2 (0%)
  - médio: 0 de 3 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 11:01 Sheffield R1 | A6 500m | 5 Timeless Truth 111p 28% > 4 Frantic Friday 98p 22% > 3 Get Up Paddy 89p 18% | 2 Chiltern Truffle 5/2 > 4 Frantic Friday 10/3 > 5 Timeless Truth 6/1 | ❌ | ❌ |
| 11:52 Sheffield R4 | HP 500m | 3 Coonough Sheila 106p 52% > 6 Conlig Boy 70p 25% > 2 Slippy Shane 42p 14% | 3 Coonough Sheila 4/6 > 1 Stouke Lulu 2/1 > 4 Text Roisin 11/2 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- Nenhum caso.
