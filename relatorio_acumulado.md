# Relatório do dia acumulado — modelo unico-8
Corridas analisadas: 161 · com resultado: 161 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **52/161 (32%)**
- Vencedor real estava no nosso top 3: **99/161 (61%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.83 de 3**
- Chance média que demos ao vencedor real: 21.2% (ao acaso seria ~17%) · log-loss 1.902 · Brier 0.879 (por corrida)
- Posição prevista do vencedor real: 1º: 52 · 2º: 32 · 3º: 15 · 4º: 30 · 5º: 19 · 6º: 13

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 185 | 7.6% | 27 | 15% |
| 10–15% | 208 | 12.5% | 31 | 15% |
| 15–20% | 164 | 17.4% | 21 | 13% |
| 20–30% | 177 | 24.8% | 40 | 23% |
| 30–100% | 116 | 38.3% | 35 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 8.45 | 7.58 | +0.87 | 8.16 | 6.91 |
| mtime | 6.36 | 5.69 | +0.67 | 6.15 | 5.14 |
| rec | 6.91 | 6.64 | +0.26 | 6.79 | 6.46 |
| msplit | 5.70 | 5.50 | +0.20 | 5.54 | 5.47 |
| time | 2.05 | 1.87 | +0.17 | 1.96 | 1.78 |
| cons_time | 2.03 | 1.88 | +0.16 | 1.96 | 1.78 |
| cons_split | 1.94 | 1.85 | +0.08 | 1.90 | 1.80 |
| cat | 5.77 | 5.70 | +0.07 | 5.69 | 5.71 |
| split | 3.72 | 3.66 | +0.06 | 3.63 | 3.71 |
| transito | -0.09 | -0.12 | +0.03 | -0.11 | -0.13 |
| largada | 6.48 | 6.50 | -0.03 | 6.45 | 6.56 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 89 | 29 (33%) | 60 (67%) |
| Irregular | 41 | 14 (34%) | 27 (66%) |
| Trombador | 27 | 7 (26%) | 17 (63%) |
| ? | 4 | 2 (50%) | 2 (50%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 59 | 36 | 14 | 62% |
| Padrão | 43 | 23 | 16 | 65% |
| Pontos + Tempo concordam | 71 | 44 | 16 | 62% |
| Todos | 102 | 59 | 30 | 63% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 30 | 21 | 10 |
| 8 | 24 | 9 | 5 |
| 7 | 15 | 11 | 7 |
| 6 | 33 | 18 | 8 |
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

Corridas com resultado e sem nenhum AvB aprovado: 71/161

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 17 | 4 (24%) | 9 (53%) |
| Doncaster | 15 | 6 (40%) | 12 (80%) |
| Dunstall Park | 5 | 0 (0%) | 2 (40%) |
| Harlow | 13 | 4 (31%) | 7 (54%) |
| Hove | 16 | 6 (38%) | 9 (56%) |
| Kinsley | 4 | 1 (25%) | 2 (50%) |
| Limerick | 1 | 1 (100%) | 1 (100%) |
| Monmore | 16 | 1 (6%) | 7 (44%) |
| Mullingar | 8 | 4 (50%) | 4 (50%) |
| Newcastle | 14 | 2 (14%) | 8 (57%) |
| Romford | 14 | 7 (50%) | 10 (71%) |
| Sheffield | 1 | 1 (100%) | 1 (100%) |
| Star Pelaw | 8 | 0 (0%) | 4 (50%) |
| Thurles | 1 | 0 (0%) | 0 (0%) |
| Towcester | 16 | 10 (62%) | 15 (94%) |
| Waterford | 1 | 1 (100%) | 1 (100%) |
| Yarmouth | 3 | 0 (0%) | 1 (33%) |
| Youghal | 8 | 4 (50%) | 6 (75%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 5 | 1 (20%) | 3 (60%) |
| 245 | 4 | 0 (0%) | 3 (75%) |
| 264 | 4 | 1 (25%) | 2 (50%) |
| 268 | 1 | 0 (0%) | 0 (0%) |
| 270 | 7 | 5 (71%) | 6 (86%) |
| 275 | 7 | 3 (43%) | 6 (86%) |
| 277 | 10 | 2 (20%) | 5 (50%) |
| 285 | 3 | 1 (33%) | 2 (67%) |
| 290 | 1 | 1 (100%) | 1 (100%) |
| 297 | 2 | 1 (50%) | 2 (100%) |
| 400 | 12 | 6 (50%) | 8 (67%) |
| 415 | 8 | 3 (38%) | 4 (50%) |
| 435 | 3 | 0 (0%) | 1 (33%) |
| 450 | 5 | 1 (20%) | 4 (80%) |
| 460 | 4 | 2 (50%) | 3 (75%) |
| 462 | 6 | 1 (17%) | 3 (50%) |
| 480 | 46 | 10 (22%) | 24 (52%) |
| 483 | 3 | 2 (67%) | 2 (67%) |
| 491 | 6 | 1 (17%) | 3 (50%) |
| 500 | 17 | 7 (41%) | 12 (71%) |
| 575 | 2 | 1 (50%) | 2 (100%) |
| 590 | 1 | 0 (0%) | 0 (0%) |
| 664 | 1 | 1 (100%) | 1 (100%) |
| 695 | 2 | 1 (50%) | 1 (50%) |
| 712 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 282 (0%)
  - médio: 0 de 150 (0%)
  - alto: 0 de 25 (0%)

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
