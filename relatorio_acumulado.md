# Relatório do dia acumulado — modelo unico-8
Corridas analisadas: 28 · com resultado: 28 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **9/28 (32%)**
- Vencedor real estava no nosso top 3: **14/28 (50%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.79 de 3**
- Chance média que demos ao vencedor real: 18.5% (ao acaso seria ~17%) · log-loss 2.124 · Brier 0.929 (por corrida)
- Posição prevista do vencedor real: 1º: 9 · 2º: 4 · 3º: 1 · 4º: 6 · 5º: 4 · 6º: 4

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 36 | 7.9% | 7 | 19% |
| 10–15% | 29 | 12.6% | 5 | 17% |
| 15–20% | 30 | 17.1% | 0 | 0% |
| 20–30% | 39 | 25.1% | 9 | 23% |
| 30–100% | 19 | 34.6% | 5 | 26% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 8.08 | 7.90 | +0.18 | 8.45 | 7.24 |
| time | 2.15 | 1.97 | +0.18 | 2.07 | 1.85 |
| rec | 7.08 | 6.91 | +0.18 | 6.99 | 6.82 |
| mtime | 6.06 | 5.92 | +0.14 | 6.28 | 5.50 |
| transito | 0.00 | -0.06 | +0.06 | -0.08 | -0.04 |
| cons_split | 1.89 | 1.97 | -0.08 | 2.04 | 1.89 |
| cons_time | 1.79 | 1.97 | -0.18 | 1.98 | 1.96 |
| split | 3.68 | 3.88 | -0.20 | 3.76 | 4.02 |
| cat | 5.67 | 5.92 | -0.25 | 6.19 | 5.61 |
| msplit | 5.29 | 5.82 | -0.53 | 5.73 | 5.93 |
| largada | 5.96 | 6.77 | -0.81 | 6.52 | 7.06 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 16 | 6 (38%) | 11 (69%) |
| Irregular | 7 | 1 (14%) | 5 (71%) |
| Trombador | 5 | 2 (40%) | 3 (60%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 10 | 4 | 2 | 71% |
| Padrão | 6 | 3 | 4 | 67% |
| Pontos + Tempo concordam | 11 | 6 | 3 | 65% |
| Todos | 16 | 7 | 6 | 70% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 1 | 2 |
| 8 | 3 | 2 | 2 |
| 7 | 3 | 2 | 0 |
| 6 | 7 | 2 | 2 |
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
| 10:32 Doncaster | ⭐ Forte | 2 Abigails Marina | 6 Keefill Bandit | 80% | 6 | 1º | 3º | ✅ acertou |
| 10:32 Doncaster | Padrão | 4 Busy Cailin | 6 Keefill Bandit | 70% | 6 | fora top3 | 3º | ❌ errou |
| 11:27 Romford | Padrão | 1 College Twain | 4 My Sweet Boy | 67% | 6 | 2º | 3º | ✅ acertou |
| 11:34 Monmore | Padrão | 6 Aero Whisper | 4 Gatchells Addon | 87% | 7 | 2º | fora top3 | ✅ acertou |
| 11:43 Romford | ⭐ Forte | 5 Swift Kelvin | 2 Kingdom Haze | 93% | 9 | 3º | fora top3 | ✅ acertou |
| 11:43 Romford | ⭐ Forte | 5 Swift Kelvin | 4 Icecool Pestana | 86% | 9 | 3º | fora top3 | ✅ acertou |
| 11:43 Romford | Padrão | 4 Icecool Pestana | 2 Kingdom Haze | 67% | 6 | fora top3 | fora top3 | — |
| 11:52 Monmore | ⭐ Forte | 4 Derrymoyle Blue | 2 Lodge Lucy | 88% | 8 | 1º | fora top3 | ✅ acertou |
| 11:52 Monmore | ⭐ Forte | 3 Blue Jazz | 6 Bits And Bobs | 82% | 8 | 2º | 3º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 12/28

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 3 | 2 (67%) | 3 (100%) |
| Doncaster | 5 | 2 (40%) | 3 (60%) |
| Harlow | 6 | 2 (33%) | 3 (50%) |
| Hove | 4 | 1 (25%) | 2 (50%) |
| Monmore | 4 | 0 (0%) | 1 (25%) |
| Mullingar | 3 | 0 (0%) | 0 (0%) |
| Romford | 3 | 2 (67%) | 2 (67%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 2 | 0 (0%) | 1 (50%) |
| 264 | 1 | 0 (0%) | 0 (0%) |
| 275 | 2 | 1 (50%) | 1 (50%) |
| 277 | 2 | 2 (100%) | 2 (100%) |
| 285 | 1 | 0 (0%) | 0 (0%) |
| 400 | 3 | 2 (67%) | 2 (67%) |
| 415 | 4 | 2 (50%) | 2 (50%) |
| 450 | 3 | 1 (33%) | 2 (67%) |
| 480 | 6 | 0 (0%) | 1 (17%) |
| 491 | 1 | 0 (0%) | 1 (100%) |
| 500 | 3 | 1 (33%) | 2 (67%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 38 (0%)
  - médio: 0 de 38 (0%)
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:48 Harlow: previsto 1 Harriestown Kate (61p, perfil Irregular) · venceu 2 Fenview Luca · ""
- 11:01 Hove: previsto 5 Westwood Ted (58p, perfil Limpo) · venceu 4 Clonkeen Mixer · ""
- 11:21 Harlow: previsto 4 Pearseys Dasher (58p, perfil Trombador) · venceu 6 Castlehill Jet · ""
- 11:34 Hove: previsto 1 Chisem Naynay (57p, perfil Limpo) · venceu 3 Ifs And Buts · ""
- 11:43 Central Park: previsto 1 Swift Paxton (59p, perfil Limpo) · venceu 3 Dapper Beth · ""
- 11:54 Harlow: previsto 6 A Pet (60p, perfil Trombador) · venceu 5 Jamaica Smiles · ""
- 10:48 Doncaster: previsto 3 Redbrick Beyonce (60p, perfil Irregular) · venceu 6 Redbrick Nuke · ""
- 11:27 Romford: previsto 6 Blazeaway Blue (60p, perfil Limpo) · venceu 3 Yahoo Bree · ""
- 11:38 Doncaster: previsto 5 Cockneys Zachery (61p, perfil Limpo) · venceu 1 Put Things Right · ""
