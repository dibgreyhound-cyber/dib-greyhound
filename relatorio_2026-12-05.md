# Relatório do dia 2026-12-05 — modelo unico-8
Corridas analisadas: 27 · com resultado: 27 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **9/27 (33%)**
- Vencedor real estava no nosso top 3: **18/27 (67%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.93 de 3**
- Chance média que demos ao vencedor real: 24.0% (ao acaso seria ~17%) · log-loss 1.783 · Brier 0.897 (por corrida)
- Posição prevista do vencedor real: 1º: 9 · 2º: 8 · 3º: 1 · 4º: 4 · 5º: 4 · 6º: 1

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 22 | 7.4% | 5 | 23% |
| 10–15% | 25 | 12.7% | 3 | 12% |
| 15–20% | 36 | 17.3% | 6 | 17% |
| 20–30% | 25 | 24.5% | 5 | 20% |
| 30–100% | 21 | 42.1% | 7 | 33% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| cat | 6.43 | 5.45 | +0.97 | 5.51 | 5.38 |
| tadj | 7.88 | 7.16 | +0.71 | 7.69 | 6.47 |
| mtime | 6.08 | 5.37 | +0.71 | 5.80 | 4.81 |
| rec | 6.92 | 6.32 | +0.60 | 6.48 | 6.10 |
| msplit | 5.67 | 5.36 | +0.32 | 5.43 | 5.26 |
| cons_time | 2.03 | 1.80 | +0.23 | 1.89 | 1.69 |
| time | 2.00 | 1.79 | +0.21 | 1.91 | 1.64 |
| cons_split | 2.01 | 1.80 | +0.21 | 1.85 | 1.73 |
| split | 3.74 | 3.59 | +0.15 | 3.62 | 3.55 |
| transito | 0.00 | -0.03 | +0.03 | -0.02 | -0.05 |
| largada | 5.54 | 6.09 | -0.55 | 5.93 | 6.28 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 16 | 7 (44%) | 12 (75%) |
| Irregular | 6 | 2 (33%) | 5 (83%) |
| Trombador | 4 | 0 (0%) | 2 (50%) |
| ? | 1 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 9 | 4 | 2 | 69% |
| Padrão | 4 | 3 | 2 | 57% |
| Pontos + Tempo concordam | 10 | 4 | 2 | 71% |
| Todos | 13 | 7 | 4 | 65% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 2 | 1 |
| 8 | 4 | 1 | 0 |
| 7 | 2 | 1 | 2 |
| 6 | 4 | 3 | 1 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Doncaster | ⭐ Forte | 2 Abigails Marina | 6 Keefill Bandit | 80% | 6 | 1º | 3º | ✅ acertou |
| 10:32 Doncaster | Padrão | 4 Busy Cailin | 6 Keefill Bandit | 70% | 6 | fora top3 | 3º | ❌ errou |
| 11:27 Romford | Padrão | 1 College Twain | 4 My Sweet Boy | 67% | 6 | 2º | 3º | ✅ acertou |
| 11:34 Monmore | Padrão | 6 Aero Whisper | 4 Gatchells Addon | 87% | 7 | 2º | fora top3 | ✅ acertou |
| 11:43 Romford | ⭐ Forte | 5 Swift Kelvin | 2 Kingdom Haze | 93% | 9 | 3º | fora top3 | ✅ acertou |
| 11:43 Romford | ⭐ Forte | 5 Swift Kelvin | 4 Icecool Pestana | 86% | 9 | 3º | fora top3 | ✅ acertou |
| 11:43 Romford | Padrão | 4 Icecool Pestana | 2 Kingdom Haze | 67% | 6 | fora top3 | fora top3 | — |
| 11:52 Monmore | ⭐ Forte | 4 Derrymoyle Blue | 2 Lodge Lucy | 88% | 8 | 1º | fora top3 | ✅ acertou |
| 11:52 Monmore | ⭐ Forte | 3 Blue Jazz | 6 Bits And Bobs | 82% | 8 | 2º | 3º | ✅ acertou |
| 12:12 Doncaster | ⭐ Forte | 6 Millhouse Charm | 4 Crystal Pixie | 80% | 7 | fora top3 | fora top3 | — |
| 12:12 Doncaster | ⭐ Forte | 6 Millhouse Charm | 3 Fond Favourite | 76% | 6 | fora top3 | 2º | ❌ errou |
| 12:26 Monmore | ⭐ Forte | 5 Green Road | 3 Tickets Bang | 77% | 6 | 3º | fora top3 | ✅ acertou |
| 12:26 Monmore | Padrão | 5 Green Road | 1 Blessed Star | 84% | 8 | 3º | 2º | ❌ errou |
| 12:26 Monmore | Padrão | 5 Green Road | 4 Exhilarated | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 12:29 Doncaster | ⭐ Forte | 4 Jazza Lila | 2 Grouchos Davy | 90% | 8 | 2º | fora top3 | ✅ acertou |
| 12:29 Doncaster | ⭐ Forte | 5 Caher Rosie | 2 Grouchos Davy | 82% | 8 | 3º | fora top3 | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Jazza Lila | 6 Grouchos Smasher | 67% | 7 | 2º | fora top3 | ✅ acertou |
| 12:42 Monmore | ⭐ Forte | 4 Droopys Nibble | 1 Pas Daly | 95% | 9 | fora top3 | fora top3 | — |
| 12:42 Monmore | ⭐ Forte | 5 Tiree | 1 Pas Daly | 84% | 9 | 1º | fora top3 | ✅ acertou |
| 12:42 Monmore | ⭐ Forte | 4 Droopys Nibble | 2 Darver Spark | 79% | 6 | fora top3 | 3º | ❌ errou |
| 12:42 Monmore | ⭐ Forte | 4 Droopys Nibble | 5 Tiree | 77% | 9 | fora top3 | 1º | ❌ errou |
| 13:17 Monmore | ⭐ Forte | 5 Downmexicoway | 1 Green Mans Girl | 85% | 9 | fora top3 | 1º | ❌ errou |
| 13:17 Monmore | Padrão | 5 Downmexicoway | 2 Romantic Love | 78% | 7 | fora top3 | 3º | ❌ errou |
| 13:17 Monmore | Padrão | 5 Downmexicoway | 4 Prove Em Wrong | 73% | 7 | fora top3 | fora top3 | — |

Corridas com resultado e sem nenhum AvB aprovado: 17/27

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 10 | 4 (40%) | 8 (80%) |
| Monmore | 9 | 1 (11%) | 4 (44%) |
| Romford | 8 | 4 (50%) | 6 (75%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 264 | 3 | 1 (33%) | 1 (33%) |
| 275 | 6 | 3 (50%) | 5 (83%) |
| 400 | 7 | 4 (57%) | 5 (71%) |
| 450 | 4 | 1 (25%) | 3 (75%) |
| 480 | 6 | 0 (0%) | 3 (50%) |
| 575 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 45 (0%)
  - médio: 0 de 21 (0%)
  - alto: 0 de 5 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Doncaster R1 | B2 450m | 2 Abigails Marina 61p 37% > 4 Busy Cailin 54p 20% > 1 Redbrick Iceman 47p 17% | 2 Abigails Marina 15/8 > 1 Redbrick Iceman 7/2 > 6 Keefill Bandit 7/4 | ✅ | ✅ |
| 10:48 Doncaster R2 | B3 450m | 3 Redbrick Beyonce 60p 37% > 6 Redbrick Nuke 54p 20% > 4 Zari Hunter 47p 16% | 6 Redbrick Nuke 7/4 > 1 Droopys Trendy 7/1 > 2 Water Diviner 4/1 | ❌ | ✅ |
| 11:01 Monmore R1 | A7 480m | 2 Aero Crumpet 59p 28% > 4 Bloos Ladysandra 55p 22% > 3 Afternoondelight 51p 18% | 1 Shes Back 7/2 > 3 Afternoondelight 4/1 > 2 Aero Crumpet 6/4 | ❌ | ❌ |
| 11:04 Doncaster R3 | D2 275m | 5 Sullane Danny 58p 33% > 4 Private Soul 54p 24% > 3 Grouchos Joe 50p 22% | 5 Sullane Danny 15/8 > 4 Private Soul 2/1 > 2 Knockrour Fly 3/1 | ✅ | ✅ |
| 11:09 Romford R1 | A7 400m | 4 Carlow Road 54p 24% > 3 Droopys Onenonly 52p 19% > 2 London Lights 52p 19% | 4 Carlow Road 7/2 > 6 Da Capsule 6/1 > 1 Aero Megan 13/2 | ✅ | ✅ |
| 11:18 Monmore R2 | A8 480m | 2 Skylars Chloe 60p 29% > 3 Has A Squeak 53p 19% > 1 Ropewalk Star 51p 18% | 6 Longacres Fee 8/1 > 2 Skylars Chloe 6/4 > 5 Aero Avalanche 9/2 | ❌ | ❌ |
| 11:21 Doncaster R4 | D1 275m | 1 Annual Mason 60p 36% > 6 Good Fleet 59p 31% > 2 Skidrow Luna 48p 15% | 4 Shots Fired 16/1 > 2 Skidrow Luna 6/1 > 1 Annual Mason 11/4 | ❌ | ❌ |
| 11:27 Romford R2 | A5 400m | 6 Blazeaway Blue 60p 32% > 2 Jeopardy Rose 57p 30% > 1 College Twain 51p 16% | 3 Yahoo Bree 7/2 > 1 College Twain 9/4 > 4 My Sweet Boy 5/1 | ❌ | ❌ |
| 11:34 Monmore R3 | D2 264m | 3 Suave Scarlet 60p 30% > 5 Longacres Noah 57p 23% > 6 Aero Whisper 55p 17% | 2 Rolo Beau 5/2 > 6 Aero Whisper 7/4 > 3 Suave Scarlet 5/1 | ❌ | ❌ |
| 11:38 Doncaster R5 | B1 450m | 5 Cockneys Zachery 61p 37% > 4 Millabbey Kitty 52p 22% > 6 Reenaderry Road 51p 19% | 1 Put Things Right 11/4 > 4 Millabbey Kitty 15/8 > 3 Easy Legend 7/1 | ❌ | ❌ |
| 11:43 Romford R3 | A12 400m | 3 Abel Mabel 65p 34% > 6 Rangey Lady 60p 26% > 5 Swift Kelvin 60p 22% | 3 Abel Mabel 11/8 > 6 Rangey Lady 15/8 > 5 Swift Kelvin 13/8 | ✅ | ✅ |
| 11:52 Monmore R4 | A8 480m | 3 Blue Jazz 62p 36% > 4 Derrymoyle Blue 58p 27% > 1 Flyaway Lizzie 49p 19% | 4 Derrymoyle Blue 3/1 > 3 Blue Jazz 5/2 > 6 Bits And Bobs 13/8 | ❌ | ✅ |
| 11:54 Doncaster R6 | B5 450m | 6 Posh Scart 56p 29% > 4 Ballymac Nellie 51p 25% > 5 Rebel Paris 51p 19% | 5 Rebel Paris 8/13 > 6 Posh Scart 10/3 > 3 Sporting Moana 8/1 | ❌ | ✅ |
| 12:01 Romford R4 | A5 400m | 6 False Tears 56p 26% > 4 Underground Jess 49p 21% > 1 Abbeyside Comet 48p 19% | 2 Brewers Hunt 3/1 > 4 Underground Jess 10/3 > 3 Stormtrooper 8/1 | ❌ | ❌ |
| 12:09 Monmore R5 | D3 264m | 2 Newinn Carole 59p 28% > 1 Rosshill Tina 56p 25% > 3 Milestone Penny 51p 17% | 6 Kittys Shop 7/1 > 2 Newinn Carole 4/9 > 1 Rosshill Tina 11/4 | ❌ | ❌ |
| 12:12 Doncaster R7 | D4 275m | 6 Millhouse Charm 61p 38% > 2 Are You Sure 48p 18% > 3 Fond Favourite 47p 18% | 2 Are You Sure 7/1 > 3 Fond Favourite 7/1 > 5 Tommys Ruth 5/2 | ❌ | ✅ |
| 12:18 Romford R5 | A2 400m | 4 Bacon Surprise 23p 100% > 1 Pin Point 0p 0% > 2 Swift Jasper 0p 0% | 4 Bacon Surprise 7/2 > 2 Swift Jasper 9/2 > 1 Pin Point 3/1 | ✅ | ✅ |
| 12:26 Monmore R6 | A9 480m | 5 Green Road 62p 36% > 2 Bandit Poppy 50p 19% > 4 Exhilarated 49p 18% | 2 Bandit Poppy 7/2 > 1 Blessed Star 9/2 > 5 Green Road Evs | ❌ | ✅ |
| 12:29 Doncaster R8 | D2 275m | 3 Rumble Strip 63p 39% > 4 Jazza Lila 57p 23% > 5 Caher Rosie 49p 17% | 3 Rumble Strip 9/2 > 4 Jazza Lila 5/4 > 5 Caher Rosie 4/1 | ✅ | ✅ |
| 12:34 Romford R6 | S4 575m | 1 Orange Camilla 0p 0% > 2 Hollywood Lilly 0p 0% > 4 Swift Official 0p 0% | 2 Hollywood Lilly 7/2 > 4 Swift Official 5/1 > 5 Swift Quick 6/4 | ❌ | ✅ |
| 12:42 Monmore R7 | A9 480m | 4 Droopys Nibble 67p 46% > 5 Tiree 52p 20% > 2 Darver Spark 51p 15% | 5 Tiree 7/4 > 3 Photo Package 17/2 > 2 Darver Spark 5/1 | ❌ | ✅ |
| 12:46 Doncaster R9 | D2 275m | 6 Easy Stump 61p 37% > 4 Side Chick 58p 27% > 3 Sparks Charm 50p 16% | 6 Easy Stump 11/8 > 4 Side Chick 2/1 > 2 Qwerty 5/1 | ✅ | ✅ |
| 12:51 Romford R7 | A3 400m | 2 Nikkis Nut Job 66p 66% > 1 Droopys Putt 47p 18% > 3 Riptide 38p 16% | 1 Droopys Putt 9/4 > 5 Yahoo Poppy 4/1 > 2 Nikkis Nut Job 5/2 | ❌ | ✅ |
| 12:59 Monmore R8 | D4 264m | 6 El Barno Blitz 57p 24% > 3 Vixons Cruise 54p 22% > 4 Vixons Vanilla 52p 18% | 6 El Barno Blitz 6/5 > 3 Vixons Cruise 4/1 > 4 Vixons Vanilla 11/4 | ✅ | ✅ |
| 13:03 Doncaster R10 | D2 275m | 4 Donishall Free 61p 39% > 3 Hollyhill Tiny 53p 23% > 6 Mustang Mile 47p 13% | 3 Hollyhill Tiny 6/5 > 6 Mustang Mile 6/5 > 4 Donishall Free 7/2 | ❌ | ✅ |
| 13:08 Romford R8 | A8 400m | 3 Hammerette 51p 55% > 6 Holding Suzie 49p 45% > 1 Sheer Magic 0p 0% | 3 Hammerette 5/4 > 6 Holding Suzie 7/2 > 2 Eddies Star 7/2 | ✅ | ✅ |
| 13:17 Monmore R9 | A6 480m | 5 Downmexicoway 66p 38% > 4 Prove Em Wrong 54p 18% > 2 Romantic Love 51p 17% | 1 Green Mans Girl 5/1 > 3 Island Ivy 11/2 > 2 Romantic Love 3/1 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:48 Doncaster: previsto 3 Redbrick Beyonce (60p, perfil Irregular) · venceu 6 Redbrick Nuke · ""
- 11:27 Romford: previsto 6 Blazeaway Blue (60p, perfil Limpo) · venceu 3 Yahoo Bree · ""
- 11:38 Doncaster: previsto 5 Cockneys Zachery (61p, perfil Limpo) · venceu 1 Put Things Right · ""
- 12:01 Romford: previsto 6 False Tears (56p, perfil Trombador) · venceu 2 Brewers Hunt · ""
- 12:12 Doncaster: previsto 6 Millhouse Charm (61p, perfil Limpo) · venceu 2 Are You Sure · ""
- 12:34 Romford: previsto 1 Orange Camilla (0p, perfil None) · venceu 2 Hollywood Lilly · ""
- 12:42 Monmore: previsto 4 Droopys Nibble (67p, perfil Trombador) · venceu 5 Tiree · ""
- 13:17 Monmore: previsto 5 Downmexicoway (66p, perfil Limpo) · venceu 1 Green Mans Girl · ""
