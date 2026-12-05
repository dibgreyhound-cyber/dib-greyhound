# Relatório do dia 2026-12-05 — modelo unico-8
Corridas analisadas: 54 · com resultado: 54 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **18/54 (33%)**
- Vencedor real estava no nosso top 3: **36/54 (67%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.89 de 3**
- Chance média que demos ao vencedor real: 22.6% (ao acaso seria ~17%) · log-loss 1.741 · Brier 0.860 (por corrida)
- Posição prevista do vencedor real: 1º: 18 · 2º: 14 · 3º: 4 · 4º: 9 · 5º: 5 · 6º: 4

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 67 | 7.6% | 10 | 15% |
| 10–15% | 56 | 12.6% | 6 | 11% |
| 15–20% | 70 | 17.3% | 12 | 17% |
| 20–30% | 56 | 24.7% | 14 | 25% |
| 30–100% | 37 | 40.3% | 11 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 8.54 | 7.60 | +0.94 | 8.11 | 7.00 |
| mtime | 6.47 | 5.70 | +0.77 | 6.13 | 5.20 |
| msplit | 6.05 | 5.66 | +0.39 | 5.66 | 5.65 |
| cat | 6.10 | 5.74 | +0.36 | 5.61 | 5.89 |
| split | 4.11 | 3.77 | +0.34 | 3.75 | 3.80 |
| cons_time | 2.19 | 1.90 | +0.29 | 2.00 | 1.79 |
| rec | 6.82 | 6.67 | +0.15 | 6.74 | 6.59 |
| time | 2.02 | 1.90 | +0.13 | 1.98 | 1.80 |
| transito | -0.06 | -0.08 | +0.02 | -0.06 | -0.10 |
| largada | 6.51 | 6.50 | +0.01 | 6.46 | 6.55 |
| cons_split | 1.88 | 1.90 | -0.02 | 1.93 | 1.87 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 35 | 14 (40%) | 23 (66%) |
| Irregular | 8 | 2 (25%) | 6 (75%) |
| Trombador | 10 | 2 (20%) | 6 (60%) |
| ? | 1 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 23 | 12 | 4 | 66% |
| Padrão | 13 | 6 | 5 | 68% |
| Pontos + Tempo concordam | 25 | 13 | 4 | 66% |
| Todos | 36 | 18 | 9 | 67% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 9 | 9 | 2 |
| 8 | 9 | 1 | 1 |
| 7 | 8 | 3 | 3 |
| 6 | 10 | 5 | 3 |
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
| 13:33 Monmore | ⭐ Forte | 5 Love The Name | 1 Hilldun Millie | 84% | 7 | fora top3 | fora top3 | — |
| 13:33 Monmore | ⭐ Forte | 3 Swift Jolly | 4 Bangon Mrs Clock | 83% | 9 | fora top3 | 1º | ❌ errou |
| 13:42 Romford | ⭐ Forte | 1 Aminutetooten | 3 Tip Top Celt | 93% | 9 | 3º | 1º | ❌ errou |
| 13:42 Romford | ⭐ Forte | 2 Jays Bruno | 3 Tip Top Celt | 89% | 9 | 2º | 1º | ❌ errou |
| 13:42 Romford | ⭐ Forte | 4 Silvertown Blues | 3 Tip Top Celt | 88% | 9 | fora top3 | 1º | ❌ errou |
| 14:26 Youghal | ⭐ Forte | 4 Cavies Spike | 1 Whitty Rambo | 92% | 9 | fora top3 | fora top3 | — |
| 14:26 Youghal | ⭐ Forte | 4 Cavies Spike | 5 Caireal Fire | 87% | 9 | fora top3 | 1º | ❌ errou |
| 14:26 Youghal | Padrão | 4 Cavies Spike | 3 Kind Bessy | 83% | 9 | fora top3 | 3º | ❌ errou |
| 14:26 Youghal | Padrão | 3 Kind Bessy | 1 Whitty Rambo | 72% | 6 | 3º | fora top3 | ✅ acertou |
| 14:44 Youghal | ⭐ Forte | 1 Joyces Mustang | 6 Inniskeen Pado | 95% | 9 | 1º | fora top3 | ✅ acertou |
| 14:44 Youghal | Padrão | 5 Knockglass Sonic | 6 Inniskeen Pado | 86% | 8 | 3º | fora top3 | ✅ acertou |
| 14:48 Newcastle | ⭐ Forte | 2 Vixons Eggshell | 6 Alright Alright | 91% | 9 | fora top3 | 1º | ❌ errou |
| 14:58 Towcester | ⭐ Forte | 2 Miss Newbury | 3 Signet Morgan | 89% | 6 | 1º | fora top3 | ✅ acertou |
| 15:03 Youghal | ⭐ Forte | 4 Bitter Bryan | 1 Fly Contemn | 95% | 9 | 1º | fora top3 | ✅ acertou |
| 15:03 Youghal | ⭐ Forte | 4 Bitter Bryan | 6 Sirius Beau | 89% | 9 | 1º | fora top3 | ✅ acertou |
| 15:03 Youghal | ⭐ Forte | 4 Bitter Bryan | 5 Lucky Heather | 79% | 9 | 1º | 3º | ✅ acertou |
| 15:03 Youghal | Padrão | 3 Carefree Swift | 1 Fly Contemn | 70% | 6 | fora top3 | fora top3 | — |
| 15:03 Youghal | Padrão | 6 Sirius Beau | 1 Fly Contemn | 67% | 8 | fora top3 | fora top3 | — |
| 15:22 Youghal | Padrão | 5 Slaneyside Noir | 6 Watch Out Maid | 85% | 7 | 1º | 2º | ✅ acertou |
| 15:22 Youghal | Padrão | 2 Baunfaun Banana | 6 Watch Out Maid | 71% | 7 | fora top3 | 2º | ❌ errou |
| 15:28 Newcastle | ⭐ Forte | 5 Blackhouseharper | 2 Glenvale Patsy | 80% | 6 | 3º | fora top3 | ✅ acertou |
| 15:28 Newcastle | ⭐ Forte | 5 Blackhouseharper | 1 Be Here Now | 78% | 6 | 3º | 2º | ❌ errou |
| 15:38 Towcester | ⭐ Forte | 6 Dublin Jimmy | 5 Maireads Duchess | 87% | 7 | 1º | fora top3 | ✅ acertou |
| 15:38 Towcester | Padrão | 6 Dublin Jimmy | 2 Jimmyintheboot | 85% | 8 | 1º | 2º | ✅ acertou |
| 15:38 Towcester | Padrão | 6 Dublin Jimmy | 1 Trapstyle Marvel | 84% | 7 | 1º | fora top3 | ✅ acertou |
| 15:38 Towcester | Padrão | 6 Dublin Jimmy | 4 Ballycleary Bell | 79% | 7 | 1º | 3º | ✅ acertou |
| 15:41 Youghal | ⭐ Forte | 1 Dellser Sunshine | 2 Whitty Island | 85% | 6 | 3º | fora top3 | ✅ acertou |
| 15:53 Youghal | ⭐ Forte | 6 Blanc | 2 Seaview Sally | 84% | 9 | 2º | 3º | ✅ acertou |
| 15:53 Youghal | ⭐ Forte | 6 Blanc | 5 Cavies Ella | 79% | 6 | 2º | fora top3 | ✅ acertou |
| 15:58 Towcester | Padrão | 5 Mums Image | 3 Frankton Dan | 70% | 6 | 1º | 2º | ✅ acertou |
| 16:08 Newcastle | Padrão | 5 Charlies Top Gun | 6 Droopys Blondie | 79% | 6 | fora top3 | fora top3 | — |
| 16:18 Towcester | ⭐ Forte | 4 Lion King | 3 Choices Range | 87% | 6 | fora top3 | 2º | ❌ errou |
| 16:18 Towcester | Padrão | 4 Lion King | 2 Monroe Bess | 69% | 7 | fora top3 | 3º | ❌ errou |
| 16:28 Newcastle | ⭐ Forte | 1 Brickkiln Matty | 4 Wraysbury Opal | 92% | 8 | 2º | fora top3 | ✅ acertou |
| 16:28 Newcastle | ⭐ Forte | 6 Wraysbury Sunset | 4 Wraysbury Opal | 88% | 9 | 1º | fora top3 | ✅ acertou |
| 16:28 Newcastle | ⭐ Forte | 1 Brickkiln Matty | 3 Blackhouse Fox | 81% | 7 | 2º | fora top3 | ✅ acertou |
| 16:28 Newcastle | ⭐ Forte | 1 Brickkiln Matty | 5 Swift Alma | 76% | 7 | 2º | fora top3 | ✅ acertou |
| 16:28 Newcastle | Padrão | 6 Wraysbury Sunset | 3 Blackhouse Fox | 72% | 8 | 1º | fora top3 | ✅ acertou |
| 16:28 Newcastle | Padrão | 6 Wraysbury Sunset | 5 Swift Alma | 65% | 8 | 1º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 28/54

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 10 | 4 (40%) | 8 (80%) |
| Monmore | 12 | 1 (8%) | 5 (42%) |
| Newcastle | 6 | 0 (0%) | 3 (50%) |
| Romford | 11 | 4 (36%) | 7 (64%) |
| Towcester | 7 | 5 (71%) | 7 (100%) |
| Youghal | 8 | 4 (50%) | 6 (75%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 264 | 4 | 1 (25%) | 2 (50%) |
| 270 | 2 | 2 (100%) | 2 (100%) |
| 275 | 6 | 3 (50%) | 5 (83%) |
| 297 | 2 | 1 (50%) | 2 (100%) |
| 400 | 10 | 4 (40%) | 6 (60%) |
| 450 | 4 | 1 (25%) | 3 (75%) |
| 460 | 2 | 1 (50%) | 2 (100%) |
| 480 | 20 | 3 (15%) | 10 (50%) |
| 500 | 3 | 2 (67%) | 3 (100%) |
| 575 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 105 (0%)
  - médio: 0 de 38 (0%)
  - alto: 0 de 9 (0%)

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
| 13:33 Monmore R10 | A5 480m | 3 Swift Jolly 62p 29% > 5 Love The Name 58p 24% > 2 Denton Girl 57p 24% | 4 Bangon Mrs Clock 11/2 > 2 Denton Girl 5/2 > 6 Prince Danny 11/4 | ❌ | ❌ |
| 13:42 Romford R10 | A4 400m | 1 Aminutetooten 65p 34% > 2 Jays Bruno 59p 23% > 4 Silvertown Blues 58p 22% | 3 Tip Top Celt 6/1 > 2 Jays Bruno 15/8 > 1 Aminutetooten 4/1 | ❌ | ❌ |
| 13:49 Youghal R1 | A3 480m | 4 Slaneyside Winx 58p 28% > 5 Seaview Ally 57p 25% > 2 Rallying Molly 52p 16% | 4 Slaneyside Winx 5/2 > 5 Seaview Ally 4/1 > 3 Serens Sonic 11/4 | ✅ | ✅ |
| 13:51 Monmore R11 | D1 264m | 2 Dhustone Spud 62p 36% > 1 Tommys Target 57p 28% > 3 Drive On Signet 50p 17% | 3 Drive On Signet 13/2 > 1 Tommys Target 2/1 > 4 Takemawaytony 10/11 | ❌ | ✅ |
| 13:59 Romford R11 | A11 400m | 2 Brandywell Queen 56p 28% > 3 Buckos Auntie 54p 24% > 1 Aint Got No Cash 50p 21% | 6 Catunda Nemo 9/2 > 2 Brandywell Queen 10/11 > 1 Aint Got No Cash 9/2 | ❌ | ❌ |
| 14:07 Monmore R12 | A7 480m | 6 Chuckies Angel 53p 21% > 1 Mad To Cashout 52p 18% > 2 Yankee Tipp 51p 18% | 4 Yama Wizard 5/1 > 1 Mad To Cashout 9/4 > 2 Yankee Tipp 10/3 | ❌ | ❌ |
| 14:08 Youghal R2 | A5 480m | 6 Garryvoe Dreamer 61p 31% > 4 Canvas Ellie 52p 17% > 2 Mumhan Jet 51p 17% | 5 Watch Out Holly 11/4 > 6 Garryvoe Dreamer 7/4 > 4 Canvas Ellie 7/2 | ❌ | ❌ |
| 14:14 Romford R12 | A7 400m | 3 Cofam Sylvia Sue 57p 25% > 5 Harley Hitch 54p 24% > 1 Swift Peach 52p 16% | 5 Harley Hitch 5/2 > 2 Whizzy Dot 9/2 > 1 Swift Peach 11/10 | ❌ | ✅ |
| 14:18 Towcester R1 | A6 500m | 4 No Dont Call Me 62p 35% > 1 Boherash Jani 60p 35% > 6 Arrigle Blue 45p 12% | 1 Boherash Jani 11/2 > 2 Choices Cara 5/1 > 6 Arrigle Blue 4/1 | ❌ | ✅ |
| 14:26 Youghal R3 | A7 480m | 6 Slaneyside Alex 66p 36% > 4 Cavies Spike 66p 33% > 3 Kind Bessy 47p 9% | 5 Caireal Fire 3/1 > 6 Slaneyside Alex 13/8 > 3 Kind Bessy 100/30 | ❌ | ❌ |
| 14:28 Newcastle R1 | A4 480m | 4 Droopys Renee 56p 27% > 1 Westons Skeleton 54p 20% > 6 A Bit Of Paige 52p 17% | 6 A Bit Of Paige 11/2 > 2 Zenith Beauty 11/4 > 3 Wraysbury Molly 6/1 | ❌ | ✅ |
| 14:38 Towcester R2 | B3 460m | 1 Quivers Bucks 69p 46% > 6 Jazzy Vibe 55p 17% > 5 Barbara 49p 13% | 6 Jazzy Vibe 6/1 > 5 Barbara 10/3 > 1 Quivers Bucks 5/6 | ❌ | ✅ |
| 14:44 Youghal R4 | A5 480m | 1 Joyces Mustang 67p 42% > 2 Slaneyside Silk 58p 22% > 5 Knockglass Sonic 54p 15% | 1 Joyces Mustang 15/8 > 3 Carefree Hoffa 6/1 > 5 Knockglass Sonic 7/2 | ✅ | ✅ |
| 14:48 Newcastle R2 | A6 480m | 2 Vixons Eggshell 72p 53% > 3 Alnwick Nuke 50p 13% > 4 Blackhouse Tom 46p 12% | 6 Alright Alright 4/1 > 5 Blackhouse Peggy 10/1 > 4 Blackhouse Tom 3/1 | ❌ | ❌ |
| 14:58 Towcester R3 | A3 500m | 2 Miss Newbury 58p 30% > 4 Tromora Bonnie 58p 29% > 5 Flitwick Trigger 57p 27% | 2 Miss Newbury 10/3 > 5 Flitwick Trigger 3/1 > 1 Kingdom Sparkle 9/2 | ✅ | ✅ |
| 15:03 Youghal R5 | S7 297m | 4 Bitter Bryan 70p 48% > 5 Lucky Heather 54p 15% > 2 Brisbane Boys 48p 14% | 4 Bitter Bryan 2/5 > 2 Brisbane Boys 15/2 > 5 Lucky Heather 11/2 | ✅ | ✅ |
| 15:08 Newcastle R3 | A3 480m | 4 Amigan Nina 64p 39% > 1 Tinnock Sheba 52p 18% > 3 Ballyhimikin Ivy 51p 15% | 1 Tinnock Sheba 12/1 > 5 Greenwell Graf 7/4 > 3 Ballyhimikin Ivy 7/1 | ❌ | ✅ |
| 15:18 Towcester R4 | B2 460m | 2 Arthur Portion 56p 29% > 3 Limerick Quaid 52p 20% > 5 Catunda Faye 46p 18% | 2 Arthur Portion 5/6 > 5 Catunda Faye 11/4 > 1 Ballymac Indo 11/2 | ✅ | ✅ |
| 15:22 Youghal R6 | A4 480m | 5 Slaneyside Noir 60p 29% > 3 Cavies Champ 55p 19% > 2 Baunfaun Banana 50p 19% | 5 Slaneyside Noir 13/8 > 6 Watch Out Maid 100/30 > 3 Cavies Champ 10/1 | ✅ | ✅ |
| 15:28 Newcastle R4 | HP 480m | 6 Slingshot Nessy 66p 38% > 4 Emers Tyson 55p 18% > 5 Blackhouseharper 51p 15% | 3 Abit Of Parker 7/4 > 1 Be Here Now 3/1 > 5 Blackhouseharper 9/1 | ❌ | ❌ |
| 15:38 Towcester R5 | D5 270m | 6 Dublin Jimmy 65p 37% > 3 Klassical Hoffa 51p 16% > 4 Ballycleary Bell 49p 14% | 6 Dublin Jimmy 6/4 > 2 Jimmyintheboot 6/4 > 4 Ballycleary Bell 14/1 | ✅ | ✅ |
| 15:41 Youghal R7 | A6 480m | 1 Dellser Sunshine 58p 23% > 4 Dower Hurricane 54p 22% > 3 Sirius Gal 54p 20% | 3 Sirius Gal 9/2 > 6 Joyces Melody 4/1 > 1 Dellser Sunshine 9/4 | ❌ | ✅ |
| 15:53 Youghal R1 | S1 297m | 3 Marys Wisdom 61p 29% > 4 Inniskeen Denis 58p 24% > 1 Seaview Hoffa 56p 21% | 4 Inniskeen Denis - > 6 Blanc - > 2 Seaview Sally - | ❌ | ✅ |
| 15:58 Towcester R6 | A7 500m | 5 Mums Image 55p 20% > 1 Trapstyle Hope 53p 19% > 6 Fierceness 51p 17% | 5 Mums Image 17/2 > 3 Frankton Dan 11/8 > 6 Fierceness 7/2 | ✅ | ✅ |
| 16:08 Newcastle R6 | A2 480m | 5 Charlies Top Gun 63p 34% > 4 Wipe The Slate 54p 20% > 1 Blackhouse Lewi 49p 16% | 3 Slingshot Louie 3/1 > 2 Greenwell Crazy 11/2 > 4 Wipe The Slate 9/2 | ❌ | ❌ |
| 16:18 Towcester R7 | D3 270m | 5 Frankton Poppy 61p 29% > 1 Cootehill 58p 26% > 4 Lion King 56p 18% | 5 Frankton Poppy 7/2 > 3 Choices Range 16/1 > 2 Monroe Bess 11/2 | ✅ | ✅ |
| 16:28 Newcastle R7 | A8 480m | 1 Brickkiln Matty 62p 31% > 6 Wraysbury Sunset 56p 20% > 2 Alnwick Jess 52p 15% | 6 Wraysbury Sunset 7/2 > 1 Brickkiln Matty 13/8 > 2 Alnwick Jess 7/4 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:48 Doncaster: previsto 3 Redbrick Beyonce (60p, perfil Irregular) · venceu 6 Redbrick Nuke · ""
- 11:27 Romford: previsto 6 Blazeaway Blue (60p, perfil Limpo) · venceu 3 Yahoo Bree · ""
- 11:38 Doncaster: previsto 5 Cockneys Zachery (61p, perfil Limpo) · venceu 1 Put Things Right · ""
- 12:01 Romford: previsto 6 False Tears (56p, perfil Trombador) · venceu 2 Brewers Hunt · ""
- 12:12 Doncaster: previsto 6 Millhouse Charm (61p, perfil Limpo) · venceu 2 Are You Sure · ""
- 12:34 Romford: previsto 1 Orange Camilla (0p, perfil None) · venceu 2 Hollywood Lilly · ""
- 12:42 Monmore: previsto 4 Droopys Nibble (67p, perfil Trombador) · venceu 5 Tiree · ""
- 13:17 Monmore: previsto 5 Downmexicoway (66p, perfil Limpo) · venceu 1 Green Mans Girl · ""
- 13:33 Monmore: previsto 3 Swift Jolly (62p, perfil Limpo) · venceu 4 Bangon Mrs Clock · ""
- 13:51 Monmore: previsto 2 Dhustone Spud (62p, perfil Limpo) · venceu 3 Drive On Signet · ""
- 14:07 Monmore: previsto 6 Chuckies Angel (53p, perfil Limpo) · venceu 4 Yama Wizard · ""
- 14:14 Romford: previsto 3 Cofam Sylvia Sue (57p, perfil Limpo) · venceu 5 Harley Hitch · ""
- 14:18 Towcester: previsto 4 No Dont Call Me (62p, perfil Limpo) · venceu 1 Boherash Jani · ""
- 14:28 Newcastle: previsto 4 Droopys Renee (56p, perfil Limpo) · venceu 6 A Bit Of Paige · ""
- 14:48 Newcastle: previsto 2 Vixons Eggshell (72p, perfil Trombador) · venceu 6 Alright Alright · ""
- 15:08 Newcastle: previsto 4 Amigan Nina (64p, perfil Trombador) · venceu 1 Tinnock Sheba · ""
- 15:28 Newcastle: previsto 6 Slingshot Nessy (66p, perfil Irregular) · venceu 3 Abit Of Parker · ""
- 15:53 Youghal: previsto 3 Marys Wisdom (61p, perfil Limpo) · venceu 4 Inniskeen Denis · ""
- 16:08 Newcastle: previsto 5 Charlies Top Gun (63p, perfil Limpo) · venceu 3 Slingshot Louie · ""
