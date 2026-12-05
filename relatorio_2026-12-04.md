# Relatório do dia 2026-12-04 — modelo unico-8
Corridas analisadas: 31 · com resultado: 31 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **11/31 (35%)**
- Vencedor real estava no nosso top 3: **17/31 (55%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.87 de 3**
- Chance média que demos ao vencedor real: 17.5% (ao acaso seria ~17%) · log-loss 2.562 · Brier 0.942 (por corrida)
- Posição prevista do vencedor real: 1º: 11 · 2º: 4 · 3º: 2 · 4º: 8 · 5º: 2 · 6º: 4

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 37 | 8.0% | 6 | 16% |
| 10–15% | 34 | 12.7% | 5 | 15% |
| 15–20% | 19 | 17.2% | 1 | 5% |
| 20–30% | 37 | 25.0% | 8 | 22% |
| 30–100% | 23 | 35.7% | 6 | 26% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| time | 1.85 | 1.75 | +0.11 | 1.82 | 1.66 |
| tadj | 7.06 | 7.02 | +0.04 | 7.41 | 6.55 |
| msplit | 5.18 | 5.16 | +0.02 | 5.09 | 5.24 |
| transito | -0.04 | -0.05 | +0.01 | -0.06 | -0.04 |
| mtime | 5.27 | 5.26 | +0.01 | 5.55 | 4.92 |
| cons_split | 1.76 | 1.75 | +0.01 | 1.81 | 1.68 |
| split | 3.42 | 3.45 | -0.03 | 3.34 | 3.57 |
| largada | 5.95 | 6.01 | -0.06 | 5.78 | 6.30 |
| cons_time | 1.61 | 1.75 | -0.14 | 1.78 | 1.71 |
| rec | 5.92 | 6.14 | -0.22 | 6.37 | 5.87 |
| cat | 4.83 | 5.26 | -0.44 | 5.38 | 5.13 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 12 | 4 (33%) | 8 (67%) |
| Irregular | 10 | 2 (20%) | 5 (50%) |
| Trombador | 6 | 3 (50%) | 4 (67%) |
| ? | 3 | 2 (67%) | 2 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 6 | 6 | 2 | 50% |
| Padrão | 12 | 5 | 5 | 71% |
| Pontos + Tempo concordam | 7 | 8 | 3 | 47% |
| Todos | 18 | 11 | 7 | 62% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 2 | 3 | 3 |
| 8 | 2 | 3 | 2 |
| 7 | 4 | 3 | 0 |
| 6 | 10 | 2 | 2 |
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

Corridas com resultado e sem nenhum AvB aprovado: 15/31

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 7 | 2 (29%) | 5 (71%) |
| Harlow | 9 | 4 (44%) | 6 (67%) |
| Hove | 8 | 2 (25%) | 3 (38%) |
| Mullingar | 7 | 3 (43%) | 3 (43%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 3 | 1 (33%) | 2 (67%) |
| 277 | 5 | 2 (40%) | 4 (80%) |
| 285 | 1 | 0 (0%) | 0 (0%) |
| 415 | 6 | 3 (50%) | 4 (67%) |
| 480 | 7 | 3 (43%) | 3 (43%) |
| 491 | 2 | 0 (0%) | 1 (50%) |
| 500 | 7 | 2 (29%) | 3 (43%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 35 (0%)
  - médio: 0 de 40 (0%)
  - alto: 0 de 6 (0%)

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
