# Relatório do dia 2026-12-04 — modelo unico-8
Corridas analisadas: 58 · com resultado: 58 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **18/58 (31%)**
- Vencedor real estava no nosso top 3: **33/58 (57%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.86 de 3**
- Chance média que demos ao vencedor real: 18.7% (ao acaso seria ~17%) · log-loss 2.194 · Brier 0.920 (por corrida)
- Posição prevista do vencedor real: 1º: 18 · 2º: 9 · 3º: 6 · 4º: 13 · 5º: 5 · 6º: 7

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 67 | 7.7% | 10 | 15% |
| 10–15% | 79 | 12.4% | 14 | 18% |
| 15–20% | 44 | 17.3% | 3 | 7% |
| 20–30% | 69 | 25.0% | 15 | 22% |
| 30–100% | 41 | 37.0% | 11 | 27% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 7.99 | 7.45 | +0.54 | 8.02 | 6.79 |
| mtime | 5.97 | 5.59 | +0.38 | 6.07 | 5.02 |
| rec | 6.79 | 6.52 | +0.27 | 6.72 | 6.29 |
| time | 2.02 | 1.86 | +0.16 | 1.94 | 1.76 |
| cons_split | 1.98 | 1.86 | +0.12 | 1.94 | 1.77 |
| transito | -0.02 | -0.06 | +0.04 | -0.03 | -0.09 |
| cons_time | 1.78 | 1.86 | -0.08 | 1.91 | 1.80 |
| msplit | 5.39 | 5.49 | -0.10 | 5.51 | 5.46 |
| largada | 6.20 | 6.39 | -0.19 | 6.31 | 6.49 |
| split | 3.41 | 3.66 | -0.25 | 3.53 | 3.82 |
| cat | 5.34 | 5.59 | -0.25 | 5.54 | 5.65 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 26 | 8 (31%) | 21 (81%) |
| Irregular | 18 | 4 (22%) | 11 (61%) |
| Trombador | 11 | 4 (36%) | 8 (73%) |
| ? | 3 | 2 (67%) | 2 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 12 | 9 | 3 | 57% |
| Padrão | 19 | 10 | 7 | 66% |
| Pontos + Tempo concordam | 16 | 11 | 4 | 59% |
| Todos | 31 | 19 | 10 | 62% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 7 | 7 | 4 |
| 8 | 7 | 4 | 3 |
| 7 | 4 | 4 | 1 |
| 6 | 13 | 4 | 2 |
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
| 13:12 Mullingar | ⭐ Forte | 3 Lilly Hopper | 4 Brynoffa Samuel | 89% | 8 | 2º | fora top3 | ✅ acertou |
| 13:12 Mullingar | Padrão | 6 Lotus Molly | 4 Brynoffa Samuel | 81% | 8 | 3º | fora top3 | ✅ acertou |
| 13:19 Harlow | Padrão | 5 Mikeys Pick | 3 Doreens Poppy | 80% | 9 | fora top3 | 2º | ❌ errou |
| 13:33 Hove | Padrão | 2 Makeyamindup | 6 Miss Swift | 65% | 6 | fora top3 | 3º | ❌ errou |
| 13:37 Harlow | ⭐ Forte | 2 Mykindaguy | 3 Foxrock Alfie | 78% | 9 | fora top3 | 1º | ❌ errou |
| 13:42 Central Park | Padrão | 1 Honest Desire | 4 Darley Devaletta | 76% | 7 | fora top3 | fora top3 | — |
| 13:42 Central Park | Padrão | 1 Honest Desire | 5 Mister Bojangles | 73% | 6 | fora top3 | 3º | ❌ errou |
| 14:07 Hove | Padrão | 3 Elite Rose | 2 Mertonaby Opal | 72% | 8 | 2º | fora top3 | ✅ acertou |
| 14:11 Harlow | ⭐ Forte | 4 Catunda Cash | 3 Old Bed Forrest | 94% | 9 | 2º | fora top3 | ✅ acertou |
| 14:11 Harlow | Padrão | 4 Catunda Cash | 1 Salems Lily | 71% | 9 | 2º | fora top3 | ✅ acertou |
| 14:14 Central Park | ⭐ Forte | 2 Hollyhill Shari | 1 Ravestock Buck | 89% | 9 | fora top3 | 1º | ❌ errou |
| 14:14 Central Park | ⭐ Forte | 2 Hollyhill Shari | 4 Pickofthebunch | 75% | 9 | fora top3 | fora top3 | — |
| 14:26 Star Pelaw | Padrão | 5 Skilmafilly | 2 Carrigmore Marlo | 90% | 9 | 2º | 2º | ❌ errou |
| 14:36 Newcastle | ⭐ Forte | 4 Swift King | 6 Solway Ernie | 79% | 9 | 2º | fora top3 | ✅ acertou |
| 14:41 Towcester | ⭐ Forte | 1 Trapstyle Pasha | 3 Romeo Jaydee | 82% | 8 | 3º | fora top3 | ✅ acertou |
| 14:41 Towcester | Padrão | 4 Hitthelids Haley | 3 Romeo Jaydee | 68% | 8 | fora top3 | fora top3 | — |
| 14:44 Star Pelaw | Padrão | 5 Bitzer Maloney | 2 Wanted Louise | 86% | 9 | 3º | fora top3 | ✅ acertou |
| 14:48 Kinsley | Padrão | 1 Lundhill Ellie | 4 Grumpy Walter | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 14:54 Newcastle | ⭐ Forte | 2 Santas Uso | 3 Fabulous Adriana | 85% | 8 | 1º | fora top3 | ✅ acertou |
| 14:54 Newcastle | Padrão | 1 Highview Joey | 3 Fabulous Adriana | 79% | 6 | 3º | fora top3 | ✅ acertou |
| 14:54 Newcastle | Padrão | 2 Santas Uso | 4 Fooled Again | 69% | 6 | 1º | fora top3 | ✅ acertou |
| 15:19 Towcester | Padrão | 5 Swift One | 4 Pavilion Luveen | 67% | 7 | fora top3 | 2º | ❌ errou |
| 15:57 Towcester | ⭐ Forte | 1 Miss Monaco | 3 Unknown Alpha | 93% | 9 | 3º | fora top3 | ✅ acertou |
| 15:57 Towcester | ⭐ Forte | 1 Miss Monaco | 5 Swift Porter | 86% | 8 | 3º | 2º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 26/58

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 11 | 2 (18%) | 5 (45%) |
| Harlow | 13 | 4 (31%) | 7 (54%) |
| Hove | 12 | 4 (33%) | 6 (50%) |
| Kinsley | 4 | 1 (25%) | 2 (50%) |
| Mullingar | 8 | 4 (50%) | 4 (50%) |
| Newcastle | 3 | 1 (33%) | 3 (100%) |
| Star Pelaw | 2 | 0 (0%) | 2 (100%) |
| Towcester | 5 | 2 (40%) | 4 (80%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 5 | 1 (20%) | 3 (60%) |
| 245 | 1 | 0 (0%) | 1 (100%) |
| 268 | 1 | 0 (0%) | 0 (0%) |
| 270 | 3 | 2 (67%) | 3 (100%) |
| 277 | 8 | 2 (25%) | 4 (50%) |
| 285 | 2 | 0 (0%) | 1 (50%) |
| 415 | 8 | 3 (38%) | 4 (50%) |
| 435 | 1 | 0 (0%) | 1 (100%) |
| 460 | 1 | 0 (0%) | 0 (0%) |
| 462 | 3 | 1 (33%) | 2 (67%) |
| 480 | 11 | 5 (45%) | 7 (64%) |
| 491 | 3 | 0 (0%) | 1 (33%) |
| 500 | 11 | 4 (36%) | 6 (55%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 94 (0%)
  - médio: 0 de 60 (0%)
  - alto: 0 de 7 (0%)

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
| 13:12 Mullingar R8 | A4 480m | 5 Glamorous Queen 62p 37% > 3 Lilly Hopper 58p 26% > 6 Lotus Molly 50p 15% | 5 Glamorous Queen 13/8 > 3 Lilly Hopper 7/2 > 6 Lotus Molly 6/5 | ✅ | ✅ |
| 13:17 Hove RChristmas Sweepstake - Heat 2 | A4 500m | 5 Kamikaze Cowgirl 65p 48% > 2 Mertonaby Ben 51p 17% > 4 Au Revoir 49p 16% | 5 Kamikaze Cowgirl 4/1 > 2 Mertonaby Ben 3/1 > 1 Miss Internet 7/2 | ✅ | ✅ |
| 13:19 Harlow R11 | A7 415m | 6 Ardnasool Hulk 61p 32% > 5 Mikeys Pick 59p 27% > 4 Maddox Rose 48p 12% | 1 Flattotheboards 2/1 > 3 Doreens Poppy 11/8 > 6 Ardnasool Hulk 3/1 | ❌ | ❌ |
| 13:26 Central Park R9 | D5 277m | 6 Closed Route 56p 25% > 1 Run Amie 56p 20% > 2 Renaes Girl 54p 19% | 3 Five Alley Skye 5/6 > 6 Closed Route 9/2 > 2 Renaes Girl 12/1 | ❌ | ❌ |
| 13:33 Hove R10 | D2 285m | 5 Mavis Minger 66p 46% > 2 Makeyamindup 49p 13% > 3 Highfield Lass 48p 12% | 3 Highfield Lass 7/1 > 4 Gin For Lisa 9/2 > 6 Miss Swift 10/1 | ❌ | ✅ |
| 13:37 Harlow R12 | D5 238m | 2 Mykindaguy 59p 33% > 5 Yahoo Anna 56p 30% > 1 Battle Ariya 50p 15% | 3 Foxrock Alfie 5/2 > 6 Scroggy Moe 7/4 > 5 Yahoo Anna 8/1 | ❌ | ❌ |
| 13:42 Central Park R10 | D3 277m | 3 Pearces Bluebell 58p 28% > 6 Seefin Top 58p 22% > 1 Honest Desire 56p 21% | 2 Barnfield Honey 9/2 > 3 Pearces Bluebell 6/5 > 5 Mister Bojangles 7/2 | ❌ | ❌ |
| 13:51 Hove R11 | A3 500m | 3 Unlock The Ace 55p 27% > 4 Taylorstown Jet 53p 24% > 2 Waste House Cyan 52p 23% | 3 Unlock The Ace 6/5 > 6 Punkrock Mercury 4/1 > 4 Taylorstown Jet 5/1 | ✅ | ✅ |
| 13:54 Harlow R13 | A6 415m | 3 Salems Anarchy 54p 26% > 5 Moaning May 53p 24% > 6 Miss Margaret 50p 23% | 1 Moaning Simone 5/2 > 3 Salems Anarchy 2/1 > 2 Royston Razzle 11/2 | ❌ | ❌ |
| 13:59 Central Park R11 | A2 491m | 4 Hollyoak Pablo 57p 25% > 2 Westwood Betty 55p 23% > 6 Drombeg Jacob 55p 20% | 5 West Coast Star 11/4 > 2 Westwood Betty 3/1 > 6 Drombeg Jacob 7/4 | ❌ | ❌ |
| 14:07 Hove R12 | A7 500m | 6 Courty Ash 66p 47% > 4 Boogie Bullet 52p 21% > 3 Elite Rose 50p 14% | 1 Punkrock Misspea 9/4 > 3 Elite Rose 4/1 > 6 Courty Ash 11/8 | ❌ | ❌ |
| 14:11 Harlow R14 | D5 238m | 4 Catunda Cash 65p 36% > 2 Comer Canal 58p 22% > 1 Salems Lily 54p 18% | 2 Comer Canal 11/4 > 4 Catunda Cash 3/1 > 5 Tobergal Millie 6/4 | ❌ | ✅ |
| 14:14 Central Park R12 | D2 277m | 5 Nineteen Bold 65p 37% > 3 Swift Vibration 57p 19% > 2 Hollyhill Shari 54p 17% | 1 Ravestock Buck 2/1 > 5 Nineteen Bold 7/4 > 6 Airlie Nambucca 12/1 | ❌ | ❌ |
| 14:23 Towcester R1 | D5 270m | 3 Makeit Dimple 66p 42% > 4 Greencroft Style 53p 18% > 6 Ballycleary Java 51p 13% | 3 Makeit Dimple 11/4 > 4 Greencroft Style 11/4 > 5 Coolemore Poppy 9/4 | ✅ | ✅ |
| 14:26 Star Pelaw R1 | A3 435m | 5 Skilmafilly 64p 53% > 3 Fruity Aye Aye 51p 23% > 4 Mossend Jan 45p 13% | 4 Mossend Jan 2/1 > 2 Carrigmore Marlo 6/1 > 5 Skilmafilly 5/6 | ❌ | ✅ |
| 14:29 Kinsley R1 | D3 268m | 6 Glenvale Jolly 65p 40% > 5 Deecee Phoenix 52p 15% > 4 Bruis Trend 48p 15% | 3 Setthealarm 11/8 > 6 Glenvale Jolly 7/2 > 2 Grumpy Florence 3/1 | ❌ | ❌ |
| 14:36 Newcastle R1 | A3 480m | 4 Swift King 59p 27% > 1 Good Teddy 58p 24% > 3 Droopys Getin 55p 22% | 1 Good Teddy Evs > 4 Swift King 9/2 > 5 Cash Mad 8/1 | ❌ | ✅ |
| 14:41 Towcester R2 | B5 460m | 1 Trapstyle Pasha 61p 32% > 2 Getup Me Charva 53p 19% > 4 Hitthelids Haley 52p 16% | 5 Zebedee Dublin 3/1 > 2 Getup Me Charva 16/1 > 1 Trapstyle Pasha 10/11 | ❌ | ❌ |
| 14:44 Star Pelaw R2 | D1 245m | 5 Bitzer Maloney 63p 39% > 1 Glavin Maz 58p 29% > 4 Quivers View 48p 15% | 1 Glavin Maz 13/8 > 4 Quivers View 13/8 > 5 Bitzer Maloney 10/3 | ❌ | ✅ |
| 14:48 Kinsley R2 | A4 462m | 2 Grovenor Albie 56p 28% > 1 Lundhill Ellie 54p 24% > 5 Da Man Joey 48p 18% | 1 Lundhill Ellie 6/4 > 2 Grovenor Albie 10/3 > 5 Da Man Joey 7/1 | ❌ | ✅ |
| 14:54 Newcastle R2 | A3 480m | 2 Santas Uso 60p 30% > 1 Highview Joey 55p 19% > 4 Fooled Again 50p 18% | 2 Santas Uso 11/8 > 5 Greenwell Genuis 10/1 > 1 Highview Joey 3/1 | ✅ | ✅ |
| 15:01 Towcester R3 | A7 500m | 5 Bellicus Breeze 55p 24% > 4 Miss Akindamagic 55p 22% > 3 Melbury Galaxy 55p 20% | 4 Miss Akindamagic 10/11 > 5 Bellicus Breeze 5/2 > 6 Amka Phantom 16/1 | ❌ | ✅ |
| 15:07 Kinsley R3 | A4 462m | 6 Lundhill Alfie 59p 36% > 4 Knotmor Ace 52p 23% > 3 Critical Katie 51p 17% | 1 Crossfield Reba 9/4 > 3 Critical Katie 10/3 > 4 Knotmor Ace 3/1 | ❌ | ❌ |
| 15:19 Towcester R4 | D4 270m | 6 Amka Jax 62p 32% > 3 Swift Isla 51p 17% > 5 Swift One 48p 17% | 6 Amka Jax 5/6 > 4 Pavilion Luveen 7/1 > 3 Swift Isla 11/2 | ✅ | ✅ |
| 15:44 Kinsley R5 | A8 462m | 6 Bells Meadow 63p 36% > 5 Coolavanny Nano 58p 29% > 3 Pennys Hiro 48p 15% | 6 Bells Meadow 3/1 > 5 Coolavanny Nano 7/2 > 1 Caras Silverlady 9/4 | ✅ | ✅ |
| 15:51 Newcastle R5 | A4 480m | 4 Fabulous Kimiko 62p 32% > 2 Highmeadow Mover 61p 29% > 6 Blackhouse Flock 49p 12% | 6 Blackhouse Flock 4/1 > 5 Coolemount Raid 8/1 > 4 Fabulous Kimiko 5/2 | ❌ | ✅ |
| 15:57 Towcester R6 | D4 270m | 1 Miss Monaco 67p 38% > 4 Sonic Angel 61p 26% > 2 Jimmy The Master 52p 16% | 2 Jimmy The Master 11/10 > 5 Swift Porter 4/1 > 1 Miss Monaco 3/1 | ❌ | ✅ |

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
- 13:33 Hove: previsto 5 Mavis Minger (66p, perfil Trombador) · venceu 3 Highfield Lass · ""
- 13:37 Harlow: previsto 2 Mykindaguy (59p, perfil Irregular) · venceu 3 Foxrock Alfie · ""
- 13:59 Central Park: previsto 4 Hollyoak Pablo (57p, perfil Irregular) · venceu 5 West Coast Star · ""
- 15:07 Kinsley: previsto 6 Lundhill Alfie (59p, perfil Limpo) · venceu 1 Crossfield Reba · ""
