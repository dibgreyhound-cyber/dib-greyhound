# Relatório do dia 2026-12-05 — modelo unico-8
Corridas analisadas: 103 · com resultado: 103 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **34/103 (33%)**
- Vencedor real estava no nosso top 3: **66/103 (64%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.82 de 3**
- Chance média que demos ao vencedor real: 22.6% (ao acaso seria ~17%) · log-loss 1.737 · Brier 0.856 (por corrida)
- Posição prevista do vencedor real: 1º: 34 · 2º: 23 · 3º: 9 · 4º: 17 · 5º: 14 · 6º: 6

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 118 | 7.6% | 17 | 14% |
| 10–15% | 129 | 12.6% | 17 | 13% |
| 15–20% | 120 | 17.4% | 18 | 15% |
| 20–30% | 108 | 24.6% | 25 | 23% |
| 30–100% | 75 | 39.1% | 24 | 32% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 8.71 | 7.65 | +1.06 | 8.23 | 6.97 |
| mtime | 6.57 | 5.74 | +0.84 | 6.19 | 5.21 |
| msplit | 5.88 | 5.51 | +0.37 | 5.55 | 5.47 |
| cons_time | 2.17 | 1.88 | +0.29 | 1.99 | 1.77 |
| rec | 6.97 | 6.71 | +0.26 | 6.83 | 6.56 |
| cat | 6.01 | 5.76 | +0.25 | 5.77 | 5.75 |
| split | 3.90 | 3.66 | +0.24 | 3.68 | 3.64 |
| time | 2.06 | 1.88 | +0.18 | 1.96 | 1.78 |
| largada | 6.63 | 6.56 | +0.07 | 6.53 | 6.61 |
| cons_split | 1.91 | 1.85 | +0.06 | 1.88 | 1.82 |
| transito | -0.13 | -0.15 | +0.02 | -0.15 | -0.16 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 63 | 21 (33%) | 39 (62%) |
| Irregular | 23 | 10 (43%) | 16 (70%) |
| Trombador | 16 | 3 (19%) | 9 (56%) |
| ? | 1 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 47 | 27 | 11 | 64% |
| Padrão | 24 | 13 | 9 | 65% |
| Pontos + Tempo concordam | 55 | 33 | 12 | 62% |
| Todos | 71 | 40 | 20 | 64% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 23 | 14 | 6 |
| 8 | 17 | 5 | 2 |
| 7 | 11 | 7 | 6 |
| 6 | 20 | 14 | 6 |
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
| 16:58 Towcester | Padrão | 2 Michaels Wildcat | 3 Lady Wivasparkle | 72% | 9 | 1º | fora top3 | ✅ acertou |
| 17:08 Newcastle | ⭐ Forte | 5 Strictly Alijaz | 6 Swift Becca | 81% | 6 | fora top3 | 2º | ❌ errou |
| 17:08 Newcastle | ⭐ Forte | 2 Chips Ahoy | 6 Swift Becca | 76% | 7 | fora top3 | 2º | ❌ errou |
| 17:30 Central Park | Padrão | 6 Woodys Wonder | 1 Rocket Tic | 86% | 8 | 3º | fora top3 | ✅ acertou |
| 17:30 Central Park | Padrão | 6 Woodys Wonder | 2 Bowes Hill Bocko | 79% | 7 | 3º | 1º | ❌ errou |
| 17:36 Towcester | ⭐ Forte | 6 Givemethemoney | 5 Fabulous Islay | 81% | 6 | 1º | 3º | ✅ acertou |
| 17:36 Towcester | Padrão | 4 Fabulous Ellen | 5 Fabulous Islay | 74% | 8 | fora top3 | 3º | ❌ errou |
| 17:43 Newcastle | ⭐ Forte | 1 Killeacle Amy | 2 Salahs The Goat | 85% | 9 | 3º | fora top3 | ✅ acertou |
| 17:47 Star Pelaw | ⭐ Forte | 5 Tromora Grace | 1 Bisto Jayden | 84% | 9 | fora top3 | fora top3 | — |
| 17:47 Star Pelaw | ⭐ Forte | 4 Jaydee Baby | 1 Bisto Jayden | 77% | 8 | 2º | fora top3 | ✅ acertou |
| 17:50 Central Park | ⭐ Forte | 3 Ferndale Free | 6 Eire Force Two | 92% | 9 | fora top3 | 2º | ❌ errou |
| 17:55 Towcester | ⭐ Forte | 1 Fabulous Trick | 4 Arthur Second | 93% | 9 | fora top3 | fora top3 | — |
| 18:20 Dunstall Park | Padrão | 1 Headford Babs | 4 Elsies Champ | 81% | 6 | 1º | 3º | ✅ acertou |
| 18:21 Star Pelaw | ⭐ Forte | 4 Inclement Dancer | 1 Another Phoenix | 94% | 9 | 3º | fora top3 | ✅ acertou |
| 18:34 Monmore | ⭐ Forte | 6 Bandanna Belle | 4 Bonita Moon | 86% | 6 | fora top3 | fora top3 | — |
| 18:34 Monmore | ⭐ Forte | 6 Bandanna Belle | 5 Aces Choice | 85% | 6 | fora top3 | fora top3 | — |
| 18:34 Monmore | ⭐ Forte | 6 Bandanna Belle | 3 Dunstein | 82% | 6 | fora top3 | 2º | ❌ errou |
| 18:34 Monmore | Padrão | 2 Gatchells Jack | 4 Bonita Moon | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 18:38 Dunstall Park | ⭐ Forte | 4 Knock Voodoo | 2 Kanturk Rural | 83% | 9 | 2º | fora top3 | ✅ acertou |
| 18:39 Star Pelaw | ⭐ Forte | 5 Rapid Raven | 1 Bollinger Boy | 93% | 9 | fora top3 | 1º | ❌ errou |
| 18:39 Star Pelaw | ⭐ Forte | 5 Rapid Raven | 2 Easy Kentucky | 89% | 9 | fora top3 | 2º | ❌ errou |
| 18:39 Star Pelaw | Padrão | 4 Baby Reindeer | 1 Bollinger Boy | 75% | 8 | fora top3 | 1º | ❌ errou |
| 18:42 Romford | ⭐ Forte | 3 Showgirl Lola | 4 Catunda Steph | 89% | 9 | 1º | fora top3 | ✅ acertou |
| 18:42 Romford | ⭐ Forte | 3 Showgirl Lola | 2 Dots Petra | 79% | 9 | 1º | 3º | ✅ acertou |
| 18:46 Doncaster | Padrão | 2 Sandwood Gabby | 3 Charming Delight | 72% | 8 | 1º | 3º | ✅ acertou |
| 18:46 Hove | ⭐ Forte | 4 Ballymac Chipz | 5 Jacktavern Boom | 86% | 7 | fora top3 | fora top3 | — |
| 18:46 Hove | ⭐ Forte | 4 Ballymac Chipz | 2 Burrows Nova | 81% | 9 | fora top3 | 2º | ❌ errou |
| 18:46 Hove | ⭐ Forte | 4 Ballymac Chipz | 3 Droopys Invasion | 78% | 7 | fora top3 | 3º | ❌ errou |
| 18:46 Hove | Padrão | 6 Are We On | 5 Jacktavern Boom | 85% | 7 | fora top3 | fora top3 | — |
| 18:46 Hove | Padrão | 4 Ballymac Chipz | 1 Bayern Bullet | 66% | 6 | fora top3 | 1º | ❌ errou |
| 18:50 Central Park | ⭐ Forte | 3 Voyage Mel | 4 Scarty Mel | 87% | 8 | 1º | 2º | ✅ acertou |
| 19:02 Romford | Padrão | 4 Chelms Harry | 6 Moaning Dolly | 83% | 7 | fora top3 | fora top3 | — |
| 19:04 Doncaster | ⭐ Forte | 6 Wachovia Clown | 4 Grumpy Jacko | 90% | 8 | 1º | fora top3 | ✅ acertou |
| 19:04 Doncaster | Padrão | 6 Wachovia Clown | 1 Judes Law | 77% | 8 | 1º | 3º | ✅ acertou |
| 19:06 Hove | ⭐ Forte | 6 Seefin Dot | 5 Montalto Star | 85% | 9 | 1º | 2º | ✅ acertou |
| 19:06 Hove | ⭐ Forte | 1 Avarua Haaland | 5 Montalto Star | 84% | 9 | 3º | 2º | ❌ errou |
| 19:06 Hove | Padrão | 3 Elite Scott | 5 Montalto Star | 68% | 6 | fora top3 | 2º | ❌ errou |
| 19:08 Yarmouth | Padrão | 5 Highview Laura | 1 Ryee | 70% | 6 | fora top3 | fora top3 | — |
| 19:10 Central Park | ⭐ Forte | 6 Good Destiny | 1 Bir Sultan | 86% | 9 | 1º | 2º | ✅ acertou |
| 19:10 Central Park | ⭐ Forte | 6 Good Destiny | 5 Ever So Thunder | 86% | 8 | 1º | fora top3 | ✅ acertou |
| 19:10 Central Park | ⭐ Forte | 2 Bruce The Boss | 1 Bir Sultan | 77% | 6 | 3º | 2º | ❌ errou |
| 19:10 Central Park | ⭐ Forte | 2 Bruce The Boss | 5 Ever So Thunder | 76% | 6 | 3º | fora top3 | ✅ acertou |
| 19:14 Monmore | Padrão | 4 Catchem Flawless | 5 Westway Hitman | 77% | 6 | 3º | fora top3 | ✅ acertou |
| 19:14 Monmore | Padrão | 4 Catchem Flawless | 2 Caldera Flow | 74% | 8 | 3º | 2º | ❌ errou |
| 19:22 Romford | ⭐ Forte | 5 Droopys Standby | 2 Dinner Spiros | 95% | 9 | 1º | fora top3 | ✅ acertou |
| 19:22 Romford | ⭐ Forte | 5 Droopys Standby | 3 Gothic Brooke | 92% | 8 | 1º | 3º | ✅ acertou |
| 19:22 Romford | ⭐ Forte | 4 Young Bubbles | 2 Dinner Spiros | 88% | 9 | 2º | fora top3 | ✅ acertou |
| 19:22 Romford | ⭐ Forte | 4 Young Bubbles | 3 Gothic Brooke | 82% | 6 | 2º | 3º | ✅ acertou |
| 19:22 Romford | Padrão | 5 Droopys Standby | 4 Young Bubbles | 72% | 9 | 1º | 2º | ✅ acertou |
| 19:24 Doncaster | ⭐ Forte | 2 Grovenor Sophie | 5 Caseys Dylan | 88% | 9 | 1º | fora top3 | ✅ acertou |
| 19:24 Doncaster | ⭐ Forte | 4 Grumpy Amber | 5 Caseys Dylan | 88% | 9 | 3º | fora top3 | ✅ acertou |
| 19:24 Doncaster | ⭐ Forte | 3 Vair Misinformed | 5 Caseys Dylan | 82% | 9 | fora top3 | fora top3 | — |
| 19:26 Hove | Padrão | 5 Broncos Bullet | 6 Newinn Cloud | 69% | 8 | fora top3 | fora top3 | — |
| 19:30 Central Park | ⭐ Forte | 3 Lenny The Bull | 2 Butterbridge Guv | 85% | 7 | 2º | fora top3 | ✅ acertou |
| 19:30 Central Park | Padrão | 1 Rising Poppy | 2 Butterbridge Guv | 73% | 6 | 1º | fora top3 | ✅ acertou |
| 19:30 Thurles | ⭐ Forte | 3 Code Emily | 6 Botswana Jewel | 96% | 9 | fora top3 | fora top3 | — |
| 19:30 Thurles | ⭐ Forte | 4 Bandit Maggie | 6 Botswana Jewel | 88% | 9 | 3º | fora top3 | ✅ acertou |
| 19:30 Thurles | ⭐ Forte | 3 Code Emily | 5 Bull Run Bean | 82% | 6 | fora top3 | 2º | ❌ errou |
| 19:30 Thurles | ⭐ Forte | 3 Code Emily | 2 Jets Travel | 82% | 7 | fora top3 | 1º | ❌ errou |
| 19:31 Star Pelaw | ⭐ Forte | 4 Prove It | 5 Glenbowen Mabel | 84% | 7 | 2º | fora top3 | ✅ acertou |
| 19:34 Monmore | ⭐ Forte | 4 Holding Aero | 3 Beatties Shelby | 81% | 6 | 2º | 1º | ❌ errou |
| 19:34 Monmore | ⭐ Forte | 4 Holding Aero | 5 Vampire Bob | 76% | 7 | 2º | 3º | ✅ acertou |
| 19:34 Monmore | Padrão | 4 Holding Aero | 1 Fletch Stretcher | 70% | 6 | 2º | fora top3 | ✅ acertou |
| 19:34 Monmore | Padrão | 1 Fletch Stretcher | 3 Beatties Shelby | 65% | 6 | fora top3 | 1º | ❌ errou |
| 19:35 Waterford | ⭐ Forte | 4 Bogger Luna | 5 Okavango | 77% | 6 | 1º | fora top3 | ✅ acertou |
| 19:35 Waterford | Padrão | 4 Bogger Luna | 3 Nametab Horus | 67% | 6 | 1º | fora top3 | ✅ acertou |
| 19:41 Yarmouth | ⭐ Forte | 6 Adamant Olaf | 3 Royalblueronnie | 91% | 8 | fora top3 | 1º | ❌ errou |
| 19:41 Yarmouth | ⭐ Forte | 1 Harlequin Eugene | 3 Royalblueronnie | 76% | 6 | 3º | 1º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 45/103

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 6 | 2 (33%) | 4 (67%) |
| Doncaster | 15 | 6 (40%) | 12 (80%) |
| Dunstall Park | 5 | 0 (0%) | 2 (40%) |
| Hove | 4 | 2 (50%) | 3 (75%) |
| Limerick | 1 | 1 (100%) | 1 (100%) |
| Monmore | 16 | 1 (6%) | 7 (44%) |
| Newcastle | 11 | 1 (9%) | 5 (45%) |
| Romford | 14 | 7 (50%) | 10 (71%) |
| Sheffield | 1 | 1 (100%) | 1 (100%) |
| Star Pelaw | 6 | 0 (0%) | 2 (33%) |
| Thurles | 1 | 0 (0%) | 0 (0%) |
| Towcester | 11 | 8 (73%) | 11 (100%) |
| Waterford | 1 | 1 (100%) | 1 (100%) |
| Yarmouth | 3 | 0 (0%) | 1 (33%) |
| Youghal | 8 | 4 (50%) | 6 (75%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 245 | 3 | 0 (0%) | 2 (67%) |
| 264 | 4 | 1 (25%) | 2 (50%) |
| 270 | 4 | 3 (75%) | 3 (75%) |
| 275 | 7 | 3 (43%) | 6 (86%) |
| 277 | 2 | 0 (0%) | 1 (50%) |
| 285 | 1 | 1 (100%) | 1 (100%) |
| 290 | 1 | 1 (100%) | 1 (100%) |
| 297 | 2 | 1 (50%) | 2 (100%) |
| 400 | 12 | 6 (50%) | 8 (67%) |
| 435 | 2 | 0 (0%) | 0 (0%) |
| 450 | 5 | 1 (20%) | 4 (80%) |
| 460 | 3 | 2 (67%) | 3 (100%) |
| 462 | 3 | 0 (0%) | 1 (33%) |
| 480 | 35 | 5 (14%) | 17 (49%) |
| 483 | 3 | 2 (67%) | 2 (67%) |
| 491 | 3 | 1 (33%) | 2 (67%) |
| 500 | 6 | 3 (50%) | 6 (100%) |
| 575 | 2 | 1 (50%) | 2 (100%) |
| 590 | 1 | 0 (0%) | 0 (0%) |
| 664 | 1 | 1 (100%) | 1 (100%) |
| 695 | 2 | 1 (50%) | 1 (50%) |
| 712 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 188 (0%)
  - médio: 0 de 90 (0%)
  - alto: 0 de 18 (0%)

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
| 16:48 Newcastle R8 | A3 480m | 4 Wraysbury Angel 68p 44% > 1 Nanna Betty 56p 19% > 3 Byebye Tonali 55p 16% | 5 Greenwell Hagler 8/11 > 1 Nanna Betty 17/2 > 2 A Bit Of Maur 4/1 | ❌ | ❌ |
| 16:58 Towcester R9 | D5 270m | 2 Michaels Wildcat 62p 43% > 3 Lady Wivasparkle 51p 22% > 6 Decent Jeff 48p 14% | 2 Michaels Wildcat 10/3 > 6 Decent Jeff 11/2 > 4 Sweet Blackbird 15/8 | ✅ | ✅ |
| 17:08 Newcastle R9 | A5 480m | 4 Alnwick Ava 59p 29% > 5 Strictly Alijaz 54p 20% > 1 Wraysbury Orchid 52p 17% | 3 Lethal Jack 2/1 > 6 Swift Becca 18/1 > 4 Alnwick Ava 4/1 | ❌ | ❌ |
| 17:18 Towcester R10 | B4 460m | 3 Ruby Blue 57p 22% > 4 Ya Rite 53p 22% > 5 Bambis Miss 53p 21% | 3 Ruby Blue 10/11 > 4 Ya Rite 15/8 > 1 Savana Limani 14/1 | ✅ | ✅ |
| 17:24 Newcastle R10 | A7 480m | 4 Munoz Onthe Kop 61p 41% > 5 Buicks Hope 47p 17% > 1 Howtimeflys 47p 15% | 6 Ballycoole Maggy 10/3 > 4 Munoz Onthe Kop 9/1 > 5 Buicks Hope 11/4 | ❌ | ❌ |
| 17:30 Central Park R1 | A2 491m | 5 Windsor Times 62p 33% > 3 Autumn Fleadh 57p 22% > 6 Woodys Wonder 56p 19% | 2 Bowes Hill Bocko 9/2 > 3 Autumn Fleadh 5/4 > 6 Woodys Wonder 15/8 | ❌ | ❌ |
| 17:36 Towcester R11 | S2 712m | 6 Givemethemoney 57p 36% > 4 Fabulous Ellen 52p 29% > 1 Betweenthesticks 45p 18% | 6 Givemethemoney 7/2 > 1 Betweenthesticks 2/1 > 5 Fabulous Islay 14/1 | ✅ | ✅ |
| 17:43 Newcastle R11 | D3 290m | 3 Strictly Alexis 55p 21% > 4 Anglesey Rolex 51p 21% > 1 Killeacle Amy 50p 19% | 3 Strictly Alexis 9/2 > 5 Mount Ruby Ace 7/4 > 1 Killeacle Amy 7/2 | ✅ | ✅ |
| 17:47 Star Pelaw R1 | A2 435m | 5 Tromora Grace 58p 31% > 3 Funky Noodle 53p 24% > 4 Jaydee Baby 52p 21% | 6 Lagile October 7/2 > 4 Jaydee Baby 7/4 > 3 Funky Noodle 2/1 | ❌ | ❌ |
| 17:50 Central Park R2 | D2 277m | 3 Ferndale Free 67p 49% > 5 Crossfield Breda 52p 17% > 4 Notorious Regan 46p 15% | 1 De Lollipop 5/2 > 6 Eire Force Two 7/2 > 4 Notorious Regan 3/1 | ❌ | ❌ |
| 17:55 Towcester R12 | A2 500m | 1 Fabulous Trick 59p 32% > 3 Dunbolg Sharon 57p 30% > 2 Ballymac Minella 53p 19% | 3 Dunbolg Sharon 15/8 > 2 Ballymac Minella 15/8 > 5 Benjamin Barclay 5/2 | ❌ | ✅ |
| 18:01 Newcastle R12 | A8 480m | 2 Alnwick Tommy 62p 34% > 3 Bushfire Jack 51p 17% > 1 Ngumohaaa 51p 16% | 1 Ngumohaaa 9/2 > 2 Alnwick Tommy 11/4 > 4 Why Says I 7/2 | ❌ | ✅ |
| 18:20 Dunstall Park R1 | D1 270m | 6 Maggies Dream 58p 27% > 5 Bogger Bale 57p 23% > 3 Sharkeys Slough 54p 19% | 1 Headford Babs 6/5 > 2 Got The Large 10/1 > 4 Elsies Champ 12/1 | ❌ | ❌ |
| 18:21 Star Pelaw RStar Sports Maiden Sprint Trophy | OR 245m | 4 Inclement Dancer 61p 42% > 6 Nametab Sirius 50p 19% > 3 Fruity Bonnie 50p 19% | 2 Friendcalled Sam 11/4 > 3 Fruity Bonnie 7/1 > 4 Inclement Dancer 11/10 | ❌ | ❌ |
| 18:26 Hove RCoral Christmas 695 Maiden Stayers | OR 695m | 1 Exotic Princess 71p 68% > 6 Jackpot Mpressiv 44p 13% > 3 Heregoesloubielu 44p 11% | 1 Exotic Princess 4/7 > 3 Heregoesloubielu 5/2 > 4 Frankton Daisy 20/1 | ✅ | ✅ |
| 18:29 Doncaster RDoncaster 483 Standard - Div | OR 483m | 5 Swift Quaid 53p 26% > 1 Bogger Cutie 50p 23% > 4 Vair Twinkletoes 46p 22% | 2 Radical Poet 11/4 > 3 Born Scooby 4/11 > 4 Vair Twinkletoes 10/1 | ❌ | ❌ |
| 18:30 Central Park RArc Maiden Sprint Trophy | OR 277m | 4 Front Risk 59p 29% > 6 Rocket Rose 55p 24% > 2 Nunhead Rosie 55p 20% | 2 Nunhead Rosie 2/1 > 4 Front Risk 7/2 > 5 Myles Faster 9/2 | ❌ | ✅ |
| 18:34 Monmore R2 | A6 480m | 6 Bandanna Belle 65p 38% > 2 Gatchells Jack 54p 16% > 3 Dunstein 47p 14% | 2 Gatchells Jack 13/8 > 3 Dunstein 5/2 > 1 Dromano Echo 5/2 | ❌ | ✅ |
| 18:38 Dunstall Park R2 | A8 480m | 4 Knock Voodoo 60p 28% > 5 Rathsilla Jo 58p 27% > 6 Kellsboro Cilla 49p 16% | 3 Swift Emery 15/2 > 4 Knock Voodoo 9/4 > 1 Taffy Wrexham 7/2 | ❌ | ❌ |
| 18:39 Star Pelaw R4 | HP 435m | 5 Rapid Raven 66p 46% > 3 Dower Skippy 55p 25% > 4 Baby Reindeer 48p 12% | 1 Bollinger Boy 11/10 > 2 Easy Kentucky 3/1 > 3 Dower Skippy 2/1 | ❌ | ❌ |
| 18:42 Romford R1 | A9 400m | 3 Showgirl Lola 64p 33% > 5 Binksy Dobbie 61p 30% > 1 Bensourboy 49p 12% | 3 Showgirl Lola 4/1 > 1 Bensourboy 5/1 > 2 Dots Petra 5/2 | ✅ | ✅ |
| 18:46 Doncaster RDoncaster 483 Bitches | OR 483m | 2 Sandwood Gabby 57p 36% > 4 Steadyon Marlene 50p 19% > 3 Charming Delight 46p 19% | 2 Sandwood Gabby 5/6 > 1 Rossa Abi 11/2 > 3 Charming Delight 5/4 | ✅ | ✅ |
| 18:46 Hove RCoral Christmas 500 Winner Of One | OR 500m | 4 Ballymac Chipz 60p 26% > 6 Are We On 59p 25% > 1 Bayern Bullet 52p 20% | 1 Bayern Bullet 5/2 > 2 Burrows Nova 11/1 > 3 Droopys Invasion 18/1 | ❌ | ✅ |
| 18:50 Central Park RArc Novice Stayers Trophy | OR 664m | 3 Voyage Mel 67p 46% > 1 Droopys Topnotch 60p 30% > 4 Scarty Mel 44p 11% | 3 Voyage Mel 6/4 > 4 Scarty Mel 5/4 > 1 Droopys Topnotch 3/1 | ✅ | ✅ |
| 18:54 Monmore R3 | A2 480m | 1 Mon Amis 58p 34% > 3 Super Sydney 55p 31% > 2 Slick Sabre 46p 14% | 3 Super Sydney 11/8 > 2 Slick Sabre 11/4 > 1 Mon Amis 11/8 | ❌ | ✅ |
| 18:56 Star Pelaw RStar Sports Sprint Trophy Div B | OR 245m | 3 Lincoln Sonnet 55p 36% > 6 Westfield Betty 49p 22% > 4 Westfield Sorrel 49p 21% | 6 Westfield Betty 9/4 > 4 Westfield Sorrel 8/15 > 3 Lincoln Sonnet 7/2 | ❌ | ✅ |
| 18:58 Dunstall Park R3 | A2 480m | 4 Dutch Caboom 56p 27% > 6 Colliers Run 55p 26% > 1 Final Sapphire 51p 22% | 3 Ballymac Edlyn 10/11 > 1 Final Sapphire 10/3 > 4 Dutch Caboom 3/1 | ❌ | ❌ |
| 19:02 Romford R2 | A12 400m | 1 Tip Top Katie 63p 34% > 4 Chelms Harry 54p 19% > 5 Clovass Spice 51p 17% | 1 Tip Top Katie 13/8 > 2 Hellofanangel 18/1 > 3 My Last Dog 2/1 | ✅ | ✅ |
| 19:04 Doncaster RDoncaster 483 Maiden | OR 483m | 6 Wachovia Clown 62p 41% > 3 Coleridge Tommy 49p 20% > 1 Judes Law 48p 15% | 6 Wachovia Clown 4/5 > 2 Move Over Ellie 9/2 > 1 Judes Law 3/1 | ✅ | ✅ |
| 19:06 Hove RSnowball Express | OR 285m | 6 Seefin Dot 60p 32% > 1 Avarua Haaland 59p 30% > 3 Elite Scott 48p 12% | 6 Seefin Dot 5/4 > 5 Montalto Star 18/1 > 1 Avarua Haaland 5/2 | ✅ | ✅ |
| 19:08 Yarmouth R1 | A3 462m | 4 Bankrobber 56p 23% > 6 Ballycowen Harry 54p 21% > 2 Rapido Camilla 54p 19% | 3 Hecrossedthesea 3/1 > 4 Bankrobber 2/1 > 6 Ballycowen Harry 5/1 | ❌ | ❌ |
| 19:10 Central Park RLuke's & Max's Birthday | OR 491m | 6 Good Destiny 60p 32% > 2 Bruce The Boss 52p 19% > 3 Wicky Podge 50p 17% | 6 Good Destiny 5/2 > 1 Bir Sultan 9/4 > 2 Bruce The Boss 11/1 | ✅ | ✅ |
| 19:14 Monmore R4 | A3 480m | 3 Get In Line 60p 30% > 4 Catchem Flawless 56p 20% > 1 Final Jewel 52p 20% | 6 Vixons Toaster 13/2 > 2 Caldera Flow 9/4 > 4 Catchem Flawless 11/4 | ❌ | ❌ |
| 19:14 Star Pelaw RStar Sports Maiden Stayers Trophy | OR 590m | 5 Wanganui Wanda 61p 58% > 3 Triple Upgrade 53p 32% > 4 Cockneys Tyson 33p 11% | 6 Gothic Joshua 1/3 > 3 Triple Upgrade 7/1 > 1 Pappys Berry 9/4 | ❌ | ❌ |
| 19:18 Dunstall Park R4 | A1 480m | 1 Senahel Scorpion 58p 32% > 2 Fercullen Dave 52p 25% > 5 Noels Supreme 50p 18% | 2 Fercullen Dave 15/8 > 1 Senahel Scorpion 15/8 > 3 Dark Dreamer 11/2 | ❌ | ✅ |
| 19:22 Romford R3 | S2 575m | 5 Droopys Standby 68p 54% > 4 Young Bubbles 57p 24% > 3 Gothic Brooke 39p 14% | 5 Droopys Standby 9/4 > 4 Young Bubbles 6/4 > 3 Gothic Brooke 9/1 | ✅ | ✅ |
| 19:24 Doncaster RDoncaster 275 Standard | OR 275m | 1 Jays Pippin 54p 24% > 2 Grovenor Sophie 53p 22% > 4 Grumpy Amber 52p 19% | 2 Grovenor Sophie 10/1 > 6 Stonepark Hoffa 1/2 > 4 Grumpy Amber 4/1 | ❌ | ✅ |
| 19:25 Yarmouth R2 | A1 462m | 3 Flashing Fender 58p 25% > 2 Always Wrighty 55p 24% > 4 Strathrannoch 54p 18% | 4 Strathrannoch 3/1 > 1 Who Dares Wins 15/2 > 5 Frankton Grange 10/1 | ❌ | ✅ |
| 19:26 Hove RCoral Christmas 695 Stayers Trophy - Heat 1 | OR3 695m | 5 Broncos Bullet 52p 30% > 2 Bubbly Holly 51p 25% > 1 Frankton Ivy 44p 17% | 3 Underground Navy 11/8 > 1 Frankton Ivy 3/1 > 4 Hopes Candy 22/1 | ❌ | ❌ |
| 19:30 Central Park RArc Maiden Standard Trophy Final | OR3 491m | 3 Lenny The Bull 60p 29% > 6 Sonnysloulou 58p 26% > 1 Rising Poppy 51p 15% | 1 Rising Poppy 6/5 > 3 Lenny The Bull 11/10 > 6 Sonnysloulou 14/1 | ❌ | ✅ |
| 19:30 Sheffield R1 | A4 500m | 4 Autumn Lydia 63p 42% > 2 Crokers Emma 58p 28% > 5 Crystal Charlie 44p 11% | 4 Autumn Lydia 5/4 > 5 Crystal Charlie 6/1 > 1 Easy Rhi 7/2 | ✅ | ✅ |
| 19:30 Thurles R1 | A5 480m | 3 Code Emily 66p 38% > 1 Dafairatshinrone 56p 21% > 4 Bandit Maggie 50p 14% | 2 Jets Travel - > 5 Bull Run Bean - > 4 Bandit Maggie - | ❌ | ❌ |
| 19:31 Star Pelaw R7 | D2 245m | 4 Prove It 63p 37% > 2 Westforth Sammy 57p 29% > 1 Catch The Wind 47p 15% | 2 Westforth Sammy 11/10 > 4 Prove It 15/8 > 3 Da Little One 3/1 | ❌ | ✅ |
| 19:34 Monmore R5 | A1 480m | 2 Stonepark Delta 59p 35% > 4 Holding Aero 57p 27% > 1 Fletch Stretcher 47p 15% | 3 Beatties Shelby 17/2 > 4 Holding Aero 11/10 > 5 Vampire Bob 4/1 | ❌ | ❌ |
| 19:35 Waterford R1 | A7 480m | 4 Bogger Luna 59p 28% > 3 Nametab Horus 50p 21% > 6 Airmount Cash 47p 14% | 4 Bogger Luna 4/5 > 2 Fagans Glory 5/4 > 6 Airmount Cash 5/2 | ✅ | ✅ |
| 19:38 Dunstall Park R5 | A4 480m | 4 Aldean Spice 58p 27% > 1 Detroit Blu 50p 20% > 3 Moyar Peg 49p 16% | 1 Detroit Blu 5/1 > 6 Whitewood Frank 9/4 > 3 Moyar Peg 5/2 | ❌ | ✅ |
| 19:39 Limerick R1 | ON2 480m | 1 Dunarus Maisey 47p 30% > 6 Goodnight Lucy 40p 18% > 5 Another Pearl 37p 16% | 1 Dunarus Maisey Evs > 3 Corcass Chick 9/4 > 5 Another Pearl 5/2 | ✅ | ✅ |
| 19:41 Yarmouth R3 | A9 462m | 6 Adamant Olaf 60p 33% > 5 Harlequin Xena 57p 29% > 4 Good Queen 52p 20% | 3 Royalblueronnie 5/2 > 5 Harlequin Xena 11/4 > 1 Harlequin Eugene 9/4 | ❌ | ❌ |
| 19:42 Doncaster RDoncaster 450 Standard - Div | OR 450m | 5 Rockmount Bob 62p 38% > 1 Wraysbury Ace 53p 20% > 3 The Other Myra 48p 14% | 1 Wraysbury Ace 9/4 > 4 Headford Megan 5/1 > 2 Knotmor Signet 7/1 | ❌ | ✅ |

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
- 16:48 Newcastle: previsto 4 Wraysbury Angel (68p, perfil Limpo) · venceu 5 Greenwell Hagler · ""
- 17:30 Central Park: previsto 5 Windsor Times (62p, perfil Limpo) · venceu 2 Bowes Hill Bocko · ""
- 17:47 Star Pelaw: previsto 5 Tromora Grace (58p, perfil Limpo) · venceu 6 Lagile October · ""
- 17:50 Central Park: previsto 3 Ferndale Free (67p, perfil Limpo) · venceu 1 De Lollipop · ""
- 17:55 Towcester: previsto 1 Fabulous Trick (59p, perfil Irregular) · venceu 3 Dunbolg Sharon · ""
- 18:20 Dunstall Park: previsto 6 Maggies Dream (58p, perfil Limpo) · venceu 1 Headford Babs · ""
- 18:29 Doncaster: previsto 5 Swift Quaid (53p, perfil Trombador) · venceu 2 Radical Poet · ""
- 18:34 Monmore: previsto 6 Bandanna Belle (65p, perfil Limpo) · venceu 2 Gatchells Jack · ""
- 18:39 Star Pelaw: previsto 5 Rapid Raven (66p, perfil Limpo) · venceu 1 Bollinger Boy · ""
- 18:46 Hove: previsto 4 Ballymac Chipz (60p, perfil Limpo) · venceu 1 Bayern Bullet · ""
- 19:14 Monmore: previsto 3 Get In Line (60p, perfil Limpo) · venceu 6 Vixons Toaster · ""
- 19:14 Star Pelaw: previsto 5 Wanganui Wanda (61p, perfil Irregular) · venceu 6 Gothic Joshua · ""
- 19:24 Doncaster: previsto 1 Jays Pippin (54p, perfil Limpo) · venceu 2 Grovenor Sophie · ""
- 19:25 Yarmouth: previsto 3 Flashing Fender (58p, perfil Limpo) · venceu 4 Strathrannoch · ""
- 19:26 Hove: previsto 5 Broncos Bullet (52p, perfil Trombador) · venceu 3 Underground Navy · ""
- 19:30 Thurles: previsto 3 Code Emily (66p, perfil Irregular) · venceu 2 Jets Travel · ""
- 19:34 Monmore: previsto 2 Stonepark Delta (59p, perfil Limpo) · venceu 3 Beatties Shelby · ""
- 19:38 Dunstall Park: previsto 4 Aldean Spice (58p, perfil Trombador) · venceu 1 Detroit Blu · ""
- 19:41 Yarmouth: previsto 6 Adamant Olaf (60p, perfil Irregular) · venceu 3 Royalblueronnie · ""
- 19:42 Doncaster: previsto 5 Rockmount Bob (62p, perfil Irregular) · venceu 1 Wraysbury Ace · ""
