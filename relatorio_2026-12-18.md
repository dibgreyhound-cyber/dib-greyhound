# Relatório do dia 2026-12-18 — modelo novo-1j
Corridas analisadas: 11 · com resultado: 11 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **2/11 (18%)**
- Vencedor real estava no nosso top 3: **6/11 (55%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.55 de 3**
- Chance média que demos ao vencedor real: 19.2% (ao acaso seria ~17%) · log-loss 1.766 · Brier 0.948 (por corrida)
- Posição prevista do vencedor real: 1º: 2 · 3º: 4 · 4º: 1 · 5º: 3 · 6º: 1

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 8
- Favorito do mercado venceu: **1/8 (12%)** · nosso 1º venceu: **2/8 (25%)**
- Concordamos com o favorito em 2 corridas: venceu 1 (50%)
- Discordamos em 6: nosso 1º venceu 1 (17%) · o favorito venceu 0 (0%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **+0.5** (+6%) · favorito **-6.0** (-75%) · só nas discordâncias **+0.5**
- Log-loss no vencedor (menor = melhor): modelo 1.747 · mercado 1.651
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 9 | 7.5% | 2 | 22% |
| 10–15% | 11 | 13.1% | 4 | 36% |
| 15–20% | 14 | 18.0% | 0 | 0% |
| 20–30% | 15 | 23.8% | 3 | 20% |
| 30–100% | 8 | 34.9% | 2 | 25% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| mspt | 19.77 | 18.64 | +1.13 | 19.70 | 17.31 |
| brtpt | 4.36 | 3.73 | +0.63 | 3.89 | 3.52 |
| catpt | 11.77 | 11.80 | -0.03 | 12.15 | 11.37 |
| vel | 48.42 | 48.53 | -0.12 | 49.17 | 47.72 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 3 | 1 (33%) | 3 (100%) |
| Trombador | 3 | 1 (33%) | 2 (67%) |
| Limpo | 5 | 0 (0%) | 2 (40%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 5 | 12 | 0 | 29% |
| Pontos + Tempo concordam | 1 | 6 | 0 | 14% |
| Todos | 5 | 12 | 0 | 29% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 2 | 9 | 0 |
| 10 | 3 | 3 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:48 Harlow | Padrão | 2 Rathmeehan Suzy | 5 Kiskillo | 74% | 9 | 1º | 6º | ✅ acertou |
| 10:48 Harlow | Padrão | 1 Sunnyside Ellie | 5 Kiskillo | 64% | 9 | 4º | 6º | ✅ acertou |
| 10:48 Harlow | Padrão | 4 Edanmount Lady | 5 Kiskillo | 61% | 10 | 2º | 6º | ✅ acertou |
| 11:09 Central Park | Padrão | 4 Pearces Bluebell | 5 Havana Skater | 74% | 9 | 5º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 3 Scary Moll Dolls | 5 Havana Skater | 64% | 9 | 4º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 2 Always Bright | 5 Havana Skater | 61% | 9 | 6º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 4 Pearces Bluebell | 6 Pearces Turbo | 61% | 9 | 5º | 3º | ❌ errou |
| 11:09 Central Park | Padrão | 1 Scilly Paris | 5 Havana Skater | 51% | 9 | 2º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 6 Revilo Grace | 2 Downgraded | 81% | 9 | 5º | 2º | ❌ errou |
| 11:13 Mullingar | Padrão | 1 Exiles Bucko | 2 Downgraded | 76% | 9 | 3º | 2º | ❌ errou |
| 11:13 Mullingar | Padrão | 3 Killeshil Hazel | 5 Crunchie | 76% | 10 | 4º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 6 Revilo Grace | 5 Crunchie | 75% | 9 | 5º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 1 Exiles Bucko | 5 Crunchie | 69% | 10 | 3º | 1º | ❌ errou |
| 11:21 Harlow | Padrão | 3 Market | 6 Hey Hurricane | 71% | 9 | 5º | 3º | ❌ errou |
| 11:21 Harlow | Padrão | 5 Boreen Pearl | 6 Hey Hurricane | 68% | 10 | 4º | 3º | ❌ errou |
| 11:21 Harlow | Padrão | 1 Makeit Sway | 6 Hey Hurricane | 64% | 10 | 1º | 3º | ✅ acertou |
| 11:21 Harlow | Padrão | 2 Old Bed Forrest | 6 Hey Hurricane | 60% | 10 | 2º | 3º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 7/11

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 2 | 1 (50%) | 1 (50%) |
| Harlow | 4 | 1 (25%) | 3 (75%) |
| Hove | 3 | 0 (0%) | 1 (33%) |
| Mullingar | 2 | 0 (0%) | 1 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 2 | 1 (50%) | 2 (100%) |
| 277 | 1 | 0 (0%) | 0 (0%) |
| 415 | 2 | 0 (0%) | 1 (50%) |
| 480 | 2 | 0 (0%) | 1 (50%) |
| 491 | 1 | 1 (100%) | 1 (100%) |
| 500 | 3 | 0 (0%) | 1 (33%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 22 (0%)
  - médio: 0 de 26 (0%)
  - alto: 0 de 4 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | A7 415m | 1 Skidrow Jake 90p 20% > 4 My Fancy Ways 89p 20% > 2 Havana Belle 88p 19% | 6 Double Errill 3/1 > 2 Havana Belle 4/5F > 1 Skidrow Jake 11/2 | ❌ | ❌ |
| 10:48 Harlow R2 | D5 238m | 2 Rathmeehan Suzy 114p 32% > 6 Jamaica Luna 93p 21% > 1 Sunnyside Ellie 89p 19% | 2 Rathmeehan Suzy 11/2 > 4 Edanmount Lady 9/4 > 6 Jamaica Luna 7/1 | ✅ | ✅ |
| 11:01 Hove R1 | A9 500m | 5 Punkrockrhapsody 121p 40% > 4 Droopys Givitago 88p 21% > 6 Sharp Surprise 78p 17% | 2 Courancove Cat 11/4 > 1 Clairekeith Kiki 5/2 > 4 Droopys Givitago 5/4F | ❌ | ❌ |
| 11:04 Harlow R3 | A7 415m | 6 Skidrow Strongbo 97p 31% > 3 Browns Barbie 90p 27% > 5 Me Bundee 82p 23% | 5 Me Bundee 11/10F > 6 Skidrow Strongbo 6/1 > 1 Blue Gemstone 2/1 | ❌ | ✅ |
| 11:09 Central Park R1 | D3 277m | 4 Pearces Bluebell 117p 28% > 6 Pearces Turbo 96p 19% > 3 Scary Moll Dolls 94p 18% | 5 Havana Skater 11/2 > 1 Scilly Paris 17/2 > 6 Pearces Turbo 13/2 | ❌ | ❌ |
| 11:13 Mullingar R1 | A6 480m | 4 Drumdoit Amad 116p 27% > 3 Killeshil Hazel 107p 23% > 6 Revilo Grace 105p 22% | 5 Crunchie 9/2 > 2 Downgraded 10/1 > 1 Exiles Bucko 5/4F | ❌ | ❌ |
| 11:18 Hove R2 | A8 500m | 6 Coppice Gemini 96p 26% > 4 Stefans Bomb 90p 23% > 2 Draconian Times 89p 23% | 2 Draconian Times 3/1 > 5 Feelin Luckypunk 9/4F > 6 Coppice Gemini 11/4 | ❌ | ✅ |
| 11:21 Harlow R4 | D5 238m | 3 Market 105p 28% > 5 Boreen Pearl 97p 24% > 1 Makeit Sway 89p 20% | 1 Makeit Sway 6/4 > 2 Old Bed Forrest 11/4 > 6 Hey Hurricane 11/8F | ❌ | ✅ |
| 11:27 Central Park R2 | A3 491m | 1 Burgess Sophia 131p 41% > 5 Swift Quail 128p 39% > 3 Hollyoak Pablo 77p 14% | 1 Burgess Sophia EvsF > 4 Beach Trip 3/1 > 5 Swift Quail 13/2 | ✅ | ✅ |
| 11:29 Mullingar R2 | A1 480m | 5 Pat The Doc 134p 32% > 6 Phoenix Lana 132p 31% > 2 Once Sober 91p 14% | 2 Once Sober 7/4 > 5 Pat The Doc 6/5F > 6 Phoenix Lana 9/4 | ❌ | ✅ |
| 11:34 Hove R3 | A2 500m | 5 Pour Decisions 122p 33% > 1 Yougo Jazz 100p 22% > 2 Bless Ya Heart 86p 16% | 4 Chain Of Hope 11/2 > 3 Droopys Playgirl 9/4 > 5 Pour Decisions 7/2 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 11:01 Hove: previsto 5 Punkrockrhapsody (121p, perfil Limpo) · venceu 2 Courancove Cat · "middle to rails, ran on"
- 11:09 Central Park: previsto 4 Pearces Bluebell (117p, perfil Limpo) · venceu 5 Havana Skater · ""
- 11:13 Mullingar: previsto 4 Drumdoit Amad (116p, perfil Limpo) · venceu 5 Crunchie · "fast away, led third"
- 11:21 Harlow: previsto 3 Market (105p, perfil Trombador) · venceu 1 Makeit Sway · ""
