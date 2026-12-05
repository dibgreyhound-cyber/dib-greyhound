# Relatório do dia acumulado — modelo unico-8
Corridas analisadas: 58 · com resultado: 58 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **20/58 (34%)**
- Vencedor real estava no nosso top 3: **35/58 (60%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.90 de 3**
- Chance média que demos ao vencedor real: 20.5% (ao acaso seria ~17%) · log-loss 2.199 · Brier 0.921 (por corrida)
- Posição prevista do vencedor real: 1º: 20 · 2º: 12 · 3º: 3 · 4º: 12 · 5º: 6 · 6º: 5

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 59 | 7.8% | 11 | 19% |
| 10–15% | 59 | 12.7% | 8 | 14% |
| 15–20% | 55 | 17.3% | 7 | 13% |
| 20–30% | 62 | 24.8% | 13 | 21% |
| 30–100% | 44 | 38.7% | 13 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 7.44 | 7.08 | +0.35 | 7.54 | 6.51 |
| mtime | 5.65 | 5.31 | +0.34 | 5.67 | 4.87 |
| cat | 5.57 | 5.35 | +0.22 | 5.44 | 5.24 |
| rec | 6.38 | 6.22 | +0.17 | 6.42 | 5.97 |
| msplit | 5.41 | 5.25 | +0.16 | 5.25 | 5.25 |
| time | 1.92 | 1.77 | +0.16 | 1.86 | 1.65 |
| cons_split | 1.88 | 1.77 | +0.10 | 1.83 | 1.71 |
| split | 3.57 | 3.51 | +0.06 | 3.47 | 3.56 |
| cons_time | 1.81 | 1.77 | +0.03 | 1.83 | 1.70 |
| transito | -0.02 | -0.04 | +0.02 | -0.05 | -0.04 |
| largada | 5.76 | 6.05 | -0.29 | 5.85 | 6.29 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 28 | 11 (39%) | 20 (71%) |
| Irregular | 16 | 4 (25%) | 10 (62%) |
| Trombador | 10 | 3 (30%) | 6 (60%) |
| ? | 4 | 2 (50%) | 2 (50%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 15 | 10 | 4 | 60% |
| Padrão | 16 | 8 | 7 | 67% |
| Pontos + Tempo concordam | 17 | 12 | 5 | 59% |
| Todos | 31 | 18 | 11 | 63% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 5 | 5 | 4 |
| 8 | 6 | 4 | 2 |
| 7 | 6 | 4 | 2 |
| 6 | 14 | 5 | 3 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | ⭐ Forte | 1 Hes Always Right | 3 Minnies Daria | 80% | 8 | 2º | 3º | ✅ acertou |
| 10:32 Harlow | ⭐ Forte | 2 Foxrock Buddy | 3 Minnies Daria | 79% | 8 | fora top3 | 3º | ❌ errou |
| 10:32 Harlow | ⭐ Forte | 5 Cofam Tiger | 3 Minnies Daria | 76% | 8 | fora top3 | 3º | ❌ errou |
| 10:48 Harlow | Padrão | 1 Harriestown Kate | 6 Royston Rubble | 66% | 7 | fora top3 | 3º | ❌ errou |
| 11:01 Hove | Padrão | 3 Westwood Shay | 2 Imagine If | 89% | 9 | 3º | fora top3 | ✅ acertou |
| 11:01 Hove | Padrão | 3 Westwood Shay | 6 Clona Kody | 65% | 6 | 3º | fora top3 | ✅ acertou |
| 11:04 Harlow | ⭐ Forte | 2 Bit Of Cover | 4 Catunda Alex | 83% | 9 | fora top3 | fora top3 | — |
| 11:04 Harlow | Padrão | 2 Bit Of Cover | 1 Battle Grace | 83% | 9 | fora top3 | fora top3 | — |
| 11:09 Central Park | Padrão | 1 Light Blossom | 6 Classic Orla | 74% | 6 | fora top3 | fora top3 | — |
| 11:13 Mullingar | ⭐ Forte | 4 Kuma Muezza | 1 Blue Summer | 92% | 7 | 2º | fora top3 | ✅ acertou |
| 11:13 Mullingar | Padrão | 2 Trapper Dash | 1 Blue Summer | 87% | 8 | fora top3 | fora top3 | — |
| 11:13 Mullingar | Padrão | 4 Kuma Muezza | 3 Snazzy Hill | 75% | 6 | 2º | 1º | ❌ errou |
| 11:18 Hove | Padrão | 6 Ballybob Curtis | 3 Chisem Mike | 77% | 7 | 1º | fora top3 | ✅ acertou |
| 11:27 Central Park | ⭐ Forte | 1 Scilly Paris | 4 Samrose Jet | 89% | 6 | 1º | fora top3 | ✅ acertou |
| 11:27 Central Park | ⭐ Forte | 6 Barnora Alexa | 4 Samrose Jet | 86% | 8 | fora top3 | fora top3 | — |
| 11:29 Mullingar | ⭐ Forte | 5 Hotshot Shadow | 3 Knockmant Arrow | 87% | 7 | fora top3 | 1º | ❌ errou |
| 11:38 Harlow | ⭐ Forte | 2 Doreens Ash | 5 Barrington Chap | 76% | 9 | fora top3 | 2º | ❌ errou |
| 11:45 Mullingar | ⭐ Forte | 5 Lahinch Toby | 4 Knockmant Twirl | 88% | 6 | 3º | fora top3 | ✅ acertou |
| 11:45 Mullingar | ⭐ Forte | 1 Nuns Beach | 4 Knockmant Twirl | 78% | 6 | 2º | fora top3 | ✅ acertou |
| 11:45 Mullingar | Padrão | 6 Trapper Suzie | 4 Knockmant Twirl | 72% | 6 | 1º | fora top3 | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 3 Stuckonthepuzzle | 83% | 6 | 1º | fora top3 | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 5 Catunda Harrison | 80% | 6 | 1º | 2º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 1 Moaning Franklyn | 72% | 6 | 1º | fora top3 | ✅ acertou |
| 12:34 Central Park | ⭐ Forte | 5 Sterling Lady | 1 Abbodabbo Emma | 92% | 9 | fora top3 | 1º | ❌ errou |
| 12:34 Central Park | ⭐ Forte | 4 Super Cooper | 1 Abbodabbo Emma | 91% | 9 | 3º | 1º | ❌ errou |
| 12:46 Harlow | Padrão | 3 Moaning Tini | 5 Jumbos Toffee | 84% | 8 | 3º | 2º | ❌ errou |
| 12:46 Harlow | Padrão | 1 Havana Kaci | 5 Jumbos Toffee | 76% | 7 | fora top3 | 2º | ❌ errou |
| 12:51 Central Park | ⭐ Forte | 2 Drumdoit Dorgu | 6 Imokilly King | 84% | 6 | 2º | fora top3 | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Drumdoit Dorgu | 3 Stophers Witch | 73% | 7 | 2º | fora top3 | ✅ acertou |
| 12:51 Central Park | Padrão | 1 Scilly Grace | 6 Imokilly King | 70% | 6 | 3º | fora top3 | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Drumdoit Dorgu | 1 Scilly Grace | 69% | 7 | 2º | 3º | ✅ acertou |
| 12:51 Central Park | Padrão | 4 Anglesey West | 5 Stophers Spirit | 68% | 6 | fora top3 | 1º | ❌ errou |
| 12:51 Central Park | Padrão | 3 Stophers Witch | 6 Imokilly King | 66% | 6 | fora top3 | fora top3 | — |
| 12:59 Hove | Padrão | 1 Romantic Richy | 3 Courancove Cat | 96% | 9 | fora top3 | fora top3 | — |
| 12:59 Hove | Padrão | 6 Rifle Bullet | 3 Courancove Cat | 86% | 8 | 2º | fora top3 | ✅ acertou |
| 12:59 Hove | Padrão | 2 Milltown Goldie | 3 Courancove Cat | 85% | 9 | 1º | fora top3 | ✅ acertou |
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

Corridas com resultado e sem nenhum AvB aprovado: 32/58

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 7 | 2 (29%) | 5 (71%) |
| Doncaster | 10 | 4 (40%) | 8 (80%) |
| Harlow | 9 | 4 (44%) | 6 (67%) |
| Hove | 8 | 2 (25%) | 3 (38%) |
| Monmore | 9 | 1 (11%) | 4 (44%) |
| Mullingar | 7 | 3 (43%) | 3 (43%) |
| Romford | 8 | 4 (50%) | 6 (75%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 3 | 1 (33%) | 2 (67%) |
| 264 | 3 | 1 (33%) | 1 (33%) |
| 275 | 6 | 3 (50%) | 5 (83%) |
| 277 | 5 | 2 (40%) | 4 (80%) |
| 285 | 1 | 0 (0%) | 0 (0%) |
| 400 | 7 | 4 (57%) | 5 (71%) |
| 415 | 6 | 3 (50%) | 4 (67%) |
| 450 | 4 | 1 (25%) | 3 (75%) |
| 480 | 13 | 3 (23%) | 6 (46%) |
| 491 | 2 | 0 (0%) | 1 (50%) |
| 500 | 7 | 2 (29%) | 3 (43%) |
| 575 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 80 (0%)
  - médio: 0 de 61 (0%)
  - alto: 0 de 11 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | A7 415m | 4 Rathmeehan Judi 60p 32% > 1 Hes Always Right 52p 15% > 2 Foxrock Buddy 51p 15% | 4 Rathmeehan Judi 2/1 > 1 Hes Always Right 13/8 > 3 Minnies Daria 7/1 | ✅ | ✅ |
| 10:48 Harlow R2 | A7 415m | 1 Harriestown Kate 61p 35% > 6 Royston Rubble 53p 24% > 5 Brindle Bomber 50p 19% | 2 Fenview Luca 11/4 > 3 Hatmore Stockey 7/2 > 6 Royston Rubble 9/4 | ❌ | ❌ |
| 11:01 Hove R1 | A1 500m | 5 Westwood Ted 58p 25% > 4 Clonkeen Mixer 56p 21% > 3 Westwood Shay 55p 18% | 4 Clonkeen Mixer 9/4 > 1 Antigua Luigi 13/2 > 3 Westwood Shay 9/4 | ❌ | ✅ |
| 11:04 Harlow R3 | D5 238m | 5 Catunda Theo 61p 30% > 2 Bit Of Cover 61p 28% > 6 Sine Nomine 51p 19% | 3 Moaning Tank 7/2 > 6 Sine Nomine 6/4 > 5 Catunda Theo 15/8 | ❌ | ❌ |
| 11:09 Central Park R1 | D4 277m | 2 Innfield Speed 60p 29% > 4 Snodland Sniper 52p 20% > 3 Hollyhill Ivy 51p 18% | 2 Innfield Speed 4/6 > 3 Hollyhill Ivy 9/4 > 4 Snodland Sniper 13/2 | ✅ | ✅ |
| 11:13 Mullingar R1 | A2 480m | 4 Kuma Muezza 62p 30% > 5 Apache Gem 56p 22% > 2 Trapper Dash 55p 18% | 3 Snazzy Hill 7/2 > 4 Kuma Muezza 4/7 > 5 Apache Gem 10/1 | ❌ | ❌ |
| 11:18 Hove R2 | A6 500m | 6 Ballybob Curtis 57p 29% > 4 Hypnodisc 55p 27% > 2 Mertonaby Simone 50p 16% | 6 Ballybob Curtis 7/4 > 2 Mertonaby Simone 5/2 > 4 Hypnodisc 5/4 | ✅ | ✅ |
| 11:21 Harlow R4 | A7 415m | 4 Pearseys Dasher 58p 38% > 3 Chelms Vickie 57p 35% > 1 Salems Disaronno 43p 13% | 6 Castlehill Jet 9/4 > 3 Chelms Vickie 4/1 > 1 Salems Disaronno 9/4 | ❌ | ❌ |
| 11:27 Central Park R2 | D4 277m | 1 Scilly Paris 60p 27% > 6 Barnora Alexa 58p 26% > 2 Hollyoak Poppet 54p 18% | 1 Scilly Paris 10/11 > 3 Swift Picky 10/3 > 2 Hollyoak Poppet 7/2 | ✅ | ✅ |
| 11:29 Mullingar R2 | A3 480m | 4 Rivendell Pixie 59p 27% > 5 Hotshot Shadow 58p 22% > 2 Scaldy Ella 55p 21% | 3 Knockmant Arrow 7/2 > 1 Delvin Man 13/8 > 4 Rivendell Pixie 4/1 | ❌ | ❌ |
| 11:34 Hove R3 | A8 500m | 1 Chisem Naynay 57p 27% > 6 Kerrs Delilah 55p 24% > 5 Feelin Luckypunk 50p 15% | 3 Ifs And Buts 15/8 > 6 Kerrs Delilah 4/1 > 5 Feelin Luckypunk 3/1 | ❌ | ❌ |
| 11:38 Harlow R5 | A5 415m | 6 Salems Amaretto 61p 34% > 3 Crafty Regalo 58p 30% > 2 Doreens Ash 53p 22% | 6 Salems Amaretto 5/6 > 5 Barrington Chap 6/1 > 3 Crafty Regalo 7/1 | ✅ | ✅ |
| 11:43 Central Park R3 | A3 491m | 1 Swift Paxton 59p 29% > 3 Dapper Beth 58p 27% > 6 Lemon Luna 52p 17% | 3 Dapper Beth 7/4 > 5 Relevance 12/1 > 2 Hollyoak Taylor 3/1 | ❌ | ✅ |
| 11:45 Mullingar R3 | A4 480m | 5 Lahinch Toby 60p 31% > 2 Cushie Spitfire 54p 22% > 1 Nuns Beach 51p 19% | 6 Trapper Suzie 100/30 > 1 Nuns Beach 15/8 > 5 Lahinch Toby 11/4 | ❌ | ❌ |
| 11:52 Hove R4 | D1 285m | 1 Why So Blue 66p 44% > 2 Bengals Champ 57p 26% > 4 Emers Dex 44p 13% | 6 Elite Liberty 2/1 > 5 Breakout Bullet 7/2 > 1 Why So Blue 4/1 | ❌ | ❌ |
| 11:54 Harlow R6 | D4 238m | 6 A Pet 60p 32% > 1 Black Len 59p 31% > 5 Jamaica Smiles 53p 21% | 5 Jamaica Smiles 9/2 > 3 Moaning Taylor 5/2 > 1 Black Len 3/1 | ❌ | ✅ |
| 12:01 Central Park R4 | D5 277m | 3 Townsend Jill 61p 30% > 5 Kajoruns Bert 54p 22% > 4 Ebony Trend 54p 17% | 5 Kajoruns Bert 12/1 > 3 Townsend Jill 15/8 > 1 Popper Pixie 11/1 | ❌ | ✅ |
| 12:04 Mullingar R4 | A4 480m | 2 Lahinch Molly 60p 35% > 3 Coonough Dreamer 60p 33% > 6 No Comet 45p 13% | 2 Lahinch Molly 6/5 > 3 Coonough Dreamer 13/8 > 6 No Comet 9/2 | ✅ | ✅ |
| 12:09 Hove R5 | A9 500m | 4 Cloheena Rodney 60p 35% > 6 Chisem Izzie 57p 31% > 3 Droopys Givitago 47p 13% | 1 Mob De Souza 10/3 > 3 Droopys Givitago 6/4 > 4 Cloheena Rodney 11/4 | ❌ | ❌ |
| 12:12 Harlow R7 | A7 415m | 2 Marys Glen 63p 38% > 1 Moaning Franklyn 52p 22% > 5 Catunda Harrison 46p 18% | 2 Marys Glen 7/2 > 5 Catunda Harrison 3/1 > 4 Tiermana Sally 10/1 | ✅ | ✅ |
| 12:18 Central Park R5 | D1 277m | 5 Angels Goold 63p 34% > 6 Pearces Magic 59p 27% > 1 Honey Cash 51p 13% | 2 Dark Rosa 5/1 > 6 Pearces Magic 10/1 > 5 Angels Goold 6/4 | ❌ | ❌ |
| 12:21 Mullingar R5 | A5 480m | 1 Killeshil Oak 0p 0% > 2 Hawkfield Risk 0p 0% > 3 Slippy Crystal 0p 0% | 1 Killeshil Oak 8/1 > 2 Hawkfield Risk 13/8 > 5 Scary Journey 5/2 | ✅ | ✅ |
| 12:26 Hove RChristmas Sweepstake - Heat 1 | A4 500m | 6 Razldazl Royco 61p 38% > 1 Westwind Ace 54p 21% > 3 Boomtown Buster 51p 20% | 4 Fastlane Reg 15/8 > 3 Boomtown Buster 11/4 > 2 Ballydarley Jack 13/2 | ❌ | ❌ |
| 12:29 Harlow R8 | A7 415m | 6 Valley Rockstar 61p 39% > 4 Moaning Gamble 60p 39% > 3 Ruadhans Boy 42p 12% | 4 Moaning Gamble 5/4 > 3 Ruadhans Boy 5/2 > 2 Blue Gemstone 9/2 | ❌ | ✅ |
| 12:34 Central Park R6 | HP 491m | 6 Beach Time 62p 42% > 5 Sterling Lady 56p 28% > 4 Super Cooper 54p 23% | 1 Abbodabbo Emma 13/8 > 3 Hollyoakachilles 4/1 > 4 Super Cooper 9/2 | ❌ | ❌ |
| 12:38 Mullingar R6 | A6 480m | 1 Tibbermore 0p 0% > 3 Bobby Bay 0p 0% > 4 Cranley Barney 0p 0% | 5 Bonnie Jo Evs > 4 Cranley Barney 6/4 > 6 Feohanagh Fancy 10/1 | ❌ | ❌ |
| 12:42 Hove R7 | A2 500m | 5 Clonkeen Jim 56p 30% > 4 Punk Rock Rose 55p 30% > 1 Rebel Charles 47p 14% | 5 Clonkeen Jim 7/2 > 1 Rebel Charles 5/2 > 3 Montalto Glory 17/2 | ✅ | ✅ |
| 12:46 Harlow R9 | D5 238m | 6 Raytown Diogo 58p 28% > 2 Moaning Mccoist 56p 23% > 3 Moaning Tini 56p 21% | 6 Raytown Diogo 10/3 > 5 Jumbos Toffee 10/1 > 3 Moaning Tini 2/1 | ✅ | ✅ |
| 12:51 Central Park R7 | D1 277m | 4 Anglesey West 63p 34% > 2 Drumdoit Dorgu 56p 18% > 5 Stophers Spirit 53p 18% | 5 Stophers Spirit 11/4 > 2 Drumdoit Dorgu 5/2 > 1 Scilly Grace 4/1 | ❌ | ✅ |
| 12:54 Mullingar R7 | A5 480m | 1 Lightfoot Vine 0p 0% > 2 Salsa Dream 0p 0% > 3 Lahinch Ayda 0p 0% | 1 Lightfoot Vine 11/2 > 6 Clodcar Lilly 13/2 > 3 Lahinch Ayda 5/2 | ✅ | ✅ |
| 12:59 Hove R8 | A8 500m | 1 Romantic Richy 66p 46% > 5 Adalida 56p 22% > 6 Rifle Bullet 50p 14% | 2 Milltown Goldie 11/10 > 6 Rifle Bullet 13/2 > 5 Adalida 3/1 | ❌ | ❌ |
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
- 10:48 Harlow: previsto 1 Harriestown Kate (61p, perfil Irregular) · venceu 2 Fenview Luca · ""
- 11:01 Hove: previsto 5 Westwood Ted (58p, perfil Limpo) · venceu 4 Clonkeen Mixer · ""
- 11:21 Harlow: previsto 4 Pearseys Dasher (58p, perfil Trombador) · venceu 6 Castlehill Jet · ""
- 11:34 Hove: previsto 1 Chisem Naynay (57p, perfil Limpo) · venceu 3 Ifs And Buts · ""
- 11:43 Central Park: previsto 1 Swift Paxton (59p, perfil Limpo) · venceu 3 Dapper Beth · ""
- 11:54 Harlow: previsto 6 A Pet (60p, perfil Trombador) · venceu 5 Jamaica Smiles · ""
- 12:26 Hove: previsto 6 Razldazl Royco (61p, perfil Limpo) · venceu 4 Fastlane Reg · ""
- 12:29 Harlow: previsto 6 Valley Rockstar (61p, perfil Irregular) · venceu 4 Moaning Gamble · ""
- 12:34 Central Park: previsto 6 Beach Time (62p, perfil Irregular) · venceu 1 Abbodabbo Emma · ""
- 12:38 Mullingar: previsto 1 Tibbermore (0p, perfil None) · venceu 5 Bonnie Jo · ""
- 12:51 Central Park: previsto 4 Anglesey West (63p, perfil Irregular) · venceu 5 Stophers Spirit · ""
- 12:59 Hove: previsto 1 Romantic Richy (66p, perfil Irregular) · venceu 2 Milltown Goldie · ""
- 10:48 Doncaster: previsto 3 Redbrick Beyonce (60p, perfil Irregular) · venceu 6 Redbrick Nuke · ""
- 11:27 Romford: previsto 6 Blazeaway Blue (60p, perfil Limpo) · venceu 3 Yahoo Bree · ""
- 11:38 Doncaster: previsto 5 Cockneys Zachery (61p, perfil Limpo) · venceu 1 Put Things Right · ""
- 12:01 Romford: previsto 6 False Tears (56p, perfil Trombador) · venceu 2 Brewers Hunt · ""
- 12:12 Doncaster: previsto 6 Millhouse Charm (61p, perfil Limpo) · venceu 2 Are You Sure · ""
- 12:34 Romford: previsto 1 Orange Camilla (0p, perfil None) · venceu 2 Hollywood Lilly · ""
- 12:42 Monmore: previsto 4 Droopys Nibble (67p, perfil Trombador) · venceu 5 Tiree · ""
- 13:17 Monmore: previsto 5 Downmexicoway (66p, perfil Limpo) · venceu 1 Green Mans Girl · ""
