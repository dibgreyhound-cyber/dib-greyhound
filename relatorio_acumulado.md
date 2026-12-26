# Relatório do dia acumulado — modelo novo-1s
Corridas analisadas: 2345 · com resultado: 2345 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **641/2345 (27%)**
- Vencedor real estava no nosso top 3: **1527/2345 (65%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.81 de 3**
- Chance média que demos ao vencedor real: 20.2% (ao acaso seria ~17%) · log-loss 2.119 · Brier 0.905 (por corrida)
- Posição prevista do vencedor real: 1º: 641 · 2º: 482 · 3º: 404 · 4º: 346 · 5º: 315 · 6º: 157

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 1595
- Favorito do mercado venceu: **644/1595 (40%)** · nosso 1º venceu: **422/1595 (26%)**
- Concordamos com o favorito em 565 corridas: venceu 240 (42%)
- Discordamos em 1030: nosso 1º venceu 182 (18%) · o favorito venceu 404 (39%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **+74.7** (+5%) · favorito **+1128.8** (+71%) · só nas discordâncias **-214.9**
- Log-loss no vencedor (menor = melhor): modelo 2.216 · mercado 1.541
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 1794 | 7.8% | 184 | 10% |
| 10–15% | 2881 | 12.6% | 399 | 14% |
| 15–20% | 2662 | 17.4% | 456 | 17% |
| 20–30% | 3011 | 24.3% | 656 | 22% |
| 30–100% | 1503 | 40.0% | 427 | 28% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 49.52 | 43.45 | +6.07 | 46.96 | 39.36 |
| tadj | 9.55 | 8.51 | +1.04 | 9.17 | 7.76 |
| mtime | 7.25 | 6.42 | +0.82 | 6.93 | 5.85 |
| mspt | 17.01 | 16.47 | +0.54 | 16.73 | 16.17 |
| catpt | 10.57 | 10.34 | +0.23 | 10.43 | 10.24 |
| brtpt | 3.54 | 3.32 | +0.21 | 3.48 | 3.14 |
| time | 2.08 | 1.88 | +0.20 | 1.99 | 1.75 |
| rec | 7.08 | 6.91 | +0.17 | 7.14 | 6.64 |
| cat | 5.96 | 5.78 | +0.17 | 5.91 | 5.64 |
| msplit | 5.10 | 4.96 | +0.14 | 5.00 | 4.92 |
| cons_time | 2.00 | 1.90 | +0.10 | 1.95 | 1.84 |
| largada | 5.77 | 5.67 | +0.09 | 5.62 | 5.73 |
| split | 3.53 | 3.46 | +0.07 | 3.47 | 3.46 |
| cons_split | 1.90 | 1.86 | +0.04 | 1.89 | 1.83 |
| transito | -0.10 | -0.13 | +0.03 | -0.13 | -0.12 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 1109 | 293 (26%) | 718 (65%) |
| Irregular | 823 | 230 (28%) | 546 (66%) |
| Trombador | 364 | 107 (29%) | 248 (68%) |
| ? | 5 | 2 (40%) | 2 (40%) |
| Sem dados | 44 | 9 (20%) | 27 (61%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 176 | 78 | 43 | 69% |
| Padrão | 1797 | 826 | 94 | 69% |
| Pontos + Tempo concordam | 1458 | 598 | 93 | 71% |
| Todos | 1973 | 904 | 137 | 69% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 714 | 329 | 33 |
| 8 | 496 | 201 | 30 |
| 7 | 312 | 149 | 22 |
| 6 | 263 | 127 | 48 |
| 10 | 188 | 98 | 4 |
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
| 15:48 Newcastle | ⭐ Forte | 6 Lexis Bullet | 4 Garrisons Gunner | 86% | 6 | fora top3 | 3º | ❌ errou |
| 15:48 Newcastle | ⭐ Forte | 5 Strictly Vito | 4 Garrisons Gunner | 83% | 6 | 1º | 3º | ✅ acertou |
| 15:48 Newcastle | Padrão | 5 Strictly Vito | 1 Blackhouseharley | 77% | 8 | 1º | fora top3 | ✅ acertou |
| 15:48 Newcastle | Padrão | 3 Medusa | 4 Garrisons Gunner | 75% | 6 | 2º | 3º | ✅ acertou |
| 15:48 Newcastle | Padrão | 6 Lexis Bullet | 3 Medusa | 67% | 6 | fora top3 | 2º | ❌ errou |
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
| 18:04 Star Pelaw | ⭐ Forte | 6 Favourite Rogue | 3 Rubber Ducky | 94% | 8 | 1º | fora top3 | ✅ acertou |
| 18:04 Star Pelaw | ⭐ Forte | 6 Favourite Rogue | 5 Mitches Cocker | 91% | 9 | 1º | 3º | ✅ acertou |
| 18:04 Star Pelaw | Padrão | 4 Donishall Ajay | 3 Rubber Ducky | 68% | 8 | fora top3 | fora top3 | — |
| 18:06 Hove | ⭐ Forte | 6 Epic Poppy | 1 Skyfall Mini | 98% | 9 | 1º | fora top3 | ✅ acertou |
| 18:06 Hove | ⭐ Forte | 4 Clairkeith Candy | 1 Skyfall Mini | 95% | 8 | fora top3 | fora top3 | — |
| 18:06 Hove | ⭐ Forte | 5 Bowmers Bullet | 1 Skyfall Mini | 93% | 8 | fora top3 | fora top3 | — |
| 18:06 Hove | ⭐ Forte | 6 Epic Poppy | 3 Clairekeith Mary | 91% | 8 | 1º | 3º | ✅ acertou |
| 18:06 Hove | ⭐ Forte | 6 Epic Poppy | 2 Raebella Bullet | 83% | 8 | 1º | 2º | ✅ acertou |
| 18:06 Hove | ⭐ Forte | 6 Epic Poppy | 5 Bowmers Bullet | 76% | 9 | 1º | fora top3 | ✅ acertou |
| 18:10 Central Park | Padrão | 6 Oioi Dannielle | 3 Miss Puddy | 87% | 8 | fora top3 | 1º | ❌ errou |
| 18:10 Central Park | Padrão | 6 Oioi Dannielle | 5 Glenhead Tom | 84% | 8 | fora top3 | fora top3 | — |
| 18:10 Central Park | Padrão | 4 Ivy Hill Ariel | 3 Miss Puddy | 81% | 6 | fora top3 | 1º | ❌ errou |
| 18:11 Doncaster | ⭐ Forte | 1 Bellmore Whiskey | 4 Good Hormuz | 76% | 8 | fora top3 | 3º | ❌ errou |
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
| 19:42 Romford | Padrão | 3 Miami Sapphire | 2 Skylars Sonny | 74% | 7 | fora top3 | 3º | ❌ errou |
| 19:45 Thurles | ⭐ Forte | 3 Try Again Ruby | 1 Rosmult Shorty | 83% | 8 | 2º | fora top3 | ✅ acertou |
| 19:46 Hove | ⭐ Forte | 5 Frankys Bullet | 2 Swift Jarvis | 91% | 9 | 2º | fora top3 | ✅ acertou |
| 19:46 Hove | Padrão | 5 Frankys Bullet | 3 Sussex Villan | 87% | 6 | 2º | 3º | ✅ acertou |
| 19:46 Hove | Padrão | 6 Bubbly Evie | 3 Sussex Villan | 71% | 6 | 1º | 3º | ✅ acertou |
| 19:46 Tralee | ⭐ Forte | 6 Court Pennie | 1 Bettyville Pam | 86% | 6 | 1º | fora top3 | ✅ acertou |
| 19:46 Tralee | ⭐ Forte | 5 Rude Rebel | 1 Bettyville Pam | 86% | 9 | 2º | fora top3 | ✅ acertou |
| 19:46 Tralee | ⭐ Forte | 6 Court Pennie | 4 Ardrahan Savvy | 82% | 6 | 1º | fora top3 | ✅ acertou |
| 19:46 Tralee | ⭐ Forte | 5 Rude Rebel | 4 Ardrahan Savvy | 82% | 9 | 2º | fora top3 | ✅ acertou |
| 19:46 Tralee | ⭐ Forte | 3 Sir Jamie | 1 Bettyville Pam | 78% | 9 | 3º | fora top3 | ✅ acertou |
| 19:46 Tralee | Padrão | 2 Bellamac Queen | 1 Bettyville Pam | 75% | 8 | fora top3 | fora top3 | — |
| 19:46 Tralee | Padrão | 3 Sir Jamie | 4 Ardrahan Savvy | 72% | 8 | 3º | fora top3 | ✅ acertou |
| 19:46 Tralee | Padrão | 2 Bellamac Queen | 4 Ardrahan Savvy | 70% | 9 | fora top3 | fora top3 | — |
| 19:46 Tralee | Padrão | 6 Court Pennie | 2 Bellamac Queen | 67% | 6 | 1º | fora top3 | ✅ acertou |
| 19:46 Tralee | Padrão | 5 Rude Rebel | 2 Bellamac Queen | 66% | 8 | 2º | fora top3 | ✅ acertou |
| 19:50 Central Park | Padrão | 1 Hands Of Stone | 2 Headford Wayne | 73% | 6 | fora top3 | fora top3 | — |
| 19:50 Central Park | Padrão | 5 Cronody Zuma | 2 Headford Wayne | 62% | 6 | 2º | fora top3 | ✅ acertou |
| 19:50 Dundalk | Padrão | 5 China Bluey | 2 Cullmac Roney | 71% | 7 | fora top3 | fora top3 | — |
| 19:50 Galway | ⭐ Forte | 3 Millbank Nala | 5 Scheffler | 86% | 9 | 1º | fora top3 | ✅ acertou |
| 19:50 Galway | ⭐ Forte | 2 Ruffian Emma | 5 Scheffler | 83% | 9 | 2º | fora top3 | ✅ acertou |
| 19:50 Galway | Padrão | 4 Astro Missile | 5 Scheffler | 81% | 9 | fora top3 | fora top3 | — |
| 19:50 Galway | Padrão | 3 Millbank Nala | 1 Brickhill Paidi | 71% | 8 | 1º | 3º | ✅ acertou |
| 19:50 Mullingar | ⭐ Forte | 6 Road West | 4 Kilquan Valley | 96% | 8 | 2º | fora top3 | ✅ acertou |
| 19:50 Mullingar | ⭐ Forte | 3 Killeshil Birch | 4 Kilquan Valley | 93% | 9 | 3º | fora top3 | ✅ acertou |
| 19:50 Waterford | Padrão | 6 Bog Cush Billy | 3 Nametab Sisu | 81% | 7 | 2º | fora top3 | ✅ acertou |
| 19:51 Star Pelaw | ⭐ Forte | 3 Rios July | 6 Westfield Rosie | 88% | 8 | 1º | 3º | ✅ acertou |
| 19:51 Star Pelaw | ⭐ Forte | 1 Fourpenny Glider | 6 Westfield Rosie | 77% | 8 | fora top3 | 3º | ❌ errou |
| 19:58 Doncaster | ⭐ Forte | 6 Droopys Bluberry | 4 Caseys Hoffa | 86% | 9 | 1º | 2º | ✅ acertou |
| 19:58 Doncaster | ⭐ Forte | 6 Droopys Bluberry | 5 Cracking Cody | 82% | 9 | 1º | 3º | ✅ acertou |
| 19:58 Dunstall Park | ⭐ Forte | 5 Bower Bliss | 1 Crokers Delight | 84% | 8 | 1º | fora top3 | ✅ acertou |
| 19:58 Dunstall Park | ⭐ Forte | 5 Bower Bliss | 6 Moulton Gracie | 78% | 7 | 1º | 3º | ✅ acertou |
| 20:00 Thurles | ⭐ Forte | 1 Ballysloe Max | 2 Rathfalla Swift | 89% | 6 | 3º | fora top3 | ✅ acertou |
| 20:00 Thurles | Padrão | 1 Ballysloe Max | 5 Bogger Nifty | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 20:00 Thurles | Padrão | 1 Ballysloe Max | 3 Kilkenny Diva | 73% | 6 | 3º | fora top3 | ✅ acertou |
| 20:01 Tralee | ⭐ Forte | 6 Alison Queen | 4 Hoodlum | 91% | 9 | 1º | fora top3 | ✅ acertou |
| 20:01 Tralee | ⭐ Forte | 6 Alison Queen | 2 Kingdom Pear | 83% | 9 | 1º | 3º | ✅ acertou |
| 20:01 Tralee | ⭐ Forte | 6 Alison Queen | 3 Samba Major | 79% | 9 | 1º | fora top3 | ✅ acertou |
| 20:01 Tralee | ⭐ Forte | 6 Alison Queen | 1 Cantankerous | 77% | 9 | 1º | fora top3 | ✅ acertou |
| 20:01 Tralee | Padrão | 1 Cantankerous | 4 Hoodlum | 75% | 8 | fora top3 | fora top3 | — |
| 20:01 Tralee | Padrão | 3 Samba Major | 4 Hoodlum | 72% | 6 | fora top3 | fora top3 | — |
| 20:02 Romford | ⭐ Forte | 1 Paradise Clover | 2 My Agne | 89% | 8 | fora top3 | 3º | ❌ errou |
| 20:06 Hove | ⭐ Forte | 1 Forgottotellya | 5 Droopys Invent | 89% | 8 | 2º | fora top3 | ✅ acertou |
| 20:06 Hove | ⭐ Forte | 1 Forgottotellya | 3 Dereks Legend | 84% | 8 | 2º | fora top3 | ✅ acertou |
| 20:06 Hove | ⭐ Forte | 2 Droopys Plunge | 3 Dereks Legend | 81% | 9 | 1º | fora top3 | ✅ acertou |
| 20:06 Hove | Padrão | 2 Droopys Plunge | 6 Bowmers Wildcat | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 20:09 Cork | ⭐ Forte | 6 Skeough Maid | 4 Butlerstown Ange | 77% | 8 | 3º | fora top3 | ✅ acertou |
| 20:09 Star Pelaw | ⭐ Forte | 4 Clonlost Dexter | 3 Grouchos Maverik | 94% | 9 | 1º | fora top3 | ✅ acertou |
| 20:09 Star Pelaw | ⭐ Forte | 2 Fruity Flyer | 3 Grouchos Maverik | 91% | 9 | 3º | fora top3 | ✅ acertou |
| 20:09 Star Pelaw | ⭐ Forte | 5 Mitches Marra | 3 Grouchos Maverik | 82% | 8 | 2º | fora top3 | ✅ acertou |
| 20:09 Star Pelaw | Padrão | 4 Clonlost Dexter | 1 Revilo Lisa | 73% | 6 | 1º | fora top3 | ✅ acertou |
| 20:10 Central Park | ⭐ Forte | 1 Mount Juliet | 4 Distant Rosie | 91% | 8 | 3º | fora top3 | ✅ acertou |
| 20:10 Galway | ⭐ Forte | 4 Starson Belle | 2 Paradise Dani | 93% | 9 | fora top3 | 3º | ❌ errou |
| 20:10 Galway | ⭐ Forte | 4 Starson Belle | 1 Rattling Gerry | 92% | 9 | fora top3 | 2º | ❌ errou |
| 20:10 Galway | ⭐ Forte | 4 Starson Belle | 6 Brickhill Faye | 91% | 9 | fora top3 | fora top3 | — |
| 20:10 Galway | ⭐ Forte | 5 Summerfield Gem | 2 Paradise Dani | 91% | 9 | 1º | 3º | ✅ acertou |
| 20:10 Galway | ⭐ Forte | 5 Summerfield Gem | 1 Rattling Gerry | 89% | 9 | 1º | 2º | ✅ acertou |
| 20:10 Galway | ⭐ Forte | 3 Astro Ace | 2 Paradise Dani | 82% | 9 | fora top3 | 3º | ❌ errou |
| 20:10 Galway | ⭐ Forte | 3 Astro Ace | 1 Rattling Gerry | 80% | 9 | fora top3 | 2º | ❌ errou |
| 20:10 Galway | Padrão | 4 Starson Belle | 3 Astro Ace | 75% | 8 | fora top3 | fora top3 | — |
| 20:11 Limerick | ⭐ Forte | 4 Private Star | 1 Asiam Magical | 83% | 6 | fora top3 | fora top3 | — |
| 20:14 Monmore | ⭐ Forte | 5 Dapper Grace | 3 Aero Traverse | 93% | 9 | 2º | fora top3 | ✅ acertou |
| 20:14 Monmore | ⭐ Forte | 1 Early Tiger | 4 Swift Faelhem | 87% | 9 | 3º | fora top3 | ✅ acertou |
| 20:14 Monmore | ⭐ Forte | 1 Early Tiger | 3 Aero Traverse | 82% | 8 | 3º | fora top3 | ✅ acertou |
| 20:14 Monmore | ⭐ Forte | 5 Dapper Grace | 2 Ballymac Mitch | 81% | 8 | 2º | 1º | ❌ errou |
| 20:15 Thurles | Padrão | 4 Supersonic Tess | 3 Comawn Patrick | 84% | 8 | 2º | fora top3 | ✅ acertou |
| 20:16 Tralee | ⭐ Forte | 1 Balliston Star | 4 Rafas Ruby | 92% | 9 | 3º | 1º | ❌ errou |
| 20:16 Tralee | ⭐ Forte | 1 Balliston Star | 3 Conaicview Chloe | 91% | 9 | 3º | fora top3 | ✅ acertou |
| 20:16 Tralee | ⭐ Forte | 6 Cashen Susie | 4 Rafas Ruby | 85% | 9 | fora top3 | 1º | ❌ errou |
| 20:16 Tralee | ⭐ Forte | 6 Cashen Susie | 3 Conaicview Chloe | 84% | 9 | fora top3 | fora top3 | — |
| 20:16 Tralee | ⭐ Forte | 5 Slippy Dave | 4 Rafas Ruby | 83% | 9 | fora top3 | 1º | ❌ errou |
| 20:16 Tralee | ⭐ Forte | 5 Slippy Dave | 3 Conaicview Chloe | 81% | 9 | fora top3 | fora top3 | — |
| 20:16 Tralee | ⭐ Forte | 1 Balliston Star | 2 Bellamac Lady | 77% | 6 | 3º | 2º | ❌ errou |
| 20:16 Tralee | Padrão | 1 Balliston Star | 5 Slippy Dave | 71% | 7 | 3º | fora top3 | ✅ acertou |
| 20:16 Tralee | Padrão | 1 Balliston Star | 6 Cashen Susie | 67% | 9 | 3º | fora top3 | ✅ acertou |
| 20:18 Shelbourne Park | Padrão | 2 Comeon Me Girl | 1 Riverside Ariel | 83% | 8 | fora top3 | 1º | ❌ errou |
| 20:18 Shelbourne Park | Padrão | 6 Drumdoit Audrey | 1 Riverside Ariel | 71% | 6 | fora top3 | 1º | ❌ errou |
| 20:20 Dundalk | ⭐ Forte | 2 Kilcarn Chloe | 6 Fercullen Hope | 80% | 7 | 2º | 1º | ❌ errou |
| 20:20 Dundalk | Padrão | 5 Makedatup | 6 Fercullen Hope | 75% | 7 | 3º | 1º | ❌ errou |
| 20:20 Dundalk | Padrão | 3 Mongys Grace | 6 Fercullen Hope | 72% | 6 | fora top3 | 1º | ❌ errou |
| 20:26 Hove | ⭐ Forte | 4 Scooby Mustang | 5 Candolim Typhoon | 93% | 9 | 1º | 3º | ✅ acertou |
| 20:26 Hove | Padrão | 4 Scooby Mustang | 1 The Other Chief | 91% | 8 | 1º | fora top3 | ✅ acertou |
| 20:26 Hove | Padrão | 2 Droopys Graph | 5 Candolim Typhoon | 80% | 9 | 2º | 3º | ✅ acertou |
| 20:26 Hove | Padrão | 2 Droopys Graph | 1 The Other Chief | 76% | 7 | 2º | fora top3 | ✅ acertou |
| 20:26 Hove | Padrão | 4 Scooby Mustang | 6 Behemoth | 76% | 7 | 1º | fora top3 | ✅ acertou |
| 20:26 Star Pelaw | ⭐ Forte | 1 Hi Tyson | 2 Ballyquin Ginny | 79% | 8 | 2º | 3º | ✅ acertou |
| 20:26 Star Pelaw | Padrão | 4 Lucy Jay | 2 Ballyquin Ginny | 70% | 6 | 1º | 3º | ✅ acertou |
| 20:26 Star Pelaw | Padrão | 1 Hi Tyson | 6 Phantasma | 67% | 6 | 2º | fora top3 | ✅ acertou |
| 20:27 Cork | ⭐ Forte | 2 Drive On Spy | 3 Walt | 91% | 9 | 1º | fora top3 | ✅ acertou |
| 20:27 Cork | ⭐ Forte | 4 Malibu Sky | 3 Walt | 80% | 6 | 3º | fora top3 | ✅ acertou |
| 20:27 Cork | Padrão | 2 Drive On Spy | 5 Oh My Island | 82% | 9 | 1º | 2º | ✅ acertou |
| 20:27 Cork | Padrão | 2 Drive On Spy | 1 Strike It Star | 77% | 7 | 1º | fora top3 | ✅ acertou |
| 20:27 Cork | Padrão | 6 Ballinahinch Jet | 3 Walt | 77% | 8 | fora top3 | fora top3 | — |
| 20:27 Cork | Padrão | 5 Oh My Island | 3 Walt | 71% | 8 | 2º | fora top3 | ✅ acertou |
| 20:27 Limerick | Padrão | 1 Highview Elegant | 3 Vigorous Ferry | 75% | 9 | fora top3 | fora top3 | — |
| 20:30 Central Park | ⭐ Forte | 6 Amazing Chief | 2 Ballymac Blanco | 87% | 9 | 2º | 1º | ❌ errou |
| 20:30 Central Park | ⭐ Forte | 3 Brunch Pal | 2 Ballymac Blanco | 84% | 8 | 3º | 1º | ❌ errou |
| 20:30 Central Park | ⭐ Forte | 5 Watcha Gotcookin | 1 Danas Star | 82% | 8 | fora top3 | fora top3 | — |
| 20:30 Thurles | ⭐ Forte | 5 Whirl | 6 Ebonys Travis | 88% | 9 | 1º | fora top3 | ✅ acertou |
| 20:30 Thurles | ⭐ Forte | 4 Oriental Moon | 6 Ebonys Travis | 87% | 9 | 2º | fora top3 | ✅ acertou |
| 20:30 Thurles | ⭐ Forte | 2 Coolroo Jet | 6 Ebonys Travis | 83% | 9 | fora top3 | fora top3 | — |
| 20:31 Tralee | ⭐ Forte | 5 Gentle Lexi | 4 Devon Lassie | 91% | 9 | 1º | fora top3 | ✅ acertou |
| 20:31 Tralee | ⭐ Forte | 5 Gentle Lexi | 3 Samba Enya | 89% | 9 | 1º | 3º | ✅ acertou |
| 20:31 Tralee | ⭐ Forte | 1 Cashen Izzie | 4 Devon Lassie | 89% | 9 | fora top3 | fora top3 | — |
| 20:31 Tralee | ⭐ Forte | 6 Ardrahan Tom Boy | 4 Devon Lassie | 88% | 8 | 2º | fora top3 | ✅ acertou |
| 20:31 Tralee | ⭐ Forte | 1 Cashen Izzie | 3 Samba Enya | 87% | 9 | fora top3 | 3º | ❌ errou |
| 20:31 Tralee | ⭐ Forte | 6 Ardrahan Tom Boy | 3 Samba Enya | 86% | 9 | 2º | 3º | ✅ acertou |
| 20:31 Tralee | ⭐ Forte | 5 Gentle Lexi | 2 Muingwee Garry | 77% | 9 | 1º | fora top3 | ✅ acertou |
| 20:31 Tralee | Padrão | 2 Muingwee Garry | 4 Devon Lassie | 74% | 8 | fora top3 | fora top3 | — |
| 20:31 Tralee | Padrão | 1 Cashen Izzie | 2 Muingwee Garry | 73% | 9 | fora top3 | fora top3 | — |
| 20:31 Tralee | Padrão | 6 Ardrahan Tom Boy | 2 Muingwee Garry | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 20:34 Monmore | ⭐ Forte | 3 Slippy Bernard | 5 Sawpit Souffle | 84% | 7 | 2º | fora top3 | ✅ acertou |
| 20:34 Monmore | Padrão | 4 Droopys Weaver | 5 Sawpit Souffle | 73% | 6 | fora top3 | fora top3 | — |
| 20:34 Monmore | Padrão | 3 Slippy Bernard | 2 Ballyboss Abi | 72% | 6 | 2º | fora top3 | ✅ acertou |
| 20:35 Dundalk | Padrão | 4 Beretta Tanya | 3 Domingo Bella | 81% | 9 | fora top3 | fora top3 | — |
| 20:36 Shelbourne Park | ⭐ Forte | 1 King Urban | 4 Snooze Button | 95% | 9 | fora top3 | 3º | ❌ errou |
| 20:36 Shelbourne Park | ⭐ Forte | 1 King Urban | 2 Fercullen Cathy | 94% | 8 | fora top3 | 2º | ❌ errou |
| 20:36 Shelbourne Park | ⭐ Forte | 1 King Urban | 6 Fun Onthe Island | 89% | 9 | fora top3 | fora top3 | — |
| 20:36 Shelbourne Park | ⭐ Forte | 3 Danikas Wildcat | 4 Snooze Button | 84% | 9 | fora top3 | 3º | ❌ errou |
| 20:36 Shelbourne Park | Padrão | 3 Danikas Wildcat | 2 Fercullen Cathy | 82% | 7 | fora top3 | 2º | ❌ errou |
| 20:37 Lifford | ⭐ Forte | 3 Aghaburren Emily | 1 Cullmac Mainse | 95% | 8 | 1º | fora top3 | ✅ acertou |
| 20:37 Lifford | ⭐ Forte | 3 Aghaburren Emily | 6 Marinas Shadow | 92% | 9 | 1º | 3º | ✅ acertou |
| 20:37 Lifford | ⭐ Forte | 3 Aghaburren Emily | 4 Fantastic News | 86% | 9 | 1º | fora top3 | ✅ acertou |
| 20:37 Lifford | ⭐ Forte | 3 Aghaburren Emily | 5 Knocknadoguesad | 83% | 9 | 1º | fora top3 | ✅ acertou |
| 20:37 Lifford | ⭐ Forte | 5 Knocknadoguesad | 1 Cullmac Mainse | 81% | 8 | fora top3 | fora top3 | — |
| 20:37 Lifford | ⭐ Forte | 4 Fantastic News | 1 Cullmac Mainse | 76% | 8 | fora top3 | fora top3 | — |
| 20:37 Yarmouth | ⭐ Forte | 2 Lottie Blue | 6 Oh So Lucky | 79% | 6 | 2º | fora top3 | ✅ acertou |
| 20:44 Limerick | ⭐ Forte | 4 Ballymac Conrad | 1 Oakfront Ace | 90% | 8 | 2º | fora top3 | ✅ acertou |
| 20:44 Limerick | ⭐ Forte | 4 Ballymac Conrad | 5 Hollyhill Stacey | 90% | 8 | 2º | fora top3 | ✅ acertou |
| 20:44 Limerick | ⭐ Forte | 6 Fourbellsup | 5 Hollyhill Stacey | 88% | 8 | 1º | fora top3 | ✅ acertou |
| 20:44 Limerick | ⭐ Forte | 4 Ballymac Conrad | 2 Boozed Foxy | 87% | 8 | 2º | fora top3 | ✅ acertou |
| 20:44 Limerick | Padrão | 6 Fourbellsup | 2 Boozed Foxy | 86% | 8 | 1º | fora top3 | ✅ acertou |
| 20:46 Hove | ⭐ Forte | 3 Scooby The Lady | 1 Bubbly Kingdom | 94% | 9 | fora top3 | 2º | ❌ errou |
| 20:46 Hove | ⭐ Forte | 3 Scooby The Lady | 5 Ballydoyle Eile | 93% | 9 | fora top3 | fora top3 | — |
| 20:46 Hove | ⭐ Forte | 6 Smokestack Saxon | 1 Bubbly Kingdom | 91% | 8 | 1º | 2º | ✅ acertou |
| 20:46 Hove | ⭐ Forte | 6 Smokestack Saxon | 5 Ballydoyle Eile | 88% | 9 | 1º | fora top3 | ✅ acertou |
| 20:46 Hove | Padrão | 4 Croydon Treaty | 1 Bubbly Kingdom | 84% | 6 | fora top3 | 2º | ❌ errou |
| 20:46 Hove | Padrão | 4 Croydon Treaty | 2 Carmac Cash | 73% | 6 | fora top3 | 3º | ❌ errou |
| 20:46 Hove | Padrão | 2 Carmac Cash | 1 Bubbly Kingdom | 66% | 7 | 3º | 2º | ❌ errou |
| 20:50 Central Park | ⭐ Forte | 4 Barnfield Story | 1 Zenith Impact | 77% | 8 | fora top3 | 2º | ❌ errou |
| 20:50 Dundalk | ⭐ Forte | 6 Ravenswood Riot | 2 Anochtagahocht | 88% | 9 | 2º | 3º | ✅ acertou |
| 20:50 Dundalk | Padrão | 6 Ravenswood Riot | 3 Freshly Squeezed | 79% | 7 | 2º | fora top3 | ✅ acertou |
| 20:50 Dundalk | Padrão | 6 Ravenswood Riot | 1 Moss Row Mouse | 78% | 8 | 2º | fora top3 | ✅ acertou |
| 20:50 Galway | ⭐ Forte | 4 Company Man | 5 Hollywell Raven | 88% | 6 | 2º | fora top3 | ✅ acertou |
| 20:50 Galway | ⭐ Forte | 4 Company Man | 3 Hollywell Eagle | 82% | 6 | 2º | fora top3 | ✅ acertou |
| 20:50 Galway | ⭐ Forte | 4 Company Man | 1 Hanover Bluebird | 78% | 6 | 2º | fora top3 | ✅ acertou |
| 20:50 Galway | ⭐ Forte | 4 Company Man | 2 Pierview Big Rob | 76% | 6 | 2º | 3º | ✅ acertou |
| 20:50 Galway | Padrão | 2 Pierview Big Rob | 5 Hollywell Raven | 70% | 8 | 3º | fora top3 | ✅ acertou |
| 20:54 Monmore | Padrão | 5 Bluejig Outlaw | 6 Bandit Paddy | 70% | 7 | fora top3 | fora top3 | — |
| 20:55 Sheffield | Padrão | 2 Speck Of Light | 3 Dromrich Penny | 74% | 7 | 1º | fora top3 | ✅ acertou |
| 20:55 Sheffield | Padrão | 2 Speck Of Light | 5 Crystal Winston | 65% | 7 | 1º | fora top3 | ✅ acertou |
| 20:56 Yarmouth | ⭐ Forte | 5 Savana Tango | 4 Havana Platinum | 76% | 6 | 1º | fora top3 | ✅ acertou |
| 20:56 Yarmouth | Padrão | 5 Savana Tango | 3 Ardagio | 75% | 6 | 1º | 3º | ✅ acertou |
| 20:58 Dunstall Park | ⭐ Forte | 4 Undo | 1 Canya Yesican | 82% | 8 | fora top3 | 2º | ❌ errou |
| 21:00 Limerick | ⭐ Forte | 1 Boylesports Paul | 4 Silver Side Eye | 82% | 7 | 1º | fora top3 | ✅ acertou |
| 21:00 Limerick | Padrão | 1 Boylesports Paul | 3 Lucky Darragh | 66% | 6 | 1º | 3º | ✅ acertou |
| 21:01 Star Pelaw | Padrão | 2 Hello Me Man | 3 Kilbarry Limit | 70% | 7 | 1º | fora top3 | ✅ acertou |
| 21:03 Cork | Padrão | 5 Curragh Rankin | 1 Castleterry Ben | 91% | 9 | fora top3 | fora top3 | — |
| 21:05 Dundalk | Padrão | 2 Monleek El Paso | 5 Tahina Leon | 75% | 6 | 3º | fora top3 | ✅ acertou |
| 21:06 Hove | ⭐ Forte | 3 Bubbly Charmer | 6 Real Diamond | 93% | 9 | 3º | fora top3 | ✅ acertou |
| 21:06 Hove | ⭐ Forte | 2 Blanca Bullet | 6 Real Diamond | 92% | 9 | 2º | fora top3 | ✅ acertou |
| 21:06 Hove | ⭐ Forte | 4 Montalto Mist | 6 Real Diamond | 92% | 9 | fora top3 | fora top3 | — |
| 21:06 Hove | ⭐ Forte | 1 Cuile Line Bucko | 6 Real Diamond | 87% | 7 | 1º | fora top3 | ✅ acertou |
| 21:07 Lifford | ⭐ Forte | 4 Bobby Boucher | 1 Florida Oscar | 78% | 7 | fora top3 | fora top3 | — |
| 21:07 Lifford | Padrão | 6 Rossmore Nessa | 1 Florida Oscar | 78% | 6 | 3º | fora top3 | ✅ acertou |
| 21:07 Mullingar | Padrão | 6 Picadero | 4 Marias Bar | 78% | 6 | fora top3 | fora top3 | — |
| 21:10 Central Park | ⭐ Forte | 1 Donishall Sam | 4 Poppadom Tom | 90% | 8 | 1º | fora top3 | ✅ acertou |
| 21:10 Central Park | ⭐ Forte | 1 Donishall Sam | 5 Valleymountshane | 79% | 7 | 1º | 3º | ✅ acertou |
| 21:10 Galway | ⭐ Forte | 5 Balure Diamond | 2 Myoldsligogirl | 93% | 9 | 2º | fora top3 | ✅ acertou |
| 21:10 Galway | Padrão | 6 Menlo Bishop | 2 Myoldsligogirl | 95% | 7 | fora top3 | fora top3 | — |
| 21:10 Galway | Padrão | 4 Pierview Rocko | 2 Myoldsligogirl | 80% | 9 | 3º | fora top3 | ✅ acertou |
| 21:12 Sheffield | ⭐ Forte | 4 Tribal Code | 6 Cloondarone Sham | 92% | 9 | 3º | fora top3 | ✅ acertou |
| 21:12 Sheffield | ⭐ Forte | 2 Drumdoit Sarabi | 6 Cloondarone Sham | 91% | 9 | 1º | fora top3 | ✅ acertou |
| 21:12 Sheffield | ⭐ Forte | 3 Rowington Rebel | 6 Cloondarone Sham | 91% | 8 | 2º | fora top3 | ✅ acertou |
| 21:12 Sheffield | ⭐ Forte | 1 Anglesey Herring | 6 Cloondarone Sham | 81% | 9 | fora top3 | fora top3 | — |
| 21:12 Sheffield | Padrão | 2 Drumdoit Sarabi | 1 Anglesey Herring | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 21:12 Sheffield | Padrão | 3 Rowington Rebel | 1 Anglesey Herring | 69% | 6 | 2º | fora top3 | ✅ acertou |
| 21:12 Shelbourne Park | Padrão | 6 Rolo Eugenie | 5 Oakwood Trent | 86% | 8 | fora top3 | 2º | ❌ errou |
| 21:14 Monmore | ⭐ Forte | 1 Headford Dane | 5 Sawpit Signature | 85% | 7 | 1º | fora top3 | ✅ acertou |
| 21:14 Monmore | ⭐ Forte | 1 Headford Dane | 6 Rubys Rocket Boy | 82% | 7 | 1º | fora top3 | ✅ acertou |
| 21:14 Yarmouth | ⭐ Forte | 2 Montana Tiger | 4 Dakota Lady | 95% | 9 | 1º | fora top3 | ✅ acertou |
| 21:14 Yarmouth | ⭐ Forte | 1 Outdoor Cracker | 4 Dakota Lady | 93% | 7 | 2º | fora top3 | ✅ acertou |
| 21:14 Yarmouth | ⭐ Forte | 6 Swift Okey | 4 Dakota Lady | 93% | 9 | fora top3 | fora top3 | — |
| 21:14 Yarmouth | Padrão | 5 Kilara Reaper | 4 Dakota Lady | 88% | 8 | 3º | fora top3 | ✅ acertou |
| 21:16 Waterford | ⭐ Forte | 6 Almighty Pete | 2 Zippy Snap | 83% | 6 | 2º | fora top3 | ✅ acertou |
| 21:17 Limerick | ⭐ Forte | 5 Magical Fiona | 4 Newbridge Flare | 92% | 8 | fora top3 | 1º | ❌ errou |
| 21:17 Limerick | ⭐ Forte | 5 Magical Fiona | 6 Corcass Major | 79% | 8 | fora top3 | fora top3 | — |
| 21:17 Limerick | Padrão | 1 Blastoff Music | 4 Newbridge Flare | 90% | 7 | 3º | 1º | ❌ errou |
| 21:20 Cork | Padrão | 2 Clonavanny Blue | 3 Bucks Free | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 21:20 Cork | Padrão | 4 Dromboy Fantasy | 3 Bucks Free | 70% | 6 | fora top3 | fora top3 | — |
| 21:22 Lifford | ⭐ Forte | 4 Ravenswood Cass | 3 Pharis Syd | 92% | 8 | 2º | fora top3 | ✅ acertou |
| 21:22 Lifford | ⭐ Forte | 4 Ravenswood Cass | 1 Cavies Jet | 87% | 7 | 2º | 3º | ✅ acertou |
| 21:22 Lifford | ⭐ Forte | 6 Tralee Warrior | 3 Pharis Syd | 84% | 8 | fora top3 | fora top3 | — |
| 21:22 Lifford | Padrão | 5 Highview Flare | 1 Cavies Jet | 66% | 6 | 1º | 3º | ✅ acertou |
| 21:26 Hove | ⭐ Forte | 4 Epic Evie | 2 Dashing Millie | 94% | 9 | 1º | 3º | ✅ acertou |
| 21:26 Hove | ⭐ Forte | 3 Bowmers Skippy | 2 Dashing Millie | 83% | 9 | fora top3 | 3º | ❌ errou |
| 21:26 Hove | ⭐ Forte | 4 Epic Evie | 1 Croydon Pine | 78% | 9 | 1º | fora top3 | ✅ acertou |
| 21:26 Hove | ⭐ Forte | 4 Epic Evie | 3 Bowmers Skippy | 76% | 7 | 1º | fora top3 | ✅ acertou |
| 21:29 Sheffield | ⭐ Forte | 6 Swift Warmth | 5 Notsofastteddy | 90% | 8 | 1º | fora top3 | ✅ acertou |
| 21:30 Central Park | ⭐ Forte | 1 Westwood Bill | 3 Don Cici | 94% | 6 | fora top3 | 3º | ❌ errou |
| 21:30 Central Park | ⭐ Forte | 2 Distant Rover | 3 Don Cici | 86% | 6 | 1º | 3º | ✅ acertou |
| 21:30 Central Park | ⭐ Forte | 5 Zari Aki | 3 Don Cici | 85% | 9 | fora top3 | 3º | ❌ errou |
| 21:30 Central Park | Padrão | 1 Westwood Bill | 5 Zari Aki | 74% | 6 | fora top3 | fora top3 | — |
| 21:30 Shelbourne Park | ⭐ Forte | 6 Swords Robin | 2 Repeat Alarm | 96% | 8 | 1º | fora top3 | ✅ acertou |
| 21:30 Shelbourne Park | ⭐ Forte | 6 Swords Robin | 4 Goldmine Diamond | 94% | 8 | 1º | 2º | ✅ acertou |
| 21:30 Shelbourne Park | ⭐ Forte | 6 Swords Robin | 5 Hackney Dino | 90% | 8 | 1º | fora top3 | ✅ acertou |
| 21:30 Shelbourne Park | ⭐ Forte | 3 Priceless Robbie | 2 Repeat Alarm | 90% | 8 | fora top3 | fora top3 | — |
| 21:30 Shelbourne Park | ⭐ Forte | 1 Cash Buyer | 2 Repeat Alarm | 89% | 7 | 3º | fora top3 | ✅ acertou |
| 21:30 Shelbourne Park | Padrão | 3 Priceless Robbie | 5 Hackney Dino | 77% | 8 | fora top3 | fora top3 | — |
| 21:30 Shelbourne Park | Padrão | 1 Cash Buyer | 5 Hackney Dino | 75% | 7 | 3º | fora top3 | ✅ acertou |
| 21:30 Shelbourne Park | Padrão | 6 Swords Robin | 3 Priceless Robbie | 74% | 6 | 1º | fora top3 | ✅ acertou |
| 21:32 Yarmouth | ⭐ Forte | 3 Morning Delight | 2 Savana Bo Peep | 82% | 7 | fora top3 | fora top3 | — |
| 21:34 Monmore | ⭐ Forte | 2 Moanteen Hatton | 5 Speedy Teddy Mac | 96% | 9 | 2º | 3º | ✅ acertou |
| 21:34 Monmore | ⭐ Forte | 2 Moanteen Hatton | 4 Droopys Poker | 91% | 9 | 2º | fora top3 | ✅ acertou |
| 21:34 Monmore | ⭐ Forte | 1 Droopys Vicar | 5 Speedy Teddy Mac | 90% | 7 | 1º | 3º | ✅ acertou |
| 21:34 Monmore | ⭐ Forte | 3 Zenith Imminent | 5 Speedy Teddy Mac | 87% | 9 | fora top3 | 3º | ❌ errou |
| 21:34 Monmore | ⭐ Forte | 2 Moanteen Hatton | 3 Zenith Imminent | 79% | 9 | 2º | fora top3 | ✅ acertou |
| 21:34 Waterford | ⭐ Forte | 2 Lucky Mover | 4 Bogger Nifty | 97% | 8 | fora top3 | fora top3 | — |
| 21:34 Waterford | ⭐ Forte | 2 Lucky Mover | 6 Darocketman | 90% | 8 | fora top3 | 1º | ❌ errou |
| 21:34 Waterford | Padrão | 3 Marlhill Jenny | 4 Bogger Nifty | 95% | 7 | fora top3 | fora top3 | — |
| 21:34 Waterford | Padrão | 5 Zippy Kolbe | 4 Bogger Nifty | 94% | 8 | 3º | fora top3 | ✅ acertou |
| 21:34 Waterford | Padrão | 1 Up The Duffs | 4 Bogger Nifty | 89% | 7 | 2º | fora top3 | ✅ acertou |
| 21:35 Dundalk | ⭐ Forte | 4 Clona Comet | 3 Changethesubject | 88% | 9 | fora top3 | 2º | ❌ errou |
| 21:35 Dundalk | ⭐ Forte | 4 Clona Comet | 2 Generous Cashout | 81% | 8 | fora top3 | fora top3 | — |
| 21:35 Dundalk | ⭐ Forte | 1 De Bull | 3 Changethesubject | 80% | 9 | 1º | 2º | ✅ acertou |
| 21:35 Dundalk | Padrão | 1 De Bull | 2 Generous Cashout | 70% | 8 | 1º | fora top3 | ✅ acertou |
| 21:35 Dundalk | Padrão | 4 Clona Comet | 1 De Bull | 65% | 8 | fora top3 | 1º | ❌ errou |
| 21:37 Cork | ⭐ Forte | 6 Bundle Of Fivers | 3 Rosstemple Blan | 90% | 8 | fora top3 | fora top3 | — |
| 21:37 Cork | ⭐ Forte | 2 Highbury Days | 3 Rosstemple Blan | 89% | 6 | 2º | fora top3 | ✅ acertou |
| 21:37 Cork | Padrão | 2 Highbury Days | 1 Two Chimneys | 81% | 6 | 2º | fora top3 | ✅ acertou |
| 21:38 Dunstall Park | ⭐ Forte | 3 Crokers Bank | 5 Vixons Samba | 83% | 7 | 3º | fora top3 | ✅ acertou |
| 21:38 Dunstall Park | Padrão | 3 Crokers Bank | 1 Deecee Dusty | 72% | 7 | 3º | fora top3 | ✅ acertou |
| 21:42 Romford | ⭐ Forte | 2 Tuna No Crust | 1 Nylas Dancer | 83% | 9 | fora top3 | fora top3 | — |
| 21:46 Hove | Padrão | 3 Droopys Delux | 6 Montalto Ranger | 86% | 8 | 1º | fora top3 | ✅ acertou |
| 21:46 Sheffield | Padrão | 6 Golden Lion | 4 Finnery Wendy | 85% | 6 | 1º | 3º | ✅ acertou |
| 21:46 Sheffield | Padrão | 3 Cavies Orla | 4 Finnery Wendy | 83% | 8 | fora top3 | 3º | ❌ errou |
| 21:48 Shelbourne Park | Padrão | 6 Droopys Quickpic | 2 Hackney Randox | 69% | 6 | 2º | fora top3 | ✅ acertou |
| 21:48 Yarmouth | ⭐ Forte | 3 Lansycomerlin | 1 Seeyouatlake | 85% | 8 | fora top3 | 3º | ❌ errou |
| 21:48 Yarmouth | ⭐ Forte | 3 Lansycomerlin | 6 American Aray | 76% | 6 | fora top3 | 1º | ❌ errou |
| 21:48 Yarmouth | Padrão | 5 Harlequin Essex | 6 American Aray | 66% | 6 | fora top3 | 1º | ❌ errou |
| 21:50 Dundalk | Padrão | 6 Drumnafern Balor | 4 Da Puca | 74% | 7 | 1º | 3º | ✅ acertou |
| 21:50 Dundalk | Padrão | 6 Drumnafern Balor | 1 Denied Access | 67% | 6 | 1º | fora top3 | ✅ acertou |
| 21:50 Limerick | ⭐ Forte | 4 Coolemount Shine | 3 Leftthelightson | 97% | 9 | fora top3 | fora top3 | — |
| 21:50 Limerick | ⭐ Forte | 4 Coolemount Shine | 5 Alleen Grove | 86% | 8 | fora top3 | 3º | ❌ errou |
| 21:50 Monmore | Padrão | 3 Ballymac Dixie | 2 Cashin Nell | 73% | 8 | fora top3 | fora top3 | — |
| 21:52 Waterford | ⭐ Forte | 4 Lulubelle | 2 Slaneyside Lane | 93% | 9 | 1º | fora top3 | ✅ acertou |
| 21:52 Waterford | ⭐ Forte | 3 Gymstar Supremo | 1 Zanoosh | 75% | 6 | 2º | 3º | ✅ acertou |
| 21:52 Waterford | Padrão | 3 Gymstar Supremo | 2 Slaneyside Lane | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 21:54 Dunstall Park | ⭐ Forte | 3 Elemjay Lass | 6 Moyar Gossip | 91% | 7 | fora top3 | 2º | ❌ errou |
| 21:54 Dunstall Park | ⭐ Forte | 3 Elemjay Lass | 2 Unknown Harry | 80% | 6 | fora top3 | 1º | ❌ errou |
| 21:54 Dunstall Park | Padrão | 3 Elemjay Lass | 4 Wingates Elsa | 71% | 6 | fora top3 | fora top3 | — |
| 21:54 Dunstall Park | Padrão | 3 Elemjay Lass | 1 Al Be Chloe | 65% | 6 | fora top3 | 3º | ❌ errou |
| 21:55 Cork | Padrão | 1 Blastoff Heffo | 6 Valleymount Lia | 72% | 6 | 3º | fora top3 | ✅ acertou |
| 22:02 Romford | Padrão | 2 Tiermana Scott | 1 Stouke Henry | 73% | 6 | fora top3 | 2º | ❌ errou |
| 22:03 Sheffield | ⭐ Forte | 3 Finnery Cecil | 1 Autumn Anne | 80% | 7 | 1º | 3º | ✅ acertou |
| 22:05 Dundalk | Padrão | 1 Ravenswood Dalas | 3 Robbies Twirl | 74% | 8 | 1º | fora top3 | ✅ acertou |
| 22:05 Dundalk | Padrão | 1 Ravenswood Dalas | 5 Westland Jess | 72% | 6 | 1º | fora top3 | ✅ acertou |
| 22:05 Dundalk | Padrão | 4 Gallant Captain | 3 Robbies Twirl | 70% | 6 | 2º | fora top3 | ✅ acertou |
| 22:05 Dundalk | Padrão | 4 Gallant Captain | 5 Westland Jess | 68% | 6 | 2º | fora top3 | ✅ acertou |
| 22:05 Dundalk | Padrão | 1 Ravenswood Dalas | 2 Brayview Sophie | 67% | 6 | 1º | fora top3 | ✅ acertou |
| 22:06 Shelbourne Park | ⭐ Forte | 2 Berry On Faya | 5 Orlas Melody | 91% | 8 | 1º | 2º | ✅ acertou |
| 22:06 Shelbourne Park | Padrão | 2 Berry On Faya | 6 Gealltanas Grace | 73% | 7 | 1º | 3º | ✅ acertou |
| 22:09 Lifford | ⭐ Forte | 5 Forest Freya | 3 Flashing Chief | 91% | 8 | fora top3 | 2º | ❌ errou |
| 22:09 Lifford | ⭐ Forte | 1 Bronx Express | 2 Meenagh Mecca | 84% | 9 | 3º | fora top3 | ✅ acertou |
| 22:09 Lifford | ⭐ Forte | 5 Forest Freya | 6 Hey Connie | 77% | 8 | fora top3 | fora top3 | — |
| 22:09 Lifford | Padrão | 1 Bronx Express | 3 Flashing Chief | 92% | 8 | 3º | 2º | ❌ errou |
| 22:09 Lifford | Padrão | 1 Bronx Express | 4 Double Drop | 81% | 8 | 3º | 1º | ❌ errou |
| 22:10 Cork | ⭐ Forte | 2 Timmys Bucks | 5 Barnfield Jigger | 91% | 9 | fora top3 | 3º | ❌ errou |
| 22:10 Cork | Padrão | 3 Ballyhooly Bruno | 1 Millridge Cindy | 68% | 6 | fora top3 | 2º | ❌ errou |
| 22:10 Galway | ⭐ Forte | 6 Lissatouk Robbie | 3 Hollywell Jive | 94% | 8 | 3º | fora top3 | ✅ acertou |
| 22:10 Galway | Padrão | 6 Lissatouk Robbie | 2 Peteles Charm | 89% | 8 | 3º | fora top3 | ✅ acertou |
| 22:20 Romford | ⭐ Forte | 6 Droopys Peru | 1 Coolanga Diamond | 97% | 9 | fora top3 | fora top3 | — |
| 22:20 Romford | ⭐ Forte | 4 You Kidding Me | 1 Coolanga Diamond | 92% | 9 | 2º | fora top3 | ✅ acertou |
| 22:20 Romford | ⭐ Forte | 6 Droopys Peru | 3 Swabys Romily | 88% | 6 | fora top3 | 3º | ❌ errou |
| 22:20 Romford | ⭐ Forte | 6 Droopys Peru | 5 Tommys Amber | 86% | 9 | fora top3 | 1º | ❌ errou |
| 22:20 Romford | ⭐ Forte | 5 Tommys Amber | 1 Coolanga Diamond | 84% | 8 | 1º | fora top3 | ✅ acertou |
| 22:20 Romford | Padrão | 6 Droopys Peru | 4 You Kidding Me | 73% | 7 | fora top3 | 2º | ❌ errou |
| 22:20 Romford | Padrão | 4 You Kidding Me | 3 Swabys Romily | 73% | 6 | 2º | 3º | ✅ acertou |
| 10:11 Valley | ⭐ Forte | 6 Affleck Airborne | 2 Knockroe Ace | 90% | 9 | 3º | fora top3 | ✅ acertou |
| 10:11 Valley | ⭐ Forte | 1 Spice Bag | 2 Knockroe Ace | 88% | 9 | fora top3 | fora top3 | — |
| 10:11 Valley | Padrão | 3 Slid John | 2 Knockroe Ace | 82% | 8 | 2º | fora top3 | ✅ acertou |
| 10:26 Valley | Padrão | 1 Wings Of War | 3 Shelone Nifty | 72% | 6 | 2º | fora top3 | ✅ acertou |
| 10:32 Doncaster | ⭐ Forte | 1 Cockneys Gals | 3 Ferryforth Axel | 82% | 6 | 1º | fora top3 | ✅ acertou |
| 10:32 Doncaster | Padrão | 1 Cockneys Gals | 2 Have You Heard | 72% | 7 | 1º | 3º | ✅ acertou |
| 10:41 Valley | ⭐ Forte | 3 Trionas Tangle | 2 Burgess Julie | 92% | 9 | 2º | fora top3 | ✅ acertou |
| 10:41 Valley | Padrão | 3 Trionas Tangle | 5 Gavins Cake | 73% | 6 | 2º | fora top3 | ✅ acertou |
| 10:48 Doncaster | ⭐ Forte | 5 Redbrick Beckham | 4 Rebel Vienna | 77% | 7 | 1º | 2º | ✅ acertou |
| 10:48 Doncaster | Padrão | 5 Redbrick Beckham | 1 Duggies Flyboy | 74% | 6 | 1º | 3º | ✅ acertou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 1 Grovenor Anna | 93% | 9 | fora top3 | 2º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 3 Baggios Raha | 92% | 8 | fora top3 | 3º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 2 Baggios Wildcat | 82% | 7 | fora top3 | 1º | ❌ errou |
| 10:57 Valley | Padrão | 2 Baggios Wildcat | 3 Baggios Raha | 73% | 6 | 1º | 3º | ✅ acertou |
| 11:01 Yarmouth | ⭐ Forte | 5 Brendas Bluebell | 6 Kilara Rodrigo | 91% | 9 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 5 Brendas Bluebell | 3 Somersham Lexie | 84% | 7 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 2 Chelms Charmer | 3 Somersham Lexie | 79% | 6 | 1º | fora top3 | ✅ acertou |
| 11:04 Doncaster | Padrão | 1 Razldazl Ella | 5 Tiktok Express | 61% | 6 | 2º | fora top3 | ✅ acertou |
| 11:09 Sunderland | Padrão | 1 Zesty Blueberry | 2 Rockstar Ronnie | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Miss Mini Lulu | 4 Hollyhill Blake | 60% | 6 | 3º | 2º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 6 Somersham Sox | 67% | 6 | fora top3 | 3º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 1 Murrow Khatani | 66% | 6 | fora top3 | 2º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 4 Rosie Be Quick | 63% | 6 | fora top3 | fora top3 | — |
| 11:34 Yarmouth | Padrão | 5 Digby Girl | 1 Murrow Khatani | 63% | 6 | 1º | 2º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 5 Digby Girl | 4 Rosie Be Quick | 61% | 6 | 1º | fora top3 | ✅ acertou |
| 11:45 Valley | Padrão | 4 First Sight | 5 Mynydd Frank | 72% | 6 | fora top3 | fora top3 | — |
| 11:45 Valley | Padrão | 6 Tri Bella | 1 Baggios Bliss | 64% | 6 | fora top3 | 2º | ❌ errou |
| 11:52 Yarmouth | Padrão | 4 Tigermilk | 2 Sidestrand Trixi | 66% | 6 | fora top3 | fora top3 | — |
| 11:52 Yarmouth | Padrão | 4 Tigermilk | 3 Thymelea Swift | 59% | 6 | fora top3 | 3º | ❌ errou |
| 12:04 Valley | Padrão | 5 Crokers Cian | 2 Odds And Nods | 61% | 6 | fora top3 | 1º | ❌ errou |
| 12:09 Yarmouth | Padrão | 5 Headford Rose | 3 Derrygrath Laura | 59% | 6 | 3º | fora top3 | ✅ acertou |
| 12:09 Yarmouth | Padrão | 4 Slight Delay | 3 Derrygrath Laura | 58% | 6 | 2º | fora top3 | ✅ acertou |
| 12:12 Doncaster | Padrão | 5 Gotacrushonyou | 6 Foxwood Carter | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 12:29 Doncaster | Padrão | 2 Tommys Flavour | 1 Ruffian Floss | 64% | 6 | fora top3 | 2º | ❌ errou |
| 12:29 Doncaster | Padrão | 2 Tommys Flavour | 3 Farney Sums | 59% | 6 | fora top3 | 3º | ❌ errou |
| 12:38 Valley | Padrão | 5 Face The Storm | 4 Epic Evelyn | 76% | 6 | 1º | 3º | ✅ acertou |
| 12:38 Valley | Padrão | 5 Face The Storm | 3 Determined Orla | 75% | 6 | 1º | 2º | ✅ acertou |
| 12:38 Valley | Padrão | 5 Face The Storm | 2 Ohtherejet | 73% | 6 | 1º | fora top3 | ✅ acertou |
| 12:38 Valley | Padrão | 6 Vanessas Tiger | 4 Epic Evelyn | 65% | 6 | fora top3 | 3º | ❌ errou |
| 12:38 Valley | Padrão | 6 Vanessas Tiger | 3 Determined Orla | 64% | 6 | fora top3 | 2º | ❌ errou |
| 12:38 Valley | Padrão | 5 Face The Storm | 6 Vanessas Tiger | 63% | 6 | 1º | fora top3 | ✅ acertou |
| 13:03 Doncaster | Padrão | 6 Footfield Nala | 1 Hasty Sam | 68% | 6 | 3º | 1º | ❌ errou |
| 13:08 Sunderland | Padrão | 3 Bawn Whisper | 2 Seefin Bobby | 65% | 6 | fora top3 | 3º | ❌ errou |
| 13:08 Sunderland | Padrão | 4 Farnahoe Pearl | 2 Seefin Bobby | 64% | 6 | 1º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 1 Balmoral Lucy | 2 Seefin Bobby | 63% | 6 | 2º | 3º | ✅ acertou |
| 13:12 Valley | Padrão | 2 Lucky Luciano | 1 Winaway Sweetie | 72% | 6 | 3º | fora top3 | ✅ acertou |
| 13:12 Valley | Padrão | 4 Thirty Seconds | 1 Winaway Sweetie | 68% | 6 | fora top3 | fora top3 | — |
| 13:12 Valley | Padrão | 2 Lucky Luciano | 6 Hawkfield Tweeny | 63% | 6 | 3º | 1º | ❌ errou |
| 13:17 Yarmouth | Padrão | 5 Head And Tales | 3 Somersham Faith | 78% | 6 | 1º | 3º | ✅ acertou |
| 13:17 Yarmouth | Padrão | 1 Slaneyside News | 3 Somersham Faith | 72% | 6 | fora top3 | 3º | ❌ errou |
| 13:19 Doncaster | Padrão | 5 Easy Guy | 2 Times Are Bad | 67% | 6 | fora top3 | 1º | ❌ errou |
| 13:33 Yarmouth | Padrão | 6 Silver Thread | 5 Danielles Lass | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 13:33 Yarmouth | Padrão | 2 Danielles Pride | 5 Danielles Lass | 66% | 6 | 2º | fora top3 | ✅ acertou |
| 13:47 Valley | Padrão | 3 Glynnscross Buzz | 5 Swift Backround | 70% | 6 | fora top3 | 3º | ❌ errou |
| 14:07 Yarmouth | Padrão | 4 Murrow Tambora | 2 Trip No Bother | 79% | 6 | 3º | fora top3 | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Murrow Tambora | 3 Oh Vienna | 66% | 6 | 3º | 2º | ❌ errou |
| 14:36 Towcester | Padrão | 3 Dunbolg Formula | 2 Droopys Erlybird | 65% | 6 | 3º | 1º | ❌ errou |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 3 Phoenix Twinkle | 70% | 6 | fora top3 | fora top3 | — |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 1 Romeo Shadow | 69% | 6 | fora top3 | 3º | ❌ errou |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 5 Chaise Lorraine | 68% | 6 | fora top3 | fora top3 | — |
| 15:01 Hove | Padrão | 5 Lupi Lopez | 6 Mr Dreamaker | 66% | 6 | fora top3 | 2º | ❌ errou |
| 15:03 Lifford | Padrão | 4 Leannes Time | 6 Walk My Way | 64% | 6 | 3º | fora top3 | ✅ acertou |
| 15:07 Sheffield | Padrão | 3 Betgoodwin Tutts | 6 Droopys Cardi | 73% | 6 | 1º | 2º | ✅ acertou |
| 15:32 Towcester | Padrão | 3 Maree Shola | 1 Velvet Isabelle | 67% | 6 | fora top3 | 3º | ❌ errou |
| 15:41 Lifford | Padrão | 5 False Rumour | 1 Cullmac Treasa | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 15:44 Sheffield | Padrão | 3 Trewmunt Slippy | 6 Hawk So Black | 73% | 6 | 2º | 3º | ✅ acertou |
| 15:44 Sheffield | Padrão | 5 Gallant Taylor | 6 Hawk So Black | 64% | 6 | fora top3 | 3º | ❌ errou |
| 15:51 Towcester | Padrão | 4 Toomevara Sheera | 3 Fabulous Camilla | 73% | 6 | 1º | 3º | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 1 Nicky Swithin | 75% | 6 | 1º | fora top3 | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 5 Ballymac Kandoo | 73% | 6 | 1º | 2º | ✅ acertou |
| 16:03 Sheffield | Padrão | 3 Fortanach John | 1 Nicky Swithin | 69% | 6 | fora top3 | fora top3 | — |
| 16:03 Sheffield | Padrão | 6 Holding Blaze | 1 Nicky Swithin | 67% | 6 | fora top3 | fora top3 | — |
| 16:03 Sheffield | Padrão | 3 Fortanach John | 5 Ballymac Kandoo | 67% | 6 | fora top3 | 2º | ❌ errou |
| 16:03 Sheffield | Padrão | 6 Holding Blaze | 5 Ballymac Kandoo | 64% | 6 | fora top3 | 2º | ❌ errou |
| 16:03 Sheffield | Padrão | 4 Grouchos Cossie | 1 Nicky Swithin | 60% | 6 | 3º | fora top3 | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 6 Holding Blaze | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 16:18 Lifford | Padrão | 6 Finnside Diamond | 5 Roanna Rex | 65% | 6 | fora top3 | fora top3 | — |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 4 Keefill Walker | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 3 Anglesey Milo | 4 Keefill Walker | 66% | 6 | fora top3 | fora top3 | — |
| 16:22 Sheffield | Padrão | 1 Romeo Sicario | 4 Keefill Walker | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 6 Untold Dinero | 64% | 6 | 3º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 3 Anglesey Milo | 59% | 6 | 3º | fora top3 | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Glencoe Queen | 1 Ballycowen Lil | 64% | 6 | fora top3 | 2º | ❌ errou |
| 16:37 Lifford | Padrão | 1 Do It Sal | 4 Hi Sonny | 70% | 6 | 2º | fora top3 | ✅ acertou |
| 16:37 Lifford | Padrão | 2 Kiskeam Alice | 4 Hi Sonny | 70% | 6 | 3º | fora top3 | ✅ acertou |
| 16:37 Lifford | Padrão | 3 Monroe Max | 4 Hi Sonny | 66% | 6 | fora top3 | fora top3 | — |
| 16:41 Sheffield | Padrão | 3 Romeo Arran | 1 Romeo Astron | 69% | 6 | 3º | fora top3 | ✅ acertou |
| 16:41 Sheffield | Padrão | 5 Signet Nayla | 1 Romeo Astron | 65% | 6 | 2º | fora top3 | ✅ acertou |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 2 King Nilsson | 73% | 6 | fora top3 | 1º | ❌ errou |
| 16:59 Sheffield | Padrão | 6 Romeo Tomcat | 2 King Nilsson | 67% | 6 | 2º | 1º | ❌ errou |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 5 Bonville Cody | 65% | 6 | fora top3 | fora top3 | — |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 1 Coppice Dakota | 63% | 6 | fora top3 | fora top3 | — |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 4 Romeo Liberty | 60% | 6 | fora top3 | 3º | ❌ errou |
| 16:59 Sheffield | Padrão | 6 Romeo Tomcat | 5 Bonville Cody | 59% | 6 | 2º | fora top3 | ✅ acertou |
| 17:06 Towcester | Padrão | 6 Garnacho Girl | 1 Railwayclubbingo | 78% | 6 | 2º | fora top3 | ✅ acertou |
| 17:06 Towcester | Padrão | 3 Doohoma Sam | 1 Railwayclubbingo | 69% | 6 | fora top3 | fora top3 | — |
| 17:06 Towcester | Padrão | 6 Garnacho Girl | 5 Coolmeen Chloe | 68% | 6 | 2º | fora top3 | ✅ acertou |
| 17:12 Hove | Padrão | 3 Gingers Paddy | 4 Kilkenny Kyteler | 73% | 6 | 1º | fora top3 | ✅ acertou |
| 17:12 Hove | Padrão | 1 Yankee Molly | 4 Kilkenny Kyteler | 70% | 6 | fora top3 | fora top3 | — |
| 17:14 Lifford | Padrão | 6 Shes A Showgirl | 4 Fridays Arminta | 65% | 6 | 2º | fora top3 | ✅ acertou |
| 17:15 Limerick | Padrão | 2 Whats Up Lads | 4 Tally Ho Brook | 68% | 6 | 3º | fora top3 | ✅ acertou |
| 17:18 Sheffield | Padrão | 3 Eagles Respect | 4 Aero Noduff | 63% | 6 | 2º | fora top3 | ✅ acertou |
| 17:18 Sheffield | Padrão | 3 Eagles Respect | 1 Aero Boris | 59% | 6 | 2º | 3º | ✅ acertou |
| 17:37 Sheffield | Padrão | 1 Countess Penny | 6 Romeo Hanyu | 69% | 6 | 3º | fora top3 | ✅ acertou |
| 17:37 Sheffield | Padrão | 1 Countess Penny | 3 Keefill Mo | 68% | 6 | 3º | fora top3 | ✅ acertou |
| 17:56 Sheffield | Padrão | 5 Keefill Teak | 2 Aero Euphoria | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 17:56 Sheffield | Padrão | 5 Keefill Teak | 6 Romeo Dutch | 69% | 6 | 2º | 1º | ❌ errou |
| 17:56 Sheffield | Padrão | 5 Keefill Teak | 1 Zappa | 63% | 6 | 2º | fora top3 | ✅ acertou |
| 18:02 Towcester | Padrão | 3 Unlikely Sadie | 4 Fabulous Allana | 67% | 6 | fora top3 | fora top3 | — |
| 18:08 Kinsley | Padrão | 2 Disengage | 4 Gizmo Panther | 78% | 6 | 2º | 1º | ❌ errou |
| 18:08 Kinsley | Padrão | 3 Burgess Bingo | 4 Gizmo Panther | 76% | 6 | 3º | 1º | ❌ errou |
| 18:08 Kinsley | Padrão | 5 De Girl Annie | 4 Gizmo Panther | 72% | 6 | fora top3 | 1º | ❌ errou |
| 18:11 Clonmel | Padrão | 4 Slaneyside Actor | 6 Okay I Dunno | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 18:15 Limerick | Padrão | 2 Bouncing Duchess | 1 Mongys Hilda | 76% | 6 | 1º | fora top3 | ✅ acertou |
| 18:15 Limerick | Padrão | 2 Bouncing Duchess | 3 Asiam Awesome | 64% | 6 | 1º | fora top3 | ✅ acertou |
| 18:15 Limerick | Padrão | 2 Bouncing Duchess | 4 Roscomroe Ruban | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 18:45 Limerick | Padrão | 6 Clashroe Ted | 3 Ballyelan Ruby | 75% | 6 | 1º | fora top3 | ✅ acertou |
| 18:45 Limerick | Padrão | 6 Clashroe Ted | 4 Gortkelly Ely | 67% | 6 | 1º | fora top3 | ✅ acertou |
| 18:45 Limerick | Padrão | 5 Highview Ben | 2 Get Bye | 62% | 6 | 3º | fora top3 | ✅ acertou |
| 19:24 Clonmel | Padrão | 4 Marlfield Kiki | 1 Fagans Bianco | 66% | 6 | 3º | 2º | ❌ errou |
| 19:33 Kinsley | Padrão | 2 Zebedee Vienna | 5 Mid Tipp Scar | 72% | 6 | 2º | fora top3 | ✅ acertou |
| 19:33 Kinsley | Padrão | 2 Zebedee Vienna | 4 Meenagh Medina | 70% | 6 | 2º | fora top3 | ✅ acertou |
| 19:42 Clonmel | Padrão | 2 Chamberlain Ruby | 5 Ballybacon Hero | 75% | 6 | 1º | fora top3 | ✅ acertou |
| 19:42 Clonmel | Padrão | 1 Cuteen Harry | 5 Ballybacon Hero | 73% | 6 | fora top3 | fora top3 | — |
| 19:42 Clonmel | Padrão | 3 Please Kitty | 5 Ballybacon Hero | 67% | 6 | 2º | fora top3 | ✅ acertou |
| 19:42 Clonmel | Padrão | 6 Phantom Cerberus | 5 Ballybacon Hero | 65% | 6 | 3º | fora top3 | ✅ acertou |
| 19:42 Clonmel | Padrão | 2 Chamberlain Ruby | 4 Foxrock Cooper | 64% | 6 | 1º | fora top3 | ✅ acertou |
| 19:58 Clonmel | Padrão | 3 Slaneyside Cyril | 4 Clondoty Joe | 72% | 6 | 2º | fora top3 | ✅ acertou |
| 19:58 Clonmel | Padrão | 1 Vivaro Warrior | 6 Barnfield Molly | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 19:58 Clonmel | Padrão | 1 Vivaro Warrior | 4 Clondoty Joe | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 20:16 Clonmel | Padrão | 6 Highview Magical | 5 Chamberlain Skye | 77% | 6 | fora top3 | 2º | ❌ errou |
| 20:16 Clonmel | Padrão | 6 Highview Magical | 1 Marlfield Stach | 73% | 6 | fora top3 | fora top3 | — |
| 20:16 Clonmel | Padrão | 2 Rathdown Lucy | 5 Chamberlain Skye | 71% | 6 | 1º | 2º | ✅ acertou |
| 20:16 Clonmel | Padrão | 6 Highview Magical | 3 Maughera Honey | 69% | 6 | fora top3 | fora top3 | — |
| 20:16 Clonmel | Padrão | 6 Highview Magical | 4 Cuteen View | 68% | 6 | fora top3 | 3º | ❌ errou |
| 20:24 Kinsley | Padrão | 5 Accumulate | 4 Cactus Closedown | 77% | 6 | 3º | fora top3 | ✅ acertou |
| 20:24 Kinsley | Padrão | 5 Accumulate | 2 Treanmanagh Ruby | 64% | 6 | 3º | 1º | ❌ errou |
| 20:52 Clonmel | Padrão | 6 Mustang Havoc | 2 Foxrock Donna | 73% | 6 | 3º | 1º | ❌ errou |
| 21:09 Clonmel | Padrão | 6 Minor Bale | 1 Chamberlain Lily | 80% | 6 | 2º | fora top3 | ✅ acertou |
| 21:09 Clonmel | Padrão | 6 Minor Bale | 3 Pepe Nero | 73% | 6 | 2º | 1º | ❌ errou |
| 21:09 Clonmel | Padrão | 6 Minor Bale | 2 Tournareekcuckoo | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 21:26 Clonmel | Padrão | 3 Breakaway Snooks | 2 Please Glas | 72% | 6 | fora top3 | fora top3 | — |
| 10:32 Harlow | Padrão | 2 Soldeu | 6 Westfield Aida | 72% | 6 | fora top3 | 3º | ❌ errou |
| 10:32 Harlow | Padrão | 1 Salems Gladiator | 6 Westfield Aida | 69% | 6 | 2º | 3º | ✅ acertou |
| 10:32 Harlow | Padrão | 3 Campside Nelly | 6 Westfield Aida | 68% | 6 | fora top3 | 3º | ❌ errou |
| 10:48 Harlow | Padrão | 4 Flyers Lily | 6 Ferndale Kit | 72% | 6 | fora top3 | 1º | ❌ errou |
| 11:09 Romford | Padrão | 1 Burgess Sharon | 3 Bedrock Bobby | 71% | 6 | 3º | fora top3 | ✅ acertou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 2 Whitty Mac | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 5 Jovial Jason | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 11:18 Dunstall Park | Padrão | 3 Bannan Dubhg | 1 Roanna Dizzy | 75% | 6 | 3º | 1º | ❌ errou |
| 11:45 Youghal | Padrão | 6 Shlowdown Ranger | 2 Deelish Chick | 80% | 6 | fora top3 | fora top3 | — |
| 11:45 Youghal | Padrão | 4 Witches Pip | 2 Deelish Chick | 75% | 6 | fora top3 | fora top3 | — |
| 11:45 Youghal | Padrão | 1 Lyreen Tommo | 2 Deelish Chick | 73% | 6 | 2º | fora top3 | ✅ acertou |
| 12:18 Romford | Padrão | 4 Four Under Par | 2 Young Dance | 71% | 6 | 1º | 3º | ✅ acertou |
| 12:18 Romford | Padrão | 6 Fastlane Betty | 2 Young Dance | 68% | 6 | fora top3 | 3º | ❌ errou |
| 12:29 Harlow | Padrão | 3 Velvet Carla | 5 Edermine Magic | 65% | 6 | 1º | fora top3 | ✅ acertou |
| 12:34 Romford | Padrão | 5 Bubbly Everest | 2 Seomra Finn | 75% | 6 | 1º | fora top3 | ✅ acertou |
| 12:42 Dunstall Park | Padrão | 3 Kilwest Ruby | 6 Cross Keys Gift | 72% | 6 | fora top3 | fora top3 | — |
| 12:46 Harlow | Padrão | 3 Gothic Lucretia | 6 Hey Hurricane | 67% | 6 | fora top3 | fora top3 | — |
| 12:46 Harlow | Padrão | 1 Rathbally Anna | 6 Hey Hurricane | 67% | 6 | 3º | fora top3 | ✅ acertou |
| 12:51 Romford | Padrão | 1 Sparkling Katie | 2 Noreason Amelia | 67% | 6 | 1º | 3º | ✅ acertou |
| 13:12 Youghal | Padrão | 3 Wagga Carr On | 2 Trixs Delight | 72% | 6 | fora top3 | fora top3 | — |
| 13:12 Youghal | Padrão | 1 Witches Adam | 6 Slaneyside Jen | 69% | 6 | 3º | 2º | ❌ errou |
| 13:12 Youghal | Padrão | 3 Wagga Carr On | 6 Slaneyside Jen | 66% | 6 | fora top3 | 2º | ❌ errou |
| 13:42 Romford | Padrão | 1 Olwinn Seen It | 3 Gurtnacrehy Halo | 69% | 6 | fora top3 | fora top3 | — |
| 14:29 Sunderland | Padrão | 2 Neon Whisper | 4 Kelseys Velma | 70% | 6 | 3º | fora top3 | ✅ acertou |
| 14:29 Sunderland | Padrão | 2 Neon Whisper | 1 Laurens Ladygaga | 66% | 6 | 3º | 1º | ❌ errou |
| 14:44 Doncaster | Padrão | 1 Cricket Bank | 6 Devilsbit Rose | 74% | 6 | 1º | 3º | ✅ acertou |
| 14:44 Doncaster | Padrão | 1 Cricket Bank | 4 Allaghaun Honey | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 14:44 Doncaster | Padrão | 1 Cricket Bank | 2 Comer Penny | 60% | 6 | 1º | 2º | ✅ acertou |
| 14:48 Sunderland | Padrão | 6 Hot Sully | 4 Solsbury Hill | 71% | 6 | 3º | fora top3 | ✅ acertou |
| 15:22 Doncaster | Padrão | 1 Grouchos Ivy | 5 Hollyhill Jimmy | 69% | 6 | 2º | fora top3 | ✅ acertou |
| 15:22 Doncaster | Padrão | 2 Hawkfield Kopek | 5 Hollyhill Jimmy | 59% | 6 | 1º | fora top3 | ✅ acertou |
| 15:32 Central Park | Padrão | 1 Turbulent Teddy | 5 Lemon Maxine | 67% | 6 | 2º | fora top3 | ✅ acertou |
| 15:38 Monmore | Padrão | 5 Hawkfield Noah | 6 Swift Iceland | 65% | 6 | 3º | fora top3 | ✅ acertou |
| 15:51 Central Park | Padrão | 1 Aphantasia | 3 Scilly Willow | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 15:51 Central Park | Padrão | 1 Aphantasia | 5 Lilywhite Sparks | 65% | 6 | 1º | 2º | ✅ acertou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 6 Perfecto Dupont | 75% | 6 | 2º | fora top3 | ✅ acertou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 4 Club Dream | 64% | 6 | 2º | 1º | ❌ errou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 1 Alno Dee | 62% | 6 | 2º | fora top3 | ✅ acertou |
| 16:03 Sunderland | Padrão | 5 Neon Rebel | 2 Swift Neutral | 64% | 6 | fora top3 | 3º | ❌ errou |
| 16:18 Doncaster | Padrão | 1 Hollyhill Sandy | 6 China Des | 68% | 6 | 3º | fora top3 | ✅ acertou |
| 16:47 Central Park | Padrão | 5 Batter Away | 2 Deelish Nice | 66% | 6 | fora top3 | 2º | ❌ errou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 3 Hollyoak Lisa | 74% | 6 | 1º | 3º | ✅ acertou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 2 Robinsons Clan | 73% | 6 | 1º | 2º | ✅ acertou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 1 Socrates Smiled | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 17:46 Doncaster | Padrão | 6 Easy Chloe | 2 Colrose Queen | 69% | 6 | fora top3 | fora top3 | — |
| 17:59 Doncaster | Padrão | 5 Easy Amber | 2 Skirk Bolger | 71% | 6 | fora top3 | fora top3 | — |
| 17:59 Doncaster | Padrão | 3 Grouchos Poppy | 2 Skirk Bolger | 65% | 6 | 1º | fora top3 | ✅ acertou |
| 18:02 Central Park | Padrão | 5 Glenrock Prince | 6 Hollyhill Violet | 72% | 6 | 1º | fora top3 | ✅ acertou |
| 18:02 Central Park | Padrão | 4 Peakys Doll | 6 Hollyhill Violet | 62% | 6 | fora top3 | fora top3 | — |
| 18:11 Harlow | Padrão | 2 Glenadda Lily | 3 Plenty Of Trend | 61% | 6 | 3º | 2º | ❌ errou |
| 18:29 Harlow | Padrão | 3 Cree Lullaby | 6 Kims Diamond | 70% | 6 | 1º | fora top3 | ✅ acertou |
| 18:29 Harlow | Padrão | 3 Cree Lullaby | 5 Yo Hunter | 65% | 6 | 1º | fora top3 | ✅ acertou |
| 19:11 Nottingham | Padrão | 5 Bombay Nutty | 2 Point Break | 74% | 6 | 1º | fora top3 | ✅ acertou |
| 19:11 Nottingham | Padrão | 5 Bombay Nutty | 4 Bull Run Bird | 72% | 6 | 1º | fora top3 | ✅ acertou |
| 19:11 Nottingham | Padrão | 5 Bombay Nutty | 3 Alwaysoptimistic | 69% | 6 | 1º | fora top3 | ✅ acertou |
| 19:27 Nottingham | Padrão | 3 Biblical | 4 Droopys Package | 78% | 6 | fora top3 | fora top3 | — |
| 19:27 Nottingham | Padrão | 3 Biblical | 6 Salacres Nando | 76% | 6 | fora top3 | 2º | ❌ errou |
| 19:27 Nottingham | Padrão | 3 Biblical | 2 Blastoff Tony | 75% | 6 | fora top3 | 3º | ❌ errou |
| 19:27 Nottingham | Padrão | 3 Biblical | 1 Beaming Rogaire | 73% | 6 | fora top3 | fora top3 | — |
| 19:56 Yarmouth | Padrão | 6 Decoy Luca | 3 Essex Gunner | 78% | 6 | 3º | fora top3 | ✅ acertou |
| 20:01 Nottingham | Padrão | 1 Shadow Storm | 3 Innfield Bucko | 80% | 6 | 1º | fora top3 | ✅ acertou |
| 20:01 Nottingham | Padrão | 6 Turnthemagicon | 3 Innfield Bucko | 72% | 6 | 3º | fora top3 | ✅ acertou |
| 20:01 Nottingham | Padrão | 1 Shadow Storm | 5 Little Pretender | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 20:01 Nottingham | Padrão | 6 Turnthemagicon | 5 Little Pretender | 60% | 6 | 3º | fora top3 | ✅ acertou |
| 20:19 Nottingham | Padrão | 2 The Other Tank | 6 Gwyn Fleet | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 20:19 Nottingham | Padrão | 3 Shelt Hill Rosie | 6 Gwyn Fleet | 67% | 6 | 3º | fora top3 | ✅ acertou |
| 20:19 Nottingham | Padrão | 4 Ballymac Gian | 6 Gwyn Fleet | 67% | 6 | 2º | fora top3 | ✅ acertou |
| 20:36 Nottingham | Padrão | 2 Magic Bus | 5 Charming Charlie | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 20:36 Nottingham | Padrão | 2 Magic Bus | 6 Shalefield Cunha | 66% | 6 | 1º | 3º | ✅ acertou |
| 20:41 Towcester | Padrão | 6 Run Kirstie Run | 3 Fabulous Cyndee | 77% | 6 | fora top3 | fora top3 | — |
| 20:41 Towcester | Padrão | 4 Mustang Miamar | 3 Fabulous Cyndee | 72% | 6 | 3º | fora top3 | ✅ acertou |
| 20:41 Towcester | Padrão | 2 Swift Undergo | 3 Fabulous Cyndee | 69% | 6 | 2º | fora top3 | ✅ acertou |
| 20:54 Nottingham | Padrão | 6 Ballinakill Liam | 5 Gwyn Luka | 64% | 6 | 2º | fora top3 | ✅ acertou |
| 11:01 Sheffield | Padrão | 5 Timeless Truth | 6 Supa Mizzy | 63% | 8 | 3º | 6º | ✅ acertou |
| 11:09 Newcastle | Padrão | 6 Canny Smokey | 2 Iraolas The Boss | 72% | 7 | 6º | 4º | ❌ errou |
| 11:13 Tralee | Padrão | 4 Steeple Rd Rhys | 6 Stubborn Love | 72% | 8 | 3º | 5º | ✅ acertou |
| 11:13 Tralee | Padrão | 4 Steeple Rd Rhys | 5 Toremore Fortune | 62% | 7 | 3º | 4º | ✅ acertou |
| 11:18 Sheffield | Padrão | 4 Lightfoot Angel | 3 Giddyup Fly | 87% | 8 | 6º | 5º | ❌ errou |
| 11:18 Sheffield | Padrão | 4 Lightfoot Angel | 6 Catunda Sniper | 84% | 8 | 6º | 3º | ❌ errou |
| 11:18 Sheffield | Padrão | 4 Lightfoot Angel | 2 Keady Dinger | 81% | 7 | 6º | 1º | ❌ errou |
| 11:18 Sheffield | Padrão | 1 Keady Sapphire | 3 Giddyup Fly | 78% | 7 | 4º | 5º | ✅ acertou |
| 11:18 Sheffield | Padrão | 1 Keady Sapphire | 6 Catunda Sniper | 75% | 7 | 4º | 3º | ❌ errou |
| 11:29 Tralee | Padrão | 5 Caoimhes Choice | 4 Lone Bolger | 71% | 8 | 1º | 6º | ✅ acertou |
| 11:29 Tralee | Padrão | 5 Caoimhes Choice | 1 Shronedraugh Kid | 70% | 8 | 1º | 5º | ✅ acertou |
| 11:43 Newcastle | Padrão | 1 Solway Ocean | 6 Moyvane Emotions | 58% | 8 | 3º | 4º | ✅ acertou |
| 12:04 Tralee | Padrão | 5 Conaicview Lexi | 1 Tokenfire Glory | 72% | 8 | 3º | 4º | ✅ acertou |
| 12:04 Tralee | Padrão | 5 Conaicview Lexi | 2 Mexican Blake | 72% | 9 | 3º | 5º | ✅ acertou |
| 12:09 Sheffield | Padrão | 4 Dingle Bottom | 6 Birdwell Belle | 64% | 8 | 4º | 6º | ✅ acertou |
| 12:18 Newcastle | Padrão | 5 Romeo Justice | 2 Solway Maggie | 79% | 9 | 4º | 2º | ❌ errou |
| 12:18 Newcastle | Padrão | 5 Romeo Justice | 3 Canny Smiler | 77% | 8 | 4º | 5º | ✅ acertou |
| 12:18 Newcastle | Padrão | 6 Joannes Hope | 2 Solway Maggie | 75% | 9 | 3º | 2º | ❌ errou |
| 12:18 Newcastle | Padrão | 6 Joannes Hope | 3 Canny Smiler | 73% | 8 | 3º | 5º | ✅ acertou |
| 12:18 Newcastle | Padrão | 5 Romeo Justice | 1 Euros Will Do | 71% | 8 | 4º | 6º | ✅ acertou |
| 12:21 Tralee | Padrão | 3 Shronedraugh Ten | 2 Confident Kim | 75% | 8 | 2º | 6º | ✅ acertou |
| 12:21 Tralee | Padrão | 6 Daleroad Decade | 4 Sporting Citizen | 70% | 8 | 1º | 3º | ✅ acertou |
| 12:21 Tralee | Padrão | 1 Tokenfire Frost | 2 Confident Kim | 68% | 9 | 5º | 6º | ✅ acertou |
| 12:21 Tralee | Padrão | 3 Shronedraugh Ten | 4 Sporting Citizen | 57% | 8 | 2º | 3º | ✅ acertou |
| 12:38 Tralee | Padrão | 6 Daleroad Poppy | 2 Lassinagh Dream | 59% | 8 | 2º | 6º | ✅ acertou |
| 12:38 Tralee | Padrão | 5 Renasup Ciara | 4 Letterbox Shelia | 56% | 8 | 4º | 3º | ❌ errou |
| 12:51 Newcastle | Padrão | 5 Drombeg Nova | 4 Amazing Rex | 56% | 9 | 5º | 6º | ✅ acertou |
| 13:08 Newcastle | Padrão | 6 Swift Enjoy | 1 In The Bunker | 65% | 8 | 1º | 5º | ✅ acertou |
| 13:08 Newcastle | Padrão | 6 Swift Enjoy | 5 Southwind Joy | 57% | 8 | 1º | 2º | ✅ acertou |
| 13:17 Sheffield | Padrão | 6 Mid Tipp Sarah | 5 Rathronan Ida | 70% | 8 | 6º | 5º | ❌ errou |
| 13:29 Tralee | Padrão | 6 Killduff Jacko | 2 Ballinabola Tom | 81% | 8 | 1º | 3º | ✅ acertou |
| 13:29 Tralee | Padrão | 6 Killduff Jacko | 1 Emilys Rosie | 78% | 7 | 1º | 4º | ✅ acertou |
| 13:29 Tralee | Padrão | 5 Ballygibba Glory | 2 Ballinabola Tom | 74% | 8 | 2º | 3º | ✅ acertou |
| 13:29 Tralee | Padrão | 5 Ballygibba Glory | 1 Emilys Rosie | 70% | 7 | 2º | 4º | ✅ acertou |
| 13:33 Sheffield | Padrão | 6 Blake Delight | 3 Pennys Oya | 75% | 7 | 4º | 5º | ✅ acertou |
| 13:42 Newcastle | Padrão | 6 Droopys Hanora | 5 Grouchos Sinatra | 70% | 7 | 1º | 2º | ✅ acertou |
| 13:42 Newcastle | Padrão | 6 Droopys Hanora | 2 Alnwick News | 54% | 7 | 1º | 4º | ✅ acertou |
| 13:47 Tralee | Padrão | 5 Millridge Athena | 3 Timtam | 74% | 7 | 3º | 6º | ✅ acertou |
| 13:49 Valley | Padrão | 2 Hawkfield Nina | 5 Cashback Express | 80% | 7 | 2º | 3º | ✅ acertou |
| 13:49 Valley | Padrão | 2 Hawkfield Nina | 1 Crokers Gloria | 80% | 7 | 2º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Droopys Glaze | 5 Cashback Express | 78% | 8 | 1º | 3º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Droopys Glaze | 1 Crokers Gloria | 77% | 7 | 1º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 2 Hawkfield Nina | 3 Flomur Smokie | 73% | 8 | 2º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Droopys Glaze | 3 Flomur Smokie | 71% | 8 | 1º | 4º | ✅ acertou |
| 13:51 Sheffield | Padrão | 6 Muldona Diamond | 4 Drumdoit Bono | 71% | 7 | 2º | 3º | ✅ acertou |
| 13:59 Newcastle | Padrão | 3 Mister Dipper | 2 Onyergostar | 87% | 8 | 2º | 3º | ✅ acertou |
| 13:59 Newcastle | Padrão | 1 Puckane Light | 2 Onyergostar | 82% | 7 | 5º | 3º | ❌ errou |
| 13:59 Newcastle | Padrão | 6 Texas Ranger | 2 Onyergostar | 71% | 7 | 4º | 3º | ❌ errou |
| 13:59 Newcastle | Padrão | 6 Texas Ranger | 4 Solway Charm | 64% | 7 | 4º | 1º | ❌ errou |
| 14:03 Tralee | Padrão | 4 Avenue Mazza | 1 Dark Princess | 79% | 8 | 3º | 4º | ✅ acertou |
| 14:03 Tralee | Padrão | 2 Beginish Danns | 1 Dark Princess | 76% | 7 | 1º | 4º | ✅ acertou |
| 14:03 Tralee | Padrão | 6 Flashing Inferno | 1 Dark Princess | 74% | 8 | 2º | 4º | ✅ acertou |
| 14:03 Tralee | Padrão | 4 Avenue Mazza | 3 Courancove Moll | 66% | 7 | 3º | 5º | ✅ acertou |
| 14:03 Tralee | Padrão | 3 Courancove Moll | 1 Dark Princess | 66% | 7 | 5º | 4º | ❌ errou |
| 14:03 Tralee | Padrão | 4 Avenue Mazza | 5 Rockbarton Dream | 56% | 7 | 3º | 6º | ✅ acertou |
| 14:14 Newcastle | Padrão | 3 Blackhouse Bolt | 4 Wraysbury King | 84% | 7 | 5º | 6º | ✅ acertou |
| 14:14 Newcastle | Padrão | 3 Blackhouse Bolt | 2 Strictly Motsi | 75% | 8 | 5º | 4º | ❌ errou |
| 14:14 Newcastle | Padrão | 1 Coppice Cochise | 2 Strictly Motsi | 70% | 7 | 3º | 4º | ✅ acertou |
| 14:14 Newcastle | Padrão | 2 Strictly Motsi | 4 Wraysbury King | 63% | 7 | 4º | 6º | ✅ acertou |
| 14:26 Valley | Padrão | 3 Shes Dramatic | 2 Pandy Daffy | 84% | 7 | 1º | 5º | ✅ acertou |
| 14:26 Valley | Padrão | 3 Shes Dramatic | 4 Kansas City Life | 67% | 7 | 1º | 3º | ✅ acertou |
| 14:41 Romford | Padrão | 3 Ashwood Links | 4 Millview Hugo | 78% | 7 | 5º | 4º | ❌ errou |
| 14:41 Romford | Padrão | 1 Scooby Dior | 4 Millview Hugo | 67% | 8 | 2º | 4º | ✅ acertou |
| 14:41 Romford | Padrão | 3 Ashwood Links | 6 Droopys Cassia | 63% | 7 | 5º | 1º | ❌ errou |
| 15:09 Monmore | Padrão | 5 Aero Bassett | 6 Longacres Spider | 72% | 7 | 6º | 5º | ❌ errou |
| 15:22 Valley | Padrão | 6 Hawkfield Faith | 2 Ballyroyal Rocky | 87% | 7 | 1º | 5º | ✅ acertou |
| 15:22 Valley | Padrão | 5 Ashway Cruiser | 2 Ballyroyal Rocky | 76% | 7 | 3º | 5º | ✅ acertou |
| 15:22 Valley | Padrão | 1 Hawkfield Bailey | 2 Ballyroyal Rocky | 76% | 7 | 4º | 5º | ✅ acertou |
| 15:22 Valley | Padrão | 4 Lady Fern | 2 Ballyroyal Rocky | 74% | 7 | 6º | 5º | ❌ errou |
| 15:41 Valley | Padrão | 6 Crokers Grayson | 3 Ashway Jessie | 80% | 7 | 3º | 6º | ✅ acertou |
| 15:47 Monmore | Padrão | 5 Droopys Melon | 1 Sparta Kingdom | 80% | 7 | 2º | 4º | ✅ acertou |
| 15:47 Monmore | Padrão | 6 Tullymurry Skies | 2 Vixons Matt | 66% | 7 | 6º | 1º | ❌ errou |
| 15:59 Valley | Padrão | 5 Livingonaprayer | 4 Coillbhui Catchy | 88% | 7 | 3º | 5º | ✅ acertou |
| 15:59 Valley | Padrão | 5 Livingonaprayer | 1 Dees Lad | 66% | 8 | 3º | 4º | ✅ acertou |
| 16:18 Valley | Padrão | 1 Bells Babe | 6 Hawkfield Hugo | 70% | 7 | 2º | 5º | ✅ acertou |
| 16:18 Valley | Padrão | 4 Tenoutof Ten | 6 Hawkfield Hugo | 70% | 7 | 1º | 5º | ✅ acertou |
| 16:18 Valley | Padrão | 1 Bells Babe | 3 Ashway Misty | 67% | 7 | 2º | 6º | ✅ acertou |
| 16:18 Valley | Padrão | 1 Bells Babe | 2 Taylors Magic | 62% | 7 | 2º | 4º | ✅ acertou |
| 16:18 Valley | Padrão | 2 Taylors Magic | 6 Hawkfield Hugo | 59% | 7 | 4º | 5º | ✅ acertou |
| 16:18 Valley | Padrão | 1 Bells Babe | 5 Pandy Chris | 55% | 7 | 2º | 3º | ✅ acertou |
| 16:34 Romford | Padrão | 1 Pawed And Bowled | 2 Hesarightbucko | 71% | 7 | fora top3 | 3º | ❌ errou |
| 16:37 Valley | Padrão | 4 Home Grainne | 3 Reel Beretta | 75% | 7 | 2º | 1º | ❌ errou |
| 16:37 Valley | Padrão | 4 Home Grainne | 2 Tiny Dancer | 70% | 7 | 2º | fora top3 | ✅ acertou |
| 16:37 Valley | Padrão | 5 Taxi Joe | 3 Reel Beretta | 67% | 7 | 3º | 1º | ❌ errou |
| 16:53 Romford | Padrão | 1 Hannipaul Lecter | 6 Distant Diana | 52% | 7 | 3º | fora top3 | ✅ acertou |
| 17:12 Romford | Padrão | 4 Drovers Violet | 3 Sparkling Millie | 75% | 7 | 2º | fora top3 | ✅ acertou |
| 17:37 Monmore | Padrão | 5 Longacres Jet | 6 Ivy Hill Viper | 64% | 7 | fora top3 | 2º | ❌ errou |
| 17:49 Romford | Padrão | 5 Unmistakeable | 3 Yahoo Cleo | 80% | 8 | fora top3 | fora top3 | — |
| 18:08 Towcester | Padrão | 6 Moredramakirstie | 4 Romeo Franco | 63% | 8 | 2º | fora top3 | ✅ acertou |
| 18:08 Towcester | Padrão | 6 Moredramakirstie | 2 Cappa Gracie | 52% | 8 | 2º | fora top3 | ✅ acertou |
| 18:29 Star Pelaw | Padrão | 5 Untold Franc | 1 Fruity Malibu | 73% | 7 | fora top3 | 2º | ❌ errou |
| 18:29 Star Pelaw | Padrão | 5 Untold Franc | 4 Fruity Bacardi | 65% | 7 | fora top3 | 3º | ❌ errou |
| 18:37 Sunderland | Padrão | 6 Roanna Chance | 1 Timmys Duo | 51% | 7 | 3º | 1º | ❌ errou |
| 18:46 Star Pelaw | Padrão | 5 Glengiblin Bella | 2 Footfield Angel | 72% | 7 | 1º | 3º | ✅ acertou |
| 18:48 Central Park | Padrão | 1 Princess Pipsie | 3 Stophers Pumpkin | 71% | 8 | fora top3 | 2º | ❌ errou |
| 18:48 Central Park | Padrão | 2 Insane Bear | 3 Stophers Pumpkin | 68% | 7 | fora top3 | 2º | ❌ errou |
| 18:48 Central Park | Padrão | 5 Catunda Miley | 6 Pearces Turbo | 57% | 7 | 1º | fora top3 | ✅ acertou |
| 18:48 Central Park | Padrão | 1 Princess Pipsie | 6 Pearces Turbo | 53% | 7 | fora top3 | fora top3 | — |
| 19:22 Central Park | Padrão | 1 King Deano | 6 Pluckanes Bell | 74% | 8 | 1º | fora top3 | ✅ acertou |
| 19:27 Sunderland | Padrão | 1 Donegal Cashout | 5 Corbrack Ryan | 78% | 8 | 1º | 3º | ✅ acertou |
| 19:27 Sunderland | Padrão | 4 Kilteely Glory | 5 Corbrack Ryan | 75% | 7 | fora top3 | 3º | ❌ errou |
| 19:27 Sunderland | Padrão | 4 Kilteely Glory | 2 Kilara Marine | 65% | 7 | fora top3 | fora top3 | — |
| 19:27 Sunderland | Padrão | 3 Dromulton Dream | 5 Corbrack Ryan | 65% | 8 | 2º | 3º | ✅ acertou |
| 19:33 Towcester | Padrão | 3 Twilight Times | 1 Blakefield Fizz | 67% | 7 | 1º | fora top3 | ✅ acertou |
| 19:33 Towcester | Padrão | 6 Unknown Fever | 1 Blakefield Fizz | 61% | 8 | 3º | fora top3 | ✅ acertou |
| 19:39 Central Park | Padrão | 5 Half Jarred | 1 Scooby Baroness | 77% | 7 | 3º | fora top3 | ✅ acertou |
| 19:39 Central Park | Padrão | 5 Half Jarred | 6 Swift Dallas | 54% | 7 | 3º | fora top3 | ✅ acertou |
| 19:42 Star Pelaw | Padrão | 5 Quivers View | 3 Dairyland Champ | 84% | 7 | 3º | 2º | ❌ errou |
| 19:42 Star Pelaw | Padrão | 6 Mattress Mick | 3 Dairyland Champ | 67% | 7 | fora top3 | 2º | ❌ errou |
| 19:44 Sunderland | Padrão | 3 Up From Eskragh | 4 Ballyquin Izzy | 66% | 8 | fora top3 | 3º | ❌ errou |
| 19:44 Sunderland | Padrão | 3 Up From Eskragh | 2 Mustang Titan | 65% | 8 | fora top3 | 2º | ❌ errou |
| 19:44 Sunderland | Padrão | 5 Aughabeg Glory | 4 Ballyquin Izzy | 64% | 7 | fora top3 | 3º | ❌ errou |
| 19:44 Sunderland | Padrão | 5 Aughabeg Glory | 2 Mustang Titan | 62% | 8 | fora top3 | 2º | ❌ errou |
| 19:44 Sunderland | Padrão | 1 Happywood | 4 Ballyquin Izzy | 59% | 8 | 1º | 3º | ✅ acertou |
| 19:44 Sunderland | Padrão | 1 Happywood | 2 Mustang Titan | 58% | 8 | 1º | 2º | ✅ acertou |
| 19:49 Towcester | Padrão | 1 Salthill Joker | 6 Clermount | 68% | 7 | fora top3 | fora top3 | — |
| 19:49 Towcester | Padrão | 1 Salthill Joker | 4 Tall Trees | 53% | 8 | fora top3 | 2º | ❌ errou |
| 19:56 Central Park | Padrão | 5 Keefill Zeus | 1 Lady Kitty | 84% | 7 | fora top3 | 3º | ❌ errou |
| 19:56 Central Park | Padrão | 6 Swift Michael | 1 Lady Kitty | 82% | 7 | 2º | 3º | ✅ acertou |
| 19:58 Star Pelaw | Padrão | 2 Violets Girl | 6 Luminous Busty | 86% | 7 | 1º | fora top3 | ✅ acertou |
| 19:58 Star Pelaw | Padrão | 4 Society Scary | 6 Luminous Busty | 86% | 7 | 3º | fora top3 | ✅ acertou |
| 19:58 Star Pelaw | Padrão | 5 Get Thumper | 6 Luminous Busty | 78% | 7 | 2º | fora top3 | ✅ acertou |
| 19:58 Star Pelaw | Padrão | 2 Violets Girl | 3 Enchanting Tommy | 62% | 7 | 1º | fora top3 | ✅ acertou |
| 19:58 Star Pelaw | Padrão | 4 Society Scary | 3 Enchanting Tommy | 61% | 7 | 3º | fora top3 | ✅ acertou |
| 20:19 Sunderland | Padrão | 4 Debbies Hope | 1 Balmoral Hollie | 76% | 7 | 2º | 3º | ✅ acertou |
| 20:19 Sunderland | Padrão | 6 Freeway Sky | 1 Balmoral Hollie | 70% | 8 | fora top3 | 3º | ❌ errou |
| 20:24 Towcester | Padrão | 5 Hitthelids Bono | 6 Swift Wally | 73% | 8 | 2º | fora top3 | ✅ acertou |
| 20:24 Towcester | Padrão | 5 Hitthelids Bono | 3 Monaghan Prince | 68% | 7 | 2º | fora top3 | ✅ acertou |
| 20:24 Towcester | Padrão | 4 Rockstar Zoey | 6 Swift Wally | 64% | 7 | fora top3 | fora top3 | — |
| 20:24 Towcester | Padrão | 4 Rockstar Zoey | 3 Monaghan Prince | 58% | 7 | fora top3 | fora top3 | — |
| 20:31 Central Park | Padrão | 6 Chelms Lambo | 2 Insane Shenen | 79% | 7 | 1º | fora top3 | ✅ acertou |
| 20:31 Central Park | Padrão | 6 Chelms Lambo | 4 Ask Julie | 64% | 7 | 1º | fora top3 | ✅ acertou |
| 20:34 Star Pelaw | Padrão | 2 Cornforth Mist | 4 Wor Bobbie | 75% | 8 | 2º | 3º | ✅ acertou |
| 20:34 Star Pelaw | Padrão | 1 Glengiblin Dave | 4 Wor Bobbie | 64% | 8 | fora top3 | 3º | ❌ errou |
| 20:41 Towcester | Padrão | 1 Hitthelids Miley | 2 Freyas Tiger | 81% | 7 | 3º | fora top3 | ✅ acertou |
| 20:41 Towcester | Padrão | 1 Hitthelids Miley | 4 Ambys Princess | 78% | 7 | 3º | 2º | ❌ errou |
| 20:41 Towcester | Padrão | 6 Hitthelids Kaley | 4 Ambys Princess | 74% | 7 | fora top3 | 2º | ❌ errou |
| 20:54 Sunderland | Padrão | 1 Wishful Nancy | 2 Usain Mary | 72% | 7 | 3º | fora top3 | ✅ acertou |
| 20:54 Sunderland | Padrão | 4 Boozed Trouble | 2 Usain Mary | 70% | 7 | 1º | fora top3 | ✅ acertou |
| 20:54 Sunderland | Padrão | 5 Flying Bocko | 2 Usain Mary | 59% | 7 | fora top3 | fora top3 | — |
| 20:59 Towcester | Padrão | 4 Hitthelids Kiley | 3 Choices Mile | 70% | 8 | 3º | fora top3 | ✅ acertou |
| 20:59 Towcester | Padrão | 4 Hitthelids Kiley | 2 Freyas Lula | 69% | 7 | 3º | fora top3 | ✅ acertou |
| 20:59 Towcester | Padrão | 6 Swift Year Long | 3 Choices Mile | 58% | 8 | fora top3 | fora top3 | — |
| 20:59 Towcester | Padrão | 6 Swift Year Long | 2 Freyas Lula | 58% | 7 | fora top3 | fora top3 | — |
| 21:04 Central Park | Padrão | 3 Yassoo Gee One | 6 Heygood Lookin | 77% | 8 | fora top3 | fora top3 | — |
| 21:04 Central Park | Padrão | 2 Swift Vacation | 6 Heygood Lookin | 68% | 7 | 3º | fora top3 | ✅ acertou |
| 21:16 Towcester | Padrão | 3 Droopys Mikayla | 1 Sovereign Poppy | 82% | 7 | fora top3 | fora top3 | — |
| 21:16 Towcester | Padrão | 4 Vinies Pet | 1 Sovereign Poppy | 71% | 8 | 3º | fora top3 | ✅ acertou |
| 21:16 Towcester | Padrão | 3 Droopys Mikayla | 5 Fabulous Maudie | 67% | 7 | fora top3 | 2º | ❌ errou |
| 21:16 Towcester | Padrão | 6 Deerland Flyer | 1 Sovereign Poppy | 67% | 7 | fora top3 | fora top3 | — |
| 21:16 Towcester | Padrão | 4 Vinies Pet | 5 Fabulous Maudie | 51% | 8 | 3º | 2º | ❌ errou |
| 10:32 Harlow | Padrão | 5 Cofam Tiger | 4 Gainstown Sky | 75% | 8 | 3º | 5º | ✅ acertou |
| 10:32 Harlow | Padrão | 1 Havana Belle | 4 Gainstown Sky | 74% | 8 | 2º | 5º | ✅ acertou |
| 10:48 Harlow | Padrão | 5 Likely Lads | 6 Spooky Candy | 68% | 8 | 2º | 5º | ✅ acertou |
| 10:48 Harlow | Padrão | 1 Kicking Bird | 6 Spooky Candy | 66% | 8 | 1º | 5º | ✅ acertou |
| 10:48 Harlow | Padrão | 4 Traptoline Elena | 6 Spooky Candy | 66% | 8 | 6º | 5º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Feed Me Cadburys | 3 Comer Tom | 78% | 8 | 3º | 4º | ✅ acertou |
| 10:57 Kilkenny | Padrão | 2 Woman In Black | 3 Comer Tom | 71% | 8 | 6º | 4º | ❌ errou |
| 11:03 Monmore | Padrão | 5 Slipalong Lotto | 2 Aero Bamboo | 76% | 8 | 3º | 5º | ✅ acertou |
| 11:04 Harlow | Padrão | 5 Blundel Croia | 6 Moaning Mojito | 71% | 9 | 5º | 1º | ❌ errou |
| 11:04 Harlow | Padrão | 4 Spring Thing | 6 Moaning Mojito | 68% | 9 | 4º | 1º | ❌ errou |
| 11:04 Harlow | Padrão | 2 Moaning Martini | 6 Moaning Mojito | 64% | 9 | 3º | 1º | ❌ errou |
| 11:13 Kilkenny | Padrão | 4 Hillroad Melia | 3 One Dothat | 78% | 9 | 3º | 2º | ❌ errou |
| 11:13 Kilkenny | Padrão | 1 Crossleigh Janey | 3 One Dothat | 59% | 9 | 5º | 2º | ❌ errou |
| 11:13 Kilkenny | Padrão | 5 No Revolut | 3 One Dothat | 55% | 9 | 1º | 2º | ✅ acertou |
| 11:13 Kilkenny | Padrão | 2 Ballydan Grange | 3 One Dothat | 52% | 8 | 4º | 2º | ❌ errou |
| 11:19 Monmore | Padrão | 3 Blue Woody | 6 Chilledout Chick | 74% | 8 | 2º | 4º | ✅ acertou |
| 11:25 Nottingham | Padrão | 6 Loxleys Wildcat | 4 Breezer | 70% | 8 | 3º | 6º | ✅ acertou |
| 11:25 Nottingham | Padrão | 5 Kinielty Bex | 4 Breezer | 69% | 8 | 1º | 6º | ✅ acertou |
| 11:25 Nottingham | Padrão | 3 Mossrich Sally | 4 Breezer | 68% | 8 | 2º | 6º | ✅ acertou |
| 11:29 Kilkenny | Padrão | 1 Giddyup Joe | 6 Finnery Ten | 82% | 8 | 2º | fora top3 | ✅ acertou |
| 11:29 Kilkenny | Padrão | 4 Ballygur Michael | 6 Finnery Ten | 79% | 9 | fora top3 | fora top3 | — |
| 11:38 Harlow | Padrão | 3 Miss Pepsi | 2 Doreens Ash | 57% | 8 | 2º | 4º | ✅ acertou |
| 11:45 Kilkenny | Padrão | 2 Kiltegan Shiv | 3 Diddley Doda | 76% | 8 | 2º | 3º | ✅ acertou |
| 11:45 Kilkenny | Padrão | 2 Kiltegan Shiv | 4 Hillroad Belle | 63% | 8 | 2º | 4º | ✅ acertou |
| 11:46 Kinsley | Padrão | 2 Tomahurra Winter | 3 Snazzy Roadwheel | 80% | 9 | 5º | 3º | ❌ errou |
| 11:46 Kinsley | Padrão | 4 Hazelgrove Raven | 3 Snazzy Roadwheel | 70% | 9 | 1º | 3º | ✅ acertou |
| 11:52 Monmore | Padrão | 3 Whats Up Mac | 1 Whisky Dream | 80% | 9 | 2º | fora top3 | ✅ acertou |
| 11:52 Monmore | Padrão | 3 Whats Up Mac | 4 Yama Romeo | 72% | 9 | 2º | 5º | ✅ acertou |
| 11:54 Harlow | Padrão | 4 Tiermana Sally | 2 Gooner Be Good | 75% | 8 | 2º | 5º | ✅ acertou |
| 11:58 Nottingham | Padrão | 5 Wolf Midnight | 6 Rialto Ben | 66% | 8 | 1º | 4º | ✅ acertou |
| 11:58 Nottingham | Padrão | 3 Unlikely Tom | 6 Rialto Ben | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 5 Moaning Gabriel | 3 Very Busy | 73% | 8 | 4º | 1º | ❌ errou |
| 12:20 Kinsley | Padrão | 5 Sporting Buchan | 2 Darver Pigeon | 68% | 8 | 1º | 4º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 3 Scotrath Star | 6 Ring Bubzy | 74% | 8 | 3º | 4º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 2 Giddyup Tess | 6 Ring Bubzy | 66% | 8 | 6º | 4º | ❌ errou |
| 12:21 Kilkenny | Padrão | 1 Ratchies Maddie | 6 Ring Bubzy | 64% | 9 | 2º | 4º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 5 Comer June | 6 Ring Bubzy | 63% | 8 | 5º | 4º | ❌ errou |
| 12:31 Nottingham | Padrão | 2 Sky Blue Jeff | 6 Wolf Dawn | 80% | 9 | 2º | 4º | ✅ acertou |
| 12:31 Nottingham | Padrão | 1 Ballymac Selma | 6 Wolf Dawn | 74% | 9 | 3º | 4º | ✅ acertou |
| 12:31 Nottingham | Padrão | 2 Sky Blue Jeff | 4 De Wife Says | 70% | 9 | 2º | 6º | ✅ acertou |
| 12:31 Nottingham | Padrão | 2 Sky Blue Jeff | 5 Lavender Blue | 64% | 8 | 2º | 5º | ✅ acertou |
| 12:31 Nottingham | Padrão | 1 Ballymac Selma | 4 De Wife Says | 63% | 8 | 3º | 6º | ✅ acertou |
| 12:31 Nottingham | Padrão | 1 Ballymac Selma | 5 Lavender Blue | 57% | 8 | 3º | 5º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 4 Ring Bridget | 3 Super Knight | 72% | 8 | 3º | 6º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 2 Kits Choice | 5 Deckos Cloe | 69% | 8 | 4º | 1º | ❌ errou |
| 12:38 Kilkenny | Padrão | 4 Ring Bridget | 6 Comer Margo | 63% | 8 | 3º | 5º | ✅ acertou |
| 12:59 Monmore | Padrão | 2 Aero Greatest | 5 Winterfield Rosa | 73% | 8 | 2º | 4º | ✅ acertou |
| 12:59 Monmore | Padrão | 2 Aero Greatest | 3 Hawkfield Zoey | 66% | 9 | 2º | 3º | ✅ acertou |
| 12:59 Monmore | Padrão | 1 Cazzers Bassey | 5 Winterfield Rosa | 64% | 8 | 1º | 4º | ✅ acertou |
| 12:59 Monmore | Padrão | 1 Cazzers Bassey | 3 Hawkfield Zoey | 57% | 9 | 1º | 3º | ✅ acertou |
| 13:03 Harlow | Padrão | 1 Salems Anise | 2 Oak Grove Thor | 74% | 8 | 5º | 3º | ❌ errou |
| 13:06 Nottingham | Padrão | 5 Clonlost Deedee | 4 Harwell Charlie | 74% | 8 | 2º | 6º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 3 Kiltegan Lucy | 4 Cashel Bob | 85% | 8 | 6º | 3º | ❌ errou |
| 13:12 Kilkenny | Padrão | 6 Feed Me Whiskey | 4 Cashel Bob | 79% | 8 | 4º | 3º | ❌ errou |
| 13:12 Kilkenny | Padrão | 5 Max Treasure | 4 Cashel Bob | 78% | 8 | 2º | 3º | ✅ acertou |
| 13:21 Nottingham | Padrão | 4 Wolf Flare | 1 Millroad Heidi | 77% | 8 | 4º | 3º | ❌ errou |
| 13:21 Nottingham | Padrão | 6 Bub Huddy | 1 Millroad Heidi | 74% | 8 | 1º | 3º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 5 Kiltegansurprise | 3 Ratchies Gamble | 58% | 8 | 3º | 4º | ✅ acertou |
| 13:37 Harlow | Padrão | 5 Jamaica Smiles | 6 Rodneys Girl | 81% | 9 | 1º | 6º | ✅ acertou |
| 13:37 Harlow | Padrão | 1 Moaning Thelma | 6 Rodneys Girl | 63% | 9 | 2º | 6º | ✅ acertou |
| 13:37 Harlow | Padrão | 2 Mustang Snow | 6 Rodneys Girl | 60% | 8 | 4º | 6º | ✅ acertou |
| 13:46 Monmore | Padrão | 3 Hillend Rachel | 1 Deelish Jerry | 55% | 8 | 1º | 6º | ✅ acertou |
| 13:46 Monmore | Padrão | 3 Hillend Rachel | 5 Roulette | 53% | 8 | 1º | 5º | ✅ acertou |
| 13:47 Kilkenny | Padrão | 6 A Lucky Rover | 3 Diddley No Go | 69% | 8 | 3º | 6º | ✅ acertou |
| 13:47 Kilkenny | Padrão | 6 A Lucky Rover | 1 Feed Me Pickles | 66% | 8 | 3º | 5º | ✅ acertou |
| 13:47 Kilkenny | Padrão | 4 Sum It Up | 1 Feed Me Pickles | 65% | 8 | 2º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 3 Tobergal Denise | 2 Captainannie | 67% | 8 | 3º | 4º | ✅ acertou |
| 13:52 Nottingham | Padrão | 5 Roanna Grout | 2 Basaljett | 73% | 8 | 5º | 2º | ❌ errou |
| 14:03 Kilkenny | Padrão | 3 Abigails Duke | 1 Feed Me Malibu | 79% | 9 | 2º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 2 Chiltern Stella | 1 Feed Me Malibu | 73% | 9 | 4º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 3 Abigails Duke | 4 Gerrys The Man | 73% | 8 | 2º | 3º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Comer Zero | 1 Feed Me Malibu | 67% | 8 | 5º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Comer Zero | 4 Gerrys The Man | 60% | 8 | 5º | 3º | ❌ errou |
| 14:08 Valley | Padrão | 2 Indian Night | 4 Flomur Fiona | 62% | 9 | 4º | 3º | ❌ errou |
| 14:08 Valley | Padrão | 2 Indian Night | 1 Kilbride Daisy | 62% | 8 | 4º | 6º | ✅ acertou |
| 14:09 Nottingham | Padrão | 3 Darley Fatty | 5 Broc Two Boyos | 64% | 8 | 4º | 5º | ✅ acertou |
| 14:14 Kinsley | Padrão | 5 Crystal Xena | 1 Step Junior | 84% | 9 | 1º | 4º | ✅ acertou |
| 14:14 Kinsley | Padrão | 2 Crystal Ranger | 1 Step Junior | 82% | 9 | 3º | 4º | ✅ acertou |
| 14:14 Kinsley | Padrão | 4 Zaconey Venus | 1 Step Junior | 68% | 8 | 5º | 4º | ❌ errou |
| 14:23 Hove | Padrão | 4 Marvellous Mabel | 5 Rickys Gunner | 61% | 8 | 2º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 1 Westwind Ace | 5 Rickys Gunner | 54% | 8 | 4º | 1º | ❌ errou |
| 14:29 Newcastle | Padrão | 3 Velocity Daisy | 5 Stormy Bale | 71% | 8 | 6º | 4º | ❌ errou |
| 14:33 Doncaster | Padrão | 6 Bombay Fantasy | 1 Ferryforth Cody | 82% | 8 | 1º | 2º | ✅ acertou |
| 14:41 Hove | Padrão | 6 Oziblue | 4 Emers Dex | 57% | 8 | 2º | 6º | ✅ acertou |
| 14:41 Hove | Padrão | 3 Highfield Lass | 4 Emers Dex | 54% | 8 | 3º | 6º | ✅ acertou |
| 14:48 Newcastle | Padrão | 3 Greenwell Tessa | 6 Royal Navy | 69% | 8 | 1º | 6º | ✅ acertou |
| 14:48 Newcastle | Padrão | 2 Rios Diva | 6 Royal Navy | 54% | 8 | 5º | 6º | ✅ acertou |
| 15:01 Hove | Padrão | 1 Cloud Blue | 4 Silverhill Ducky | 73% | 8 | 2º | 1º | ❌ errou |
| 15:01 Hove | Padrão | 1 Cloud Blue | 6 Simba Boy | 70% | 9 | 2º | 5º | ✅ acertou |
| 15:03 Valley | Padrão | 4 Roseberry Beanri | 5 Mid West Daisy | 67% | 8 | 3º | 1º | ❌ errou |
| 15:07 Newcastle | Padrão | 5 Canny Orla | 2 Blackhouse Cat | 58% | 8 | 3º | 1º | ❌ errou |
| 15:22 Valley | Padrão | 3 Baggios Gizmo | 2 Crokers Lisa | 80% | 8 | 1º | 3º | ✅ acertou |
| 15:22 Valley | Padrão | 5 My Little Farmer | 2 Crokers Lisa | 79% | 8 | 2º | 3º | ✅ acertou |
| 15:22 Valley | Padrão | 3 Baggios Gizmo | 6 Not To Worrie | 75% | 8 | 1º | 5º | ✅ acertou |
| 15:22 Valley | Padrão | 5 My Little Farmer | 6 Not To Worrie | 74% | 9 | 2º | 5º | ✅ acertou |
| 15:22 Valley | Padrão | 3 Baggios Gizmo | 4 Mohican Ramsey | 72% | 8 | 1º | 4º | ✅ acertou |
| 15:22 Valley | Padrão | 5 My Little Farmer | 4 Mohican Ramsey | 71% | 9 | 2º | 4º | ✅ acertou |
| 15:29 Doncaster | Padrão | 5 Archies Gamble | 1 Maybe Sydney | 65% | 8 | 6º | 1º | ❌ errou |
| 15:29 Doncaster | Padrão | 5 Archies Gamble | 4 Cockneys Shiloh | 59% | 8 | 6º | 2º | ❌ errou |
| 15:41 Valley | Padrão | 5 Cill Dubh Cohal | 6 Rollover Lucy | 71% | 9 | 1º | 4º | ✅ acertou |
| 15:41 Valley | Padrão | 2 Kippagh Epic | 4 Hawkfield Jasmin | 54% | 8 | 2º | 3º | ✅ acertou |
| 15:44 Newcastle | Padrão | 6 Crokers Luna | 5 Alnwick Tornado | 74% | 8 | 2º | 3º | ✅ acertou |
| 15:44 Newcastle | Padrão | 6 Crokers Luna | 4 Crooks Haway | 73% | 8 | 2º | 5º | ✅ acertou |
| 15:44 Newcastle | Padrão | 6 Crokers Luna | 1 Tyne Tees Richie | 66% | 8 | 2º | 6º | ✅ acertou |
| 15:51 Sunderland | Padrão | 5 Autumn Meadow | 2 Kanturk Pride | 72% | 8 | 3º | 5º | ✅ acertou |
| 15:51 Sunderland | Padrão | 6 Gemmas Hope | 2 Kanturk Pride | 69% | 8 | 4º | 5º | ✅ acertou |
| 15:51 Sunderland | Padrão | 3 Rosstemple Ben | 2 Kanturk Pride | 66% | 8 | 2º | 5º | ✅ acertou |
| 15:57 Hove | Padrão | 5 Barley Mo | 2 Burrow Lightyear | 55% | 8 | 1º | 4º | ✅ acertou |
| 15:59 Valley | Padrão | 5 Memories Clash | 6 Hawkfield Beebee | 84% | 9 | 6º | 5º | ❌ errou |
| 15:59 Valley | Padrão | 1 Sawpit Seagull | 6 Hawkfield Beebee | 81% | 8 | 1º | 5º | ✅ acertou |
| 15:59 Valley | Padrão | 2 Tra Bhui | 6 Hawkfield Beebee | 73% | 8 | 2º | 5º | ✅ acertou |
| 15:59 Valley | Padrão | 3 Trump World | 6 Hawkfield Beebee | 60% | 8 | 4º | 5º | ✅ acertou |
| 16:03 Newcastle | Padrão | 4 Rowington Ruby | 1 Swift Frills | 74% | 8 | 6º | 3º | ❌ errou |
| 16:03 Newcastle | Padrão | 4 Rowington Ruby | 5 Ekitike | 70% | 8 | 6º | 2º | ❌ errou |
| 16:03 Newcastle | Padrão | 2 Sivako | 5 Ekitike | 62% | 8 | 1º | 2º | ✅ acertou |
| 16:09 Sunderland | Padrão | 6 Eviesteel Hope | 5 Rein Back | 85% | 8 | 4º | 3º | ❌ errou |
| 16:09 Sunderland | Padrão | 3 Drish River | 5 Rein Back | 82% | 8 | 5º | 3º | ❌ errou |
| 16:09 Sunderland | Padrão | 1 Noirs Rita | 5 Rein Back | 74% | 8 | 2º | 3º | ✅ acertou |
| 16:09 Sunderland | Padrão | 6 Eviesteel Hope | 3 Drish River | 56% | 9 | 4º | 5º | ✅ acertou |
| 16:18 Valley | Padrão | 4 Roanna Smiley | 6 Tagalong Bucko | 77% | 8 | 1º | 4º | ✅ acertou |
| 16:18 Valley | Padrão | 5 Knockmant Zee | 3 Crokers Procecco | 57% | 8 | 2º | 5º | ✅ acertou |
| 16:18 Valley | Padrão | 6 Tagalong Bucko | 3 Crokers Procecco | 52% | 8 | 4º | 5º | ✅ acertou |
| 16:22 Newcastle | Padrão | 1 Howay Ramsey | 4 Glengar Amelia | 70% | 8 | 2º | 5º | ✅ acertou |
| 16:22 Newcastle | Padrão | 6 Withme Withoutme | 4 Glengar Amelia | 65% | 8 | 6º | 5º | ❌ errou |
| 16:26 Doncaster | Padrão | 3 Silver Spec | 1 Tommys Dolly | 73% | 9 | 2º | 4º | ✅ acertou |
| 16:28 Sunderland | Padrão | 1 Ballyhooly Rory | 3 Cantcallhimaero | 74% | 8 | 1º | 3º | ✅ acertou |
| 16:28 Sunderland | Padrão | 1 Ballyhooly Rory | 4 Marinas Mendoza | 70% | 9 | 1º | 4º | ✅ acertou |
| 16:28 Sunderland | Padrão | 5 Neon Extreme | 3 Cantcallhimaero | 69% | 8 | 5º | 3º | ❌ errou |
| 16:28 Sunderland | Padrão | 5 Neon Extreme | 4 Marinas Mendoza | 65% | 9 | 5º | 4º | ❌ errou |
| 16:28 Sunderland | Padrão | 2 Aero Donishall | 3 Cantcallhimaero | 60% | 8 | 2º | 3º | ✅ acertou |
| 16:44 Doncaster | Padrão | 2 Luminous Dream | 4 Jazza Darcy | 80% | 8 | 1º | 4º | ✅ acertou |
| 16:44 Doncaster | Padrão | 2 Luminous Dream | 3 Hasty Sheila | 76% | 8 | 1º | 3º | ✅ acertou |
| 16:47 Sunderland | Padrão | 4 Nickos Hunter | 1 Pomba Christine | 80% | 8 | 3º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 6 Watermill Wendy | 1 Pomba Christine | 76% | 8 | 1º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 3 Easy Caoimhe | 1 Pomba Christine | 72% | 8 | 6º | 4º | ❌ errou |
| 16:53 Hove | Padrão | 4 Mad Mouse | 3 Elite Rose | 68% | 8 | 1º | 4º | ✅ acertou |
| 17:06 Sunderland | Padrão | 4 Rising Delight | 6 Slanestown Bear | 78% | 9 | 5º | 1º | ❌ errou |
| 17:18 Newcastle | Padrão | 2 Trevorfoot | 4 Blackhousereggie | 53% | 8 | 6º | 4º | ❌ errou |
| 17:24 Sunderland | Padrão | 4 Bathams Panther | 2 Harlequin Ada | 73% | 8 | 5º | 2º | ❌ errou |
| 17:24 Sunderland | Padrão | 4 Bathams Panther | 5 Chiltern Lily | 73% | 8 | 5º | 3º | ❌ errou |
| 17:24 Sunderland | Padrão | 4 Bathams Panther | 6 Mikeyknowsbest | 69% | 8 | 5º | 4º | ❌ errou |
| 17:31 Hove | Padrão | 2 Draconian Times | 1 Mertonaby Opal | 79% | 8 | 5º | 6º | ✅ acertou |
| 17:37 Newcastle | Padrão | 6 Swift Leon | 5 Five Alley Macy | 76% | 8 | 3º | 5º | ✅ acertou |
| 17:37 Newcastle | Padrão | 4 Vinny Chase | 5 Five Alley Macy | 67% | 8 | 1º | 5º | ✅ acertou |
| 17:37 Newcastle | Padrão | 1 Woe Colette | 5 Five Alley Macy | 56% | 8 | 4º | 5º | ✅ acertou |
| 17:37 Newcastle | Padrão | 3 Alnwick Hooray | 5 Five Alley Macy | 55% | 8 | 6º | 5º | ❌ errou |
| 17:43 Sunderland | Padrão | 5 Sooty View | 4 Timahoe Shark | 69% | 8 | 6º | 2º | ❌ errou |
| 17:43 Sunderland | Padrão | 6 Mid Tipp Fran | 4 Timahoe Shark | 63% | 8 | 3º | 2º | ❌ errou |
| 17:43 Sunderland | Padrão | 6 Mid Tipp Fran | 2 Las Vegas | 56% | 8 | 3º | 4º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Townsend Daisy | 1 Flattotheboards | 68% | 9 | 3º | 4º | ✅ acertou |
| 18:11 Harlow | Padrão | 2 Forest Mark | 1 Flattotheboards | 63% | 8 | 2º | 4º | ✅ acertou |
| 18:14 Yarmouth | Padrão | 4 Make Sail | 5 Harlequin Xena | 63% | 8 | 1º | 4º | ✅ acertou |
| 18:14 Yarmouth | Padrão | 6 Savana Macey | 5 Harlequin Xena | 55% | 8 | 3º | 4º | ✅ acertou |
| 18:21 Mullingar | Padrão | 3 Scary Journey | 6 Bawn Bucko | 80% | 8 | 1º | 6º | ✅ acertou |
| 18:21 Mullingar | Padrão | 1 Salsa Venus | 6 Bawn Bucko | 57% | 8 | 2º | 6º | ✅ acertou |
| 18:31 Yarmouth | Padrão | 2 Blackrose Blue | 3 Drive On Belle | 75% | 8 | 4º | 5º | ✅ acertou |
| 18:31 Yarmouth | Padrão | 2 Blackrose Blue | 1 Savana Bo Peep | 61% | 9 | 4º | 2º | ❌ errou |
| 18:37 Dunstall Park | Padrão | 5 Rapido Beat | 2 Flyhigh Birdseye | 70% | 8 | 4º | 5º | ✅ acertou |
| 18:37 Dunstall Park | Padrão | 6 Shanmoyle Pat | 1 Mercia Diana | 58% | 8 | 2º | 6º | ✅ acertou |
| 18:39 Mullingar | Padrão | 3 Lahinch Toby | 6 Granree Got It | 83% | 9 | 5º | 6º | ✅ acertou |
| 18:39 Mullingar | Padrão | 5 Home Chase | 6 Granree Got It | 81% | 8 | 3º | 6º | ✅ acertou |
| 18:39 Mullingar | Padrão | 2 Klombo | 6 Granree Got It | 81% | 8 | 1º | 6º | ✅ acertou |
| 18:39 Mullingar | Padrão | 1 Bawn Paul | 6 Granree Got It | 72% | 8 | 2º | 6º | ✅ acertou |
| 18:46 Harlow | Padrão | 1 Old Fort Lakota | 6 Ballinabola Vol | 76% | 9 | 4º | 2º | ❌ errou |
| 18:46 Harlow | Padrão | 5 Gagas Merry | 6 Ballinabola Vol | 62% | 8 | 3º | 2º | ❌ errou |
| 18:48 Yarmouth | Padrão | 5 Emers Honeybee | 3 Illumination | 80% | 8 | 2º | 1º | ❌ errou |
| 18:48 Yarmouth | Padrão | 5 Emers Honeybee | 2 Airport Merry | 76% | 8 | 2º | 3º | ✅ acertou |
| 18:48 Yarmouth | Padrão | 6 Oh So Lucky | 2 Airport Merry | 70% | 8 | 4º | 3º | ❌ errou |
| 18:56 Mullingar | Padrão | 3 Salsa Dream | 6 Feohanagh Fancy | 85% | 8 | 2º | 4º | ✅ acertou |
| 18:56 Mullingar | Padrão | 2 Trapper Morgan | 6 Feohanagh Fancy | 78% | 8 | 1º | 4º | ✅ acertou |
| 18:56 Mullingar | Padrão | 3 Salsa Dream | 1 Fortune Peach | 76% | 8 | 2º | 5º | ✅ acertou |
| 18:56 Mullingar | Padrão | 5 Crackon Angie | 1 Fortune Peach | 70% | 8 | 3º | 5º | ✅ acertou |
| 18:56 Mullingar | Padrão | 2 Trapper Morgan | 1 Fortune Peach | 67% | 8 | 1º | 5º | ✅ acertou |
| 18:56 Mullingar | Padrão | 3 Salsa Dream | 5 Crackon Angie | 57% | 8 | 2º | 3º | ✅ acertou |
| 19:06 Yarmouth | Padrão | 5 Swift Bachelor | 4 Royalblueronnie | 77% | 8 | 1º | 2º | ✅ acertou |
| 19:06 Yarmouth | Padrão | 2 Brownsdon Lexi | 4 Royalblueronnie | 65% | 8 | 3º | 2º | ❌ errou |
| 19:14 Mullingar | Padrão | 6 Shelone Yankee | 4 Trapper Rose | 62% | 8 | 4º | 5º | ✅ acertou |
| 19:14 Mullingar | Padrão | 3 Bawn Knockard | 1 Lahinch Molly | 53% | 8 | 1º | 2º | ✅ acertou |
| 19:22 Yarmouth | Padrão | 4 Saleen Dubh | 6 Solid Luna | 76% | 8 | 2º | 6º | ✅ acertou |
| 19:22 Yarmouth | Padrão | 4 Saleen Dubh | 3 Curraleigh Rose | 69% | 8 | 2º | 4º | ✅ acertou |
| 19:22 Yarmouth | Padrão | 1 Beatle Juice | 6 Solid Luna | 55% | 8 | 3º | 6º | ✅ acertou |
| 19:24 Harlow | Padrão | 2 Marys Glen | 3 Ballybreen Zeta | 57% | 8 | 5º | 3º | ❌ errou |
| 19:31 Mullingar | Padrão | 4 Kuma Daenerys | 5 Riviera Robbie | 69% | 8 | 6º | 4º | ❌ errou |
| 19:39 Yarmouth | Padrão | 6 Swift Livia | 4 Good Queen | 63% | 8 | 1º | 3º | ✅ acertou |
| 19:39 Yarmouth | Padrão | 6 Swift Livia | 2 Homesick Blues | 62% | 8 | 1º | 2º | ✅ acertou |
| 19:39 Yarmouth | Padrão | 5 Adamant Olaf | 4 Good Queen | 60% | 8 | 4º | 3º | ❌ errou |
| 19:51 Mullingar | Padrão | 2 Burj Azizi | 5 Thanks Da | 83% | 8 | 3º | 2º | ❌ errou |
| 20:01 Dunstall Park | Padrão | 6 Grouchos Simon | 4 Aero Razorwind | 56% | 8 | 6º | 3º | ❌ errou |
| 20:09 Mullingar | Padrão | 6 Kuma Muezza | 3 Kilmessan Tiara | 84% | 9 | 1º | 5º | ✅ acertou |
| 20:09 Mullingar | Padrão | 6 Kuma Muezza | 1 Scaldy Ella | 75% | 9 | 1º | 3º | ✅ acertou |
| 20:09 Mullingar | Padrão | 2 Delvin Man | 3 Kilmessan Tiara | 63% | 8 | 2º | 5º | ✅ acertou |
| 20:47 Yarmouth | Padrão | 2 Harlequin Brinn | 4 Lilac Lady | 64% | 9 | 1º | 6º | ✅ acertou |
| 20:54 Dunstall Park | Padrão | 5 Shockwave Salina | 6 Anchor Banken | 78% | 8 | 1º | 4º | ✅ acertou |
| 20:54 Dunstall Park | Padrão | 5 Shockwave Salina | 4 Roanna Panther | 76% | 8 | 1º | 3º | ✅ acertou |
| 20:54 Dunstall Park | Padrão | 3 Cockneys Cracker | 6 Anchor Banken | 66% | 8 | 6º | 4º | ❌ errou |
| 20:54 Dunstall Park | Padrão | 4 Roanna Panther | 6 Anchor Banken | 53% | 8 | 3º | 4º | ✅ acertou |
| 21:09 Harlow | Padrão | 2 Savana Rip | 1 Savana Ripple | 78% | 8 | 2º | 1º | ❌ errou |
| 21:11 Dunstall Park | Padrão | 2 Unknown Harry | 6 Inclementweather | 68% | 8 | 1º | 3º | ✅ acertou |
| 11:09 Nottingham | Padrão | 6 Headford Angela | 2 Adamant Storm | 80% | 9 | 1º | 4º | ✅ acertou |
| 11:09 Nottingham | Padrão | 5 Proper Sandy | 2 Adamant Storm | 78% | 9 | 3º | 4º | ✅ acertou |
| 11:13 Waterford | Padrão | 1 Slaneyside Max | 2 Fly Swift | 71% | 9 | 3º | 6º | ✅ acertou |
| 11:29 Waterford | Padrão | 2 Knockduff Wild | 4 Chiltern Boom | 67% | 9 | 6º | 4º | ❌ errou |
| 11:30 Kinsley | Padrão | 1 Treamanagh Star | 6 Scotrath Kiki | 80% | 9 | 1º | 6º | ✅ acertou |
| 11:30 Kinsley | Padrão | 1 Treamanagh Star | 5 Bens Nellie | 69% | 9 | 1º | 5º | ✅ acertou |
| 11:45 Waterford | Padrão | 4 Jumbos Ziggy | 5 Brynoffa Scotch | 70% | 10 | 5º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 1 Whiteys Belle | 5 Brynoffa Scotch | 67% | 10 | 2º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 3 Forge Tara | 5 Brynoffa Scotch | 63% | 10 | 1º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 6 Fly Jet | 5 Brynoffa Scotch | 57% | 9 | 4º | 6º | ✅ acertou |
| 11:52 Sheffield | Padrão | 2 Fire Lucy | 4 Cloondarone Luna | 72% | 9 | 2º | 4º | ✅ acertou |
| 11:52 Sheffield | Padrão | 1 Mistley Memory | 4 Cloondarone Luna | 57% | 9 | 3º | 4º | ✅ acertou |
| 11:52 Sheffield | Padrão | 3 Helicopter Wilma | 4 Cloondarone Luna | 53% | 9 | 5º | 4º | ❌ errou |
| 12:03 Kinsley | Padrão | 2 Grumpy Rupert | 6 Queen Babs | 74% | 9 | 1º | 6º | ✅ acertou |
| 12:03 Kinsley | Padrão | 2 Grumpy Rupert | 5 White Sun | 72% | 9 | 1º | 5º | ✅ acertou |
| 12:03 Kinsley | Padrão | 1 Hazelgrove Sara | 5 White Sun | 61% | 10 | 2º | 5º | ✅ acertou |
| 12:04 Waterford | Padrão | 2 Almighty Orla | 3 Harneys Marie | 75% | 10 | 3º | 5º | ✅ acertou |
| 12:04 Waterford | Padrão | 1 Tycoon Gorm | 3 Harneys Marie | 66% | 9 | 2º | 5º | ✅ acertou |
| 12:04 Waterford | Padrão | 5 Almighty Lorcan | 3 Harneys Marie | 63% | 10 | 4º | 5º | ✅ acertou |
| 12:04 Waterford | Padrão | 5 Almighty Lorcan | 6 Slaneyside Clara | 55% | 10 | 4º | 6º | ✅ acertou |
| 12:21 Waterford | Padrão | 3 Bisto Bucks | 2 Ballybrazil Lane | 77% | 9 | 1º | 3º | ✅ acertou |
| 12:21 Waterford | Padrão | 3 Bisto Bucks | 4 Avalon Killian | 68% | 9 | 1º | 2º | ✅ acertou |
| 12:21 Waterford | Padrão | 5 Unspeakable | 2 Ballybrazil Lane | 66% | 9 | 4º | 3º | ❌ errou |
| 12:21 Waterford | Padrão | 5 Unspeakable | 6 Harchibald | 65% | 9 | 4º | 5º | ✅ acertou |
| 12:21 Waterford | Padrão | 5 Unspeakable | 4 Avalon Killian | 55% | 9 | 4º | 2º | ❌ errou |
| 12:21 Waterford | Padrão | 3 Bisto Bucks | 1 Giddyup Bee | 54% | 9 | 1º | 6º | ✅ acertou |
| 12:26 Sheffield | Padrão | 6 Elegant Jet | 5 Nans Miguel | 60% | 9 | 4º | 5º | ✅ acertou |
| 12:38 Waterford | Padrão | 1 Eyup Bumble | 6 Bing Khaya | 84% | 9 | 5º | 3º | ❌ errou |
| 12:38 Waterford | Padrão | 2 Nans Lark | 6 Bing Khaya | 80% | 9 | 4º | 3º | ❌ errou |
| 12:54 Waterford | Padrão | 3 Jumbos Epic | 2 Danehill | 58% | 9 | 5º | 3º | ❌ errou |
| 12:54 Waterford | Padrão | 6 Slaneyside Flo | 2 Danehill | 56% | 10 | 1º | 3º | ✅ acertou |
| 12:59 Sheffield | Padrão | 3 Blanch Bull | 5 Rossa Zinnia | 74% | 9 | 3º | 2º | ❌ errou |
| 13:11 Kinsley | Padrão | 4 Unknown Daisy | 2 Caulry Ella | 65% | 10 | 1º | 3º | ✅ acertou |
| 13:12 Waterford | Padrão | 2 Risk Management | 1 Bisto Misty | 84% | 10 | 3º | 4º | ✅ acertou |
| 13:12 Waterford | Padrão | 6 Mrs Hoffa | 1 Bisto Misty | 83% | 10 | 2º | 4º | ✅ acertou |
| 13:12 Waterford | Padrão | 2 Risk Management | 5 Shantla | 77% | 9 | 3º | 1º | ❌ errou |
| 13:12 Waterford | Padrão | 4 Supporting Raya | 1 Bisto Misty | 70% | 9 | 5º | 4º | ❌ errou |
| 13:12 Waterford | Padrão | 2 Risk Management | 3 Lisnakill Louise | 64% | 9 | 3º | 6º | ✅ acertou |
| 13:12 Waterford | Padrão | 6 Mrs Hoffa | 3 Lisnakill Louise | 64% | 9 | 2º | 6º | ✅ acertou |
| 13:21 Nottingham | Padrão | 2 Invincia Jewel | 1 Sudoky Zoom | 74% | 9 | 3º | 2º | ❌ errou |
| 13:26 Kinsley | Padrão | 2 Hazelgrove Dusk | 3 Highview Roots | 50% | 9 | 3º | 4º | ✅ acertou |
| 13:31 Sheffield | Padrão | 1 Chiltern Dreams | 4 Effernogue Dave | 77% | 9 | 3º | 4º | ✅ acertou |
| 13:41 Kinsley | Padrão | 1 Westfield Wispa | 3 Legendary Queen | 60% | 9 | 2º | 5º | ✅ acertou |
| 13:41 Kinsley | Padrão | 4 Toems Diva | 3 Legendary Queen | 59% | 10 | 1º | 5º | ✅ acertou |
| 13:46 Sheffield | Padrão | 2 Westway Sailor | 1 Skidrow Sophie | 77% | 9 | 1º | 2º | ✅ acertou |
| 13:46 Sheffield | Padrão | 2 Westway Sailor | 6 Nellies Charm | 68% | 10 | 1º | 4º | ✅ acertou |
| 13:47 Waterford | Padrão | 2 Pearse Thecooper | 3 Keplar Suzie | 66% | 9 | 2º | 4º | ✅ acertou |
| 13:47 Waterford | Padrão | 5 Nyro Bolt | 3 Keplar Suzie | 56% | 9 | 3º | 4º | ✅ acertou |
| 13:52 Nottingham | Padrão | 2 Legion Cash Out | 1 Princes Legacy | 81% | 9 | 5º | 3º | ❌ errou |
| 13:52 Nottingham | Padrão | 3 Newinn Rosie | 1 Princes Legacy | 67% | 9 | 1º | 3º | ✅ acertou |
| 13:58 Kinsley | Padrão | 3 Pro Cooper | 5 Drombeg Dolly | 73% | 9 | 6º | 3º | ❌ errou |
| 14:03 Waterford | Padrão | 1 Nyro Nitro | 4 Crack On Tom | 77% | 9 | 2º | 6º | ✅ acertou |
| 14:03 Waterford | Padrão | 6 Slanestown Davy | 4 Crack On Tom | 66% | 9 | 4º | 6º | ✅ acertou |
| 14:03 Waterford | Padrão | 5 Whitewood Echo | 4 Crack On Tom | 66% | 9 | 5º | 6º | ✅ acertou |
| 14:04 Sheffield | Padrão | 2 Lexis Dunganon | 5 Drumdoit Kula | 70% | 9 | 5º | 2º | ❌ errou |
| 14:14 Kinsley | Padrão | 6 Grumpy Baby Dave | 3 Elite Lizzie | 72% | 9 | 2º | 3º | ✅ acertou |
| 14:18 Waterford | Padrão | 3 Giddyup Duchess | 6 Coolemount Ger | 71% | 9 | 3º | 4º | ✅ acertou |
| 14:18 Waterford | Padrão | 1 Almighty Laura | 6 Coolemount Ger | 65% | 10 | 2º | 4º | ✅ acertou |
| 14:36 Towcester | Padrão | 3 Runlike Skippy | 6 Confey Story | 80% | 10 | 1º | 6º | ✅ acertou |
| 14:36 Towcester | Padrão | 4 Brownsdon Max | 6 Confey Story | 62% | 10 | 3º | 6º | ✅ acertou |
| 14:41 Central Park | Padrão | 3 Roseville Icon | 5 Bowes Hill News | 63% | 10 | 4º | 3º | ❌ errou |
| 14:41 Central Park | Padrão | 3 Roseville Icon | 2 Best Miney | 52% | 9 | 4º | 5º | ✅ acertou |
| 14:48 Dunstall Park | Padrão | 4 Ohtheresally | 6 Daring Smurf | 87% | 9 | 1º | 2º | ✅ acertou |
| 14:48 Dunstall Park | Padrão | 5 Ballymac Arbac | 6 Daring Smurf | 80% | 9 | 5º | 2º | ❌ errou |
| 14:48 Dunstall Park | Padrão | 2 Holeinmybucket | 6 Daring Smurf | 74% | 9 | 3º | 2º | ❌ errou |
| 15:03 Limerick | Padrão | 6 Hazelhill Anna | 4 Knockbawn Magic | 74% | 9 | 1º | 6º | ✅ acertou |
| 15:03 Limerick | Padrão | 2 Varra Lasrach | 4 Knockbawn Magic | 65% | 9 | 4º | 6º | ✅ acertou |
| 15:07 Dunstall Park | Padrão | 5 Bluntys Blue Eye | 6 Lynnia Maisie | 62% | 9 | 2º | 4º | ✅ acertou |
| 15:32 Towcester | Padrão | 4 Ruby Blue | 5 Josies Angel | 68% | 9 | 1º | 2º | ✅ acertou |
| 15:41 Limerick | Padrão | 5 Painters Lucy | 3 Coss Junior | 71% | 9 | 5º | 1º | ❌ errou |
| 15:41 Limerick | Padrão | 6 Aqua Magnolia | 2 Hidden Holly | 64% | 9 | 2º | 3º | ✅ acertou |
| 15:57 Central Park | Padrão | 6 Roseville Comet | 4 Harlequin Windy | 80% | 9 | 2º | 5º | ✅ acertou |
| 15:59 Limerick | Padrão | 3 Groovy Marina | 6 Lickadoon Pandy | 73% | 10 | 3º | 4º | ✅ acertou |
| 15:59 Limerick | Padrão | 3 Groovy Marina | 2 Coss Senorita | 70% | 10 | 3º | 2º | ❌ errou |
| 15:59 Limerick | Padrão | 3 Groovy Marina | 4 Thunderin Minnie | 66% | 10 | 3º | 1º | ❌ errou |
| 15:59 Limerick | Padrão | 3 Groovy Marina | 5 Ballygibba Champ | 60% | 10 | 3º | 6º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Slippy Debra | 6 So Its Flash | 88% | 9 | 1º | 4º | ✅ acertou |
| 16:09 Towcester | Padrão | 5 Bellicus Breeze | 4 Ballyclearyflash | 66% | 10 | 2º | 3º | ✅ acertou |
| 16:09 Towcester | Padrão | 3 Speedy Painter | 4 Ballyclearyflash | 57% | 10 | 5º | 3º | ❌ errou |
| 16:16 Central Park | Padrão | 1 Canal River | 3 Rushmoor Rosie | 82% | 9 | 5º | 3º | ❌ errou |
| 16:16 Central Park | Padrão | 4 Ferndale Free | 3 Rushmoor Rosie | 73% | 9 | 4º | 3º | ❌ errou |
| 16:18 Limerick | Padrão | 5 Fast Fit Jewel | 3 Fast Fit Holly | 51% | 9 | 6º | 1º | ❌ errou |
| 16:22 Dunstall Park | Padrão | 4 Aldean Spice | 2 Moulton Melanie | 54% | 9 | 1º | 2º | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Adamant Finn | 6 Clona Bingo | 85% | 9 | 2º | 3º | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Adamant Finn | 5 Bossy Bullet | 80% | 10 | 2º | 5º | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Adamant Finn | 2 Maggie Bombastic | 76% | 10 | 2º | 1º | ❌ errou |
| 16:28 Towcester | Padrão | 2 Maggie Bombastic | 6 Clona Bingo | 65% | 9 | 1º | 3º | ✅ acertou |
| 16:28 Towcester | Padrão | 2 Maggie Bombastic | 5 Bossy Bullet | 56% | 9 | 1º | 5º | ✅ acertou |
| 16:28 Towcester | Padrão | 1 Kingdom Sparkle | 5 Bossy Bullet | 51% | 9 | 4º | 5º | ✅ acertou |
| 16:37 Limerick | Padrão | 1 Gortkelly Hazard | 4 Carrigmore Milo | 60% | 10 | 5º | 1º | ❌ errou |
| 16:37 Limerick | Padrão | 1 Gortkelly Hazard | 3 Snuggie Benny | 52% | 9 | 5º | 2º | ❌ errou |
| 16:47 Towcester | Padrão | 3 Melbury Galaxy | 1 Trapstyle Hope | 77% | 9 | 3º | 5º | ✅ acertou |
| 16:47 Towcester | Padrão | 6 Fierceness | 1 Trapstyle Hope | 70% | 9 | 1º | 5º | ✅ acertou |
| 16:47 Towcester | Padrão | 2 Twominutes Ellie | 5 Turners Sky | 67% | 10 | 4º | 2º | ❌ errou |
| 16:47 Towcester | Padrão | 6 Fierceness | 5 Turners Sky | 66% | 10 | 1º | 2º | ✅ acertou |
| 16:47 Towcester | Padrão | 2 Twominutes Ellie | 4 Vinegarhill Mist | 59% | 9 | 4º | 6º | ✅ acertou |
| 16:53 Central Park | Padrão | 3 Super Trick | 5 Imokilly King | 70% | 10 | 6º | 3º | ❌ errou |
| 16:53 Central Park | Padrão | 3 Super Trick | 6 Hollyoak Speedy | 67% | 9 | 6º | 5º | ❌ errou |
| 16:53 Central Park | Padrão | 4 King Wilson | 5 Imokilly King | 63% | 9 | 2º | 3º | ✅ acertou |
| 16:53 Central Park | Padrão | 4 King Wilson | 6 Hollyoak Speedy | 59% | 9 | 2º | 5º | ✅ acertou |
| 16:53 Central Park | Padrão | 4 King Wilson | 1 Scilly Grace | 52% | 9 | 2º | 4º | ✅ acertou |
| 16:56 Limerick | Padrão | 4 Millmount Socks | 1 Passing Kate | 60% | 9 | 1º | 2º | ✅ acertou |
| 16:59 Dunstall Park | Padrão | 4 Mohican Ruby | 1 Skin Fade | 64% | 9 | 5º | 4º | ❌ errou |
| 17:14 Limerick | Padrão | 6 Riverdale Ash | 5 Carrigmore Finn | 66% | 9 | 1º | 4º | ✅ acertou |
| 17:18 Dunstall Park | Padrão | 1 Goulane Vegas | 3 Swift Helena | 69% | 9 | 2º | 4º | ✅ acertou |
| 17:18 Dunstall Park | Padrão | 6 Skinnylittlemiss | 3 Swift Helena | 57% | 9 | 3º | 4º | ✅ acertou |
| 17:18 Dunstall Park | Padrão | 1 Goulane Vegas | 2 Blazeaway Drip | 56% | 10 | 2º | 5º | ✅ acertou |
| 17:31 Central Park | Padrão | 1 Ballydoyle Boo | 5 Oioi Dannielle | 75% | 10 | 5º | 2º | ❌ errou |
| 17:31 Central Park | Padrão | 1 Ballydoyle Boo | 4 Ivy Hill Ariel | 74% | 10 | 5º | 3º | ❌ errou |
| 17:31 Central Park | Padrão | 1 Ballydoyle Boo | 2 Always Hoffa | 62% | 10 | 5º | 1º | ❌ errou |
| 17:37 Dunstall Park | Padrão | 5 We Dont Know | 6 Lemon Rogue | 75% | 9 | 6º | 2º | ❌ errou |
| 17:37 Dunstall Park | Padrão | 1 Pharis Pearl | 6 Lemon Rogue | 72% | 9 | 1º | 2º | ✅ acertou |
| 17:56 Dunstall Park | Padrão | 2 Moulton Issy | 6 Moulton Jessie | 77% | 9 | 3º | 4º | ✅ acertou |
| 18:26 Hove | Padrão | 2 Ower Cracker | 6 Ballymac Kinga | 63% | 9 | 2º | 5º | ✅ acertou |
| 18:42 Hove | Padrão | 2 Burrows Dilemma | 6 Mustang Bronco | 68% | 9 | 2º | 5º | ✅ acertou |
| 18:46 Valley | Padrão | 6 Crokers Pat | 2 Affleck Henbit | 53% | 9 | 2º | 5º | ✅ acertou |
| 18:48 Monmore | Padrão | 6 Chuckies Angel | 1 Aero Crumpet | 64% | 9 | 2º | 4º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 4 Seamount Joy | 6 Dolls Rose | 78% | 9 | 2º | 6º | ✅ acertou |
| 19:04 Valley | Padrão | 3 Burkos Buster | 4 Hawkfield Irish | 67% | 10 | 4º | 3º | ❌ errou |
| 19:14 Enniscorthy | Padrão | 1 Neds Friend | 5 Chanceme Loads | 91% | 9 | 2º | 6º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 1 Neds Friend | 4 Aoife Thecooper | 83% | 9 | 2º | 5º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 6 Marions Bingo | 5 Chanceme Loads | 81% | 9 | 3º | 6º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 1 Neds Friend | 3 Hillbilly Bambi | 79% | 9 | 2º | 4º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 2 Tobergal Rosie | 5 Chanceme Loads | 79% | 10 | 1º | 6º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 1 Neds Friend | 2 Tobergal Rosie | 73% | 9 | 2º | 1º | ❌ errou |
| 19:27 Newcastle | Padrão | 5 Thanks Magic | 6 Sunnyside Fergie | 55% | 9 | 1º | 3º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 6 Chloes Minute | 3 Battstreet Lady | 81% | 9 | 5º | 2º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 6 Chloes Minute | 5 Poor But Happy | 81% | 10 | 5º | 6º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 6 Chloes Minute | 4 Tagalong Dee | 80% | 9 | 5º | 4º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 1 Related Two | 3 Battstreet Lady | 75% | 9 | 3º | 2º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 1 Related Two | 5 Poor But Happy | 75% | 9 | 3º | 6º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 1 Related Two | 4 Tagalong Dee | 74% | 9 | 3º | 4º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 2 Whitewood Murf | 3 Battstreet Lady | 68% | 9 | 1º | 2º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 6 Chloes Minute | 2 Whitewood Murf | 66% | 10 | 5º | 1º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 1 Related Two | 2 Whitewood Murf | 58% | 9 | 3º | 1º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 4 Tagalong Dee | 3 Battstreet Lady | 52% | 9 | 4º | 2º | ❌ errou |
| 19:42 Valley | Padrão | 1 Wings Of War | 5 Glengar Isla | 85% | 10 | 1º | 3º | ✅ acertou |
| 19:42 Valley | Padrão | 1 Wings Of War | 6 Vixons Lionheart | 84% | 9 | 1º | 6º | ✅ acertou |
| 19:42 Valley | Padrão | 3 Cathals Rock | 5 Glengar Isla | 77% | 10 | 2º | 3º | ✅ acertou |
| 19:42 Valley | Padrão | 3 Cathals Rock | 6 Vixons Lionheart | 76% | 9 | 2º | 6º | ✅ acertou |
| 19:42 Valley | Padrão | 2 Lucky Luciano | 5 Glengar Isla | 63% | 9 | 4º | 3º | ❌ errou |
| 19:42 Valley | Padrão | 2 Lucky Luciano | 6 Vixons Lionheart | 62% | 9 | 4º | 6º | ✅ acertou |
| 19:49 Hove | Padrão | 4 Blarney Roy | 2 Backoftheline | 75% | 10 | 5º | 3º | ❌ errou |
| 19:49 Hove | Padrão | 6 Annadown Jacob | 2 Backoftheline | 63% | 9 | 4º | 3º | ❌ errou |
| 19:56 Monmore | Padrão | 6 Ballymac Prada | 3 Whisky Elsa | 88% | 9 | 2º | 4º | ✅ acertou |
| 19:56 Monmore | Padrão | 6 Ballymac Prada | 1 Zenith Scorpion | 77% | 9 | 2º | 3º | ✅ acertou |
| 19:58 Valley | Padrão | 4 Glory Goodtime | 2 Baggios Spice | 77% | 9 | 1º | 5º | ✅ acertou |
| 19:58 Valley | Padrão | 5 A Touch Of Class | 2 Baggios Spice | 74% | 9 | 4º | 5º | ✅ acertou |
| 19:58 Valley | Padrão | 4 Glory Goodtime | 1 Ashway Granite | 71% | 9 | 1º | 2º | ✅ acertou |
| 19:58 Valley | Padrão | 1 Ashway Granite | 2 Baggios Spice | 57% | 9 | 2º | 5º | ✅ acertou |
| 20:09 Enniscorthy | Padrão | 6 Toker Bridge | 3 Liams Thunder | 68% | 10 | 2º | 4º | ✅ acertou |
| 20:13 Monmore | Padrão | 5 Vampire Bob | 3 Shronedraug Tom | 62% | 9 | 3º | 4º | ✅ acertou |
| 20:19 Newcastle | Padrão | 5 Darcys Dude | 2 Whyaye Mister | 81% | 9 | 5º | 2º | ❌ errou |
| 20:26 Enniscorthy | Padrão | 3 Cant Be Slow | 1 Ballinabola Raya | 80% | 9 | 3º | 6º | ✅ acertou |
| 20:34 Valley | Padrão | 4 Gizmo Mysterious | 2 Hawkfield Jackie | 82% | 9 | 1º | 5º | ✅ acertou |
| 20:34 Valley | Padrão | 4 Gizmo Mysterious | 5 Rollerball | 67% | 10 | 1º | 3º | ✅ acertou |
| 20:34 Valley | Padrão | 4 Gizmo Mysterious | 3 Hawkfield Feral | 65% | 9 | 1º | 4º | ✅ acertou |
| 20:41 Hove | Padrão | 2 Tea For Me | 3 Slick Scout | 77% | 9 | 5º | 1º | ❌ errou |
| 20:41 Hove | Padrão | 2 Tea For Me | 6 Studley Dudley | 71% | 9 | 5º | 2º | ❌ errou |
| 20:41 Hove | Padrão | 2 Tea For Me | 4 Ambiguous | 62% | 9 | 5º | 2º | ❌ errou |
| 20:43 Enniscorthy | Padrão | 2 Elsie Mischief | 3 Running Skip | 76% | 9 | 1º | 6º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 4 Highview Corner | 3 Running Skip | 74% | 9 | 3º | 6º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 2 Elsie Mischief | 6 Kellistown Jet | 66% | 9 | 1º | 5º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 4 Highview Corner | 6 Kellistown Jet | 63% | 9 | 3º | 5º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 4 Highview Corner | 1 Dolls Gold | 53% | 9 | 3º | 4º | ✅ acertou |
| 20:59 Hove | Padrão | 5 Burrows Sonic | 6 Dawncourt Dolly | 61% | 9 | 2º | 3º | ✅ acertou |
| 21:01 Enniscorthy | Padrão | 3 Ravens Lady | 6 Fairy Bridge | 78% | 9 | 2º | 4º | ✅ acertou |
| 21:04 Monmore | Padrão | 4 Aero Fuengi | 3 Kilara Jag | 78% | 9 | 3º | 4º | ✅ acertou |
| 21:22 Shelbourne Park | Padrão | 1 Snazzy Black | 4 Tommys Gift | 79% | 10 | 5º | 3º | ❌ errou |
| 21:28 Newcastle | Padrão | 6 Fabulous Harmony | 5 Toddys Panther | 58% | 10 | 3º | 6º | ✅ acertou |
| 22:02 Shelbourne Park | Padrão | 6 Pauls Pick | 5 Lolos Aki | 76% | 9 | 5º | 6º | ✅ acertou |
| 10:48 Harlow | Padrão | 1 Tapa Torpedo | 2 Fenview Ladygrey | 64% | 10 | 5º | 2º | ❌ errou |
| 11:01 Hove | Padrão | 5 Adalida | 4 Stefans Bomb | 74% | 9 | 4º | 1º | ❌ errou |
| 11:01 Hove | Padrão | 3 Cloheena Rodney | 4 Stefans Bomb | 61% | 9 | 2º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 1 Apache Gem | 6 Pennys Wizzer | 82% | 10 | 4º | 6º | ✅ acertou |
| 11:13 Mullingar | Padrão | 2 Killeshil Callie | 6 Pennys Wizzer | 82% | 9 | 3º | 6º | ✅ acertou |
| 11:13 Mullingar | Padrão | 3 Marinas Rocket | 6 Pennys Wizzer | 80% | 10 | 1º | 6º | ✅ acertou |
| 11:13 Mullingar | Padrão | 1 Apache Gem | 4 Blue Summer | 59% | 10 | 4º | 5º | ✅ acertou |
| 11:13 Mullingar | Padrão | 2 Killeshil Callie | 4 Blue Summer | 58% | 10 | 3º | 5º | ✅ acertou |
| 11:34 Hove | Padrão | 6 Razldazl Royco | 4 Kilkenny Kyteler | 70% | 9 | 4º | 5º | ✅ acertou |
| 11:34 Hove | Padrão | 1 Amazing Force | 4 Kilkenny Kyteler | 60% | 9 | 3º | 5º | ✅ acertou |
| 11:43 Central Park | Padrão | 6 King Iggy | 4 Swift United | 61% | 9 | 4º | 1º | ❌ errou |
| 12:04 Mullingar | Padrão | 2 Trapper Star | 5 Autumn Prince | 59% | 9 | 3º | 2º | ❌ errou |
| 12:12 Harlow | Padrão | 1 Cofam Girl | 5 Coolruss Izzy | 60% | 9 | 1º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Cofam Girl | 3 Stuckonthepuzzle | 51% | 9 | 1º | 3º | ✅ acertou |
| 12:21 Mullingar | Padrão | 5 Rivendell Pixie | 4 Saimer Skyline | 81% | 9 | 2º | 5º | ✅ acertou |
| 12:21 Mullingar | Padrão | 3 Hotshot Shadow | 4 Saimer Skyline | 76% | 9 | 3º | 5º | ✅ acertou |
| 12:21 Mullingar | Padrão | 3 Hotshot Shadow | 6 Careful Prince | 70% | 10 | 3º | 1º | ❌ errou |
| 12:21 Mullingar | Padrão | 2 Breffni Katie | 4 Saimer Skyline | 67% | 9 | 4º | 5º | ✅ acertou |
| 12:21 Mullingar | Padrão | 6 Careful Prince | 4 Saimer Skyline | 57% | 9 | 1º | 5º | ✅ acertou |
| 12:51 Central Park | Padrão | 1 Renaes Girl | 2 Dunbolg Stream | 69% | 10 | 3º | 4º | ✅ acertou |
| 12:54 Mullingar | Padrão | 5 Breffni Sheila | 6 Keanos Magic | 81% | 9 | 5º | 3º | ❌ errou |
| 12:54 Mullingar | Padrão | 5 Breffni Sheila | 2 Balthasar | 66% | 9 | 5º | 1º | ❌ errou |
| 12:54 Mullingar | Padrão | 5 Breffni Sheila | 1 Mad About Rovers | 53% | 9 | 5º | 4º | ❌ errou |
| 13:03 Harlow | Padrão | 3 Velvet Carla | 5 Edermine Magic | 82% | 10 | fora top3 | 5º | ❌ errou |
| 13:08 Central Park | Padrão | 2 Devonshire Lady | 3 Cronody Versa | 85% | 9 | 5º | 6º | ✅ acertou |
| 13:08 Central Park | Padrão | 5 Jumpstart Sarah | 3 Cronody Versa | 82% | 9 | 3º | 6º | ✅ acertou |
| 13:08 Central Park | Padrão | 2 Devonshire Lady | 1 Beach Bar | 80% | 10 | 5º | 4º | ❌ errou |
| 13:08 Central Park | Padrão | 5 Jumpstart Sarah | 1 Beach Bar | 75% | 9 | 3º | 4º | ✅ acertou |
| 13:17 Hove | Padrão | 5 Reefer Madness | 1 Fauna Rae | 80% | 9 | 4º | 3º | ❌ errou |
| 13:17 Hove | Padrão | 6 Airlie Coogee | 1 Fauna Rae | 79% | 9 | 1º | 3º | ✅ acertou |
| 13:17 Hove | Padrão | 4 Punkrock Pitstop | 1 Fauna Rae | 69% | 9 | 5º | 3º | ❌ errou |
| 13:33 Hove | Padrão | 4 Easy Tizzy | 1 Sheer Haze | 55% | 10 | 4º | 1º | ❌ errou |
| 13:42 Central Park | Padrão | 4 Beach Time | 6 Windsor Beauty | 86% | 9 | 1º | 3º | ✅ acertou |
| 13:42 Central Park | Padrão | 2 Hollyoak Bailey | 6 Windsor Beauty | 80% | 9 | 2º | 3º | ✅ acertou |
| 13:42 Central Park | Padrão | 3 Hollyoak Pablo | 6 Windsor Beauty | 76% | 9 | 5º | 3º | ❌ errou |
| 13:54 Harlow | Padrão | 1 Skidrow Jake | 4 Salems Moonshine | 59% | 10 | 3º | 3º | ❌ errou |
| 13:54 Harlow | Padrão | 2 Hes Always Right | 6 Double Errill | 54% | 9 | 2º | fora top3 | ✅ acertou |
| 13:59 Central Park | Padrão | 3 Outdoor Annie | 2 Beach Bonzo | 63% | 10 | 4º | 3º | ❌ errou |
| 14:07 Hove | Padrão | 6 Vegan Warrior | 5 Montalto Ranger | 74% | 9 | 3º | 1º | ❌ errou |
| 14:07 Hove | Padrão | 6 Vegan Warrior | 2 Jess Again | 70% | 9 | 3º | 5º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Amka Bruce | 1 Club Micky | 82% | 9 | 2º | 5º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Amka Bruce | 5 Zebedee Dublin | 76% | 10 | 2º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 4 Fenay Lane | 1 Fruity Licious | 80% | 9 | 2º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 5 Triple Upgrade | 1 Fruity Licious | 79% | 10 | 1º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 5 Triple Upgrade | 2 Kilbarry Limit | 60% | 9 | 1º | 5º | ✅ acertou |
| 14:48 Kinsley | Padrão | 3 Hazelgrove Pixie | 1 Disco Kate | 66% | 9 | 3º | 2º | ❌ errou |
| 15:01 Towcester | Padrão | 4 Vegas Chatter | 1 Skilled Prince | 75% | 9 | 2º | 3º | ✅ acertou |
| 15:01 Towcester | Padrão | 5 Under The Bridge | 1 Skilled Prince | 75% | 10 | 4º | 3º | ❌ errou |
| 15:07 Kinsley | Padrão | 6 Me Birthday | 3 Ballymac Baxter | 72% | 9 | 1º | 3º | ✅ acertou |
| 15:13 Newcastle | Padrão | 1 Good Teddy | 3 Alnwick Nidge | 57% | 9 | 1º | 3º | ✅ acertou |
| 15:13 Newcastle | Padrão | 5 Tammy The Best | 3 Alnwick Nidge | 51% | 9 | 5º | 3º | ❌ errou |
| 15:26 Kinsley | Padrão | 4 Norristown May | 1 Ballymac Dalton | 80% | 9 | 4º | 3º | ❌ errou |
| 15:26 Kinsley | Padrão | 4 Norristown May | 5 Lundhill Alfie | 77% | 10 | 4º | 2º | ❌ errou |
| 15:32 Newcastle | Padrão | 3 Medusa | 6 Easy Oz | 81% | 10 | 6º | 2º | ❌ errou |
| 15:38 Towcester | Padrão | 4 Toomevara Sheera | 3 Highview Conor | 62% | 9 | 1º | 6º | ✅ acertou |
| 15:41 Star Pelaw | Padrão | 6 Phantasma | 4 Cowboy Diego | 75% | 9 | 2º | 1º | ❌ errou |
| 15:41 Star Pelaw | Padrão | 1 Ballyquin Ginny | 5 Applewood Girl | 73% | 9 | 3º | 5º | ✅ acertou |
| 15:41 Star Pelaw | Padrão | 1 Ballyquin Ginny | 4 Cowboy Diego | 58% | 9 | 3º | 1º | ❌ errou |
| 15:44 Kinsley | Padrão | 2 Butts Legend | 5 Amazing Molly | 72% | 10 | 1º | 3º | ✅ acertou |
| 15:44 Kinsley | Padrão | 2 Butts Legend | 4 Grantstown Road | 69% | 10 | 1º | 2º | ✅ acertou |
| 15:57 Towcester | Padrão | 5 Beaming Duke | 2 Scooby Van Gogh | 65% | 9 | 6º | 3º | ❌ errou |
| 15:59 Star Pelaw | Padrão | 5 Keefill Digger | 1 Cherry Darling | 67% | 9 | 1º | 3º | ✅ acertou |
| 15:59 Star Pelaw | Padrão | 5 Keefill Digger | 4 Glenbowen Mabel | 61% | 9 | 1º | 5º | ✅ acertou |
| 16:41 Kinsley | Padrão | 5 Step The Beat | 6 Inky Glow | 68% | 9 | 1º | 5º | ✅ acertou |
| 16:47 Newcastle | Padrão | 5 A Bit Of Ebony | 4 Alnwick Gem | 84% | 10 | 2º | 1º | ❌ errou |
| 16:47 Newcastle | Padrão | 6 Alnwick Barney | 4 Alnwick Gem | 73% | 9 | 5º | 1º | ❌ errou |
| 16:47 Newcastle | Padrão | 5 A Bit Of Ebony | 3 Abit Of Silly | 67% | 9 | 2º | 4º | ✅ acertou |
| 17:06 Newcastle | Padrão | 2 Hardwick Teddy | 4 Greenwell Genuis | 66% | 9 | 1º | 5º | ✅ acertou |
| 17:12 Towcester | Padrão | 1 Clongour Duo | 6 Slaheny Storm | 58% | 9 | 6º | 1º | ❌ errou |
| 17:18 Kinsley | Padrão | 5 Lynnway Again | 6 Crystal Buck | 64% | 10 | 1º | 2º | ✅ acertou |
| 17:43 Newcastle | Padrão | 6 Romeo Elite | 3 Alnwick Megan | 69% | 9 | 3º | 4º | ✅ acertou |
| 17:49 Towcester | Padrão | 1 Monroe Bess | 4 Creative Way | 67% | 9 | 3º | 2º | ❌ errou |
| 17:49 Towcester | Padrão | 6 St Edmunds Dan | 4 Creative Way | 58% | 9 | 1º | 2º | ✅ acertou |
| 17:49 Towcester | Padrão | 1 Monroe Bess | 3 Choices Range | 56% | 9 | 3º | 5º | ✅ acertou |
| 17:51 Harlow | Padrão | 5 Breakaway Bell | 6 The Other Rafa | 84% | 10 | 5º | 2º | ❌ errou |
| 17:51 Harlow | Padrão | 5 Breakaway Bell | 1 Jumbos Mia | 56% | 9 | 5º | 1º | ❌ errou |
| 18:02 Newcastle | Padrão | 6 Drombeg Olive | 5 Jackos Flyte | 74% | 9 | 1º | 6º | ✅ acertou |
| 18:02 Newcastle | Padrão | 3 Stormy Kira | 5 Jackos Flyte | 74% | 9 | 5º | 6º | ✅ acertou |
| 18:02 Newcastle | Padrão | 1 Blackhousehariet | 5 Jackos Flyte | 69% | 9 | 3º | 6º | ✅ acertou |
| 18:02 Newcastle | Padrão | 2 Chips Ahoy | 5 Jackos Flyte | 67% | 9 | 4º | 6º | ✅ acertou |
| 18:08 Dunstall Park | Padrão | 5 Knock Voodoo | 2 Kanturk Rural | 69% | 9 | 1º | 3º | ✅ acertou |
| 18:11 Harlow | Padrão | 4 Foxrock Bell | 5 Shortwood Ally | 81% | 9 | 1º | 3º | ✅ acertou |
| 18:11 Harlow | Padrão | 2 Savanalittlelegs | 5 Shortwood Ally | 78% | 9 | 2º | 3º | ✅ acertou |
| 18:11 Harlow | Padrão | 1 Small But Speedy | 5 Shortwood Ally | 67% | 9 | 4º | 3º | ❌ errou |
| 18:11 Harlow | Padrão | 2 Savanalittlelegs | 1 Small But Speedy | 64% | 9 | 2º | 4º | ✅ acertou |
| 10:26 Thurles | Padrão | 1 Dafairatshinrone | 4 Botswana Jewel | 70% | 9 | 1º | 3º | ✅ acertou |
| 10:26 Thurles | Padrão | 1 Dafairatshinrone | 5 Cabra Flash | 66% | 10 | 1º | 6º | ✅ acertou |
| 10:26 Thurles | Padrão | 2 Millsy | 4 Botswana Jewel | 59% | 9 | 5º | 3º | ❌ errou |
| 10:26 Thurles | Padrão | 2 Millsy | 5 Cabra Flash | 54% | 9 | 5º | 6º | ✅ acertou |
| 10:32 Doncaster | Padrão | 4 Busy Cailin | 6 Keefill Bandit | 64% | 10 | 5º | 6º | ✅ acertou |
| 10:32 Doncaster | Padrão | 5 Redbrick Beckham | 6 Keefill Bandit | 52% | 9 | 3º | 6º | ✅ acertou |
| 10:41 Thurles | Padrão | 6 Rathfalla Salah | 1 Tonagha Scally | 77% | 9 | 1º | 6º | ✅ acertou |
| 10:41 Thurles | Padrão | 2 Bull Run Buggy | 1 Tonagha Scally | 73% | 10 | 2º | 6º | ✅ acertou |
| 10:57 Thurles | Padrão | 1 Too Easy | 2 Tonagha Cabra | 85% | 10 | 2º | 3º | ✅ acertou |
| 10:57 Thurles | Padrão | 1 Too Easy | 5 Rosmult Shorty | 80% | 9 | 2º | 5º | ✅ acertou |
| 10:57 Thurles | Padrão | 4 Cabra Rambo | 5 Rosmult Shorty | 71% | 9 | 6º | 5º | ❌ errou |
| 11:34 Monmore | Padrão | 5 Green Road | 6 Winterfield Star | 78% | 9 | 1º | 4º | ✅ acertou |
| 11:34 Monmore | Padrão | 5 Green Road | 2 Dashgrove Posh | 72% | 9 | 1º | 6º | ✅ acertou |
| 11:34 Monmore | Padrão | 5 Green Road | 3 Tickets Bang | 65% | 10 | 1º | 5º | ✅ acertou |
| 11:34 Monmore | Padrão | 1 Blessed Star | 2 Dashgrove Posh | 59% | 9 | 2º | 6º | ✅ acertou |
| 11:38 Doncaster | Padrão | 1 Pulleen Princess | 2 Abigail Surprise | 74% | 10 | 3º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 5 Droopys Podium | 2 Abigail Surprise | 64% | 9 | 1º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Zari Sam | 2 Abigail Surprise | 59% | 10 | 4º | 5º | ✅ acertou |
| 11:43 Romford | Padrão | 3 Bedrock Pearl | 4 Icecool Pestana | 79% | 9 | 2º | 4º | ✅ acertou |
| 11:45 Thurles | Padrão | 3 Cabra Keiser | 2 Cash Out Lad | 76% | 9 | 2º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 6 Aero Whisper | 5 Soap Box Surfer | 73% | 10 | 1º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Aero Whisper | 1 Rosshill Tina | 64% | 9 | 1º | 6º | ✅ acertou |
| 12:04 Thurles | Padrão | 3 Lisdaleen Mona | 2 Ebonys Music | 73% | 10 | 4º | 1º | ❌ errou |
| 12:04 Thurles | Padrão | 3 Lisdaleen Mona | 4 Holiday Robin | 72% | 9 | 4º | 6º | ✅ acertou |
| 12:21 Thurles | Padrão | 1 Giddyup Cash | 2 Bull Run Bean | 69% | 9 | 4º | 5º | ✅ acertou |
| 12:26 Monmore | Padrão | 3 Prove Em Wrong | 2 Heaven Reversed | 57% | 10 | 3º | 5º | ✅ acertou |
| 12:29 Doncaster | Padrão | 2 Skidrow Luna | 6 China Des | 71% | 9 | 1º | 3º | ✅ acertou |
| 12:38 Thurles | Padrão | 4 Ridge Hill | 1 Coosane Holly | 59% | 9 | 2º | 5º | ✅ acertou |
| 13:19 Doncaster | Padrão | 6 Mustang Mile | 2 Qwerty | 72% | 9 | 1º | 6º | ✅ acertou |
| 13:26 Romford | Padrão | 1 Pin Point | 4 Bubbly Queenie | 80% | 9 | 4º | 5º | ✅ acertou |
| 13:26 Romford | Padrão | 6 Kilara Zach | 4 Bubbly Queenie | 73% | 9 | 3º | 5º | ✅ acertou |
| 13:33 Monmore | Padrão | 1 Hollywell Cookie | 2 Romantic Love | 73% | 9 | 3º | 1º | ❌ errou |
| 13:33 Monmore | Padrão | 1 Hollywell Cookie | 4 Yama Wizard | 72% | 9 | 3º | 4º | ✅ acertou |
| 13:33 Monmore | Padrão | 5 Peace O Mind | 2 Romantic Love | 63% | 9 | 5º | 1º | ❌ errou |
| 14:18 Towcester | Padrão | 6 Ashway Marshy | 5 Mums Image | 86% | 10 | 6º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 2 Flickering Belle | 5 Mums Image | 83% | 9 | 2º | 4º | ✅ acertou |
| 14:18 Towcester | Padrão | 6 Ashway Marshy | 1 Trumpers Derek | 82% | 9 | 6º | 3º | ❌ errou |
| 14:18 Towcester | Padrão | 6 Ashway Marshy | 4 Miss Akindamagic | 74% | 10 | 6º | 5º | ❌ errou |
| 14:18 Towcester | Padrão | 3 Fabulous Donna | 5 Mums Image | 70% | 9 | 1º | 4º | ✅ acertou |
| 14:18 Towcester | Padrão | 4 Miss Akindamagic | 5 Mums Image | 69% | 9 | 5º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 1 Trumpers Derek | 5 Mums Image | 58% | 10 | 3º | 4º | ✅ acertou |
| 14:18 Towcester | Padrão | 6 Ashway Marshy | 2 Flickering Belle | 56% | 9 | 6º | 2º | ❌ errou |
| 14:26 Youghal | Padrão | 6 Warriors Way | 3 Lucky Steen | 62% | 10 | 6º | 4º | ❌ errou |
| 14:26 Youghal | Padrão | 6 Warriors Way | 2 Whitty Island | 59% | 9 | 6º | 3º | ❌ errou |
| 14:26 Youghal | Padrão | 1 Canvas Holly | 2 Whitty Island | 59% | 9 | 2º | 3º | ✅ acertou |
| 14:28 Newcastle | Padrão | 2 Onyago Kathy | 5 Solway Pearl | 75% | 9 | 6º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 1 Bullyz Girl | 5 Solway Pearl | 65% | 9 | 2º | 1º | ❌ errou |
| 14:58 Towcester | Padrão | 6 Knockard Joe | 5 Benjamin Barclay | 73% | 9 | 2º | 1º | ❌ errou |
| 15:03 Youghal | Padrão | 3 Castlerock Abby | 5 Knockglass Sonic | 52% | 9 | 6º | 1º | ❌ errou |
| 15:08 Newcastle | Padrão | 1 Slingshot Nessy | 3 Abit Of Mason | 73% | 10 | 4º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 6 Charlies Top Gun | 3 Abit Of Mason | 60% | 10 | 3º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 4 Fabulous Leona | 3 Abit Of Mason | 55% | 10 | 5º | 6º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Ballyea Hope | 4 Fabulous Leia | 62% | 9 | 2º | 4º | ✅ acertou |
| 15:48 Newcastle | Padrão | 4 Rebel Euro | 1 Salahs The Goat | 68% | 9 | 5º | 3º | ❌ errou |
| 15:48 Newcastle | Padrão | 4 Rebel Euro | 6 Alnwick Tina | 50% | 9 | 5º | 6º | ✅ acertou |
| 15:59 Youghal | Padrão | 3 Affane Fanta | 6 Witches Venus | 55% | 10 | 6º | 2º | ❌ errou |
| 16:08 Newcastle | Padrão | 4 False Step | 6 Romeo Mig | 73% | 9 | 2º | 6º | ✅ acertou |
| 16:28 Newcastle | Padrão | 1 Fine By Me | 2 Orchid Simone | 73% | 10 | 4º | 6º | ✅ acertou |
| 16:48 Newcastle | Padrão | 4 Swift King | 6 Solway Ernie | 73% | 9 | 1º | fora top3 | ✅ acertou |
| 16:48 Newcastle | Padrão | 1 Nanna Betty | 6 Solway Ernie | 54% | 9 | 4º | fora top3 | ✅ acertou |
| 16:58 Towcester | Padrão | 5 Onthemissinglist | 6 Holmleigh Gill | 69% | 9 | 2º | 6º | ✅ acertou |
| 17:08 Newcastle | Padrão | 3 Blackhouse Sadie | 1 Alnwick Teeny | 78% | 10 | 5º | 3º | ❌ errou |
| 17:08 Newcastle | Padrão | 6 Lexis Bullet | 1 Alnwick Teeny | 69% | 10 | 6º | 3º | ❌ errou |
| 17:18 Towcester | Padrão | 1 Trapstyle Pasha | 5 Denvers Boy | 77% | 9 | 1º | 5º | ✅ acertou |
| 17:18 Towcester | Padrão | 3 Doohoma Sam | 5 Denvers Boy | 70% | 9 | 2º | 5º | ✅ acertou |
| 17:18 Towcester | Padrão | 1 Trapstyle Pasha | 3 Doohoma Sam | 59% | 9 | 1º | 2º | ✅ acertou |
| 17:24 Newcastle | Padrão | 3 Strictly Alexis | 6 Fruity Sprite | 61% | 9 | 3º | 6º | ✅ acertou |
| 17:36 Towcester | Padrão | 2 Mustang Razor | 1 Trapstyle Happy | 76% | 9 | 1º | 3º | ✅ acertou |
| 17:43 Newcastle | Padrão | 4 Fabulous Kimiko | 5 Mustang On Fire | 64% | 9 | 1º | 4º | ✅ acertou |
| 17:50 Central Park | Padrão | 2 Insane Marshall | 5 Mister Bojangles | 73% | 9 | 3º | 4º | ✅ acertou |
| 17:50 Central Park | Padrão | 2 Insane Marshall | 6 Seefin Top | 58% | 9 | 3º | 1º | ❌ errou |
| 18:01 Newcastle | Padrão | 3 Strictly Nancy | 6 Wraysbury Sunset | 73% | 9 | 1º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 1 Malt Sally | 6 Wraysbury Sunset | 72% | 9 | 3º | 5º | ✅ acertou |
| 18:10 Central Park | Padrão | 5 Pretty Epic | 1 Deelish Nice | 59% | 9 | 1º | 4º | ✅ acertou |
| 18:14 Monmore | Padrão | 2 Ballymac Dixie | 6 Whisky Hunter | 68% | 9 | 4º | 2º | ❌ errou |
| 18:21 Star Pelaw | Padrão | 2 Witton Gucci | 5 Spy Master | 80% | 9 | 1º | 5º | ✅ acertou |
| 18:21 Star Pelaw | Padrão | 2 Witton Gucci | 1 Cockneys Crafty | 68% | 9 | 1º | 3º | ✅ acertou |
| 18:26 Hove | Padrão | 6 Epic Hawk | 1 Bayern Bullet | 79% | 9 | 1º | 4º | ✅ acertou |
| 18:26 Hove | Padrão | 4 Bubbly Charmer | 1 Bayern Bullet | 60% | 10 | 3º | 4º | ✅ acertou |
| 18:29 Doncaster | Padrão | 1 Grovenor Sophie | 5 Caseys Dylan | 72% | 9 | 2º | 4º | ✅ acertou |
| 18:29 Doncaster | Padrão | 3 Grumpy Amber | 5 Caseys Dylan | 66% | 9 | 3º | 4º | ✅ acertou |
| 18:43 Valley | Padrão | 6 Battle Taylor | 3 Antons Anna | 65% | 9 | 6º | 4º | ❌ errou |
| 18:43 Valley | Padrão | 6 Battle Taylor | 5 Cashback Express | 61% | 9 | 6º | 2º | ❌ errou |
| 18:46 Hove | Padrão | 6 Burrows Fizz | 3 Gingers Ada | 58% | 10 | 3º | 6º | ✅ acertou |
| 19:02 Valley | Padrão | 4 Trionas Tangle | 1 Burgess Julie | 80% | 9 | 4º | 3º | ❌ errou |
| 19:02 Valley | Padrão | 4 Trionas Tangle | 2 Ashway Danny | 78% | 9 | 4º | 1º | ❌ errou |
| 19:02 Valley | Padrão | 4 Trionas Tangle | 3 Shes Dramatic | 77% | 9 | 4º | 2º | ❌ errou |
| 19:08 Yarmouth | Padrão | 1 Westway Buzz | 4 Hecrossedthesea | 71% | 9 | 1º | 4º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Headford Rose | 5 American Aray | 80% | 9 | 2º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Headford Rose | 2 Oldtrafford Girl | 64% | 9 | 2º | 4º | ✅ acertou |
| 19:34 Valley | Padrão | 4 Badminton Mahler | 5 Hawkfield Hugo | 70% | 10 | 3º | 5º | ✅ acertou |
| 19:34 Valley | Padrão | 3 Ashway Dolly | 5 Hawkfield Hugo | 70% | 9 | 4º | 5º | ✅ acertou |
| 19:34 Valley | Padrão | 2 Taylors Magic | 5 Hawkfield Hugo | 64% | 9 | 2º | 5º | ✅ acertou |
| 19:34 Valley | Padrão | 3 Ashway Dolly | 2 Taylors Magic | 56% | 9 | 4º | 2º | ❌ errou |
| 19:46 Hove | Padrão | 4 Cloheena Boyce | 1 Move Over Eva | 58% | 9 | 4º | 3º | ❌ errou |
| 10:11 Valley | Padrão | 4 No Dont Panic | 2 Most Dapper | 82% | 9 | 2º | 5º | ✅ acertou |
| 10:11 Valley | Padrão | 5 Hawkfield Zoom | 2 Most Dapper | 75% | 9 | 3º | 5º | ✅ acertou |
| 10:11 Valley | Padrão | 4 No Dont Panic | 6 Hawkfield Tweeny | 74% | 10 | 2º | 4º | ✅ acertou |
| 10:26 Valley | Padrão | 5 Hawkfield Zippy | 4 Flomur Smokie | 73% | 9 | 2º | 4º | ✅ acertou |
| 10:26 Valley | Padrão | 5 Hawkfield Zippy | 1 Captainannie | 72% | 9 | 2º | 1º | ❌ errou |
| 10:41 Valley | Padrão | 4 Kansas City Life | 5 Livingonaprayer | 80% | 10 | 1º | 4º | ✅ acertou |
| 10:41 Valley | Padrão | 2 Spice Bag | 5 Livingonaprayer | 79% | 9 | 3º | 4º | ✅ acertou |
| 10:48 Doncaster | Padrão | 1 Cricket Bank | 6 Swift Homer | 60% | 10 | 1º | 5º | ✅ acertou |
| 11:04 Doncaster | Padrão | 4 Rebel Vienna | 1 Duggies Flyboy | 59% | 9 | 4º | 1º | ❌ errou |
| 11:04 Doncaster | Padrão | 1 Duggies Flyboy | 6 Ketchup On Me | 54% | 9 | 1º | 2º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 2 Somersham Wolf | 1 Naphill | 77% | 10 | 3º | 6º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 3 Murrow Catatumbo | 1 Naphill | 68% | 10 | 5º | 6º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Daisy | 1 Magical Boss | 70% | 9 | 2º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 5 Cyclers Deran | 4 Kelseys Velma | 65% | 10 | 2º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 1 Zesty Blueberry | 4 Kelseys Velma | 60% | 9 | 3º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 3 Balmoral Lacy | 4 Kelseys Velma | 50% | 10 | 1º | 4º | ✅ acertou |
| 11:29 Valley | Padrão | 4 Crokers Grayson | 2 Baggios Dilemma | 65% | 9 | 3º | 4º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Redbrick Beyonce | 1 Droopys Trendy | 71% | 9 | 2º | 3º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Redbrick Beyonce | 4 Tromora Cherish | 60% | 9 | 2º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 2 Water Diviner | 1 Droopys Trendy | 54% | 9 | 4º | 3º | ❌ errou |
| 11:52 Yarmouth | Padrão | 3 Cansherun | 1 Followdelite | 68% | 9 | 1º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 5 Cill Dubh Cohal | 4 Rollover Lucy | 81% | 9 | 4º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 3 Roanna Smiley | 4 Rollover Lucy | 75% | 9 | 2º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 6 Taxi Joe | 4 Rollover Lucy | 63% | 9 | 1º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 2 Kippagh Epic | 4 Rollover Lucy | 62% | 9 | 3º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 2 Harlequin Eugene | 4 Danielles Lass | 87% | 9 | 1º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 5 Silver Thread | 4 Danielles Lass | 78% | 9 | 3º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 2 Harlequin Eugene | 3 Nanna Jean | 69% | 9 | 1º | 4º | ✅ acertou |
| 12:12 Doncaster | Padrão | 4 Da President | 6 Easy Who | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:12 Doncaster | Padrão | 1 Tommys Dolly | 6 Easy Who | 51% | 9 | 2º | 4º | ✅ acertou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 1 Pandy Daffy | 88% | 9 | 4º | 3º | ❌ errou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 5 Hawkfield Beebee | 75% | 9 | 4º | 2º | ❌ errou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 2 Sunnybank Fox | 54% | 10 | 4º | 1º | ❌ errou |
| 12:26 Yarmouth | Padrão | 4 Murrow Tambora | 1 Jinksy Lass | 69% | 9 | 2º | 4º | ✅ acertou |
| 12:26 Yarmouth | Padrão | 4 Murrow Tambora | 2 Trip No Bother | 67% | 9 | 2º | 6º | ✅ acertou |
| 12:54 Valley | Padrão | 3 Roseberry Beanri | 5 Flomur Fiona | 65% | 9 | 2º | 5º | ✅ acertou |
| 13:12 Valley | Padrão | 5 Tagalong Bucko | 3 Crokers Procecco | 60% | 9 | 4º | 5º | ✅ acertou |
| 13:17 Yarmouth | Padrão | 6 Queen Gracie | 3 Fastnet Ranger | 72% | 9 | 2º | 5º | ✅ acertou |
| 13:33 Yarmouth | Padrão | 4 Crypto Wallet | 3 Bingo Jean | 56% | 9 | 3º | 4º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Brendas Bluebell | 1 Farneys Mabel | 73% | 10 | 1º | 3º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Brendas Bluebell | 6 Fleetwood Breeze | 59% | 9 | 1º | 6º | ✅ acertou |
| 14:41 Hove | Padrão | 6 Sly Ash | 1 We Are Leeds | 67% | 9 | 2º | 4º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 5 Ballymac Connery | 80% | 9 | 1º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 4 Parkview Jack | 5 Ballymac Connery | 75% | 9 | 4º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 3 Brentfordpenguin | 5 Ballymac Connery | 70% | 9 | 2º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 3 Brentfordpenguin | 63% | 9 | 1º | 2º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 4 Parkview Jack | 57% | 9 | 1º | 4º | ✅ acertou |
| 15:01 Hove | Padrão | 3 Southafrikka | 6 Mr Dreamaker | 76% | 10 | 4º | 6º | ✅ acertou |
| 15:01 Hove | Padrão | 3 Southafrikka | 5 Courty Ash | 65% | 9 | 4º | 3º | ❌ errou |
| 15:01 Hove | Padrão | 5 Courty Ash | 6 Mr Dreamaker | 63% | 9 | 3º | 6º | ✅ acertou |
| 11:09 Newcastle | Padrão | 3 Santas Hurricane | 5 Lightfoot Lass | 81% | 9 | 5º | 3º | ❌ errou |
| 11:09 Newcastle | Padrão | 6 Alnwick River | 5 Lightfoot Lass | 80% | 9 | 1º | 3º | ✅ acertou |
| 11:09 Newcastle | Padrão | 3 Santas Hurricane | 1 Whitehills Magic | 67% | 10 | 5º | 2º | ❌ errou |
| 11:18 Sheffield | Padrão | 2 Chiltern Dreams | 6 Catunda Sniper | 83% | 9 | 1º | 5º | ✅ acertou |
| 11:34 Sheffield | Padrão | 1 Desconhecido | 4 Desconhecido | 79% | 9 | 2º | 4º | ✅ acertou |
| 11:34 Sheffield | Padrão | 3 Desconhecido | 5 Desconhecido | 69% | 9 | 1º | 5º | ✅ acertou |
| 11:34 Sheffield | Padrão | 1 Desconhecido | 6 Desconhecido | 56% | 10 | 2º | 6º | ✅ acertou |
| 11:43 Newcastle | Padrão | 6 Drombeg Nova | 5 Southwind Joy | 67% | 9 | 4º | 1º | ❌ errou |
| 11:43 Newcastle | Padrão | 3 A Bit Of Trudy | 5 Southwind Joy | 66% | 9 | 6º | 1º | ❌ errou |
| 11:45 Tralee | Padrão | 3 Steeple Rd Rhys | 2 Marlon Brandog | 55% | 9 | 2º | fora top3 | ✅ acertou |
| 12:09 Sheffield | Padrão | 5 Desconhecido | 4 Desconhecido | 70% | 9 | 3º | 6º | ✅ acertou |
| 12:09 Sheffield | Padrão | 6 Desconhecido | 1 Desconhecido | 69% | 9 | 4º | 2º | ❌ errou |
| 12:09 Sheffield | Padrão | 2 Desconhecido | 4 Desconhecido | 63% | 9 | 1º | 6º | ✅ acertou |
| 12:09 Sheffield | Padrão | 6 Desconhecido | 4 Desconhecido | 51% | 9 | 4º | 6º | ✅ acertou |
| 12:18 Newcastle | Padrão | 6 Desconhecido | 2 Desconhecido | 85% | 10 | 4º | 1º | ❌ errou |
| 12:18 Newcastle | Padrão | 5 Desconhecido | 2 Desconhecido | 79% | 9 | 2º | 1º | ❌ errou |
| 12:18 Newcastle | Padrão | 3 Desconhecido | 2 Desconhecido | 75% | 10 | 5º | 1º | ❌ errou |
| 12:26 Sheffield | Padrão | 3 Frantic Friday | 4 Conlig Boy | 62% | 9 | 2º | 4º | ✅ acertou |
| 12:26 Sheffield | Padrão | 5 Timeless Truth | 4 Conlig Boy | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:42 Sheffield | Padrão | 4 Desconhecido | 2 Desconhecido | 85% | 9 | 1º | 2º | ✅ acertou |
| 12:42 Sheffield | Padrão | 6 Desconhecido | 2 Desconhecido | 77% | 9 | 3º | 2º | ❌ errou |
| 12:51 Newcastle | Padrão | 3 Desconhecido | 6 Desconhecido | 58% | 9 | 5º | 1º | ❌ errou |
| 12:59 Sheffield | Padrão | 6 Muldona Diamond | 1 Drumdoit Rosie | 81% | 9 | 2º | 4º | ✅ acertou |
| 13:12 Tralee | Padrão | 3 Outer Banks | 1 Riverfield Best | 84% | 9 | 1º | fora top3 | ✅ acertou |
| 13:12 Tralee | Padrão | 3 Outer Banks | 4 Jasons Hope | 65% | 9 | 1º | 2º | ✅ acertou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 2 Desconhecido | 79% | 9 | 2º | 3º | ✅ acertou |
| 13:17 Sheffield | Padrão | 3 Desconhecido | 2 Desconhecido | 71% | 9 | 4º | 3º | ❌ errou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 3 Desconhecido | 61% | 9 | 2º | 4º | ✅ acertou |
| 13:17 Sheffield | Padrão | 6 Desconhecido | 2 Desconhecido | 58% | 9 | 5º | 3º | ❌ errou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 5 Desconhecido | 58% | 9 | 2º | 1º | ❌ errou |
| 13:26 Newcastle | Padrão | 1 Desconhecido | 4 Desconhecido | 56% | 9 | 1º | 4º | ✅ acertou |
| 13:29 Tralee | Padrão | 6 Flashing Inferno | 4 Dark Princess | 79% | 10 | fora top3 | fora top3 | — |
| 13:49 Valley | Padrão | 1 Desconhecido | 2 Desconhecido | 84% | 10 | 2º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 3 Desconhecido | 2 Desconhecido | 82% | 10 | 1º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Desconhecido | 2 Desconhecido | 64% | 10 | 3º | 4º | ✅ acertou |
| 13:51 Sheffield | Padrão | 1 Catunda Sydney | 6 Easy Next One | 60% | 9 | 2º | fora top3 | ✅ acertou |
| 13:59 Newcastle | Padrão | 3 Blackhouse Bolt | 6 Swift Hairy | 68% | 9 | 4º | 2º | ❌ errou |
| 13:59 Newcastle | Padrão | 5 Wraysbury Artist | 6 Swift Hairy | 50% | 9 | 5º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 6 Tri Bella | 4 Ballyhealy Zip | 82% | 9 | 5º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 4 Ballyhealy Zip | 82% | 10 | 1º | 2º | ✅ acertou |
| 14:08 Valley | Padrão | 1 Crokers Sun | 4 Ballyhealy Zip | 81% | 9 | 3º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 2 Random Vicky | 3 Hawkfield Jackie | 81% | 9 | 4º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 6 Tri Bella | 3 Hawkfield Jackie | 72% | 9 | 5º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 3 Hawkfield Jackie | 72% | 9 | 1º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 1 Crokers Sun | 51% | 9 | 1º | 3º | ✅ acertou |
| 14:14 Newcastle | Padrão | 6 Crokers Mimi | 3 Stormy Vegas | 75% | 9 | 1º | 6º | ✅ acertou |
| 14:14 Newcastle | Padrão | 6 Crokers Mimi | 2 Blackhouse Silly | 73% | 10 | 1º | 4º | ✅ acertou |
| 14:14 Newcastle | Padrão | 5 Five Alley Macy | 3 Stormy Vegas | 61% | 9 | 3º | 6º | ✅ acertou |
| 14:23 Romford | Padrão | 3 Jan Jan | 1 Bloos Mr Maguire | 75% | 9 | 2º | 1º | ❌ errou |
| 14:26 Valley | Padrão | 4 Hawkfield Elvis | 2 Ashway Granite | 68% | 10 | 1º | 2º | ✅ acertou |
| 14:26 Valley | Padrão | 4 Hawkfield Elvis | 1 Da Pickpocket | 59% | 9 | 1º | fora top3 | ✅ acertou |
| 10:32 Harlow | Padrão | 2 Gothic Lucretia | 3 Salems Sambuca | 68% | 9 | 2º | 4º | ✅ acertou |
| 10:32 Harlow | Padrão | 2 Gothic Lucretia | 1 Harriestown Kate | 66% | 10 | 2º | 1º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 6 One Lulu | 83% | 9 | 5º | 2º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 5 Abigails Magpie | 74% | 9 | 5º | 4º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 3 Chiltern Emmie | 71% | 9 | 5º | 1º | ❌ errou |
| 10:57 Kilkenny | Padrão | 5 Abigails Magpie | 6 One Lulu | 63% | 9 | 4º | 2º | ❌ errou |
| 11:03 Monmore | Padrão | 4 Aero Deploy | 3 Southwood Jake | 66% | 9 | 6º | 5º | ❌ errou |
| 11:13 Kilkenny | Padrão | 6 Florican Bucko | 5 Sum It Up | 75% | 9 | 4º | 5º | ✅ acertou |
| 11:13 Kilkenny | Padrão | 4 Kevinsfort Gun | 5 Sum It Up | 65% | 10 | 3º | 5º | ✅ acertou |
| 11:14 Kinsley | Padrão | 2 Hazelgrove Sara | 4 Ballymac Beau | 73% | 9 | 6º | 5º | ❌ errou |
| 11:19 Monmore | Padrão | 2 Longacres Senna | 5 Aero Sonny | 72% | 9 | 1º | 5º | ✅ acertou |
| 11:21 Harlow | Padrão | 5 Catunda Alex | 6 Westfield Aida | 61% | 10 | 1º | 4º | ✅ acertou |
| 11:21 Harlow | Padrão | 3 Fagans Flame | 6 Westfield Aida | 59% | 10 | 3º | 4º | ✅ acertou |
| 11:30 Kinsley | Padrão | 1 Jennywins | 2 Highview Arrow | 81% | 10 | 3º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 5 Romantic River | 2 Highview Arrow | 76% | 10 | 4º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 3 Hazelgrove Dawn | 2 Highview Arrow | 68% | 10 | 2º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 4 Swift Often | 2 Highview Arrow | 60% | 10 | 5º | 1º | ❌ errou |
| 11:36 Monmore | Padrão | 1 Dashgrove Posh | 5 Roulette | 62% | 9 | 2º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 2 Moaning Simone | 3 Fortunate Rose | 67% | 9 | 1º | 3º | ✅ acertou |
| 11:41 Nottingham | Padrão | 5 Rathcoole Reds | 4 Broomfleet Flyer | 74% | 9 | 2º | 4º | ✅ acertou |
| 11:41 Nottingham | Padrão | 5 Rathcoole Reds | 3 Hollywell Flint | 60% | 9 | 2º | 5º | ✅ acertou |
| 11:46 Kinsley | Padrão | 2 Grovenor Bigsox | 6 De Girl Annie | 81% | 9 | 3º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 4 First Dates | 6 Betrayl | 67% | 9 | 3º | 2º | ❌ errou |
| 11:54 Harlow | Padrão | 6 Olwinn Jackson | 4 Oak Grove Thor | 79% | 10 | 2º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 2 Soldeu | 4 Oak Grove Thor | 74% | 9 | 3º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 5 Likely Lads | 4 Oak Grove Thor | 72% | 9 | 4º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 3 Salems Sangria | 4 Oak Grove Thor | 65% | 10 | 1º | 6º | ✅ acertou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 1 Scuba Stevie | 73% | 9 | 2º | 1º | ❌ errou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 4 Highview Roots | 64% | 9 | 2º | 4º | ✅ acertou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 6 Sporting Buchan | 56% | 9 | 2º | 5º | ✅ acertou |
| 12:04 Kilkenny | Padrão | 1 Hillroad Melia | 2 Chiltern Jasmine | 83% | 9 | 1º | 3º | ✅ acertou |
| 12:09 Monmore | Padrão | 1 Aero Bluebell | 6 Noduff Delta | 81% | 9 | 2º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Maxgrove Diamond | 1 Rathmeehan Honey | 71% | 9 | 5º | 2º | ❌ errou |
| 12:12 Harlow | Padrão | 2 Maxgrove Diamond | 5 Doggy Parton | 57% | 10 | 5º | 4º | ❌ errou |
| 12:20 Kinsley | Padrão | 4 Swift Charlotte | 5 Bens Nellie | 65% | 10 | 1º | 4º | ✅ acertou |
| 12:20 Kinsley | Padrão | 6 Swift Lambada | 5 Bens Nellie | 58% | 9 | 5º | 4º | ❌ errou |
| 12:21 Kilkenny | Padrão | 6 Ring Bridget | 2 Abigails Alfie | 80% | 9 | 1º | 3º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 3 Kits Choice | 2 Abigails Alfie | 70% | 9 | 2º | 3º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 5 Comer Margo | 1 Larkins Freya | 69% | 9 | 4º | 5º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 5 Comer Margo | 2 Abigails Alfie | 60% | 10 | 4º | 3º | ❌ errou |
| 12:26 Monmore | Padrão | 4 Sheerans Boy | 1 Catunda Apollo | 73% | 9 | 1º | 5º | ✅ acertou |
| 12:29 Harlow | Padrão | 3 Ravestock Nancy | 6 Tis The Time | 74% | 10 | 1º | 5º | ✅ acertou |
| 12:29 Harlow | Padrão | 3 Ravestock Nancy | 4 Mallogs Reba | 74% | 10 | 1º | 3º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 5 Feed Me Cadburys | 2 Hillroad Bandit | 64% | 10 | 1º | 3º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 3 Kiltegan Lucy | 2 Hillroad Bandit | 62% | 9 | 6º | 3º | ❌ errou |
| 12:46 Harlow | Padrão | 2 Adamant Breeze | 6 Sine Nomine | 71% | 9 | 6º | 4º | ❌ errou |
| 12:46 Harlow | Padrão | 1 Fenview Ladygrey | 6 Sine Nomine | 62% | 9 | 2º | 4º | ✅ acertou |
| 12:46 Harlow | Padrão | 3 Minnies Daria | 6 Sine Nomine | 58% | 9 | 5º | 4º | ❌ errou |
| 12:54 Kilkenny | Padrão | 4 Comer Zero | 2 Feed Me Pickles | 81% | 9 | 3º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 5 Swift Zip | 2 Feed Me Pickles | 76% | 9 | 5º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 3 A Lucky Rover | 2 Feed Me Pickles | 73% | 9 | 1º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 4 Comer Zero | 1 Brostaigh Daisy | 66% | 10 | 3º | 4º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 6 Scotrath Wiseone | 2 Feed Me Pickles | 65% | 9 | 2º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 5 Swift Zip | 1 Brostaigh Daisy | 59% | 9 | 5º | 4º | ❌ errou |
| 12:54 Kilkenny | Padrão | 3 A Lucky Rover | 1 Brostaigh Daisy | 54% | 10 | 1º | 4º | ✅ acertou |
| 12:59 Monmore | Padrão | 5 Englewood | 4 Cazzers Margo | 75% | 10 | 1º | 3º | ✅ acertou |
| 12:59 Monmore | Padrão | 6 Stackemup Polly | 4 Cazzers Margo | 65% | 9 | 2º | 3º | ✅ acertou |
| 13:03 Harlow | Padrão | 1 Swift Waffle | 6 Smiling Ollie | 59% | 9 | 3º | 2º | ❌ errou |
| 13:06 Nottingham | Padrão | 1 Tromora Jenny | 4 Headford Tara | 60% | 9 | 1º | 5º | ✅ acertou |
| 13:11 Kinsley | Padrão | 6 Step The Beat | 5 Drombeg Dolly | 78% | 9 | 2º | 3º | ✅ acertou |
| 13:11 Kinsley | Padrão | 4 Droopys Willya | 5 Drombeg Dolly | 75% | 9 | 5º | 3º | ❌ errou |
| 13:11 Kinsley | Padrão | 2 Crystal Jess | 5 Drombeg Dolly | 71% | 9 | 1º | 3º | ✅ acertou |
| 13:11 Kinsley | Padrão | 2 Crystal Jess | 3 Cotswold Milady | 60% | 10 | 1º | 4º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 4 Comer June | 3 Deckos Cloe | 69% | 10 | 1º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 2 Giddyup Tess | 3 Deckos Cloe | 66% | 10 | 4º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 5 Ring Bubzy | 3 Deckos Cloe | 65% | 10 | 2º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 1 Charming Prince | 3 Deckos Cloe | 62% | 9 | 3º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 4 Comer June | 5 Ring Bubzy | 55% | 9 | 1º | 2º | ✅ acertou |
| 13:19 Harlow | Padrão | 4 Moaning Gabriel | 6 Black Chintz | 64% | 9 | 2º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 3 Very Busy | 6 Black Chintz | 54% | 9 | 1º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 1 Headford Cooper | 6 Black Chintz | 53% | 10 | 3º | 4º | ✅ acertou |
| 13:26 Kinsley | Padrão | 6 Twoshookmen | 2 Caddells Pride | 73% | 9 | 4º | 5º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Markstreet Barry | 2 Caddells Pride | 59% | 9 | 1º | 5º | ✅ acertou |
| 13:26 Kinsley | Padrão | 3 Real Queen | 2 Caddells Pride | 57% | 10 | 6º | 5º | ❌ errou |
| 13:29 Kilkenny | Padrão | 6 Kits Smacker | 3 Ratchies Maddie | 87% | 9 | 1º | 4º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 6 Kits Smacker | 1 Feed Me Malibu | 85% | 10 | 1º | 2º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 5 Kiltegansurprise | 3 Ratchies Maddie | 77% | 9 | 5º | 4º | ❌ errou |
| 13:29 Kilkenny | Padrão | 2 Chiltern Stella | 3 Ratchies Maddie | 73% | 9 | 6º | 4º | ❌ errou |
| 13:29 Kilkenny | Padrão | 2 Chiltern Stella | 1 Feed Me Malibu | 69% | 10 | 6º | 2º | ❌ errou |
| 13:29 Kilkenny | Padrão | 4 Comer Jack | 3 Ratchies Maddie | 69% | 9 | 3º | 4º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 4 Comer Jack | 1 Feed Me Malibu | 65% | 10 | 3º | 2º | ❌ errou |
| 13:31 Monmore | Padrão | 3 Aero Benny | 4 Cashed Irita | 59% | 9 | 3º | 5º | ✅ acertou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 4 Abigails Pal | 68% | 10 | 5º | 1º | ❌ errou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 6 Gerrys The Man | 59% | 10 | 5º | 4º | ❌ errou |
| 13:47 Kilkenny | Padrão | 1 Jackis Knight | 5 Comer Storm | 57% | 9 | 3º | 2º | ❌ errou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 5 Comer Storm | 55% | 9 | 5º | 2º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 3 Kearneys Image | 85% | 9 | 4º | 2º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 2 Burgess Julie | 80% | 9 | 4º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 5 Swift Backround | 67% | 9 | 4º | 1º | ❌ errou |
| 13:49 Valley | Padrão | 1 Tra Bhui | 5 Swift Backround | 60% | 9 | 3º | 1º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 1 Tra Bhui | 58% | 9 | 4º | 3º | ❌ errou |
| 13:54 Harlow | Padrão | 1 Soggy Runner | 5 Gainstown Sky | 78% | 9 | 2º | 5º | ✅ acertou |
| 13:54 Harlow | Padrão | 4 Rathmeehan Judi | 6 Classic Lisa | 61% | 9 | 4º | 6º | ✅ acertou |
| 13:58 Kinsley | Padrão | 4 Hazelgrove Vixen | 6 Darbys Bud | 75% | 9 | 3º | 4º | ✅ acertou |
| 13:58 Kinsley | Padrão | 1 Carra Em | 6 Darbys Bud | 62% | 9 | 1º | 4º | ✅ acertou |
| 13:58 Kinsley | Padrão | 4 Hazelgrove Vixen | 3 Hazelgrove Siren | 58% | 10 | 3º | 2º | ❌ errou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 4 Ratchies Gamble | 72% | 9 | 4º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 2 Brandons Boy | 67% | 9 | 4º | 5º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 1 Comer Tom | 4 Ratchies Gamble | 61% | 9 | 3º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 3 One Dothat | 55% | 9 | 4º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 3 Miss Ball | 6 Battle Taylor | 69% | 9 | 6º | 4º | ❌ errou |
| 14:09 Nottingham | Padrão | 5 Clonlost Deedee | 4 Blae No Play | 86% | 9 | 4º | 2º | ❌ errou |
| 14:09 Nottingham | Padrão | 1 Wolf Goggins | 4 Blae No Play | 75% | 10 | 5º | 2º | ❌ errou |
| 14:09 Nottingham | Padrão | 6 Vigorous Val | 4 Blae No Play | 69% | 10 | 3º | 2º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 2 Rhombus Lass | 84% | 9 | 1º | 3º | ✅ acertou |
| 14:11 Harlow | Padrão | 5 Catunda Cash | 2 Rhombus Lass | 74% | 9 | 5º | 3º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 6 Tobergal View | 72% | 9 | 1º | 4º | ✅ acertou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 4 Kilbarry Balyboy | 70% | 10 | 1º | 6º | ✅ acertou |
| 14:11 Harlow | Padrão | 6 Tobergal View | 2 Rhombus Lass | 68% | 9 | 4º | 3º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 5 Catunda Cash | 66% | 10 | 1º | 5º | ✅ acertou |
| 14:11 Harlow | Padrão | 5 Catunda Cash | 4 Kilbarry Balyboy | 55% | 9 | 5º | 6º | ✅ acertou |
| 14:14 Kinsley | Padrão | 1 Crystal Ranger | 4 Meenagh Medina | 83% | 9 | 2º | 4º | ✅ acertou |
| 14:14 Kinsley | Padrão | 5 Mid Tipp Scar | 4 Meenagh Medina | 67% | 9 | 5º | 4º | ❌ errou |
| 14:23 Hove | Padrão | 1 Cloud Blue | 6 Punkrock Inuendo | 78% | 9 | 4º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 4 Alright Irene | 6 Punkrock Inuendo | 75% | 9 | 5º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 5 Window Rattler | 6 Punkrock Inuendo | 65% | 9 | 3º | 1º | ❌ errou |
| 14:26 Valley | Padrão | 5 Vixons Nala | 3 Dees Lad | 76% | 9 | 2º | 5º | ✅ acertou |
| 14:29 Newcastle | Padrão | 5 Interest Free | 6 Alnwick Wildcat | 61% | 10 | 5º | 3º | ❌ errou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 6 Alnwick Wildcat | 59% | 9 | 1º | 3º | ✅ acertou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 1 Mad For Porter | 56% | 9 | 1º | 6º | ✅ acertou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 4 Rowington Ruby | 53% | 10 | 1º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 2 Luminous Dream | 3 Cockneys Charm | 87% | 9 | 3º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 2 Luminous Dream | 6 Tommys Crown | 84% | 9 | 3º | 2º | ❌ errou |
| 14:33 Doncaster | Padrão | 1 Another Phoenix | 3 Cockneys Charm | 76% | 9 | 1º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 1 Another Phoenix | 6 Tommys Crown | 72% | 10 | 1º | 2º | ✅ acertou |
| 14:33 Doncaster | Padrão | 5 Jazza Rooney | 6 Tommys Crown | 70% | 9 | 5º | 2º | ❌ errou |
| 14:41 Hove | Padrão | 4 Mad To Run | 1 Mob De Souza | 80% | 9 | 5º | 3º | ❌ errou |
| 14:44 Valley | Padrão | 3 Trionas Tangle | 1 Sawpit Stanley | 70% | 9 | 4º | 3º | ❌ errou |
| 14:44 Valley | Padrão | 2 Odds And Nods | 1 Sawpit Stanley | 63% | 9 | 2º | 3º | ✅ acertou |
| 14:44 Valley | Padrão | 3 Trionas Tangle | 2 Odds And Nods | 58% | 9 | 4º | 2º | ❌ errou |
| 14:48 Newcastle | Padrão | 6 Crokers Luna | 3 Droopys Renee | 57% | 10 | 4º | 5º | ✅ acertou |
| 14:52 Doncaster | Padrão | 3 Silver Spec | 6 Cockneys Gunner | 73% | 10 | 2º | 5º | ✅ acertou |
| 15:01 Hove | Padrão | 4 Au Revoir | 1 Spot On Tpol | 77% | 9 | 4º | 1º | ❌ errou |
| 15:01 Hove | Padrão | 5 Swift Vest | 1 Spot On Tpol | 76% | 9 | 5º | 1º | ❌ errou |
| 15:01 Hove | Padrão | 5 Swift Vest | 2 Milltown Goldie | 69% | 9 | 5º | 3º | ❌ errou |
| 15:03 Valley | Padrão | 6 Hawkfield Taken | 5 Mohican Carly | 81% | 9 | 1º | 5º | ✅ acertou |
| 15:03 Valley | Padrão | 6 Hawkfield Taken | 3 Tickets Holly | 68% | 9 | 1º | 2º | ✅ acertou |
| 15:07 Newcastle | Padrão | 4 Glengar Amelia | 2 Rushmoor Denny | 73% | 9 | 3º | 5º | ✅ acertou |
| 15:07 Newcastle | Padrão | 3 Fooled Again | 2 Rushmoor Denny | 69% | 9 | 6º | 5º | ❌ errou |
| 15:07 Newcastle | Padrão | 1 Highview Joey | 2 Rushmoor Denny | 65% | 9 | 4º | 5º | ✅ acertou |
| 15:11 Doncaster | Padrão | 6 Easy Stump | 5 Sullane Danny | 61% | 9 | 1º | 2º | ✅ acertou |
| 15:13 Sunderland | Padrão | 6 Kilwest Joss | 4 Marchon Kittymae | 59% | 9 | 3º | 4º | ✅ acertou |
| 15:19 Hove | Padrão | 2 Blackheartedpunk | 4 Rayna | 76% | 9 | 2º | 3º | ✅ acertou |
| 15:22 Valley | Padrão | 2 Rory Bellows | 4 Tenoutof Ten | 75% | 9 | 3º | 4º | ✅ acertou |
| 15:29 Doncaster | Padrão | 4 Ivy Hill Stella | 6 Transfer Girl | 64% | 10 | 1º | 3º | ✅ acertou |
| 15:29 Doncaster | Padrão | 2 Cockneys Sal | 6 Transfer Girl | 60% | 10 | 4º | 3º | ❌ errou |
| 15:32 Sunderland | Padrão | 2 People Watching | 4 Farnahoe Pearl | 60% | 9 | 1º | 5º | ✅ acertou |
| 15:38 Hove | Padrão | 4 Lemon Cliff | 6 Annadown Jacob | 78% | 9 | 4º | 3º | ❌ errou |
| 15:38 Hove | Padrão | 4 Lemon Cliff | 1 Deadly Ruben | 73% | 9 | 4º | 5º | ✅ acertou |
| 15:38 Hove | Padrão | 3 Ambiguous | 1 Deadly Ruben | 54% | 9 | 2º | 5º | ✅ acertou |
| 15:41 Valley | Padrão | 1 Wings Of War | 2 Hawkfield Bailey | 77% | 10 | 4º | 5º | ✅ acertou |
| 15:41 Valley | Padrão | 1 Wings Of War | 4 Evies Choice | 68% | 9 | 4º | 2º | ❌ errou |
| 15:44 Newcastle | Padrão | 3 Mister Dipper | 4 Wraysbury King | 79% | 9 | 5º | 6º | ✅ acertou |
| 15:44 Newcastle | Padrão | 3 Mister Dipper | 2 Onyergostar | 75% | 9 | 5º | 2º | ❌ errou |
| 15:44 Newcastle | Padrão | 6 Texas Ranger | 4 Wraysbury King | 61% | 9 | 3º | 6º | ✅ acertou |
| 15:44 Newcastle | Padrão | 6 Texas Ranger | 2 Onyergostar | 55% | 9 | 3º | 2º | ❌ errou |
| 15:49 Doncaster | Padrão | 2 Have You Heard | 1 Hasty Sam | 66% | 10 | 5º | 3º | ❌ errou |
| 15:59 Valley | Padrão | 6 Constitution | 5 Hawkfield Hugo | 78% | 9 | 1º | 2º | ✅ acertou |
| 15:59 Valley | Padrão | 1 Sawpit Seagull | 5 Hawkfield Hugo | 64% | 9 | 4º | 2º | ❌ errou |
| 16:07 Doncaster | Padrão | 5 Posh Scart | 4 Ballymac Nellie | 71% | 9 | 4º | 5º | ✅ acertou |
| 16:16 Hove | Padrão | 2 Azura Star | 6 Montalto Ranger | 74% | 9 | 5º | 1º | ❌ errou |
| 16:18 Valley | Padrão | 5 Baggios Gizmo | 1 Crokers Anton | 75% | 9 | 1º | 3º | ✅ acertou |
| 16:18 Valley | Padrão | 3 Tiny Dancer | 1 Crokers Anton | 70% | 10 | 4º | 3º | ❌ errou |
| 16:18 Valley | Padrão | 2 Lucky Luciano | 1 Crokers Anton | 70% | 9 | 5º | 3º | ❌ errou |
| 16:18 Valley | Padrão | 2 Lucky Luciano | 4 Loughiney Magic | 69% | 9 | 5º | 2º | ❌ errou |
| 16:18 Valley | Padrão | 4 Loughiney Magic | 1 Crokers Anton | 51% | 9 | 2º | 3º | ✅ acertou |
| 16:22 Newcastle | Padrão | 6 Swift Leon | 4 Garrisons Gunner | 57% | 9 | 1º | 5º | ✅ acertou |
| 16:28 Sunderland | Padrão | 1 Lady Miami | 4 Abbys Hope | 66% | 9 | 1º | 4º | ✅ acertou |
| 16:34 Hove | Padrão | 1 Fauna Rae | 6 Gun Maker | 61% | 10 | 2º | 1º | ❌ errou |
| 16:34 Hove | Padrão | 2 Chisem Mayura | 6 Gun Maker | 53% | 9 | 5º | 1º | ❌ errou |
| 16:47 Sunderland | Padrão | 3 Drish River | 4 Marinas Mendoza | 78% | 10 | 2º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 5 Ruadhans Hope | 4 Marinas Mendoza | 69% | 9 | 3º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 2 Donegal Cashout | 4 Marinas Mendoza | 63% | 9 | 5º | 4º | ❌ errou |
| 16:47 Sunderland | Padrão | 1 Rosstemple Izzy | 4 Marinas Mendoza | 55% | 10 | 6º | 4º | ❌ errou |
| 16:47 Sunderland | Padrão | 2 Donegal Cashout | 6 Gemmas Hope | 55% | 9 | 5º | 1º | ❌ errou |
| 16:53 Hove | Padrão | 4 Jackpot Mpressiv | 2 Yougo Charlie | 76% | 9 | 1º | 4º | ✅ acertou |
| 16:53 Hove | Padrão | 4 Jackpot Mpressiv | 3 Kerrs Sam | 71% | 10 | 1º | 5º | ✅ acertou |
| 16:53 Hove | Padrão | 1 Mertonaby Gigi | 3 Kerrs Sam | 67% | 10 | 2º | 5º | ✅ acertou |
| 16:53 Hove | Padrão | 6 Punkrock Mercury | 3 Kerrs Sam | 54% | 10 | 3º | 5º | ✅ acertou |
| 16:59 Newcastle | Padrão | 4 Highview Evie | 5 Hurry Up Ivy | 67% | 9 | 2º | 4º | ✅ acertou |
| 17:12 Hove | Padrão | 3 Raffs Den | 2 Waste House Cyan | 78% | 10 | 1º | 3º | ✅ acertou |
| 17:12 Hove | Padrão | 3 Raffs Den | 6 Kamikaze Cowgirl | 61% | 9 | 1º | 5º | ✅ acertou |
| 17:34 Harlow | Padrão | 2 Toker Havana | 4 Yo Hunter | 64% | 10 | 1º | 3º | ✅ acertou |
| 17:39 Doncaster | Padrão | 4 Cockneychampagne | 2 Lissan Bro | 68% | 9 | 1º | 4º | ✅ acertou |
| 17:43 Sunderland | Padrão | 2 Harlequin Ada | 3 Canvas Lyra | 69% | 9 | 2º | 6º | ✅ acertou |
| 17:43 Sunderland | Padrão | 4 Neon Extreme | 3 Canvas Lyra | 65% | 9 | 3º | 6º | ✅ acertou |
| 17:43 Sunderland | Padrão | 6 Mikeyknowsbest | 3 Canvas Lyra | 64% | 9 | 4º | 6º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 6 Imonlytwink | 69% | 10 | 2º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 1 Droopys Sense | 6 Imonlytwink | 64% | 9 | 1º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 4 Hello Maggie | 62% | 9 | 2º | 3º | ✅ acertou |
| 17:49 Hove | Padrão | 4 Hello Maggie | 6 Imonlytwink | 57% | 10 | 3º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 1 Droopys Sense | 55% | 9 | 2º | 1º | ❌ errou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 5 Kamikaze Star | 52% | 9 | 2º | 6º | ✅ acertou |
| 17:51 Harlow | Padrão | 2 Savana Ohmy Jo | 5 Plaza Bruno | 56% | 10 | 3º | 1º | ❌ errou |
| 18:02 Sunderland | Padrão | 4 Whitburnwarriors | 6 Homework Diary | 60% | 9 | 2º | 4º | ✅ acertou |
| 18:21 Mullingar | Padrão | 4 Home Chase | 5 Thanks Da | 77% | 10 | 2º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 6 Phoenix Duke | 5 Thanks Da | 72% | 9 | 1º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 3 Trapper Rose | 5 Thanks Da | 69% | 9 | 3º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 1 Breffni Sheila | 5 Thanks Da | 69% | 9 | 4º | 5º | ✅ acertou |
| 18:26 Romford | Padrão | 5 Gosport Girl | 4 Moaning Dolly | 86% | 9 | 1º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 1 Burgess Sharon | 4 Moaning Dolly | 78% | 9 | 2º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 5 Gosport Girl | 6 Rising Chimes | 75% | 9 | 1º | 3º | ✅ acertou |
| 18:26 Romford | Padrão | 6 Rising Chimes | 4 Moaning Dolly | 67% | 9 | 3º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 1 Burgess Sharon | 6 Rising Chimes | 63% | 10 | 2º | 3º | ✅ acertou |
| 11:09 Nottingham | Padrão | 5 Proper Sandy | 3 Chasing Niamh | 76% | 9 | 5º | 6º | ✅ acertou |
| 11:09 Nottingham | Padrão | 4 Newinn Rosie | 3 Chasing Niamh | 66% | 10 | 2º | 6º | ✅ acertou |
| 11:13 Waterford | Padrão | 5 Airmount Cash | 6 Teamo | 68% | 9 | 3º | 5º | ✅ acertou |
| 11:29 Waterford | Padrão | 2 Blue Bucko | 1 Nans Starling | 58% | 10 | 1º | 4º | ✅ acertou |
| 11:30 Kinsley | Padrão | 2 Slanestown Cindy | 6 Ballyroe Bach | 71% | 9 | 1º | 5º | ✅ acertou |
| 11:30 Kinsley | Padrão | 1 Crossfield Reba | 6 Ballyroe Bach | 63% | 10 | 2º | 5º | ✅ acertou |
| 11:45 Waterford | Padrão | 3 Almighty Orla | 6 Slaneyside Clara | 73% | 10 | 3º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 5 Whitewood Echo | 6 Slaneyside Clara | 66% | 9 | 5º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 2 Fly Boyo | 6 Slaneyside Clara | 65% | 9 | 1º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 4 Slanestown Davy | 6 Slaneyside Clara | 63% | 9 | 2º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 1 Tycoon Gorm | 6 Slaneyside Clara | 60% | 9 | 4º | 6º | ✅ acertou |
| 11:45 Waterford | Padrão | 3 Almighty Orla | 2 Fly Boyo | 60% | 9 | 3º | 1º | ❌ errou |
| 11:45 Waterford | Padrão | 4 Slanestown Davy | 1 Tycoon Gorm | 53% | 9 | 2º | 4º | ✅ acertou |
| 12:04 Waterford | Padrão | 5 Beautys Blue | 4 Airmount Silver | 78% | 9 | 4º | 6º | ✅ acertou |
| 12:20 Kinsley | Padrão | 6 Me Birthday | 4 Grovenor Apache | 79% | 9 | 2º | 5º | ✅ acertou |
| 12:20 Kinsley | Padrão | 3 Setthealarm | 4 Grovenor Apache | 76% | 9 | 1º | 5º | ✅ acertou |
| 12:20 Kinsley | Padrão | 2 Hidden John | 4 Grovenor Apache | 73% | 9 | 3º | 5º | ✅ acertou |
| 12:20 Kinsley | Padrão | 6 Me Birthday | 5 Gizmo Panther | 64% | 10 | 2º | 4º | ✅ acertou |
| 12:20 Kinsley | Padrão | 2 Hidden John | 5 Gizmo Panther | 55% | 10 | 3º | 4º | ✅ acertou |
| 12:21 Waterford | Padrão | 6 Slaneyside Flo | 5 Ballygur Diva | 56% | 10 | 3º | 2º | ❌ errou |
| 12:26 Sheffield | Padrão | 6 Golden Lion | 2 Grandad Bingo | 85% | 9 | 4º | 3º | ❌ errou |
| 12:26 Sheffield | Padrão | 3 Anglesey Shadow | 2 Grandad Bingo | 78% | 9 | 5º | 3º | ❌ errou |
| 12:26 Sheffield | Padrão | 5 Blake Delight | 4 Drumdoit Minnie | 73% | 9 | 1º | 6º | ✅ acertou |
| 12:26 Sheffield | Padrão | 5 Blake Delight | 3 Anglesey Shadow | 70% | 9 | 1º | 5º | ✅ acertou |
| 12:26 Sheffield | Padrão | 6 Golden Lion | 4 Drumdoit Minnie | 65% | 9 | 4º | 6º | ✅ acertou |
| 12:26 Sheffield | Padrão | 6 Golden Lion | 3 Anglesey Shadow | 62% | 10 | 4º | 5º | ✅ acertou |
| 12:26 Sheffield | Padrão | 3 Anglesey Shadow | 4 Drumdoit Minnie | 54% | 9 | 5º | 6º | ✅ acertou |
| 12:38 Waterford | Padrão | 4 Risk Management | 1 Bisto Misty | 77% | 10 | 3º | 1º | ❌ errou |
| 12:38 Waterford | Padrão | 4 Risk Management | 2 Supporting Raya | 72% | 9 | 3º | 6º | ✅ acertou |
| 12:38 Waterford | Padrão | 4 Risk Management | 5 Tobergal Bella | 68% | 9 | 3º | 4º | ✅ acertou |
| 12:38 Waterford | Padrão | 3 Giddyup Bee | 5 Tobergal Bella | 68% | 10 | 2º | 4º | ✅ acertou |
| 12:38 Waterford | Padrão | 6 Harchibald | 1 Bisto Misty | 61% | 9 | 5º | 1º | ❌ errou |
| 12:38 Waterford | Padrão | 6 Harchibald | 2 Supporting Raya | 54% | 9 | 5º | 6º | ✅ acertou |
| 12:42 Sheffield | Padrão | 4 Harton Apple | 1 Honour Tracy | 89% | 9 | 1º | 2º | ✅ acertou |
| 12:42 Sheffield | Padrão | 4 Harton Apple | 6 Canavour Con | 70% | 9 | 1º | 6º | ✅ acertou |
| 12:48 Nottingham | Padrão | 1 Sudoky Zoom | 4 Keefill Amelia | 72% | 9 | 1º | 3º | ✅ acertou |
| 12:54 Waterford | Padrão | 3 Crack On Sadie | 6 Percival Lady | 74% | 10 | 1º | 5º | ✅ acertou |
| 12:54 Waterford | Padrão | 3 Crack On Sadie | 1 Ballygur Teddy | 60% | 9 | 1º | 2º | ✅ acertou |
| 12:54 Waterford | Padrão | 3 Crack On Sadie | 2 Bing Four Winds | 59% | 10 | 1º | 6º | ✅ acertou |
| 12:54 Waterford | Padrão | 3 Crack On Sadie | 5 Nyro Bolt | 59% | 9 | 1º | 3º | ✅ acertou |
| 12:54 Waterford | Padrão | 4 Corock Shadow | 1 Ballygur Teddy | 54% | 10 | 4º | 2º | ❌ errou |
| 12:54 Waterford | Padrão | 5 Nyro Bolt | 1 Ballygur Teddy | 51% | 9 | 3º | 2º | ❌ errou |
| 12:59 Sheffield | Padrão | 3 Drumdoit Juniper | 2 Honour Break | 90% | 9 | 6º | 5º | ❌ errou |
| 13:06 Nottingham | Padrão | 5 Micks Missile | 1 Perdey | 76% | 9 | 1º | 6º | ✅ acertou |
| 13:06 Nottingham | Padrão | 4 Cloneen Honey | 6 Noelles Pelo | 71% | 10 | 2º | 5º | ✅ acertou |
| 13:06 Nottingham | Padrão | 2 Sky Blue Jeff | 6 Noelles Pelo | 63% | 10 | 3º | 5º | ✅ acertou |
| 13:06 Nottingham | Padrão | 2 Sky Blue Jeff | 1 Perdey | 57% | 9 | 3º | 6º | ✅ acertou |
| 13:06 Nottingham | Padrão | 1 Perdey | 6 Noelles Pelo | 56% | 9 | 6º | 5º | ❌ errou |
| 13:11 Kinsley | Padrão | 5 Deelish Lucy | 4 Bruis Trend | 71% | 9 | 6º | 5º | ❌ errou |
| 13:11 Kinsley | Padrão | 1 Queen Nina | 4 Bruis Trend | 70% | 9 | 4º | 5º | ✅ acertou |
| 13:12 Waterford | Padrão | 2 Eyup Bumble | 6 Bing Khaya | 77% | 9 | 3º | 4º | ✅ acertou |
| 13:12 Waterford | Padrão | 3 Slaneyside Lane | 6 Bing Khaya | 76% | 9 | 1º | 4º | ✅ acertou |
| 13:12 Waterford | Padrão | 3 Slaneyside Lane | 4 Slaneyside Ace | 60% | 9 | 1º | 2º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Aurora Queen | 2 Grumpy Kevin | 71% | 9 | 2º | 5º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Aurora Queen | 6 Da Man Joey | 61% | 10 | 2º | 4º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Aurora Queen | 3 Ardsallagh Lady | 61% | 9 | 2º | 3º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Aurora Queen | 4 Southwind Twirl | 53% | 9 | 2º | 1º | ❌ errou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 5 Four Monkeys | 77% | 10 | 1º | 5º | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 5 Four Monkeys | 73% | 10 | 2º | 5º | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 3 Crack On Mylo | 69% | 9 | 1º | 4º | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 6 Ealas Pride | 67% | 10 | 1º | 6º | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 4 Slaneyside Fame | 67% | 10 | 1º | 3º | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 3 Crack On Mylo | 64% | 9 | 2º | 4º | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 6 Ealas Pride | 63% | 9 | 2º | 6º | ✅ acertou |
| 13:31 Sheffield | Padrão | 4 Whizz Kaz | 3 Avongate Maximus | 76% | 9 | 3º | 6º | ✅ acertou |
| 13:31 Sheffield | Padrão | 6 Supa Mizzy | 3 Avongate Maximus | 76% | 9 | 1º | 6º | ✅ acertou |
| 13:31 Sheffield | Padrão | 5 Stouke Lulu | 3 Avongate Maximus | 74% | 10 | 5º | 6º | ✅ acertou |
| 13:31 Sheffield | Padrão | 4 Whizz Kaz | 5 Stouke Lulu | 53% | 9 | 3º | 5º | ✅ acertou |
| 13:31 Sheffield | Padrão | 4 Whizz Kaz | 6 Supa Mizzy | 50% | 9 | 3º | 1º | ❌ errou |
| 13:41 Kinsley | Padrão | 2 Eimhears Girl | 1 Kellyseyenoone | 80% | 9 | 3º | 5º | ✅ acertou |
| 13:47 Waterford | Padrão | 3 Colorspin | 2 Unspeakable | 73% | 9 | 6º | 5º | ❌ errou |
| 13:47 Waterford | Padrão | 1 Clogga Blackbird | 2 Unspeakable | 66% | 9 | 2º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 5 Rollerball | 6 Glengar Isla | 83% | 9 | 5º | 4º | ❌ errou |
| 13:49 Valley | Padrão | 3 No Dont Panic | 6 Glengar Isla | 81% | 9 | 1º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 5 Rollerball | 2 Country Skipper | 75% | 9 | 5º | 6º | ✅ acertou |
| 13:49 Valley | Padrão | 3 No Dont Panic | 2 Country Skipper | 72% | 10 | 1º | 6º | ✅ acertou |
| 13:49 Valley | Padrão | 5 Rollerball | 1 Crokers Venus | 63% | 10 | 5º | 3º | ❌ errou |
| 13:49 Valley | Padrão | 5 Rollerball | 4 Coding | 59% | 9 | 5º | 2º | ❌ errou |
| 13:49 Valley | Padrão | 3 No Dont Panic | 4 Coding | 55% | 9 | 1º | 2º | ✅ acertou |
| 13:58 Kinsley | Padrão | 3 Hazelgrove Pixie | 1 Disco Kate | 55% | 9 | 2º | 5º | ✅ acertou |
| 13:58 Kinsley | Padrão | 4 Betweenthe Lines | 6 Inky Glow | 53% | 9 | 4º | 1º | ❌ errou |
| 14:03 Waterford | Padrão | 6 Crack On Ziggy | 5 Meenagh Mambo | 84% | 9 | 1º | 6º | ✅ acertou |
| 14:03 Waterford | Padrão | 1 Chiltern Boom | 4 Keplar Suzie | 82% | 9 | 4º | 5º | ✅ acertou |
| 14:03 Waterford | Padrão | 6 Crack On Ziggy | 4 Keplar Suzie | 77% | 10 | 1º | 5º | ✅ acertou |
| 14:03 Waterford | Padrão | 2 Pearse Thecooper | 4 Keplar Suzie | 68% | 9 | 3º | 5º | ✅ acertou |
| 14:03 Waterford | Padrão | 3 Nametab Osiris | 4 Keplar Suzie | 59% | 9 | 2º | 5º | ✅ acertou |
| 14:04 Sheffield | Padrão | 3 Mymoneyson | 5 Drumdoit Kula | 74% | 9 | 1º | 4º | ✅ acertou |
| 14:04 Sheffield | Padrão | 1 Sudoky Ourora | 5 Drumdoit Kula | 72% | 9 | 2º | 4º | ✅ acertou |
| 14:04 Sheffield | Padrão | 4 Tribal Code | 5 Drumdoit Kula | 64% | 10 | 3º | 4º | ✅ acertou |
| 14:08 Valley | Padrão | 3 Roseberry Beanri | 4 Crokers Procecco | 77% | 9 | 1º | 4º | ✅ acertou |
| 14:08 Valley | Padrão | 3 Roseberry Beanri | 1 Afan Louie | 66% | 9 | 1º | 2º | ✅ acertou |
| 14:23 Central Park | Padrão | 1 Aphantasia | 6 Chrissys Dixie | 66% | 9 | 2º | 4º | ✅ acertou |
| 14:23 Central Park | Padrão | 2 Canal River | 6 Chrissys Dixie | 61% | 9 | 1º | 4º | ✅ acertou |
| 14:23 Central Park | Padrão | 5 Glosha Sally | 6 Chrissys Dixie | 57% | 9 | 5º | 4º | ❌ errou |
| 14:54 Towcester | Padrão | 2 Claim The Stars | 6 Dreamin Santi | 68% | 9 | 2º | 3º | ✅ acertou |
| 14:54 Towcester | Padrão | 5 Tall Trees | 4 Adamant Roxy | 59% | 10 | 1º | 4º | ✅ acertou |
| 15:01 Central Park | Padrão | 6 Intrinsic | 2 Insane Shenen | 85% | 9 | 4º | 6º | ✅ acertou |
| 15:01 Central Park | Padrão | 4 Coillbhui Nora | 2 Insane Shenen | 81% | 9 | 1º | 6º | ✅ acertou |
| 15:01 Central Park | Padrão | 6 Intrinsic | 1 Honey Cash | 77% | 9 | 4º | 2º | ❌ errou |
| 15:01 Central Park | Padrão | 4 Coillbhui Nora | 1 Honey Cash | 71% | 10 | 1º | 2º | ✅ acertou |
| 15:01 Central Park | Padrão | 6 Intrinsic | 5 Baggios Diva | 70% | 10 | 4º | 3º | ❌ errou |
| 15:01 Central Park | Padrão | 6 Intrinsic | 3 King Wilson | 69% | 9 | 4º | 5º | ✅ acertou |
| 15:01 Central Park | Padrão | 4 Coillbhui Nora | 5 Baggios Diva | 63% | 10 | 1º | 3º | ✅ acertou |
| 15:01 Central Park | Padrão | 4 Coillbhui Nora | 3 King Wilson | 62% | 9 | 1º | 5º | ✅ acertou |
| 15:03 Valley | Padrão | 4 Cill Dubh Minnie | 5 Mohican Ramsey | 80% | 10 | fora top3 | fora top3 | — |
| 15:03 Valley | Padrão | 6 Affleck Nashwan | 5 Mohican Ramsey | 78% | 10 | fora top3 | fora top3 | — |
| 15:03 Valley | Padrão | 4 Cill Dubh Minnie | 3 Fagans Bam Bam | 71% | 9 | fora top3 | 1º | ❌ errou |
| 15:03 Valley | Padrão | 6 Affleck Nashwan | 3 Fagans Bam Bam | 68% | 9 | fora top3 | 1º | ❌ errou |
| 15:03 Valley | Padrão | 2 Kippagh Epic | 5 Mohican Ramsey | 65% | 10 | 3º | fora top3 | ✅ acertou |
| 15:03 Valley | Padrão | 3 Fagans Bam Bam | 5 Mohican Ramsey | 62% | 10 | 1º | fora top3 | ✅ acertou |
| 15:03 Valley | Padrão | 2 Kippagh Epic | 3 Fagans Bam Bam | 53% | 9 | 3º | 1º | ❌ errou |
| 15:07 Dunstall Park | Padrão | 2 Kanturk Rural | 5 Rushmoor Patsy | 84% | 9 | 1º | fora top3 | ✅ acertou |
| 15:07 Dunstall Park | Padrão | 3 Swift Emery | 5 Rushmoor Patsy | 75% | 9 | 2º | fora top3 | ✅ acertou |
| 15:07 Dunstall Park | Padrão | 2 Kanturk Rural | 6 Rathsilla Jo | 67% | 9 | 1º | fora top3 | ✅ acertou |
| 15:22 Valley | Padrão | 5 Face The Storm | 2 Grovenor Sienna | 93% | 9 | 1º | fora top3 | ✅ acertou |
| 15:26 Dunstall Park | Padrão | 5 Knock Voodoo | 6 Lynnia Maisie | 67% | 9 | 2º | 6º | ✅ acertou |
| 15:26 Dunstall Park | Padrão | 1 Taffy Wrexham | 6 Lynnia Maisie | 62% | 9 | 3º | 6º | ✅ acertou |
| 15:26 Dunstall Park | Padrão | 4 Swift Olympia | 6 Lynnia Maisie | 50% | 9 | 1º | 6º | ✅ acertou |
| 15:38 Central Park | Padrão | 2 Hollyoak Maggie | 3 Knockane Janey | 83% | 9 | 3º | 2º | ❌ errou |
| 15:38 Central Park | Padrão | 1 Hollyoak Mable | 3 Knockane Janey | 73% | 9 | 1º | 2º | ✅ acertou |
| 15:38 Central Park | Padrão | 2 Hollyoak Maggie | 4 Autumn Annesley | 64% | 9 | 3º | 6º | ✅ acertou |
| 15:38 Central Park | Padrão | 2 Hollyoak Maggie | 1 Hollyoak Mable | 63% | 10 | 3º | 1º | ❌ errou |
| 15:38 Central Park | Padrão | 2 Hollyoak Maggie | 6 Mellieha Maria | 52% | 9 | 3º | 4º | ✅ acertou |
| 15:41 Valley | Padrão | 4 Roanna Smiley | 6 Rollover Lucy | 77% | 9 | 2º | 4º | ✅ acertou |
| 15:41 Valley | Padrão | 2 Home Grainne | 6 Rollover Lucy | 62% | 9 | 5º | 4º | ❌ errou |
| 15:41 Valley | Padrão | 3 Tagalong Jess | 6 Rollover Lucy | 50% | 9 | 1º | 4º | ✅ acertou |
| 15:44 Dunstall Park | Padrão | 6 Swift Elm | 5 Scaletric | 85% | 9 | 3º | 4º | ✅ acertou |
| 15:44 Dunstall Park | Padrão | 4 Chinese Way | 5 Scaletric | 79% | 9 | 5º | 4º | ❌ errou |
| 15:44 Dunstall Park | Padrão | 6 Swift Elm | 1 Tantalising Jess | 75% | 10 | 3º | 1º | ❌ errou |
| 15:44 Dunstall Park | Padrão | 3 Barntick Blackie | 5 Scaletric | 69% | 9 | 2º | 4º | ✅ acertou |
| 15:51 Towcester | Padrão | 6 Cragbrien Hero | 2 Rockstar Lilly | 65% | 9 | 1º | 4º | ✅ acertou |
| 15:57 Central Park | Padrão | 3 Good Rainbow | 1 Drombeg Amble | 79% | 10 | 4º | 5º | ✅ acertou |
| 15:57 Central Park | Padrão | 3 Good Rainbow | 2 Sportsmans Jet | 78% | 9 | 4º | 2º | ❌ errou |
| 15:57 Central Park | Padrão | 5 Ballymac Pyramid | 1 Drombeg Amble | 77% | 9 | 1º | 5º | ✅ acertou |
| 15:57 Central Park | Padrão | 3 Good Rainbow | 6 Devonshire Ace | 70% | 9 | 4º | 3º | ❌ errou |
| 15:57 Central Park | Padrão | 6 Devonshire Ace | 1 Drombeg Amble | 62% | 9 | 3º | 5º | ✅ acertou |
| 15:57 Central Park | Padrão | 2 Sportsmans Jet | 1 Drombeg Amble | 52% | 9 | 2º | 5º | ✅ acertou |
| 15:59 Valley | Padrão | 4 Baggios Wildcat | 1 Baggios Raha | 82% | 10 | 4º | 3º | ❌ errou |
| 15:59 Valley | Padrão | 3 Grovenor Anna | 1 Baggios Raha | 75% | 9 | 2º | 3º | ✅ acertou |
| 15:59 Valley | Padrão | 5 Ashway June | 1 Baggios Raha | 65% | 9 | 1º | 3º | ✅ acertou |
| 15:59 Valley | Padrão | 4 Baggios Wildcat | 3 Grovenor Anna | 59% | 10 | 4º | 2º | ❌ errou |
| 16:03 Dunstall Park | Padrão | 4 Zip Away | 3 Scarborough Lucy | 65% | 9 | 2º | 3º | ✅ acertou |
| 16:03 Dunstall Park | Padrão | 1 Roanna Koko | 3 Scarborough Lucy | 60% | 9 | 5º | 3º | ❌ errou |
| 16:09 Towcester | Padrão | 1 Rowington Rascal | 6 Swift Wally | 74% | 10 | 1º | 6º | ✅ acertou |
| 16:09 Towcester | Padrão | 1 Rowington Rascal | 3 Ballycleary Diva | 73% | 9 | 1º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Blue Robin | 5 Denvers Boy | 72% | 9 | 4º | 3º | ❌ errou |
| 16:09 Towcester | Padrão | 2 Blue Robin | 6 Swift Wally | 68% | 10 | 4º | 6º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Blue Robin | 3 Ballycleary Diva | 67% | 9 | 4º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 4 Joe Little | 5 Denvers Boy | 60% | 9 | 2º | 3º | ✅ acertou |
| 16:09 Towcester | Padrão | 4 Joe Little | 6 Swift Wally | 56% | 10 | 2º | 6º | ✅ acertou |
| 16:09 Towcester | Padrão | 4 Joe Little | 3 Ballycleary Diva | 55% | 9 | 2º | 5º | ✅ acertou |
| 16:16 Central Park | Padrão | 5 Lemon Maxine | 1 Rosstemple Chase | 65% | 9 | 2º | 6º | ✅ acertou |
| 16:18 Valley | Padrão | 5 Hawkfield Beebee | 4 Breffni Tina | 91% | 9 | 1º | 4º | ✅ acertou |
| 16:18 Valley | Padrão | 2 Pandy Daffy | 4 Breffni Tina | 82% | 9 | 3º | 4º | ✅ acertou |
| 16:22 Dunstall Park | Padrão | 2 Porthall Foyle | 5 Moulton Jessie | 72% | 9 | 1º | 4º | ✅ acertou |
| 16:22 Dunstall Park | Padrão | 2 Porthall Foyle | 1 Ivys Violet | 71% | 10 | 1º | 6º | ✅ acertou |
| 16:22 Dunstall Park | Padrão | 3 Swift Ida | 5 Moulton Jessie | 53% | 9 | 2º | 4º | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Barnagrane Kid | 1 Itwaswhatitwas | 87% | 9 | 1º | 4º | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Barnagrane Kid | 3 Railwayclubbingo | 62% | 9 | 1º | 3º | ✅ acertou |
| 16:37 Valley | Padrão | 6 Swift Kadesha | 3 Pure Panfila | 84% | 10 | 1º | 5º | ✅ acertou |
| 16:37 Valley | Padrão | 6 Swift Kadesha | 4 Livingonaprayer | 82% | 9 | 1º | 4º | ✅ acertou |
| 16:37 Valley | Padrão | 6 Swift Kadesha | 2 Spice Bag | 74% | 9 | 1º | 2º | ✅ acertou |
| 16:37 Valley | Padrão | 5 Roanna Jack | 4 Livingonaprayer | 73% | 9 | 3º | 4º | ✅ acertou |
| 16:37 Valley | Padrão | 2 Spice Bag | 3 Pure Panfila | 65% | 9 | 2º | 5º | ✅ acertou |
| 16:37 Valley | Padrão | 2 Spice Bag | 4 Livingonaprayer | 62% | 9 | 2º | 4º | ✅ acertou |
| 16:47 Towcester | Padrão | 5 Bambis Miss | 2 Canvas Beauty | 75% | 9 | 2º | 6º | ✅ acertou |
| 16:47 Towcester | Padrão | 5 Bambis Miss | 6 Jazzy Blues | 71% | 9 | 2º | 5º | ✅ acertou |
| 16:47 Towcester | Padrão | 3 Ballymac Ventry | 4 Marshall Sam | 64% | 9 | 1º | 3º | ✅ acertou |
| 16:47 Towcester | Padrão | 3 Ballymac Ventry | 6 Jazzy Blues | 62% | 9 | 1º | 5º | ✅ acertou |
| 16:47 Towcester | Padrão | 1 Trapstyle Pasha | 2 Canvas Beauty | 53% | 9 | 4º | 6º | ✅ acertou |
| 16:56 Valley | Padrão | 1 Bale Out Lucy | 4 Coillbhui Catchy | 83% | 9 | 5º | 3º | ❌ errou |
| 16:56 Valley | Padrão | 1 Bale Out Lucy | 3 Most Dapper | 70% | 9 | 5º | 4º | ❌ errou |
| 16:56 Valley | Padrão | 5 Hawkfield Tweeny | 3 Most Dapper | 66% | 9 | 1º | 4º | ✅ acertou |
| 16:56 Valley | Padrão | 2 Ballymac Kuro | 3 Most Dapper | 64% | 9 | 2º | 4º | ✅ acertou |
| 17:06 Towcester | Padrão | 5 Choices Jean | 1 Lady Wiva Jewel | 62% | 9 | 5º | 3º | ❌ errou |
| 17:12 Central Park | Padrão | 1 Harlequin Upbeat | 6 Hollyoak Speedy | 75% | 9 | 6º | 4º | ❌ errou |
| 17:12 Central Park | Padrão | 1 Harlequin Upbeat | 4 Genuine Sambuca | 66% | 9 | 6º | 2º | ❌ errou |
| 17:14 Valley | Padrão | 5 Crokers Cian | 4 Kansas City Life | 76% | 9 | 6º | 5º | ❌ errou |
| 17:14 Valley | Padrão | 6 Crokers Grayson | 1 Baggios Dilemma | 62% | 9 | 4º | 1º | ❌ errou |
| 17:14 Valley | Padrão | 5 Crokers Cian | 1 Baggios Dilemma | 62% | 9 | 6º | 1º | ❌ errou |
| 17:29 Valley | Padrão | 3 Hawkfield Nina | 1 Captainannie | 71% | 9 | 5º | 3º | ❌ errou |
| 17:29 Valley | Padrão | 3 Hawkfield Nina | 4 Flomur Smokie | 70% | 9 | 5º | 1º | ❌ errou |
| 17:29 Valley | Padrão | 5 Hawkfield Zippy | 1 Captainannie | 68% | 9 | 2º | 3º | ✅ acertou |
| 17:29 Valley | Padrão | 5 Hawkfield Zippy | 4 Flomur Smokie | 67% | 9 | 2º | 1º | ❌ errou |
| 17:31 Central Park | Padrão | 6 Wantthatone | 2 Whosdogisthat | 70% | 10 | 6º | 3º | ❌ errou |
| 17:31 Central Park | Padrão | 6 Wantthatone | 3 Dapper Beth | 68% | 10 | 6º | 2º | ❌ errou |
| 17:31 Central Park | Padrão | 1 Devonshire Lad | 2 Whosdogisthat | 62% | 10 | 1º | 3º | ✅ acertou |
| 17:31 Central Park | Padrão | 1 Devonshire Lad | 3 Dapper Beth | 60% | 9 | 1º | 2º | ✅ acertou |
| 17:37 Dunstall Park | Padrão | 3 Lov De Nitelife | 6 Hotshot Hero | 83% | 10 | 3º | 6º | ✅ acertou |
| 17:37 Dunstall Park | Padrão | 5 Roseville Daisy | 6 Hotshot Hero | 81% | 9 | 2º | 6º | ✅ acertou |
| 17:37 Dunstall Park | Padrão | 4 Timahoe Rocky | 6 Hotshot Hero | 72% | 9 | 1º | 6º | ✅ acertou |
| 17:37 Dunstall Park | Padrão | 1 Transfusion | 6 Hotshot Hero | 68% | 9 | 4º | 6º | ✅ acertou |
| 17:37 Dunstall Park | Padrão | 2 Belindas Royal | 6 Hotshot Hero | 67% | 10 | 5º | 6º | ✅ acertou |
| 17:49 Central Park | Padrão | 2 Hollyoakachilles | 3 Sennas Spirit | 78% | 10 | 4º | 2º | ❌ errou |
| 17:49 Central Park | Padrão | 1 Barnfield Lola | 3 Sennas Spirit | 70% | 9 | 6º | 2º | ❌ errou |
| 17:49 Central Park | Padrão | 4 Blossomfort Coco | 3 Sennas Spirit | 66% | 9 | 3º | 2º | ❌ errou |
| 18:02 Towcester | Padrão | 3 Adamant Finn | 5 Clona Bingo | 83% | 9 | 1º | 5º | ✅ acertou |
| 18:02 Towcester | Padrão | 4 Ballymac Seomra | 1 Kingdom Sparkle | 71% | 10 | 3º | 2º | ❌ errou |
| 18:02 Towcester | Padrão | 4 Ballymac Seomra | 5 Clona Bingo | 71% | 10 | 3º | 5º | ✅ acertou |
| 18:14 Monmore | Padrão | 2 Joes Luck | 1 Without Wings | 68% | 9 | 5º | 3º | ❌ errou |
| 18:14 Monmore | Padrão | 3 Rinn Soileir | 1 Without Wings | 66% | 9 | 2º | 3º | ✅ acertou |
| 18:31 Monmore | Padrão | 2 Zenith Dazzler | 3 Whisky Elsa | 77% | 9 | 5º | 4º | ❌ errou |
| 18:31 Monmore | Padrão | 2 Zenith Dazzler | 1 Emers Julie | 63% | 9 | 5º | 3º | ❌ errou |
| 18:37 Newcastle | Padrão | 2 So Its Lillie | 6 Romeo Mig | 83% | 9 | 4º | 6º | ✅ acertou |
| 18:37 Newcastle | Padrão | 2 So Its Lillie | 1 Bramble Revel | 75% | 10 | 4º | 2º | ❌ errou |
| 18:42 Hove | Padrão | 3 Droopys Prospect | 6 Rickys Gunner | 58% | 9 | 1º | 2º | ✅ acertou |
| 18:48 Monmore | Padrão | 2 Aero Stays | 3 Has A Squeak | 76% | 10 | 1º | 6º | ✅ acertou |
| 18:48 Monmore | Padrão | 2 Aero Stays | 6 Cazzers Ellie | 62% | 10 | 1º | 4º | ✅ acertou |
| 18:48 Monmore | Padrão | 1 Beaming Cocoa | 6 Cazzers Ellie | 61% | 10 | 5º | 4º | ❌ errou |
| 18:48 Monmore | Padrão | 4 Swift Flo | 6 Cazzers Ellie | 59% | 9 | 3º | 4º | ✅ acertou |
| 18:48 Monmore | Padrão | 5 Bloos Bro Bugsy | 6 Cazzers Ellie | 57% | 10 | 2º | 4º | ✅ acertou |
| 18:53 Newcastle | Padrão | 6 Betgoodwin Tom | 3 Greenwell Kelly | 60% | 10 | 4º | 6º | ✅ acertou |
| 18:53 Newcastle | Padrão | 4 Shelookslikefun | 5 Greenwell Gomez | 56% | 9 | 2º | 1º | ❌ errou |
| 18:53 Newcastle | Padrão | 4 Shelookslikefun | 3 Greenwell Kelly | 55% | 9 | 2º | 6º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 3 Misterin Sam | 6 Corrageenrunaway | 83% | 9 | 3º | 6º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 3 Misterin Sam | 1 Fairly Silky | 78% | 9 | 3º | 4º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 4 Saunders Blue | 6 Corrageenrunaway | 75% | 10 | 1º | 6º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 3 Misterin Sam | 5 Ballinabola Juno | 73% | 9 | 3º | 5º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 4 Saunders Blue | 1 Fairly Silky | 67% | 10 | 1º | 4º | ✅ acertou |
| 18:56 Enniscorthy | Padrão | 4 Saunders Blue | 5 Ballinabola Juno | 62% | 10 | 1º | 5º | ✅ acertou |
| 18:59 Hove | Padrão | 1 Burrow Lightyear | 3 Wedontdopanic | 71% | 9 | 1º | 5º | ✅ acertou |
| 18:59 Hove | Padrão | 4 The Hill | 3 Wedontdopanic | 62% | 9 | 4º | 5º | ✅ acertou |
| 18:59 Hove | Padrão | 6 Portobello Quay | 3 Wedontdopanic | 58% | 9 | 2º | 5º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 1 Neds Friend | 6 Tyford Diamond | 69% | 9 | 2º | 5º | ✅ acertou |
| 19:14 Enniscorthy | Padrão | 5 Poor But Happy | 6 Tyford Diamond | 58% | 9 | 1º | 5º | ✅ acertou |
| 19:27 Newcastle | Padrão | 6 Blacklisted | 5 Sunnyside Fergie | 72% | 9 | 1º | 5º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 6 Marions Bingo | 5 Dashing Oscor | 66% | 9 | 3º | 6º | ✅ acertou |
| 19:31 Enniscorthy | Padrão | 6 Marions Bingo | 3 Hillbilly Bambi | 59% | 9 | 3º | 2º | ❌ errou |
| 19:31 Enniscorthy | Padrão | 2 Wheelagowershine | 5 Dashing Oscor | 58% | 9 | 1º | 6º | ✅ acertou |
| 19:33 Hove | Padrão | 6 Simba Boy | 4 Finnery Nike | 69% | 9 | 4º | 5º | ✅ acertou |
| 19:33 Hove | Padrão | 3 Epic Holly | 2 Coolavanny Nancy | 69% | 9 | 1º | 2º | ✅ acertou |
| 19:33 Hove | Padrão | 1 Lose Control | 2 Coolavanny Nancy | 60% | 9 | 3º | 2º | ❌ errou |
| 19:49 Hove | Padrão | 2 Ower Cracker | 4 Clonkeen Mixer | 65% | 9 | 2º | 3º | ✅ acertou |
| 19:49 Hove | Padrão | 1 Zenith Eze | 3 Slick Scout | 56% | 10 | 1º | 5º | ✅ acertou |
| 19:50 Galway | Padrão | 4 Elevator Rose | 3 Badgerfort Jody | 87% | 10 | 1º | 2º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 3 Liams Thunder | 5 Ballinabola Maya | 82% | 9 | 1º | 6º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 1 Related Two | 5 Ballinabola Maya | 76% | 10 | 3º | 6º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 1 Related Two | 2 Tobergal Rosie | 75% | 9 | 3º | 4º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 1 Related Two | 6 Battstreet Lady | 75% | 9 | 3º | 5º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 4 Whitewood Murf | 5 Ballinabola Maya | 73% | 9 | 2º | 6º | ✅ acertou |
| 19:51 Enniscorthy | Padrão | 4 Whitewood Murf | 6 Battstreet Lady | 72% | 9 | 2º | 5º | ✅ acertou |
| 20:01 Newcastle | Padrão | 3 Toddys Time | 5 Epic Titan | 83% | 10 | 2º | 1º | ❌ errou |
| 20:01 Newcastle | Padrão | 4 Thanks Magic | 5 Epic Titan | 76% | 9 | 5º | 1º | ❌ errou |
| 20:01 Newcastle | Padrão | 3 Toddys Time | 4 Thanks Magic | 62% | 9 | 2º | 5º | ✅ acertou |
| 20:01 Newcastle | Padrão | 2 My Twilight Zone | 5 Epic Titan | 60% | 9 | 4º | 1º | ❌ errou |
| 20:07 Hove | Padrão | 5 Lupi Lopez | 4 Greenys Prince | 59% | 9 | 4º | 3º | ❌ errou |
| 20:07 Hove | Padrão | 1 Gigis Parachute | 4 Greenys Prince | 58% | 9 | 5º | 3º | ❌ errou |
| 20:09 Enniscorthy | Padrão | 6 Whisper Kiki | 5 Tagalong Dee | 78% | 10 | 4º | 6º | ✅ acertou |
| 20:09 Enniscorthy | Padrão | 4 Monbeg Park | 5 Tagalong Dee | 68% | 9 | 3º | 6º | ✅ acertou |
| 20:09 Enniscorthy | Padrão | 3 Lord Nico | 5 Tagalong Dee | 65% | 10 | 5º | 6º | ✅ acertou |
| 20:09 Enniscorthy | Padrão | 4 Monbeg Park | 1 Cant Be Silent | 65% | 9 | 3º | 1º | ❌ errou |
| 20:13 Monmore | Padrão | 3 Newinn Pauline | 2 Sugar Gold | 62% | 10 | 4º | 5º | ✅ acertou |
| 20:24 Hove | Padrão | 2 Violet Freya | 1 Aston Martini | 73% | 10 | 3º | 2º | ❌ errou |
| 20:24 Hove | Padrão | 2 Violet Freya | 4 Burrows Bluebell | 69% | 9 | 3º | 5º | ✅ acertou |
| 20:24 Hove | Padrão | 3 Ferryforth Bonny | 1 Aston Martini | 63% | 10 | 4º | 2º | ❌ errou |
| 20:24 Hove | Padrão | 3 Ferryforth Bonny | 4 Burrows Bluebell | 58% | 10 | 4º | 5º | ✅ acertou |
| 20:26 Enniscorthy | Padrão | 5 Cians Bucko | 2 Ballinabola Toni | 84% | 10 | 1º | 6º | ✅ acertou |
| 20:26 Enniscorthy | Padrão | 5 Cians Bucko | 1 Fairly Light | 74% | 9 | 1º | 2º | ✅ acertou |
| 20:26 Enniscorthy | Padrão | 3 Highview Trive | 2 Ballinabola Toni | 73% | 9 | 5º | 6º | ✅ acertou |
| 20:26 Enniscorthy | Padrão | 1 Fairly Light | 2 Ballinabola Toni | 65% | 10 | 2º | 6º | ✅ acertou |
| 20:30 Galway | Padrão | 2 Sophias Choice | 1 Killanin Bono | 79% | 9 | 4º | 6º | ✅ acertou |
| 20:30 Galway | Padrão | 2 Sophias Choice | 6 Flyers Burger | 79% | 9 | 4º | 5º | ✅ acertou |
| 20:30 Galway | Padrão | 2 Sophias Choice | 4 Fortune Seven | 76% | 10 | 4º | 1º | ❌ errou |
| 20:31 Monmore | Padrão | 4 Ballyboy News | 1 Aero Crumpet | 84% | 9 | 4º | 5º | ✅ acertou |
| 20:31 Monmore | Padrão | 2 Marinas Victoria | 1 Aero Crumpet | 81% | 9 | 3º | 5º | ✅ acertou |
| 20:31 Monmore | Padrão | 4 Ballyboy News | 3 Amka Raven | 62% | 9 | 4º | 1º | ❌ errou |
| 20:31 Monmore | Padrão | 4 Ballyboy News | 6 Yama King | 61% | 9 | 4º | 2º | ❌ errou |
| 20:31 Monmore | Padrão | 2 Marinas Victoria | 3 Amka Raven | 57% | 9 | 3º | 1º | ❌ errou |
| 20:36 Newcastle | Padrão | 5 Santas Amigo | 4 Toddys Vision | 83% | 9 | 1º | 3º | ✅ acertou |
| 20:36 Newcastle | Padrão | 5 Santas Amigo | 3 Kilmore Cash | 82% | 9 | 1º | 5º | ✅ acertou |
| 20:36 Newcastle | Padrão | 1 Droopys Bookem | 6 Fabulous Harmony | 75% | 9 | 4º | 2º | ❌ errou |
| 20:36 Newcastle | Padrão | 3 Kilmore Cash | 6 Fabulous Harmony | 62% | 9 | 5º | 2º | ❌ errou |
| 20:36 Newcastle | Padrão | 3 Kilmore Cash | 4 Toddys Vision | 51% | 10 | 5º | 3º | ❌ errou |
| 20:43 Enniscorthy | Padrão | 2 Search For Glory | 5 Cant Be Shy | 73% | 9 | 2º | 5º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 6 Toker Bridge | 1 Lady Sky Blue | 69% | 10 | 3º | 6º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 2 Search For Glory | 1 Lady Sky Blue | 68% | 10 | 2º | 6º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 3 Monbeg Natalie | 1 Lady Sky Blue | 61% | 9 | 4º | 6º | ✅ acertou |
| 20:43 Enniscorthy | Padrão | 6 Toker Bridge | 3 Monbeg Natalie | 59% | 9 | 3º | 4º | ✅ acertou |
| 20:54 Shelbourne Park | Padrão | 5 Gealltanas Bill | 1 Yaya Wan More | 86% | 9 | 2º | 3º | ✅ acertou |
| 20:54 Shelbourne Park | Padrão | 5 Gealltanas Bill | 2 Gealltanas Zach | 78% | 10 | 2º | 4º | ✅ acertou |
| 20:54 Shelbourne Park | Padrão | 3 Vixen Encounter | 1 Yaya Wan More | 77% | 9 | 5º | 3º | ❌ errou |
| 20:54 Shelbourne Park | Padrão | 3 Vixen Encounter | 4 Ifthe Hat Fits | 70% | 9 | 5º | 6º | ✅ acertou |
| 21:01 Enniscorthy | Padrão | 2 Ravens Lady | 6 Fairy Bridge | 74% | 9 | 4º | 6º | ✅ acertou |
| 21:01 Enniscorthy | Padrão | 2 Ravens Lady | 3 Faraway Downs | 62% | 9 | 4º | 5º | ✅ acertou |
| 21:01 Enniscorthy | Padrão | 2 Ravens Lady | 4 Tomahurra Scar | 57% | 9 | 4º | 3º | ❌ errou |
| 21:10 Galway | Padrão | 4 Annadown Chloe | 5 Koby | 81% | 9 | 1º | 4º | ✅ acertou |
| 21:16 Hove | Padrão | 4 Bonoandutoo | 6 Rapido Willow | 58% | 10 | 4º | 3º | ❌ errou |
| 21:16 Hove | Padrão | 1 Flojo | 6 Rapido Willow | 55% | 9 | 1º | 3º | ✅ acertou |
| 21:23 Monmore | Padrão | 4 Dunstein | 2 Crossfield Jess | 62% | 10 | 3º | 1º | ❌ errou |
| 21:23 Monmore | Padrão | 3 Soapbox Hope | 2 Crossfield Jess | 60% | 9 | 2º | 1º | ❌ errou |
| 21:28 Newcastle | Padrão | 1 Howay Big Dan | 4 Greenwell Tessa | 82% | 9 | 2º | 4º | ✅ acertou |
| 21:28 Newcastle | Padrão | 6 Greenwell Hagler | 4 Greenwell Tessa | 75% | 10 | 1º | 4º | ✅ acertou |
| 21:28 Newcastle | Padrão | 2 Crooks Sambuca | 4 Greenwell Tessa | 75% | 9 | 3º | 4º | ✅ acertou |
| 21:30 Shelbourne Park | Padrão | 5 At Large | 1 Banacek | 74% | 9 | 1º | 4º | ✅ acertou |
| 21:46 Newcastle | Padrão | 6 Greenwell Bolt | 3 Byebye Tonali | 76% | 9 | 4º | 2º | ❌ errou |
| 21:48 Shelbourne Park | Padrão | 4 Vale Raven | 5 Taplagh Bonnie | 65% | 9 | 5º | 6º | ✅ acertou |
| 21:48 Shelbourne Park | Padrão | 4 Vale Raven | 2 Tommys Gift | 62% | 9 | 5º | 1º | ❌ errou |
| 21:50 Galway | Padrão | 6 Portumna Frankie | 5 Brynoffa Titch | 60% | 10 | 2º | 6º | ✅ acertou |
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
| 11:38 Harlow | Padrão | 5 Ballintine Ten | 4 Cofam Princess | 73% | 9 | 4º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 3 Tiermana Sally | 4 Cofam Princess | 72% | 9 | 3º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 3 Tiermana Sally | 6 Salems Margarita | 64% | 9 | 3º | 1º | ❌ errou |
| 11:43 Central Park | Padrão | 1 Hollyhill Shari | 3 Reagrove Boyo | 74% | 9 | 2º | 4º | ✅ acertou |
| 11:43 Central Park | Padrão | 1 Hollyhill Shari | 6 Pluckanes Bell | 67% | 10 | 2º | 6º | ✅ acertou |
| 11:43 Central Park | Padrão | 4 Ballinabola Lara | 6 Pluckanes Bell | 61% | 9 | 5º | 6º | ✅ acertou |
| 11:43 Central Park | Padrão | 2 Barnfield Bonbon | 3 Reagrove Boyo | 57% | 9 | 3º | 4º | ✅ acertou |
| 11:52 Hove | Padrão | 2 Jacktavern Mojo | 4 Droopys Runaway | 56% | 9 | 3º | 5º | ✅ acertou |
| 11:54 Harlow | Padrão | 3 Sloyans Ace | 5 Castlehill Jet | 78% | 9 | 5º | 4º | ❌ errou |
| 12:04 Mullingar | Padrão | 5 Tonight Only | 3 Hold It Daisy | 67% | 9 | 5º | 6º | ✅ acertou |
| 12:04 Mullingar | Padrão | 6 Lahinch Toby | 2 Killeshil Oak | 65% | 10 | 1º | 3º | ✅ acertou |
| 12:04 Mullingar | Padrão | 1 Trapper Shadow | 3 Hold It Daisy | 58% | 9 | 4º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Day Tripper | 5 Foxrock Bell | 75% | 9 | 1º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Be The Key | 4 Maddox Rose | 68% | 10 | 2º | 3º | ✅ acertou |
| 12:12 Harlow | Padrão | 3 Salems Moonshine | 4 Maddox Rose | 67% | 9 | 6º | 3º | ❌ errou |
| 12:12 Harlow | Padrão | 6 Ardnasool Hulk | 5 Foxrock Bell | 66% | 10 | 4º | 5º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 2 Run Amie | 82% | 9 | 1º | 4º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 5 Marinas Bubble | 79% | 10 | 1º | 2º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 1 Renaes Girl | 76% | 9 | 1º | 5º | ✅ acertou |
| 12:21 Mullingar | Padrão | 3 Lahinch Molly | 6 Knockmant Twirl | 79% | 10 | 3º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 6 Knockmant Twirl | 73% | 9 | 5º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 1 Balthasar | 71% | 9 | 5º | 4º | ❌ errou |
| 12:21 Mullingar | Padrão | 3 Lahinch Molly | 2 Saimer Skyline | 71% | 9 | 3º | 2º | ❌ errou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 2 Saimer Skyline | 63% | 9 | 5º | 2º | ❌ errou |
| 12:21 Mullingar | Padrão | 2 Saimer Skyline | 6 Knockmant Twirl | 61% | 10 | 2º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 1 Balthasar | 6 Knockmant Twirl | 53% | 10 | 4º | 6º | ✅ acertou |
| 12:34 Central Park | Padrão | 1 Abbodabbo Emma | 6 Beach Party | 53% | 9 | 3º | 2º | ❌ errou |
| 12:38 Mullingar | Padrão | 3 Clodcar Lilly | 6 Road West | 71% | 9 | 1º | 5º | ✅ acertou |
| 12:46 Harlow | Padrão | 3 Bambina | 1 Battle Grace | 59% | 9 | 3º | 4º | ✅ acertou |
| 12:51 Central Park | Padrão | 4 Anglesey West | 1 Ravestock Buck | 79% | 9 | 2º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Bumble Brie | 1 Ravestock Buck | 77% | 9 | 3º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 3 Snowdon Clyde | 1 Ravestock Buck | 71% | 9 | 5º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Bumble Brie | 6 Eire Force Two | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 6 Trapper Suzie | 82% | 9 | 1º | 3º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 3 Ballyfore Blonde | 80% | 9 | 1º | 4º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 5 Tabasco | 75% | 9 | 1º | 6º | ✅ acertou |
| 12:54 Mullingar | Padrão | 2 Scary Journey | 6 Trapper Suzie | 70% | 9 | 2º | 3º | ✅ acertou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 6 Trapper Suzie | 68% | 9 | 5º | 3º | ❌ errou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 2 Scary Journey | 66% | 9 | 1º | 2º | ✅ acertou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 3 Ballyfore Blonde | 65% | 9 | 5º | 4º | ❌ errou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 5 Tabasco | 59% | 10 | 5º | 6º | ✅ acertou |
| 12:59 Hove | Padrão | 3 Droopys Delux | 1 Sheer Haze | 80% | 10 | 4º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 2 Yougo Freddie | 1 Sheer Haze | 78% | 10 | 2º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 5 Westwood Ted | 1 Sheer Haze | 69% | 9 | 3º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 6 Droopys Invasion | 1 Sheer Haze | 67% | 9 | 5º | 1º | ❌ errou |
| 13:08 Central Park | Padrão | 1 Swift Paxton | 2 Super Cooper | 78% | 9 | 1º | 3º | ✅ acertou |
| 13:08 Central Park | Padrão | 6 Roaming Polly | 5 Harlequin Missy | 62% | 10 | 2º | 4º | ✅ acertou |
| 13:17 Hove | Padrão | 5 Jacktavern Lab | 2 Swift Zane | 73% | 9 | 4º | 2º | ❌ errou |
| 13:19 Harlow | Padrão | 4 Jamaica Smiles | 3 Fridays Ariana | 80% | 10 | 5º | 4º | ❌ errou |
| 13:19 Harlow | Padrão | 5 Foxrock Cupatae | 3 Fridays Ariana | 60% | 10 | 3º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 4 Jamaica Smiles | 6 Rapido Aria | 55% | 9 | 5º | 2º | ❌ errou |
| 13:26 Central Park | Padrão | 3 Deelish Millie | 6 Barnora Alexa | 65% | 9 | 2º | 5º | ✅ acertou |
| 13:37 Harlow | Padrão | 4 Lemon Beaufort | 1 Battle Ariya | 68% | 9 | 5º | 1º | ❌ errou |
| 13:42 Central Park | Padrão | 4 Beach Time | 5 Speedy Simone | 78% | 9 | 3º | 5º | ✅ acertou |
| 13:54 Harlow | Padrão | 3 Ballybrennan Tim | 6 Scroggy Moe | 63% | 9 | 1º | 3º | ✅ acertou |
| 13:54 Harlow | Padrão | 1 Faces And Places | 6 Scroggy Moe | 50% | 9 | 2º | 3º | ✅ acertou |
| 14:14 Central Park | Padrão | 6 Aghaburren Pete | 2 Beach Weather | 80% | 9 | 2º | 5º | ✅ acertou |
| 14:14 Central Park | Padrão | 4 Russmur Dancer | 2 Beach Weather | 76% | 9 | 3º | 5º | ✅ acertou |
| 14:14 Central Park | Padrão | 4 Russmur Dancer | 5 Silver Trumpet | 60% | 9 | 3º | 6º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Bossy Bullet | 3 Cavan For Sam | 81% | 9 | 2º | 5º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Bossy Bullet | 2 Topper Shea | 74% | 9 | 2º | 6º | ✅ acertou |
| 14:29 Kinsley | Padrão | 1 Westfield Wispa | 4 Cactus Closedown | 88% | 9 | 3º | 6º | ✅ acertou |
| 14:29 Kinsley | Padrão | 1 Westfield Wispa | 2 Catunda Nova | 57% | 10 | 3º | 2º | ❌ errou |
| 14:36 Newcastle | Padrão | 6 Blackhouse Flock | 5 Lump On Col | 77% | 9 | 1º | 3º | ✅ acertou |
| 14:36 Newcastle | Padrão | 1 Tyne Tees Richie | 5 Lump On Col | 65% | 9 | 2º | 3º | ✅ acertou |
| 14:36 Newcastle | Padrão | 6 Blackhouse Flock | 1 Tyne Tees Richie | 65% | 9 | 1º | 2º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 1 Hi Tyson | 3 Releaseyawiggle | 81% | 10 | 2º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 4 Vale Spot | 3 Releaseyawiggle | 63% | 9 | 1º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 1 Hi Tyson | 5 Phantasma | 59% | 9 | 2º | 5º | ✅ acertou |
| 14:48 Kinsley | Padrão | 5 Individual Man | 1 Flyers Lemon | 62% | 9 | 3º | 1º | ❌ errou |
| 14:48 Kinsley | Padrão | 2 Ballymac Frisby | 1 Flyers Lemon | 56% | 9 | 2º | 1º | ❌ errou |
| 15:07 Kinsley | Padrão | 5 Swift Perry | 4 Westfield Ramfis | 69% | 10 | 3º | 5º | ✅ acertou |
| 15:26 Kinsley | Padrão | 4 Grantstown Road | 2 Crystal Ray | 73% | 9 | 2º | 3º | ✅ acertou |
| 15:26 Kinsley | Padrão | 4 Grantstown Road | 5 Ramblin Frosty | 68% | 9 | 2º | 5º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 6 Holmleigh Gill | 83% | 9 | 1º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 4 My Brindle Diva | 78% | 9 | 1º | 6º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 3 Trapstyle Dubois | 76% | 9 | 3º | 5º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 2 Ollys Jill | 75% | 10 | 1º | 2º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 6 Holmleigh Gill | 71% | 9 | 3º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 2 Ollys Jill | 59% | 9 | 3º | 2º | ❌ errou |
| 15:44 Kinsley | Padrão | 5 Private Kevin | 4 Jella | 66% | 9 | 3º | 4º | ✅ acertou |
| 15:44 Kinsley | Padrão | 6 Bellmore Ozzy | 4 Jella | 64% | 9 | 2º | 4º | ✅ acertou |
| 15:44 Kinsley | Padrão | 2 Deecee Gracie | 4 Jella | 56% | 9 | 5º | 4º | ❌ errou |
| 15:59 Star Pelaw | Padrão | 1 Millroad Rain | 6 Get Thumper | 71% | 9 | 3º | 2º | ❌ errou |
| 15:59 Star Pelaw | Padrão | 5 Keefill Digger | 6 Get Thumper | 54% | 9 | 1º | 2º | ✅ acertou |
| 16:03 Kinsley | Padrão | 1 Grumpy Adagio | 2 Crystal Henry | 80% | 9 | 2º | 4º | ✅ acertou |
| 16:16 Towcester | Padrão | 4 Amka Patch | 2 Newline Codi | 69% | 9 | 2º | 3º | ✅ acertou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 1 Westforth Sammy | 77% | 9 | 5º | 2º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 4 Inclement Dancer | 71% | 9 | 5º | 1º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 3 Coolavannydelboy | 69% | 10 | 5º | 4º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 6 Bitzer Maloney | 4 Inclement Dancer | 66% | 9 | 3º | 1º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 6 Bitzer Maloney | 3 Coolavannydelboy | 63% | 9 | 3º | 4º | ✅ acertou |
| 16:22 Kinsley | Padrão | 1 Zebedee Paphos | 5 Twisted Logic | 70% | 9 | 1º | 3º | ✅ acertou |
| 16:34 Towcester | Padrão | 6 Ballymac Andre | 4 Ya Rite | 69% | 10 | 4º | 2º | ❌ errou |
| 16:34 Towcester | Padrão | 3 Miss Money Mad | 4 Ya Rite | 53% | 10 | 6º | 2º | ❌ errou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 1 Inclement Shadow | 68% | 9 | 3º | 2º | ❌ errou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 2 Links Ginola | 66% | 9 | 3º | 5º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 4 Mirandas Best | 1 Inclement Shadow | 65% | 9 | 1º | 2º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 4 Mirandas Best | 2 Links Ginola | 63% | 9 | 1º | 5º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 4 Mirandas Best | 53% | 9 | 3º | 1º | ❌ errou |
| 16:41 Kinsley | Padrão | 4 Conlig Annie | 2 Hollywell Spice | 79% | 9 | 1º | 2º | ✅ acertou |
| 16:41 Kinsley | Padrão | 4 Conlig Annie | 3 Killieford Alpha | 75% | 9 | 1º | 4º | ✅ acertou |
| 16:59 Kinsley | Padrão | 4 Toems Diva | 2 Treanmanagh Ruby | 66% | 9 | 1º | 5º | ✅ acertou |
| 16:59 Kinsley | Padrão | 5 Glenvale Dave | 2 Treanmanagh Ruby | 59% | 10 | 3º | 5º | ✅ acertou |
| 16:59 Kinsley | Padrão | 6 Speedy Killeavy | 3 Swift Loch | 52% | 9 | 4º | 6º | ✅ acertou |
| 17:06 Newcastle | Padrão | 4 Fabulous Leona | 6 Indelible Mark | 73% | 9 | 1º | 3º | ✅ acertou |
| 17:12 Towcester | Padrão | 2 Mustang Razor | 1 Trapstyle Happy | 74% | 10 | 4º | 3º | ❌ errou |
| 17:18 Kinsley | Padrão | 4 Norristown May | 5 Ventry Oracle | 81% | 9 | 3º | 2º | ❌ errou |
| 17:18 Kinsley | Padrão | 4 Norristown May | 3 Critical Katie | 68% | 10 | 3º | 4º | ✅ acertou |
| 17:24 Newcastle | Padrão | 5 Emmas Teddy | 4 Solway Charm | 77% | 9 | 3º | 2º | ❌ errou |
| 17:24 Newcastle | Padrão | 6 Droopys Lakota | 4 Solway Charm | 77% | 10 | 5º | 2º | ❌ errou |
| 17:31 Towcester | Padrão | 3 Savana Perama | 1 Moolah | 78% | 9 | 2º | 3º | ✅ acertou |
| 17:31 Towcester | Padrão | 3 Savana Perama | 5 Freeway Dotty | 62% | 9 | 2º | 4º | ✅ acertou |
| 17:31 Towcester | Padrão | 2 Ballymac Nats | 5 Freeway Dotty | 60% | 9 | 5º | 4º | ❌ errou |
| 17:43 Newcastle | Padrão | 6 Annadown Alice | 1 Dunelm Le Fee | 83% | 9 | fora top3 | 2º | ❌ errou |
| 17:43 Newcastle | Padrão | 3 Droopys Getin | 1 Dunelm Le Fee | 70% | 9 | 3º | 2º | ❌ errou |
| 17:49 Towcester | Padrão | 3 Unknown Alpha | 1 Netherton Lad | 63% | 9 | 3º | 4º | ✅ acertou |
| 18:02 Newcastle | Padrão | 6 Drombeg Olive | 5 Solway Pearl | 63% | 9 | 4º | 1º | ❌ errou |
| 18:08 Dunstall Park | Padrão | 4 Darbys Harlie | 1 Skin Fade | 65% | 9 | 5º | 1º | ❌ errou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 6 Savana Grandad | 79% | 9 | 1º | 4º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 4 Jura Go Bucko | 76% | 9 | 1º | 5º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 2 Rockmount Moe | 68% | 9 | 1º | 2º | ✅ acertou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 1 Sandlash Sunrise | 84% | 10 | 2º | 4º | ✅ acertou |
| 18:18 Sheffield | Padrão | 4 Rossa Zinnia | 1 Sandlash Sunrise | 78% | 9 | 5º | 4º | ❌ errou |
| 18:18 Sheffield | Padrão | 2 Harton Nipper | 1 Sandlash Sunrise | 70% | 9 | 3º | 4º | ✅ acertou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 5 Economicalreason | 62% | 10 | 2º | 1º | ❌ errou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 4 Rossa Zinnia | 61% | 9 | 2º | 5º | ✅ acertou |
| 18:33 Romford | Padrão | 5 Pitchestoriches | 2 Velvet Kaela | 68% | 9 | 1º | 2º | ✅ acertou |
| 18:43 Sunderland | Padrão | 3 Ambers Hope | 6 Colrose Lady | 68% | 10 | 4º | 1º | ❌ errou |
| 18:43 Sunderland | Padrão | 3 Ambers Hope | 2 Seefin Bobby | 63% | 9 | 4º | 6º | ✅ acertou |
| 18:43 Sunderland | Padrão | 5 Rossa Bella | 2 Seefin Bobby | 62% | 9 | 2º | 6º | ✅ acertou |
| 18:48 Dunstall Park | Padrão | 4 Children Say | 3 Kelseys Angel | 68% | 9 | 3º | 5º | ✅ acertou |
| 18:48 Dunstall Park | Padrão | 4 Children Say | 1 Moyar Ivy | 59% | 9 | 3º | 2º | ❌ errou |
| 18:53 Romford | Padrão | 2 Jays Bruno | 5 Remember Ronnie | 77% | 9 | 6º | 1º | ❌ errou |
| 18:58 Sheffield | Padrão | 4 Cavies Orla | 6 Crystal Jet | 74% | 9 | 3º | 4º | ✅ acertou |
| 19:04 Harlow | Padrão | 1 Jura Yala Enki | 4 Luminous Cutie | 63% | 10 | 1º | 5º | ✅ acertou |
| 19:24 Harlow | Padrão | 1 Kender | 3 Savana Catapilla | 72% | 10 | 3º | 2º | ❌ errou |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 6 Ballybacon Hero | 83% | 10 | fora top3 | fora top3 | — |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 5 Thomasins Cross | 79% | 9 | fora top3 | fora top3 | — |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 1 Tullovin Bucko | 78% | 10 | fora top3 | 1º | ❌ errou |
| 19:31 Clonmel | Padrão | 4 Raceway Holly | 6 Ballybacon Hero | 66% | 10 | 2º | fora top3 | ✅ acertou |
| 19:31 Clonmel | Padrão | 1 Tullovin Bucko | 6 Ballybacon Hero | 59% | 9 | 1º | fora top3 | ✅ acertou |
| 19:31 Clonmel | Padrão | 5 Thomasins Cross | 6 Ballybacon Hero | 57% | 9 | fora top3 | fora top3 | — |
| 19:38 Sheffield | Padrão | 2 Oglala Ondo | 1 Keady Corky | 85% | 9 | 2º | 4º | ✅ acertou |
| 19:42 Shelbourne Park | Padrão | 5 Rios Miracle | 2 Devalera | 76% | 9 | 1º | 4º | ✅ acertou |
| 19:42 Shelbourne Park | Padrão | 4 Fercullen Ryan | 1 Old Cairo | 72% | 9 | 5º | 3º | ❌ errou |
| 19:43 Sunderland | Padrão | 5 Endova Chance | 6 Bangersandsmash | 73% | 9 | 1º | 2º | ✅ acertou |
| 19:51 Clonmel | Padrão | 4 Samrose Express | 2 Minor Cashout | 69% | 10 | 3º | 4º | ✅ acertou |
| 19:51 Clonmel | Padrão | 4 Samrose Express | 5 Glenbervie Chubs | 66% | 9 | 3º | 1º | ❌ errou |
| 19:58 Galway | Padrão | 1 Heathlawn Cash | 6 Megans Return | 80% | 9 | 3º | 5º | ✅ acertou |
| 19:58 Galway | Padrão | 1 Heathlawn Cash | 3 Let Them Talk | 79% | 9 | 3º | 6º | ✅ acertou |
| 19:58 Sheffield | Padrão | 3 Ridgedale Mazza | 1 Mistley Memory | 64% | 9 | 2º | 4º | ✅ acertou |
| 19:58 Sheffield | Padrão | 3 Ridgedale Mazza | 6 Colrose Flyer | 58% | 9 | 2º | 6º | ✅ acertou |
| 20:03 Sunderland | Padrão | 1 Maes Star | 4 Ballyquin Ash | 73% | 7 | 4º | 1º | ❌ errou |
| 20:03 Sunderland | Padrão | 3 Baby Centurion | 4 Ballyquin Ash | 72% | 7 | 5º | 1º | ❌ errou |
| 20:06 Tralee | Padrão | 5 Lissycasey Liam | 2 Canyoutell | 69% | 6 | 5º | 2º | ❌ errou |
| 20:08 Dunstall Park | Padrão | 4 Swift Yanny | 3 Fast Walk | 89% | 8 | 2º | 4º | ✅ acertou |
| 20:08 Dunstall Park | Padrão | 1 Holeinmybucket | 3 Fast Walk | 79% | 8 | 1º | 4º | ✅ acertou |
| 20:08 Dunstall Park | Padrão | 6 Ballymac Arbac | 3 Fast Walk | 78% | 8 | 3º | 4º | ✅ acertou |
| 20:08 Dunstall Park | Padrão | 5 Rathsilla Gizmo | 3 Fast Walk | 66% | 8 | 5º | 4º | ❌ errou |
| 20:08 Kilkenny | Padrão | 5 Galeno | 3 Cashel Tom | 69% | 8 | 3º | 2º | ❌ errou |
| 20:08 Kilkenny | Padrão | 2 Macs Rosie | 3 Cashel Tom | 56% | 8 | 4º | 2º | ❌ errou |
| 20:10 Waterford | Padrão | 1 My Best Mate | 6 Charming Kat | 84% | 7 | 2º | 4º | ✅ acertou |
| 20:10 Waterford | Padrão | 3 Caylas Hope | 6 Charming Kat | 74% | 6 | 3º | 4º | ✅ acertou |
| 20:16 Harlow | Padrão | 3 Swift Zaylee | 2 Doreens Ash | 78% | 7 | 1º | 5º | ✅ acertou |
| 20:20 Dundalk | Padrão | 6 Aunt Venus | 4 Abbeyville Japan | 75% | 8 | 4º | 5º | ✅ acertou |
| 20:20 Dundalk | Padrão | 6 Aunt Venus | 1 Panda Jack | 72% | 7 | 4º | 6º | ✅ acertou |
| 20:20 Dundalk | Padrão | 3 Domingo Bella | 1 Panda Jack | 56% | 6 | 1º | 6º | ✅ acertou |
| 20:20 Dundalk | Padrão | 6 Aunt Venus | 5 Gwan Ar Tina | 55% | 7 | 4º | 2º | ❌ errou |
| 20:22 Kilkenny | Padrão | 6 Eyeofthekiln | 2 Comer Hondo | 87% | 8 | 2º | 6º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 3 Foyle Hill | 2 Comer Hondo | 82% | 7 | 3º | 6º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 1 Community Sport | 2 Comer Hondo | 81% | 8 | 4º | 6º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 5 Swift Quiver | 2 Comer Hondo | 78% | 7 | 5º | 6º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 4 Lemon Gogo | 2 Comer Hondo | 76% | 8 | 1º | 6º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 3 Foyle Hill | 4 Lemon Gogo | 58% | 6 | 3º | 1º | ❌ errou |
| 20:22 Kilkenny | Padrão | 3 Foyle Hill | 5 Swift Quiver | 55% | 6 | 3º | 5º | ✅ acertou |
| 20:22 Kilkenny | Padrão | 1 Community Sport | 5 Swift Quiver | 54% | 7 | 4º | 5º | ✅ acertou |
| 20:22 Tralee | Padrão | 5 Headleys Ronnie | 2 Cahirard Kango | 86% | 7 | 1º | 3º | ✅ acertou |
| 20:22 Tralee | Padrão | 6 Daleroad Poppy | 2 Cahirard Kango | 80% | 7 | 6º | 3º | ❌ errou |
| 20:22 Tralee | Padrão | 5 Headleys Ronnie | 4 Bounard Joanie | 79% | 8 | 1º | 2º | ✅ acertou |
| 20:22 Tralee | Padrão | 1 Sign On Hugo | 2 Cahirard Kango | 78% | 7 | 5º | 3º | ❌ errou |
| 20:22 Tralee | Padrão | 6 Daleroad Poppy | 4 Bounard Joanie | 70% | 8 | 6º | 2º | ❌ errou |
| 20:22 Tralee | Padrão | 5 Headleys Ronnie | 3 Coolemore Cookie | 69% | 8 | 1º | 4º | ✅ acertou |
| 20:22 Tralee | Padrão | 1 Sign On Hugo | 4 Bounard Joanie | 68% | 7 | 5º | 2º | ❌ errou |
| 20:22 Tralee | Padrão | 6 Daleroad Poppy | 3 Coolemore Cookie | 59% | 8 | 6º | 4º | ❌ errou |
| 20:22 Tralee | Padrão | 1 Sign On Hugo | 3 Coolemore Cookie | 56% | 8 | 5º | 4º | ❌ errou |
| 20:23 Sunderland | Padrão | 6 Hollyhill Dave | 1 Toonarmy Pippin | 81% | 7 | 4º | 3º | ❌ errou |
| 20:23 Sunderland | Padrão | 6 Hollyhill Dave | 4 Timahoe Shark | 76% | 7 | 4º | 1º | ❌ errou |
| 20:23 Sunderland | Padrão | 5 Monadreen Jazz | 4 Timahoe Shark | 62% | 7 | 5º | 1º | ❌ errou |
| 20:25 Waterford | Padrão | 2 Yonder Tara | 4 Coolemount Ger | 77% | 7 | 3º | 4º | ✅ acertou |
| 20:25 Waterford | Padrão | 6 Famous Gus | 4 Coolemount Ger | 68% | 7 | 2º | 4º | ✅ acertou |
| 20:28 Dunstall Park | Padrão | 2 Moyar Hill | 1 Al Be Chloe | 65% | 8 | 3º | 4º | ✅ acertou |
| 20:33 Romford | Padrão | 1 Scooby Amethyst | 3 Skidroe Lady | 65% | 7 | 3º | 4º | ✅ acertou |
| 20:35 Dundalk | Padrão | 4 Mandeville Pats | 3 Eglish Boy | 85% | 8 | 1º | 6º | ✅ acertou |
| 20:38 Sheffield | Padrão | 5 Crystal Charlie | 4 Jacobs Charm | 78% | 8 | 4º | 5º | ✅ acertou |
| 20:39 Tralee | Padrão | 3 Saleen Birdy | 4 In The Eyes | 68% | 7 | 3º | 6º | ✅ acertou |
| 20:40 Waterford | Padrão | 5 Eyup Sam | 2 Maximus Jet | 78% | 8 | 1º | 5º | ✅ acertou |
| 20:40 Waterford | Padrão | 5 Eyup Sam | 6 Billy Buster | 71% | 8 | 1º | 3º | ✅ acertou |
| 20:40 Waterford | Padrão | 5 Eyup Sam | 1 Nans Sophie | 64% | 7 | 1º | 2º | ✅ acertou |
| 20:40 Waterford | Padrão | 5 Eyup Sam | 3 Terrific Ted | 63% | 8 | 1º | 6º | ✅ acertou |
| 20:40 Waterford | Padrão | 5 Eyup Sam | 4 Marys Fault | 57% | 8 | 1º | 4º | ✅ acertou |
| 20:42 Shelbourne Park | Padrão | 2 Droopys Gameplan | 6 Tempted | 81% | 8 | 2º | fora top3 | ✅ acertou |
| 20:42 Shelbourne Park | Padrão | 3 Manch Rocker | 6 Tempted | 77% | 8 | 5º | fora top3 | ✅ acertou |
| 20:42 Shelbourne Park | Padrão | 4 Club Sandwiches | 6 Tempted | 75% | 8 | 1º | fora top3 | ✅ acertou |
| 20:42 Shelbourne Park | Padrão | 2 Droopys Gameplan | 5 Crossfield Mikel | 72% | 7 | 2º | 4º | ✅ acertou |
| 20:42 Shelbourne Park | Padrão | 3 Manch Rocker | 5 Crossfield Mikel | 66% | 7 | 5º | 4º | ❌ errou |
| 20:42 Shelbourne Park | Padrão | 4 Club Sandwiches | 5 Crossfield Mikel | 64% | 7 | 1º | 4º | ✅ acertou |
| 20:43 Clonmel | Padrão | 4 Keplar Schuman | 2 Please Kitty | 76% | 8 | 3º | 6º | ✅ acertou |
| 20:43 Clonmel | Padrão | 4 Keplar Schuman | 5 Da White Flash | 76% | 8 | 3º | 5º | ✅ acertou |
| 20:43 Clonmel | Padrão | 4 Keplar Schuman | 1 Giglis Freya | 71% | 7 | 3º | 4º | ✅ acertou |
| 20:43 Clonmel | Padrão | 4 Keplar Schuman | 6 Slaneyside Fairy | 68% | 7 | 3º | 1º | ❌ errou |
| 20:43 Sunderland | Padrão | 2 Fruity Pebbles | 5 Moyvane Alice | 76% | 6 | 6º | 5º | ❌ errou |
| 20:43 Sunderland | Padrão | 1 Strike It Minton | 5 Moyvane Alice | 74% | 6 | 1º | 5º | ✅ acertou |
| 20:43 Sunderland | Padrão | 4 Sunnyside Penny | 5 Moyvane Alice | 65% | 7 | 2º | 5º | ✅ acertou |
| 20:48 Dunstall Park | Padrão | 4 Noels Supreme | 3 Swift Zilch | 79% | 7 | 1º | 5º | ✅ acertou |
| 20:48 Dunstall Park | Padrão | 1 Dark Dreamer | 3 Swift Zilch | 79% | 8 | 2º | 5º | ✅ acertou |
| 20:48 Dunstall Park | Padrão | 4 Noels Supreme | 5 Bower Lioness | 67% | 8 | 1º | 4º | ✅ acertou |
| 20:48 Kilkenny | Padrão | 4 Deadly Ace | 5 Walkabout Murt | 79% | 8 | 2º | 4º | ✅ acertou |
| 20:48 Kilkenny | Padrão | 4 Deadly Ace | 1 Walkabout Johnny | 67% | 7 | 2º | 3º | ✅ acertou |
| 20:48 Kilkenny | Padrão | 4 Deadly Ace | 2 Edelweiss Melody | 66% | 7 | 2º | 5º | ✅ acertou |
| 20:48 Kilkenny | Padrão | 4 Deadly Ace | 3 Spudz Are Rotten | 59% | 8 | 2º | 1º | ❌ errou |
| 20:48 Kilkenny | Padrão | 4 Deadly Ace | 6 Kilgraney Bob | 57% | 7 | 2º | 6º | ✅ acertou |
| 20:52 Harlow | Padrão | 2 Yo Ranger | 1 Sister Peg | 89% | 7 | 3º | 5º | ✅ acertou |
| 20:55 Waterford | Padrão | 3 Rockmount Global | 6 Ballinabola Nyla | 82% | 8 | 3º | 6º | ✅ acertou |
| 20:58 Sheffield | Padrão | 4 Finnery Wendy | 1 Honour Face | 88% | 7 | 6º | 5º | ❌ errou |
| 20:58 Sheffield | Padrão | 6 Cotswold Prince | 1 Honour Face | 86% | 8 | 1º | 5º | ✅ acertou |
| 20:58 Sheffield | Padrão | 2 Ast Milgi Du | 1 Honour Face | 86% | 7 | 4º | 5º | ✅ acertou |
| 20:58 Sheffield | Padrão | 3 Jolly Arlo | 1 Honour Face | 80% | 7 | 3º | 5º | ✅ acertou |
| 20:58 Sheffield | Padrão | 4 Finnery Wendy | 5 Honour Bellie | 79% | 6 | 6º | 2º | ❌ errou |
| 20:58 Sheffield | Padrão | 6 Cotswold Prince | 5 Honour Bellie | 76% | 6 | 1º | 2º | ✅ acertou |
| 20:58 Sheffield | Padrão | 2 Ast Milgi Du | 5 Honour Bellie | 76% | 6 | 4º | 2º | ❌ errou |
| 20:58 Sheffield | Padrão | 3 Jolly Arlo | 5 Honour Bellie | 68% | 7 | 3º | 2º | ❌ errou |
| 20:58 Sheffield | Padrão | 5 Honour Bellie | 1 Honour Face | 66% | 8 | 2º | 5º | ✅ acertou |
| 20:58 Sheffield | Padrão | 6 Cotswold Prince | 3 Jolly Arlo | 61% | 7 | 1º | 3º | ✅ acertou |
| 21:00 Lifford | Padrão | 2 Fantastic News | 4 Equity Cross | 64% | 8 | 4º | 5º | ✅ acertou |
| 21:00 Newbridge | Padrão | 4 Jet Fighter | 5 Blessington Ace | 85% | 8 | 2º | 6º | ✅ acertou |
| 21:00 Newbridge | Padrão | 4 Jet Fighter | 1 Daisy Call | 79% | 8 | 2º | 5º | ✅ acertou |
| 21:00 Newbridge | Padrão | 6 Truly Julie | 5 Blessington Ace | 73% | 8 | 4º | 6º | ✅ acertou |
| 21:00 Newbridge | Padrão | 3 Admiral Kidd | 5 Blessington Ace | 71% | 7 | 1º | 6º | ✅ acertou |
| 21:00 Newbridge | Padrão | 6 Truly Julie | 1 Daisy Call | 66% | 7 | 4º | 5º | ✅ acertou |
| 21:00 Newbridge | Padrão | 3 Admiral Kidd | 1 Daisy Call | 63% | 6 | 1º | 5º | ✅ acertou |
| 21:00 Newbridge | Padrão | 2 Black Daimler | 1 Daisy Call | 60% | 6 | 3º | 5º | ✅ acertou |
| 21:01 Clonmel | Padrão | 5 Pops Lottie | 4 Slaneyside Beth | 79% | 8 | 3º | 2º | ❌ errou |
| 21:01 Clonmel | Padrão | 1 North Nifty | 4 Slaneyside Beth | 78% | 8 | 1º | 2º | ✅ acertou |
| 21:01 Clonmel | Padrão | 5 Pops Lottie | 6 Popular Gem | 77% | 8 | 3º | 6º | ✅ acertou |
| 21:01 Clonmel | Padrão | 1 North Nifty | 6 Popular Gem | 76% | 7 | 1º | 6º | ✅ acertou |
| 21:01 Clonmel | Padrão | 3 Cloheena Skye | 4 Slaneyside Beth | 71% | 8 | 4º | 2º | ❌ errou |
| 21:01 Clonmel | Padrão | 5 Pops Lottie | 2 Bionic Balor | 69% | 8 | 3º | 5º | ✅ acertou |
| 21:01 Clonmel | Padrão | 3 Cloheena Skye | 6 Popular Gem | 69% | 7 | 4º | 6º | ✅ acertou |
| 21:03 Sunderland | Padrão | 3 Sophias Hope | 1 Zesty Raspberry | 59% | 7 | 1º | 3º | ✅ acertou |
| 21:06 Galway | Padrão | 4 Crafty Superhero | 5 Kazankina | 85% | 7 | 1º | 2º | ✅ acertou |
| 21:06 Galway | Padrão | 4 Crafty Superhero | 1 Pierview Big Rob | 83% | 8 | 1º | 4º | ✅ acertou |
| 21:06 Galway | Padrão | 4 Crafty Superhero | 2 Ozark Magic | 83% | 7 | 1º | 5º | ✅ acertou |
| 21:06 Galway | Padrão | 4 Crafty Superhero | 3 Pierview Rocko | 77% | 8 | 1º | 3º | ✅ acertou |
| 21:06 Galway | Padrão | 4 Crafty Superhero | 6 Balure Diamond | 74% | 7 | 1º | 6º | ✅ acertou |
| 21:06 Galway | Padrão | 3 Pierview Rocko | 1 Pierview Big Rob | 60% | 7 | 3º | 4º | ✅ acertou |
| 21:08 Dunstall Park | Padrão | 2 Mercia Raven | 1 Detroit Blu | 60% | 7 | 4º | 6º | ✅ acertou |
| 21:08 Waterford | Padrão | 6 Bog Cush Billy | 1 Skahanrane Paddy | 76% | 7 | 2º | 4º | ✅ acertou |
| 21:08 Waterford | Padrão | 6 Bog Cush Billy | 3 Forge Ruby | 72% | 7 | 2º | 5º | ✅ acertou |
| 21:08 Waterford | Padrão | 6 Bog Cush Billy | 2 Roseville Gizmo | 70% | 6 | 2º | 6º | ✅ acertou |
| 21:13 Romford | Padrão | 2 Mad For Cash | 6 Capel Fortuna | 75% | 7 | 1º | 2º | ✅ acertou |
| 21:13 Romford | Padrão | 4 Droopys Rhona | 6 Capel Fortuna | 74% | 7 | 3º | 2º | ❌ errou |
| 21:13 Romford | Padrão | 3 Finchogue Fury | 6 Capel Fortuna | 64% | 7 | 4º | 2º | ❌ errou |
| 21:13 Romford | Padrão | 2 Mad For Cash | 3 Finchogue Fury | 63% | 7 | 1º | 4º | ✅ acertou |
| 21:13 Romford | Padrão | 4 Droopys Rhona | 3 Finchogue Fury | 61% | 7 | 3º | 4º | ✅ acertou |
| 21:18 Clonmel | Padrão | 3 Lacken Mandy | 1 Kevinsfort Trump | 84% | 8 | 1º | 6º | ✅ acertou |
| 21:18 Clonmel | Padrão | 3 Lacken Mandy | 6 Freeway Luna | 83% | 8 | 1º | 3º | ✅ acertou |
| 21:18 Clonmel | Padrão | 3 Lacken Mandy | 2 Beaky Blinders | 81% | 8 | 1º | 5º | ✅ acertou |
| 21:18 Clonmel | Padrão | 4 Dakota Gift | 1 Kevinsfort Trump | 72% | 8 | 4º | 6º | ✅ acertou |
| 21:18 Clonmel | Padrão | 5 Lennies Jamesmac | 1 Kevinsfort Trump | 68% | 7 | 2º | 6º | ✅ acertou |
| 21:24 Galway | Padrão | 1 Hollywell Eagle | 2 Ozark Sassy | 81% | 8 | 1º | 3º | ✅ acertou |
| 21:24 Galway | Padrão | 4 Westwood Jenson | 2 Ozark Sassy | 71% | 6 | 4º | 3º | ❌ errou |
| 21:24 Galway | Padrão | 3 Inception | 2 Ozark Sassy | 59% | 8 | 2º | 3º | ✅ acertou |
| 21:25 Limerick | Padrão | 1 Ballygibbon Smok | 6 Airfield Katie | 83% | 7 | 3º | 6º | ✅ acertou |
| 21:25 Limerick | Padrão | 4 Feed Me Quavers | 6 Airfield Katie | 75% | 7 | 5º | 6º | ✅ acertou |
| 21:25 Limerick | Padrão | 5 Coss Jane | 6 Airfield Katie | 70% | 7 | 4º | 6º | ✅ acertou |
| 21:28 Dunstall Park | Padrão | 2 Swift Wag | 5 Racecourse Pluto | 82% | 8 | 2º | 4º | ✅ acertou |
| 21:28 Dunstall Park | Padrão | 4 Sister Grace | 5 Racecourse Pluto | 78% | 8 | 1º | 4º | ✅ acertou |
| 21:28 Dunstall Park | Padrão | 2 Swift Wag | 1 Ashtons Ollie | 77% | 7 | 2º | 5º | ✅ acertou |
| 21:28 Dunstall Park | Padrão | 4 Sister Grace | 1 Ashtons Ollie | 72% | 6 | 1º | 5º | ✅ acertou |
| 21:30 Kilkenny | Padrão | 4 Droopys Mezza | 6 Mission Control | 50% | 7 | 4º | 3º | ❌ errou |
| 21:30 Newbridge | Padrão | 5 Cross Bono | 3 Shear Bear | 86% | 7 | 1º | 4º | ✅ acertou |
| 21:30 Newbridge | Padrão | 5 Cross Bono | 1 Bawn Monk | 80% | 7 | 1º | 5º | ✅ acertou |
| 21:30 Newbridge | Padrão | 5 Cross Bono | 2 Ridgemount Wind | 79% | 7 | 1º | 6º | ✅ acertou |
| 21:30 Newbridge | Padrão | 6 Arrow Roxy | 3 Shear Bear | 70% | 7 | 2º | 4º | ✅ acertou |
| 21:30 Newbridge | Padrão | 5 Cross Bono | 4 Mylerstown Lil | 67% | 8 | 1º | 3º | ✅ acertou |
| 21:30 Newbridge | Padrão | 4 Mylerstown Lil | 2 Ridgemount Wind | 66% | 7 | 3º | 6º | ✅ acertou |
| 21:30 Newbridge | Padrão | 6 Arrow Roxy | 2 Ridgemount Wind | 60% | 7 | 2º | 6º | ✅ acertou |
| 21:35 Dundalk | Padrão | 1 Deckies Tornado | 2 Courtlough Lass | 58% | 7 | 5º | 4º | ❌ errou |
| 21:40 Galway | Padrão | 1 No Nuggets | 2 Hollywell Mac | 82% | 6 | 3º | 6º | ✅ acertou |
| 21:40 Galway | Padrão | 1 No Nuggets | 4 Rock Country | 74% | 6 | 3º | 1º | ❌ errou |
| 21:40 Galway | Padrão | 6 Hanover Storm | 4 Rock Country | 68% | 8 | 5º | 1º | ❌ errou |
| 21:40 Galway | Padrão | 5 Lady Belford | 4 Rock Country | 59% | 6 | 2º | 1º | ❌ errou |
| 10:32 Doncaster | Padrão | 6 Dark Eddie | 1 Droopys Trendy | 66% | 8 | 4º | 2º | ❌ errou |
| 11:21 Doncaster | Padrão | 2 Skidrow Luna | 5 Mustang Mile | 81% | 8 | 3º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 4 Icecool Pestana | 86% | 8 | 2º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 5 Surely Mad | 4 Icecool Pestana | 81% | 8 | 3º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 6 Swift Kelvin | 4 Icecool Pestana | 79% | 7 | 1º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 3 Reeva | 71% | 8 | 2º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 5 Surely Mad | 3 Reeva | 63% | 8 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 6 Swift Kelvin | 62% | 8 | 2º | 1º | ❌ errou |
| 11:27 Romford | Padrão | 6 Swift Kelvin | 3 Reeva | 61% | 8 | 1º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 5 Surely Mad | 59% | 7 | 2º | 3º | ✅ acertou |
| 11:43 Romford | Padrão | 4 Hollywood Hustle | 6 Dontkidakidder | 81% | 7 | 4º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 1 Romantic Jade | 6 Dontkidakidder | 77% | 7 | 3º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 2 Underground Debs | 6 Dontkidakidder | 72% | 7 | 6º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 5 Mollycoddle | 6 Dontkidakidder | 66% | 7 | 2º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 3 Stonepark Shine | 6 Dontkidakidder | 61% | 6 | 5º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 4 Blue Jazz | 2 Bandit Poppy | 80% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 4 Blue Jazz | 5 Green Road | 76% | 7 | 2º | 3º | ✅ acertou |
| 12:01 Romford | Padrão | 6 Holding Suzie | 3 Gurtnacrehy Halo | 83% | 6 | 4º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 4 Grouchos Panther | 3 Gurtnacrehy Halo | 75% | 6 | 3º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 5 Distant Diana | 3 Gurtnacrehy Halo | 74% | 6 | 2º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 1 Lemming Panna | 3 Gurtnacrehy Halo | 73% | 7 | 5º | 6º | ✅ acertou |
| 12:12 Doncaster | Padrão | 2 Limerick Boy | 1 Duggies Flyboy | 68% | 8 | 4º | 5º | ✅ acertou |
| 12:18 Romford | Padrão | 3 Pavilion Hoggie | 6 Droopys Granny | 80% | 8 | 5º | 2º | ❌ errou |
| 12:18 Romford | Padrão | 3 Pavilion Hoggie | 4 Bubbly Queenie | 65% | 7 | 5º | 4º | ❌ errou |
| 12:26 Monmore | Padrão | 5 Hollywell Sky | 4 Garnacanty Rob | 76% | 8 | 1º | 4º | ✅ acertou |
| 12:26 Monmore | Padrão | 6 Longacres Noah | 4 Garnacanty Rob | 63% | 8 | 2º | 4º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 5 Baran Ghost | 82% | 7 | 1º | 4º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 3 Good Azzaro | 80% | 8 | 1º | 5º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Hawkfield Impact | 3 Good Azzaro | 68% | 8 | 3º | 5º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 2 Crystal Pixie | 68% | 8 | 1º | 2º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Hawkfield Impact | 2 Crystal Pixie | 52% | 7 | 3º | 2º | ❌ errou |
| 12:42 Monmore | Padrão | 5 Prove Em Wrong | 4 Suave Scarlet | 67% | 7 | 4º | 3º | ❌ errou |
| 12:51 Romford | Padrão | 2 Roxana | 4 Kingdom Galaxy | 67% | 7 | 2º | 4º | ✅ acertou |
| 12:51 Romford | Padrão | 2 Roxana | 1 Bonfire Bullet | 64% | 7 | 2º | 1º | ❌ errou |
| 13:03 Doncaster | Padrão | 5 Rebel Paris | 6 Malbay Thor | 66% | 7 | 4º | 1º | ❌ errou |
| 13:08 Romford | Padrão | 4 Union Reever | 3 Bubbly Cinders | 84% | 7 | 2º | 3º | ✅ acertou |
| 13:08 Romford | Padrão | 5 Kingdom Tilly | 3 Bubbly Cinders | 81% | 7 | 6º | 3º | ❌ errou |
| 13:08 Romford | Padrão | 6 False Time | 3 Bubbly Cinders | 66% | 6 | 4º | 3º | ❌ errou |
| 13:08 Romford | Padrão | 1 Sparkling Katie | 3 Bubbly Cinders | 64% | 6 | 1º | 3º | ✅ acertou |
| 13:17 Monmore | Padrão | 2 Beating Statues | 1 Fourpenny Jill | 76% | 8 | 3º | 6º | ✅ acertou |
| 13:17 Monmore | Padrão | 2 Beating Statues | 5 Clonroosk Tom | 71% | 8 | 3º | 4º | ✅ acertou |
| 13:17 Monmore | Padrão | 4 Lukey Bee | 1 Fourpenny Jill | 59% | 7 | 2º | 6º | ✅ acertou |
| 13:22 Youghal | Padrão | 1 Burgess Dream | 5 Witches Iris | 70% | 8 | 1º | 5º | ✅ acertou |
| 13:22 Youghal | Padrão | 1 Burgess Dream | 6 Barnfield Trudi | 70% | 7 | 1º | 4º | ✅ acertou |
| 13:42 Romford | Padrão | 6 Seomra Miska | 4 Fishesninetynine | 60% | 8 | 3º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 1 Velvet Murillo | 4 Fishesninetynine | 58% | 8 | 2º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 5 Old Fort Monaco | 4 Fishesninetynine | 58% | 6 | 4º | 6º | ✅ acertou |
| 13:49 Youghal | Padrão | 6 Witches Venus | 4 Opee Dasher | 75% | 8 | 2º | 6º | ✅ acertou |
| 13:49 Youghal | Padrão | 3 Affane Fanta | 1 Unlikely Harp | 66% | 7 | 3º | 5º | ✅ acertou |
| 13:49 Youghal | Padrão | 2 Cavies Spike | 1 Unlikely Harp | 62% | 8 | 1º | 5º | ✅ acertou |
| 13:59 Romford | Padrão | 3 Showgirl Lola | 4 Rondatortoise | 66% | 7 | 2º | 4º | ✅ acertou |
| 13:59 Romford | Padrão | 1 Jogon Flo Joe | 4 Rondatortoise | 62% | 8 | 1º | 4º | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 5 Witches Bronte | 78% | 7 | 1º | 6º | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 4 Witches Hum | 72% | 7 | 1º | 3º | ✅ acertou |
| 14:08 Youghal | Padrão | 2 Rallying Molly | 6 Lavish Lady | 51% | 7 | 4º | 2º | ❌ errou |
| 14:14 Romford | Padrão | 5 Yahoo Poppy | 4 Roanna General | 79% | 6 | 1º | 4º | ✅ acertou |
| 14:14 Romford | Padrão | 2 Crystal Cash | 4 Roanna General | 69% | 6 | 5º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 5 Coolmeen Chloe | 75% | 8 | 1º | 4º | ✅ acertou |
| 14:18 Towcester | Padrão | 4 Lamorna Rudie | 5 Coolmeen Chloe | 72% | 8 | 5º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 3 Club Lily | 71% | 8 | 1º | 3º | ✅ acertou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 2 Doohoma Sam | 68% | 7 | 1º | 2º | ✅ acertou |
| 14:18 Towcester | Padrão | 4 Lamorna Rudie | 2 Doohoma Sam | 65% | 7 | 5º | 2º | ❌ errou |
| 14:18 Towcester | Padrão | 3 Club Lily | 5 Coolmeen Chloe | 55% | 8 | 3º | 4º | ✅ acertou |
| 14:26 Youghal | Padrão | 1 Mumhan Jet | 2 Canvas Eyeman | 55% | 7 | 4º | 6º | ✅ acertou |
| 14:26 Youghal | Padrão | 1 Mumhan Jet | 6 Slaneyside Alex | 53% | 8 | 4º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 2 Highmeadow Mover | 1 Clona Levi | 85% | 6 | 2º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 4 False Step | 1 Clona Levi | 84% | 7 | 3º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 5 Greenwell Genuis | 1 Clona Levi | 80% | 8 | 3º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 6 A Bit Of Paige | 1 Clona Levi | 73% | 7 | 6º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 3 Alnwick Megan | 1 Clona Levi | 71% | 7 | 5º | 1º | ❌ errou |
| 14:44 Youghal | Padrão | 2 Cunnigar Bubbles | 6 Seaview Sally | 84% | 6 | 1º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 4 Marys Wisdom | 6 Seaview Sally | 74% | 7 | 2º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 1 Ashville Flight | 6 Seaview Sally | 73% | 7 | 5º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 3 Seaview Hoffa | 6 Seaview Sally | 71% | 6 | 4º | 6º | ✅ acertou |
| 15:03 Youghal | Padrão | 1 Whitty Mac | 2 Caireal Katie | 64% | 8 | 3º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 5 A Bit Of Ebony | 6 Alnwick Barney | 75% | 7 | 5º | 4º | ❌ errou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 6 Alnwick Barney | 73% | 6 | 1º | 4º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 2 Orchid Simone | 65% | 6 | 1º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 4 Lady Of Bebba | 62% | 6 | 1º | 3º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 3 Mcdara Julie | 56% | 7 | 1º | 2º | ✅ acertou |
| 15:18 Towcester | Padrão | 3 Lion King | 6 St Edmunds Joe | 74% | 7 | 3º | 5º | ✅ acertou |
| 15:22 Youghal | Padrão | 3 Hollyhill Sienna | 1 Canvas Ellie | 70% | 8 | 1º | 6º | ✅ acertou |
| 15:38 Towcester | Padrão | 3 Toomevara Sheera | 4 Salthill Selby | 85% | 8 | 5º | 4º | ❌ errou |
| 15:38 Towcester | Padrão | 3 Toomevara Sheera | 1 Ballymac Dashel | 83% | 8 | 5º | 3º | ❌ errou |
| 15:38 Towcester | Padrão | 5 Catunda Faye | 4 Salthill Selby | 77% | 7 | 2º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Catunda Faye | 1 Ballymac Dashel | 74% | 8 | 2º | 3º | ✅ acertou |
| 15:38 Towcester | Padrão | 2 Brentfordpenguin | 4 Salthill Selby | 73% | 8 | 1º | 4º | ✅ acertou |
| 15:41 Youghal | Padrão | 3 In A Moment | 1 Gagas Gubble Gun | 74% | 7 | 2º | 5º | ✅ acertou |
| 15:41 Youghal | Padrão | 3 In A Moment | 6 Witches South | 72% | 8 | 2º | 4º | ✅ acertou |
| 15:41 Youghal | Padrão | 5 Carefree Hoffa | 1 Gagas Gubble Gun | 71% | 7 | 6º | 5º | ❌ errou |
| 15:41 Youghal | Padrão | 5 Carefree Hoffa | 6 Witches South | 70% | 7 | 6º | 4º | ❌ errou |
| 15:41 Youghal | Padrão | 4 Dower Hurricane | 1 Gagas Gubble Gun | 67% | 6 | 1º | 5º | ✅ acertou |
| 15:41 Youghal | Padrão | 4 Dower Hurricane | 6 Witches South | 65% | 7 | 1º | 4º | ✅ acertou |
| 15:58 Towcester | Padrão | 6 Ashway Marshy | 3 Distant Dahlia | 87% | 8 | 3º | 2º | ❌ errou |
| 15:58 Towcester | Padrão | 2 Ballycowen Lil | 3 Distant Dahlia | 77% | 8 | 1º | 2º | ✅ acertou |
| 15:58 Towcester | Padrão | 4 Glencoe Queen | 3 Distant Dahlia | 69% | 8 | 5º | 2º | ❌ errou |
| 15:59 Youghal | Padrão | 4 Caireal Gold | 1 Whitty Island | 74% | 6 | 3º | 6º | ✅ acertou |
| 15:59 Youghal | Padrão | 6 Joyces Melody | 1 Whitty Island | 70% | 6 | 4º | 6º | ✅ acertou |
| 15:59 Youghal | Padrão | 4 Caireal Gold | 6 Joyces Melody | 55% | 7 | 3º | 4º | ✅ acertou |
| 16:18 Towcester | Padrão | 4 Sweet Blackbird | 6 Tolpuddleduchess | 68% | 8 | 5º | 2º | ❌ errou |
| 16:18 Youghal | Padrão | 6 Witches Addis | 2 Cavies Champ | 76% | 8 | 2º | 4º | ✅ acertou |
| 16:18 Youghal | Padrão | 6 Witches Addis | 1 Slaneyside Silk | 69% | 8 | 2º | 6º | ✅ acertou |
| 16:18 Youghal | Padrão | 3 Glenfinn Paddy | 2 Cavies Champ | 68% | 8 | 5º | 4º | ❌ errou |
| 16:28 Newcastle | Padrão | 5 A Bit Of Betty | 3 Alnwick Nidge | 76% | 8 | 1º | 6º | ✅ acertou |
| 16:37 Youghal | Padrão | 2 Witches Giza | 4 Canvas Gold | 73% | 8 | 4º | 1º | ❌ errou |
| 16:37 Youghal | Padrão | 1 Slaheny Steeple | 4 Canvas Gold | 70% | 7 | 2º | 1º | ❌ errou |
| 16:38 Towcester | Padrão | 6 Blue Sensation | 2 Swift Delicious | 74% | 7 | 6º | 4º | ❌ errou |
| 16:38 Towcester | Padrão | 1 Sapphire Wolf | 2 Swift Delicious | 63% | 7 | 1º | 4º | ✅ acertou |
| 16:48 Newcastle | Padrão | 6 Strictly Vito | 2 Bullyz Boy | 80% | 7 | 2º | 1º | ❌ errou |
| 17:18 Towcester | Padrão | 1 Railwayclub Bob | 3 Unlikely Sadie | 63% | 7 | 2º | 3º | ✅ acertou |
| 17:18 Towcester | Padrão | 2 Dunbolg Grove | 3 Unlikely Sadie | 60% | 7 | 4º | 3º | ❌ errou |
| 17:18 Towcester | Padrão | 4 Flitwick Raquel | 3 Unlikely Sadie | 57% | 6 | 5º | 3º | ❌ errou |
| 17:30 Central Park | Padrão | 1 Capel Icon | 5 Glenhead Tom | 68% | 8 | 2º | 5º | ✅ acertou |
| 17:30 Central Park | Padrão | 1 Capel Icon | 6 Windsor Times | 55% | 7 | 2º | 4º | ✅ acertou |
| 17:36 Towcester | Padrão | 1 Roanna Sharp | 4 Ballymac Connery | 78% | 8 | 1º | 6º | ✅ acertou |
| 17:36 Towcester | Padrão | 1 Roanna Sharp | 3 Dunbolg Formula | 65% | 6 | 1º | 3º | ✅ acertou |
| 17:43 Newcastle | Padrão | 6 Lexis Bullet | 3 Wraysbury Pearl | 63% | 8 | 1º | 3º | ✅ acertou |
| 17:43 Newcastle | Padrão | 4 Blackhouse Bobby | 3 Wraysbury Pearl | 63% | 8 | 2º | 3º | ✅ acertou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 2 Shramore Lady | 80% | 8 | 2º | 5º | ✅ acertou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 3 Septimus | 72% | 8 | 2º | 1º | ❌ errou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 6 St Edmunds Steve | 69% | 8 | 2º | 3º | ✅ acertou |
| 18:01 Newcastle | Padrão | 4 Trinity Coco | 5 Fwesh Bambino | 68% | 7 | 2º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 1 Fine By Me | 5 Fwesh Bambino | 67% | 7 | 1º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 3 Sixsevensixseven | 5 Fwesh Bambino | 65% | 7 | 4º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 6 Strictly Alijaz | 5 Fwesh Bambino | 55% | 6 | 3º | 5º | ✅ acertou |
| 18:04 Star Pelaw | Padrão | 5 Westfield Sorrel | 4 Lincoln Sonnet | 87% | 8 | 1º | 3º | ✅ acertou |
| 18:06 Hove | Padrão | 6 Millers Gem | 2 Miss Internet | 75% | 7 | fora top3 | 2º | ❌ errou |
| 18:06 Hove | Padrão | 4 Fastlane Reg | 2 Miss Internet | 72% | 7 | fora top3 | 2º | ❌ errou |
| 18:06 Hove | Padrão | 3 As Happy As Bryn | 2 Miss Internet | 60% | 7 | 3º | 2º | ❌ errou |
| 18:10 Central Park | Padrão | 3 Noire Bella | 1 Deelish Nice | 67% | 8 | 2º | 5º | ✅ acertou |
| 18:10 Central Park | Padrão | 5 Notorious Sue | 1 Deelish Nice | 56% | 6 | 3º | 5º | ✅ acertou |
| 18:20 Nottingham | Padrão | 3 Darley Fatty | 5 After That | 74% | 8 | 6º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 1 Blackfriars Buzz | 5 After That | 72% | 8 | 2º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 3 Darley Fatty | 2 Mid Tipp Festy | 67% | 7 | 6º | 4º | ❌ errou |
| 18:20 Nottingham | Padrão | 1 Blackfriars Buzz | 2 Mid Tipp Festy | 65% | 8 | 2º | 4º | ✅ acertou |
| 18:20 Nottingham | Padrão | 6 Hillend Maise | 5 After That | 64% | 8 | 3º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 6 Hillend Maise | 2 Mid Tipp Festy | 56% | 8 | 3º | 4º | ✅ acertou |
| 18:26 Hove | Padrão | 3 Fwesh Julie Rose | 1 Annie Eva Afta | 77% | 8 | 2º | 3º | ✅ acertou |
| 18:26 Hove | Padrão | 6 Reefer Madness | 1 Annie Eva Afta | 74% | 8 | 1º | 3º | ✅ acertou |
| 18:26 Hove | Padrão | 6 Reefer Madness | 5 Lets Go Gavin | 65% | 6 | 1º | fora top3 | ✅ acertou |
| 18:29 Doncaster | Padrão | 1 Grovenor Sophie | 2 Caseys Dylan | 73% | 8 | fora top3 | fora top3 | — |
| 18:29 Doncaster | Padrão | 3 No Dreamers | 2 Caseys Dylan | 69% | 8 | 1º | fora top3 | ✅ acertou |
| 18:30 Central Park | Padrão | 6 Swithins Woolie | 1 Deelish Lady | 84% | 7 | 1º | 2º | ✅ acertou |
| 18:30 Central Park | Padrão | 6 Swithins Woolie | 5 Myles Faster | 79% | 7 | 1º | 4º | ✅ acertou |
| 18:30 Central Park | Padrão | 3 Crossbar | 1 Deelish Lady | 72% | 8 | 6º | 2º | ❌ errou |
| 18:38 Nottingham | Padrão | 1 Tally Ho Molly | 5 Mind The Dresser | 84% | 8 | 2º | 6º | ✅ acertou |
| 18:38 Nottingham | Padrão | 2 Dower Holly | 5 Mind The Dresser | 57% | 8 | 4º | 6º | ✅ acertou |
| 18:39 Star Pelaw | Padrão | 4 Catunda Leo | 1 Hells Babe | 80% | 8 | 5º | 3º | ❌ errou |
| 18:46 Doncaster | Padrão | 6 Stitch Smurph | 5 Grumpy Jacko | 56% | 7 | 3º | 1º | ❌ errou |
| 18:46 Hove | Padrão | 5 Gert Lush | 1 Speed Time | 76% | 7 | 1º | 3º | ✅ acertou |
| 18:46 Hove | Padrão | 3 Butterbridge Fiz | 1 Speed Time | 72% | 7 | 2º | 3º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 3 Clona Crystal | 79% | 8 | 3º | 6º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 5 Magical Faye | 73% | 8 | 3º | 1º | ❌ errou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 6 Velvet Harper | 71% | 8 | 3º | 5º | ✅ acertou |
| 18:54 Monmore | Padrão | 4 Venetian Jojo | 6 Velvet Harper | 62% | 7 | 4º | 5º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 4 Venetian Jojo | 59% | 8 | 3º | 4º | ✅ acertou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 4 Blackfriars Gold | 70% | 8 | 6º | 4º | ❌ errou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 1 Honeygar Flow | 68% | 7 | 6º | 5º | ❌ errou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 2 Swift Cortez | 67% | 7 | 6º | 3º | ❌ errou |
| 19:00 Thurles | Padrão | 6 Falcon Park | 3 Dafairatshinrone | 81% | 7 | 5º | 1º | ❌ errou |
| 19:00 Thurles | Padrão | 1 Whizzing Meg | 3 Dafairatshinrone | 73% | 8 | 3º | 1º | ❌ errou |
| 19:02 Romford | Padrão | 4 Dans Peach | 2 Joescourtsad | 85% | 8 | 2º | 5º | ✅ acertou |
| 19:02 Romford | Padrão | 4 Dans Peach | 5 Barkingmad Ozzie | 76% | 7 | 2º | 3º | ✅ acertou |
| 19:02 Romford | Padrão | 6 Da Capsule | 2 Joescourtsad | 70% | 8 | 1º | 5º | ✅ acertou |
| 19:02 Romford | Padrão | 6 Da Capsule | 5 Barkingmad Ozzie | 56% | 7 | 1º | 3º | ✅ acertou |
| 19:06 Hove | Padrão | 5 Seefin Dot | 6 Breakout Bullet | 75% | 8 | 3º | 6º | ✅ acertou |
| 19:22 Romford | Padrão | 2 Nikkis Nut Job | 4 Lil Bo Beep | 62% | 6 | 5º | 1º | ❌ errou |
| 19:24 Doncaster | Padrão | 3 Coonough Scobie | 1 Caseys Jake | 78% | 8 | 5º | 6º | ✅ acertou |
| 19:24 Doncaster | Padrão | 4 Butterbride Fiz | 1 Caseys Jake | 69% | 8 | 2º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Essjay Whisper | 6 Ballycowen Harry | 82% | 7 | 2º | 3º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 5 Mystical Otis | 6 Ballycowen Harry | 77% | 6 | 1º | 3º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Essjay Whisper | 1 Ryee | 74% | 7 | 2º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 5 Mystical Otis | 1 Ryee | 68% | 7 | 1º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 3 Rapido Camilla | 1 Ryee | 51% | 7 | 4º | 6º | ✅ acertou |
| 19:30 Central Park | Padrão | 1 Coppice Dakota | 6 Barnfield Story | 87% | 8 | 5º | 4º | ❌ errou |
| 19:30 Central Park | Padrão | 3 Shes A Gooner | 6 Barnfield Story | 75% | 8 | 3º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 3 Cabra Kim | 2 Bull Run Beast | 76% | 8 | fora top3 | 4º | ❌ errou |
| 19:30 Thurles | Padrão | 3 Cabra Kim | 4 Self Propelled | 75% | 8 | fora top3 | 5º | ❌ errou |
| 19:30 Thurles | Padrão | 1 Tourniquet | 2 Bull Run Beast | 68% | 8 | 3º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 1 Tourniquet | 4 Self Propelled | 67% | 8 | 3º | 5º | ✅ acertou |
| 19:30 Thurles | Padrão | 6 Encanto | 2 Bull Run Beast | 67% | 8 | 1º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 6 Encanto | 4 Self Propelled | 67% | 8 | 1º | 5º | ✅ acertou |
| 19:30 Thurles | Padrão | 5 Code Bella | 4 Self Propelled | 63% | 7 | 2º | 5º | ✅ acertou |
| 19:38 Nottingham | Padrão | 4 Hardy Bucko | 3 Mossrich Mossy | 74% | 8 | 4º | 3º | ❌ errou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 1 Blackrosepopcorn | 85% | 7 | 1º | 4º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 6 Cape Exile | 1 Blackrosepopcorn | 82% | 6 | 2º | 4º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 4 Blackrose Justin | 70% | 7 | 1º | 6º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 6 Cape Exile | 4 Blackrose Justin | 65% | 7 | 2º | 6º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 5 Radical Bear | 61% | 7 | 1º | 3º | ✅ acertou |
| 19:42 Romford | Padrão | 1 Underground Ruby | 4 Bumble Gus | 67% | 6 | 3º | 2º | ❌ errou |
| 19:42 Romford | Padrão | 5 Lollipop Lucy | 4 Bumble Gus | 52% | 6 | 5º | 2º | ❌ errou |
| 19:45 Thurles | Padrão | 1 Cloneen Oscar | 4 Gealltanas Alex | 77% | 8 | 2º | 1º | ❌ errou |
| 19:45 Thurles | Padrão | 2 Try Again Ruby | 4 Gealltanas Alex | 71% | 8 | 4º | 1º | ❌ errou |
| 19:45 Thurles | Padrão | 5 Florida Major | 4 Gealltanas Alex | 59% | 7 | 3º | 1º | ❌ errou |
| 19:50 Central Park | Padrão | 3 Droopys Topnotch | 2 Quivers Cassie | 81% | 7 | 2º | 6º | ✅ acertou |
| 19:50 Mullingar | Padrão | 6 Horseleap Lilly | 3 Creevy Sparrow | 76% | 8 | 1º | 6º | ✅ acertou |
| 19:50 Mullingar | Padrão | 1 Granree Janey | 3 Creevy Sparrow | 72% | 8 | 4º | 6º | ✅ acertou |
| 19:54 Monmore | Padrão | 6 Whisky Hunter | 4 Cashin Nell | 84% | 8 | 5º | 1º | ❌ errou |
| 19:55 Sheffield | Padrão | 3 Superb Morning | 5 Blue Danube | 86% | 7 | 4º | 3º | ❌ errou |
| 19:57 Limerick | Padrão | 5 Roscomroe Ruban | 6 Kitmins Rian | 85% | 8 | 3º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 2 Asiam Awesome | 6 Kitmins Rian | 82% | 8 | 5º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 3 Tyrap Duke | 6 Kitmins Rian | 79% | 8 | 1º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 5 Roscomroe Ruban | 4 Rockmount Kismet | 67% | 8 | 3º | 2º | ❌ errou |
| 19:57 Limerick | Padrão | 3 Tyrap Duke | 4 Rockmount Kismet | 58% | 7 | 1º | 2º | ✅ acertou |
| 20:00 Lifford | Padrão | 5 Margan Minnie | 1 Bit Of Cheddar | 66% | 8 | 5º | 4º | ❌ errou |
| 20:00 Thurles | Padrão | 3 Carneys Firmino | 6 Beat The Chasers | 83% | 7 | 5º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 4 Giddyup Cash | 6 Beat The Chasers | 81% | 7 | 2º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 5 Rathfalla Swift | 6 Beat The Chasers | 78% | 7 | 1º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 2 Tonagha Cabra | 6 Beat The Chasers | 76% | 7 | 4º | 6º | ✅ acertou |
| 20:01 Tralee | Padrão | 1 Supersonic Pete | 6 Oak Cabra | 68% | 8 | 2º | 3º | ✅ acertou |
| 20:02 Romford | Padrão | 4 Underground Bell | 1 Nylas Dancer | 84% | 8 | 3º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 5 Run Away Terry | 1 Nylas Dancer | 81% | 8 | 2º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 2 Blackrose Ruth | 1 Nylas Dancer | 74% | 8 | 5º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 4 Underground Bell | 6 Yahoo Elsie | 64% | 8 | 3º | 4º | ✅ acertou |
| 20:02 Romford | Padrão | 5 Run Away Terry | 6 Yahoo Elsie | 59% | 8 | 2º | 4º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 5 Ever So Cheerio | 90% | 7 | 1º | 5º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 4 Distant Rover | 80% | 7 | 1º | 6º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 1 Slaneyside Ross | 80% | 7 | 1º | 4º | ✅ acertou |
| 20:14 Monmore | Padrão | 1 Anglesey Milo | 5 Droopys Pioneer | 91% | 7 | 2º | 5º | ✅ acertou |
| 20:14 Monmore | Padrão | 2 Moanteen Hatton | 5 Droopys Pioneer | 79% | 6 | 6º | 5º | ❌ errou |
| 20:14 Monmore | Padrão | 1 Anglesey Milo | 6 Lincoln Impact | 79% | 8 | 2º | 4º | ✅ acertou |
| 20:15 Thurles | Padrão | 3 Cabra Kostas | 5 Bull Run Red | 86% | 8 | 2º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 3 Cabra Kostas | 1 Tonagha Whiskey | 82% | 8 | 2º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 2 Giddyup Dash | 5 Bull Run Red | 77% | 8 | 3º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 2 Giddyup Dash | 1 Tonagha Whiskey | 71% | 7 | 3º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 4 Millsy | 5 Bull Run Red | 71% | 7 | 4º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 4 Millsy | 1 Tonagha Whiskey | 64% | 6 | 4º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 6 Lonesome Day | 1 Tonagha Whiskey | 57% | 6 | 1º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 4 Some Bassett | 5 Bawn Noah | 85% | 8 | 5º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 2 Bold | 5 Bawn Noah | 83% | 8 | 3º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 1 Knockmant Luna | 5 Bawn Noah | 83% | 8 | 4º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 6 Wee Ava | 5 Bawn Noah | 81% | 8 | 2º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 2 Bold | 3 Gallant Oscar | 78% | 8 | 3º | 1º | ❌ errou |
| 20:20 Mullingar | Padrão | 6 Wee Ava | 3 Gallant Oscar | 74% | 8 | 2º | 1º | ❌ errou |
| 20:20 Mullingar | Padrão | 3 Gallant Oscar | 5 Bawn Noah | 59% | 8 | 1º | 6º | ✅ acertou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 3 Ten Pound | 84% | 8 | 3º | 2º | ❌ errou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 1 Hollywood Lilly | 75% | 8 | 3º | 1º | ❌ errou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 4 Swabys Romily | 69% | 8 | 3º | 4º | ✅ acertou |
| 20:22 Romford | Padrão | 1 Hollywood Lilly | 3 Ten Pound | 63% | 7 | 1º | 2º | ✅ acertou |
| 20:30 Central Park | Padrão | 3 Donishall Sam | 5 Danas Star | 76% | 8 | 4º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 2 Rosmult Shorty | 81% | 8 | 5º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 5 Gunters Charlie | 77% | 8 | 5º | 2º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 1 Bull Run Buggy | 73% | 8 | 5º | 4º | ❌ errou |
| 20:30 Thurles | Padrão | 4 Enchanted Diva | 2 Rosmult Shorty | 65% | 7 | 6º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 5 Gunters Charlie | 2 Rosmult Shorty | 56% | 8 | 2º | 3º | ✅ acertou |
| 20:31 Tralee | Padrão | 3 Steeple Rd Enoch | 1 Ballinabola Tom | 61% | 8 | 3º | 5º | ✅ acertou |
| 20:40 Waterford | Padrão | 4 Rastafari Rafa | 5 Rains Trev | 75% | 8 | 1º | 3º | ✅ acertou |
| 20:40 Waterford | Padrão | 4 Rastafari Rafa | 6 Mystical Ranger | 58% | 8 | 1º | 2º | ✅ acertou |
| 20:42 Romford | Padrão | 1 Crossfield Jazz | 6 Four Votes | 69% | 7 | 3º | 2º | ❌ errou |
| 20:42 Romford | Padrão | 2 Paradise Clover | 6 Four Votes | 68% | 8 | 6º | 2º | ❌ errou |
| 20:42 Romford | Padrão | 1 Crossfield Jazz | 5 Klassical Emily | 68% | 8 | 3º | 5º | ✅ acertou |
| 20:42 Romford | Padrão | 4 Hollywood Samba | 5 Klassical Emily | 59% | 8 | 1º | 5º | ✅ acertou |
| 20:45 Lifford | Padrão | 2 Dilly Mac Best | 6 Lotus Regie | 81% | 8 | 5º | 3º | ❌ errou |
| 20:45 Lifford | Padrão | 4 On The Wire | 6 Lotus Regie | 80% | 8 | 1º | 3º | ✅ acertou |
| 20:45 Lifford | Padrão | 2 Dilly Mac Best | 3 False Statement | 71% | 8 | 5º | 4º | ❌ errou |
| 20:45 Lifford | Padrão | 4 On The Wire | 3 False Statement | 70% | 8 | 1º | 4º | ✅ acertou |
| 20:46 Hove | Padrão | 5 Drive On Annie | 3 Spot On Bodge It | 82% | 8 | 4º | 2º | ❌ errou |
| 20:46 Hove | Padrão | 5 Drive On Annie | 1 Crohane Pearl | 71% | 8 | 4º | 1º | ❌ errou |
| 20:50 Dundalk | Padrão | 3 Drumlough Flyer | 2 Freshly Squeezed | 70% | 7 | 3º | 5º | ✅ acertou |
| 20:50 Dundalk | Padrão | 4 Ravenswood Boss | 2 Freshly Squeezed | 62% | 7 | 6º | 5º | ❌ errou |
| 20:51 Limerick | Padrão | 3 Private Lola | 1 Rallying Solo | 60% | 8 | 1º | 3º | ✅ acertou |
| 21:00 Lifford | Padrão | 4 Darraghs Dreamer | 3 More Porter | 67% | 8 | 1º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 6 Ardrahan Hotspot | 83% | 8 | 1º | 5º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 6 Ardrahan Hotspot | 80% | 8 | 3º | 5º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 1 Hunca Munca | 79% | 8 | 1º | 4º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 1 Hunca Munca | 76% | 7 | 3º | 4º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 2 Millridge Mac | 74% | 8 | 1º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 2 Millridge Mac | 70% | 8 | 3º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 5 Ardrahan Tilly | 54% | 8 | 1º | 3º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 4 Millridge Ciri | 53% | 7 | 1º | 2º | ✅ acertou |
| 21:05 Dundalk | Padrão | 3 Hearsay | 5 Cullmac Roney | 82% | 6 | fora top3 | 3º | ❌ errou |
| 21:05 Dundalk | Padrão | 3 Hearsay | 4 Kilcarn Scobie | 79% | 6 | fora top3 | 1º | ❌ errou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 5 Bogger Callie | 93% | 7 | 1º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 3 Connemara Lady | 5 Bogger Callie | 85% | 7 | 3º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 2 Tubber Ace | 85% | 8 | 1º | 2º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 4 Town Kitten | 5 Bogger Callie | 83% | 8 | 4º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 6 Magical Be Nifty | 80% | 7 | 1º | 6º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 6 Magical Be Nifty | 5 Bogger Callie | 78% | 7 | 6º | 5º | ❌ errou |
| 21:10 Waterford | Padrão | 3 Rosegarland Mist | 1 Yellow Miley | 87% | 8 | 1º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 1 Yellow Miley | 85% | 8 | 3º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 5 Slaneyside Alan | 1 Yellow Miley | 84% | 8 | 2º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 6 Esmonde Ekitike | 77% | 8 | 3º | 5º | ✅ acertou |
| 21:10 Waterford | Padrão | 3 Rosegarland Mist | 2 Knockdrinna Cara | 72% | 8 | 1º | 4º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 2 Knockdrinna Cara | 70% | 7 | 3º | 4º | ✅ acertou |
| 21:10 Waterford | Padrão | 5 Slaneyside Alan | 2 Knockdrinna Cara | 68% | 7 | 2º | 4º | ✅ acertou |
| 21:14 Monmore | Padrão | 1 Early Tiger | 2 Adelinesfirstdog | 77% | 6 | 1º | 2º | ✅ acertou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 2 Adelinesfirstdog | 73% | 6 | 5º | 2º | ❌ errou |
| 21:14 Monmore | Padrão | 1 Early Tiger | 6 Dubliners Flyer | 64% | 7 | 1º | 3º | ✅ acertou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 6 Dubliners Flyer | 58% | 8 | 5º | 3º | ❌ errou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 3 Speedy Teddy Mac | 54% | 8 | 5º | 4º | ❌ errou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 2 Whizzing Daisy | 78% | 6 | 5º | 3º | ❌ errou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 2 Whizzing Daisy | 75% | 6 | 2º | 3º | ✅ acertou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 3 Cash Out Lad | 74% | 8 | 5º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 6 Rathfalla Salah | 71% | 8 | 5º | 4º | ❌ errou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 3 Cash Out Lad | 71% | 8 | 2º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 6 Rathfalla Salah | 67% | 8 | 2º | 4º | ✅ acertou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 5 Whizzing Johnny | 62% | 7 | 2º | 1º | ❌ errou |
| 21:15 Thurles | Padrão | 5 Whizzing Johnny | 3 Cash Out Lad | 60% | 8 | 1º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 6 Rathfalla Salah | 3 Cash Out Lad | 54% | 6 | 4º | 6º | ✅ acertou |
| 21:20 Dundalk | Padrão | 3 Kilcarn Chloe | 6 Coolemount Blaze | 79% | 7 | 1º | 4º | ✅ acertou |
| 21:20 Dundalk | Padrão | 1 New Caledonia | 6 Coolemount Blaze | 75% | 8 | 3º | 4º | ✅ acertou |
| 21:20 Dundalk | Padrão | 5 Drumnafern Balor | 6 Coolemount Blaze | 74% | 7 | 6º | 4º | ❌ errou |
| 21:22 Romford | Padrão | 1 Easy Flossy | 4 Hams Twin Turbo | 76% | 6 | 5º | 3º | ❌ errou |
| 21:22 Romford | Padrão | 2 Bee Inmy Bonnet | 4 Hams Twin Turbo | 74% | 6 | 4º | 3º | ❌ errou |
| 21:22 Romford | Padrão | 1 Easy Flossy | 3 Gothic Apache | 70% | 6 | 5º | 2º | ❌ errou |
| 21:22 Romford | Padrão | 2 Bee Inmy Bonnet | 3 Gothic Apache | 68% | 6 | 4º | 2º | ❌ errou |
| 21:22 Romford | Padrão | 5 Droopys Chef | 4 Hams Twin Turbo | 65% | 7 | 1º | 3º | ✅ acertou |
| 21:22 Romford | Padrão | 3 Gothic Apache | 4 Hams Twin Turbo | 57% | 6 | 2º | 3º | ✅ acertou |
| 10:11 Valley | Padrão | 3 Ashway Molly | 4 Hawkfield Feral | 72% | 7 | 1º | 4º | ✅ acertou |
| 10:11 Valley | Padrão | 5 Gizmo Cashout | 4 Hawkfield Feral | 71% | 7 | 5º | 4º | ❌ errou |
| 10:11 Valley | Padrão | 1 Affleck Henbit | 4 Hawkfield Feral | 71% | 8 | 3º | 4º | ✅ acertou |
| 10:57 Valley | Padrão | 2 Heres Tommy | 6 Ashway Joe | 74% | 7 | 2º | 3º | ✅ acertou |
| 10:57 Valley | Padrão | 2 Heres Tommy | 3 Mossend Bute | 69% | 9 | 2º | 5º | ✅ acertou |
| 10:57 Valley | Padrão | 5 Crokers Pat | 6 Ashway Joe | 68% | 7 | 6º | 3º | ❌ errou |
| 11:04 Doncaster | Padrão | 6 Transfer Girl | 1 Aghaburren Milly | 69% | 7 | 1º | 3º | ✅ acertou |
| 11:13 Valley | Padrão | 4 Comer Sue | 6 Vixons Lionheart | 69% | 9 | 2º | 5º | ✅ acertou |
| 11:13 Valley | Padrão | 4 Comer Sue | 5 Affleck Salsabil | 68% | 8 | 2º | 4º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 5 Sansonnet | 2 Loftusroad Hoops | 69% | 7 | 6º | 3º | ❌ errou |
| 11:18 Yarmouth | Padrão | 6 Nova Boots | 2 Loftusroad Hoops | 68% | 8 | 1º | 3º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 3 Bingo Jean | 2 Loftusroad Hoops | 68% | 8 | 4º | 3º | ❌ errou |
| 11:27 Sunderland | Padrão | 3 Burkos Wicked | 4 Watermill Mya | 69% | 7 | 1º | 5º | ✅ acertou |
| 11:27 Sunderland | Padrão | 5 Kanturk Got It | 4 Watermill Mya | 66% | 7 | 4º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 4 Ruffian Kimber | 2 Hasty Sam | 70% | 9 | 4º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 1 Redbrick Iceman | 2 Hasty Sam | 70% | 9 | 3º | 5º | ✅ acertou |
| 11:45 Valley | Padrão | 4 Trump World | 5 Kearneys Image | 70% | 8 | 2º | 5º | ✅ acertou |
| 11:45 Valley | Padrão | 4 Trump World | 1 Ashway Granite | 68% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Yarmouth | Padrão | 1 Cockneys Mufasa | 3 Monroe Daisy | 69% | 9 | 5º | 4º | ❌ errou |
| 11:52 Yarmouth | Padrão | 1 Cockneys Mufasa | 4 Good Pearl | 67% | 9 | 5º | 2º | ❌ errou |
| 12:01 Sunderland | Padrão | 2 Drimeen Blue | 6 Sleepy Bale | 71% | 8 | 1º | 6º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 4 Roro Coco | 2 Farneys Mabel | 71% | 9 | 1º | 5º | ✅ acertou |
| 12:18 Sunderland | Padrão | 2 Untold Floki | 6 Cyclers Deran | 67% | 8 | 2º | 6º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Private Soul | 6 Cockneys Gunner | 69% | 9 | 2º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 1 Finnery Julie | 5 Rein Back | 71% | 8 | 3º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 6 False Witness | 5 Rein Back | 71% | 9 | 5º | 4º | ❌ errou |
| 12:34 Sunderland | Padrão | 1 Finnery Julie | 3 Boozed Trouble | 69% | 7 | 3º | 2º | ❌ errou |
| 12:34 Sunderland | Padrão | 2 Kildonogue Derek | 5 Rein Back | 68% | 7 | 1º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 4 Aughabeg Glory | 5 Rein Back | 67% | 9 | 6º | 4º | ❌ errou |
| 12:34 Sunderland | Padrão | 3 Boozed Trouble | 5 Rein Back | 66% | 8 | 2º | 4º | ✅ acertou |
| 12:42 Yarmouth | Padrão | 1 Oh So Lucy | 6 Crover Hill | 83% | 8 | 3º | 6º | ✅ acertou |
| 12:42 Yarmouth | Padrão | 5 Harlequin Xena | 3 Nanna Jean | 75% | 8 | 2º | 1º | ❌ errou |
| 12:42 Yarmouth | Padrão | 1 Oh So Lucy | 3 Nanna Jean | 73% | 8 | 3º | 1º | ❌ errou |
| 13:03 Doncaster | Padrão | 4 Send For You | 3 Tommys Light | 71% | 9 | 4º | 5º | ✅ acertou |
| 13:03 Doncaster | Padrão | 2 Donishall Emily | 3 Tommys Light | 71% | 8 | 2º | 5º | ✅ acertou |
| 13:03 Doncaster | Padrão | 5 Galloway Gracie | 3 Tommys Light | 69% | 7 | 3º | 5º | ✅ acertou |
| 13:08 Sunderland | Padrão | 3 Vegas Good Night | 5 Hollyhill Beauty | 72% | 8 | 1º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 1 Wishful Nancy | 5 Hollyhill Beauty | 68% | 8 | 2º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 4 Kildonogue Bucks | 5 Hollyhill Beauty | 64% | 7 | 4º | 3º | ❌ errou |
| 13:59 Sunderland | Padrão | 2 Glideaway Ellie | 3 My Solitude | 65% | 8 | 1º | 2º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 1 Somersham Wolf | 3 Murrow Catatumbo | 71% | 7 | 4º | 2º | ❌ errou |
| 14:14 Sunderland | Padrão | 2 Lukes Stellar | 6 Swift Verified | 69% | 8 | 5º | 2º | ❌ errou |
| 14:23 Hove | Padrão | 1 Amazing Force | 4 Kilkenny Kyteler | 71% | 9 | 4º | 2º | ❌ errou |
| 14:23 Hove | Padrão | 1 Amazing Force | 6 Droopys Bafta | 67% | 9 | 4º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 5 Dinner Billycat | 4 Kilkenny Kyteler | 66% | 8 | 3º | 2º | ❌ errou |
| 14:26 Lifford | Padrão | 6 Puckane Novel | 3 Swanson Friday | 73% | 8 | 5º | 6º | ✅ acertou |
| 14:44 Lifford | Padrão | 3 Gortatlea Jack | 2 Chancer Jim | 66% | 9 | 4º | 6º | ✅ acertou |
| 14:44 Lifford | Padrão | 6 Fridays Verve | 5 Ballycowen Izzy | 65% | 8 | 3º | 2º | ❌ errou |
| 14:44 Lifford | Padrão | 6 Fridays Verve | 4 Hawkfield Google | 64% | 9 | 3º | 5º | ✅ acertou |
| 15:01 Hove | Padrão | 4 Chisem Dodger | 3 Farout Cian | 72% | 8 | 5º | 4º | ❌ errou |
| 15:01 Hove | Padrão | 6 Airlie Coogee | 3 Farout Cian | 70% | 8 | 3º | 4º | ✅ acertou |
| 15:13 Towcester | Padrão | 2 Jungles Ace | 1 Boherash Jani | 67% | 8 | 2º | 5º | ✅ acertou |
| 15:13 Towcester | Padrão | 2 Jungles Ace | 5 Kranky Paddy | 67% | 9 | 2º | 3º | ✅ acertou |
| 15:19 Hove | Padrão | 6 Suppress Success | 3 Goddessaphrodite | 67% | 8 | 3º | 6º | ✅ acertou |
| 15:19 Hove | Padrão | 1 Punkrock Hotshot | 3 Goddessaphrodite | 67% | 8 | 2º | 6º | ✅ acertou |
| 15:19 Hove | Padrão | 4 Monbeg Mystery | 3 Goddessaphrodite | 66% | 7 | 5º | 6º | ✅ acertou |
| 15:22 Lifford | Padrão | 3 Monroe Max | 1 Elicit Danger | 70% | 9 | 3º | 6º | ✅ acertou |
| 15:22 Lifford | Padrão | 5 Leannes Time | 1 Elicit Danger | 70% | 9 | 5º | 6º | ✅ acertou |
| 15:41 Lifford | Padrão | 2 Kandoo Kid | 5 Hera Daisy | 71% | 8 | 6º | 5º | ❌ errou |
| 15:41 Lifford | Padrão | 1 Porthall Hannah | 5 Hera Daisy | 71% | 8 | 2º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 6 Mineola Man From | 5 Hera Daisy | 69% | 8 | 1º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 2 Kandoo Kid | 4 Gentle Regina | 69% | 7 | 6º | 3º | ❌ errou |
| 15:41 Lifford | Padrão | 1 Porthall Hannah | 4 Gentle Regina | 69% | 7 | 2º | 3º | ✅ acertou |
| 15:41 Lifford | Padrão | 3 Run On Bean | 5 Hera Daisy | 69% | 8 | 4º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 6 Mineola Man From | 4 Gentle Regina | 68% | 7 | 1º | 3º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 1 Hackney Toast | 72% | 9 | 2º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 4 Romeo Tomcat | 70% | 8 | 2º | 1º | ❌ errou |
| 16:09 Towcester | Padrão | 3 Romantic Bingo | 1 Hackney Toast | 68% | 9 | 3º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 3 Romantic Bingo | 67% | 8 | 2º | 3º | ✅ acertou |
| 16:16 Hove | Padrão | 3 Southafrikka | 6 Mr Dreamaker | 74% | 9 | 6º | 5º | ❌ errou |
| 16:16 Hove | Padrão | 3 Southafrikka | 1 Punkrock Misspea | 73% | 9 | 6º | 4º | ❌ errou |
| 16:18 Lifford | Padrão | 5 Autumn Darcy | 4 Sniper Messi | 70% | 8 | 4º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 2 Hollywell Toffee | 4 Sniper Messi | 70% | 8 | 2º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 1 Aghaburren Emily | 4 Sniper Messi | 70% | 8 | 3º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 3 Porthall Boatman | 4 Sniper Messi | 68% | 8 | 1º | 5º | ✅ acertou |
| 16:22 Sheffield | Padrão | 2 King Nilsson | 5 Made To Measure | 69% | 9 | 1º | 3º | ✅ acertou |
| 16:37 Lifford | Padrão | 4 Baddabong | 2 Borna Wisp | 75% | 8 | 1º | 4º | ✅ acertou |
| 16:37 Lifford | Padrão | 6 Gamble Frank | 2 Borna Wisp | 74% | 8 | 3º | 4º | ✅ acertou |
| 16:37 Lifford | Padrão | 3 Duarigle Millie | 2 Borna Wisp | 73% | 9 | 5º | 4º | ❌ errou |
| 16:37 Lifford | Padrão | 5 Lotus Molly | 2 Borna Wisp | 68% | 7 | 6º | 4º | ❌ errou |
| 16:56 Lifford | Padrão | 2 De Bonds Bend | 4 Finnside Diamond | 71% | 8 | 1º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 1 Cullmac Treasa | 4 Finnside Diamond | 69% | 8 | 2º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 3 Kuma Yalla | 4 Finnside Diamond | 68% | 8 | 3º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 6 Swift Calm | 4 Finnside Diamond | 68% | 8 | 4º | 5º | ✅ acertou |
| 16:59 Sheffield | Padrão | 2 Betgoodwin Tutts | 6 Droopys Cardi | 78% | 8 | 2º | 6º | ✅ acertou |
| 17:06 Towcester | Padrão | 1 Trumpers Derek | 6 Fifis Lad | 69% | 8 | 1º | 4º | ✅ acertou |
| 17:31 Hove | Padrão | 3 Alanas Eske | 6 Amys Onthe Run | 70% | 8 | 1º | 5º | ✅ acertou |
| 17:31 Hove | Padrão | 2 Ballydarley Jack | 6 Amys Onthe Run | 66% | 8 | 3º | 5º | ✅ acertou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 1 Mrs Jean | 79% | 8 | 2º | 1º | ❌ errou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 4 Fridays Fort | 76% | 8 | 2º | 4º | ✅ acertou |
| 17:46 Lifford | Padrão | 3 Tinks Lad | 1 Mrs Jean | 75% | 8 | 6º | 1º | ❌ errou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 2 Larkintheevening | 72% | 9 | 2º | 5º | ✅ acertou |
| 18:08 Kinsley | Padrão | 1 Chamberlain Jet | 4 Danesrath Finn | 71% | 9 | 2º | 6º | ✅ acertou |
| 18:08 Kinsley | Padrão | 3 Hazelgrove Petra | 4 Danesrath Finn | 69% | 8 | 5º | 6º | ✅ acertou |
| 18:08 Kinsley | Padrão | 6 Swift Lambada | 4 Danesrath Finn | 65% | 8 | 4º | 6º | ✅ acertou |
| 18:11 Clonmel | Padrão | 6 Princess Kady | 5 Gerpatsgolightly | 69% | 9 | 3º | 1º | ❌ errou |
| 18:26 Kinsley | Padrão | 1 Mohican Yoshi | 6 Swift Vienna | 73% | 9 | 4º | 3º | ❌ errou |
| 18:26 Kinsley | Padrão | 2 Shady Della | 6 Swift Vienna | 71% | 8 | 2º | 3º | ✅ acertou |
| 18:26 Kinsley | Padrão | 1 Mohican Yoshi | 5 Clay Twister | 69% | 9 | 4º | 5º | ✅ acertou |
| 18:26 Kinsley | Padrão | 2 Shady Della | 5 Clay Twister | 67% | 8 | 2º | 5º | ✅ acertou |
| 18:26 Kinsley | Padrão | 3 Swift Charlotte | 6 Swift Vienna | 66% | 9 | 1º | 3º | ✅ acertou |
| 18:29 Clonmel | Padrão | 4 Cuteen Light | 6 Pats Favourite | 69% | 7 | 4º | 1º | ❌ errou |
| 18:42 Kinsley | Padrão | 6 Bells Meadow | 3 Meenagh Medina | 67% | 7 | 3º | 5º | ✅ acertou |
| 18:42 Kinsley | Padrão | 6 Bells Meadow | 2 Elite Lizzie | 65% | 7 | 3º | 4º | ✅ acertou |
| 19:33 Kinsley | Padrão | 4 Alno Rose | 3 Sporting Chicpea | 69% | 9 | 2º | 3º | ✅ acertou |
| 19:33 Kinsley | Padrão | 6 Backscratcher | 3 Sporting Chicpea | 64% | 8 | 5º | 3º | ❌ errou |
| 20:16 Clonmel | Padrão | 1 Kerryroad Jessie | 4 Pops Sophie | 69% | 8 | 1º | 4º | ✅ acertou |
| 20:16 Clonmel | Padrão | 6 Foxrock Sandy | 2 Marlfield Stach | 68% | 9 | 6º | 3º | ❌ errou |
| 20:16 Clonmel | Padrão | 1 Kerryroad Jessie | 2 Marlfield Stach | 68% | 9 | 1º | 3º | ✅ acertou |
| 20:16 Clonmel | Padrão | 5 Highview Magical | 4 Pops Sophie | 68% | 8 | 2º | 4º | ✅ acertou |
| 20:16 Clonmel | Padrão | 5 Highview Magical | 2 Marlfield Stach | 67% | 9 | 2º | 3º | ✅ acertou |
| 20:34 Clonmel | Padrão | 6 Minor Bale | 4 Ivy Ace | 68% | 7 | 2º | 1º | ❌ errou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 4 Samrose Crash | 68% | 9 | 3º | 1º | ❌ errou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 5 Slaneyside Badge | 68% | 8 | 3º | 4º | ✅ acertou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 3 Chamberlain Sean | 64% | 8 | 3º | 6º | ✅ acertou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 2 Maughera Honey | 64% | 9 | 3º | 5º | ✅ acertou |
| 10:32 Harlow | Padrão | 2 Saltees Luna | 6 Minnies Oaleg | 69% | 8 | 6º | 3º | ❌ errou |
| 11:04 Harlow | Padrão | 1 Cofam Girl | 3 Chelms Vickie | 66% | 8 | 3º | 1º | ❌ errou |
| 11:09 Romford | Padrão | 5 Keefill Darwin | 3 Whizzy Nocashout | 71% | 7 | 5º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 5 Keefill Darwin | 1 Haverhill Matt | 68% | 7 | 5º | 4º | ❌ errou |
| 11:09 Romford | Padrão | 2 Dots Petra | 3 Whizzy Nocashout | 67% | 7 | 6º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 2 Dots Petra | 1 Haverhill Matt | 64% | 7 | 6º | 4º | ❌ errou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 6 Inniskeen Ella | 81% | 7 | 3º | 6º | ✅ acertou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 5 Seri Star | 77% | 7 | 3º | 5º | ✅ acertou |
| 11:13 Youghal | Padrão | 3 Lyras Promise | 6 Inniskeen Ella | 74% | 8 | 4º | 6º | ✅ acertou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 4 Slaneyside Croi | 73% | 8 | 3º | 1º | ❌ errou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 3 Lyras Promise | 71% | 7 | 3º | 4º | ✅ acertou |
| 11:13 Youghal | Padrão | 3 Lyras Promise | 5 Seri Star | 70% | 7 | 4º | 5º | ✅ acertou |
| 11:21 Harlow | Padrão | 4 Pro Flo | 6 Tommys Clan | 67% | 7 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 1 Pantone Alley | 5 Moaning Dolly | 73% | 7 | 2º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 4 Young Song | 5 Moaning Dolly | 72% | 7 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 3 Bedrock Pearl | 5 Moaning Dolly | 72% | 7 | 4º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 1 Pantone Alley | 2 Tuna No Crust | 67% | 7 | 2º | 5º | ✅ acertou |
| 11:27 Romford | Padrão | 4 Young Song | 2 Tuna No Crust | 67% | 8 | 3º | 5º | ✅ acertou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 2 Shanbally Gem | 69% | 7 | 1º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 1 Hold The Door | 68% | 8 | 1º | 2º | ✅ acertou |
| 11:29 Youghal | Padrão | 5 Its Paddys Wish | 2 Shanbally Gem | 67% | 7 | 4º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 6 Slaneyside Jen | 2 Shanbally Gem | 66% | 7 | 3º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 5 Its Paddys Wish | 1 Hold The Door | 66% | 7 | 4º | 2º | ❌ errou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 6 Slaneyside Jen | 65% | 7 | 1º | 3º | ✅ acertou |
| 11:34 Dunstall Park | Padrão | 3 Camp Robin | 1 Mohican Cookie | 67% | 6 | 1º | 3º | ✅ acertou |
| 11:38 Harlow | Padrão | 2 Ballinulty Jess | 6 Ballinabola Vol | 66% | 7 | 1º | 3º | ✅ acertou |
| 11:45 Youghal | Padrão | 3 Ballydorgan Val | 1 Whitty Rose | 75% | 8 | 5º | 4º | ❌ errou |
| 11:45 Youghal | Padrão | 6 Corrin Danny | 1 Whitty Rose | 70% | 7 | 3º | 4º | ✅ acertou |
| 11:45 Youghal | Padrão | 5 Dower Maddie | 1 Whitty Rose | 69% | 8 | 2º | 4º | ✅ acertou |
| 11:45 Youghal | Padrão | 4 Carefree Daisy | 1 Whitty Rose | 69% | 7 | 6º | 4º | ❌ errou |
| 11:52 Dunstall Park | Padrão | 5 Moulton Gracie | 6 Anchor Banken | 71% | 7 | 1º | 3º | ✅ acertou |
| 11:52 Dunstall Park | Padrão | 4 Tonagha Conway | 6 Anchor Banken | 70% | 7 | 5º | 3º | ❌ errou |
| 11:52 Dunstall Park | Padrão | 1 Buda Tom | 6 Anchor Banken | 70% | 7 | 4º | 3º | ❌ errou |
| 12:04 Youghal | Padrão | 4 Slaneyside Winx | 3 Trixs Delight | 69% | 8 | 3º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 3 Foxrock Alfie | 69% | 7 | 1º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 6 Donnybrook | 68% | 7 | 1º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 5 Coolruss Izzy | 68% | 8 | 1º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 3 Foxrock Alfie | 67% | 8 | 2º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 6 Donnybrook | 66% | 8 | 2º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 5 Coolruss Izzy | 66% | 8 | 2º | 6º | ✅ acertou |
| 12:18 Romford | Padrão | 2 Didier Dogba | 3 Getaway Jay Jay | 69% | 8 | 3º | 2º | ❌ errou |
| 12:18 Romford | Padrão | 1 Siennasbabyangel | 3 Getaway Jay Jay | 69% | 8 | 4º | 2º | ❌ errou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 4 Burgess Bonnie | 72% | 7 | 6º | 4º | ❌ errou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 1 Slaneyside Luna | 70% | 6 | 6º | 5º | ❌ errou |
| 12:21 Youghal | Padrão | 5 Shlowdown King | 4 Burgess Bonnie | 68% | 7 | 3º | 4º | ✅ acertou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 6 Renata | 66% | 6 | 6º | 1º | ❌ errou |
| 12:21 Youghal | Padrão | 2 Garryvoe Bullet | 4 Burgess Bonnie | 66% | 6 | 2º | 4º | ✅ acertou |
| 12:34 Romford | Padrão | 1 Aero Sasha | 4 Ashwood Links | 68% | 7 | 2º | 5º | ✅ acertou |
| 12:38 Youghal | Padrão | 3 Jovial Jason | 1 Canvas Holly | 68% | 7 | 1º | 2º | ✅ acertou |
| 12:38 Youghal | Padrão | 2 Black Deise | 1 Canvas Holly | 65% | 8 | 4º | 2º | ❌ errou |
| 12:38 Youghal | Padrão | 6 Dukes Ronnie | 1 Canvas Holly | 65% | 7 | 6º | 2º | ❌ errou |
| 12:46 Harlow | Padrão | 2 Moaning Simone | 4 Barrington Chap | 71% | 6 | 4º | 1º | ❌ errou |
| 12:46 Harlow | Padrão | 1 Hollywell Orchid | 4 Barrington Chap | 69% | 6 | 3º | 1º | ❌ errou |
| 12:51 Romford | Padrão | 3 Toneitdown | 6 Catunda Nemo | 67% | 6 | 2º | 3º | ✅ acertou |
| 12:51 Romford | Padrão | 4 Sparkling Millie | 6 Catunda Nemo | 67% | 7 | 6º | 3º | ❌ errou |
| 12:51 Romford | Padrão | 1 Toems Jess | 6 Catunda Nemo | 67% | 7 | 5º | 3º | ❌ errou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 2 Newtown Minnie | 69% | 8 | 1º | 6º | ✅ acertou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 5 Knockglass Anton | 69% | 8 | 1º | 4º | ✅ acertou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 3 Dower Dasher | 67% | 8 | 1º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 2 Bacon Hotpot | 5 Mob Moretti | 78% | 7 | 2º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 3 Kinielty Rosie | 5 Mob Moretti | 75% | 6 | 1º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 1 College Twain | 5 Mob Moretti | 75% | 6 | 4º | 5º | ✅ acertou |
| 13:12 Youghal | Padrão | 1 Joyces Mustang | 2 Lyreen Tommo | 70% | 7 | 6º | 3º | ❌ errou |
| 13:12 Youghal | Padrão | 5 Knockglass Sonic | 2 Lyreen Tommo | 68% | 8 | 2º | 3º | ✅ acertou |
| 13:12 Youghal | Padrão | 3 Watch Out Holly | 2 Lyreen Tommo | 65% | 7 | 5º | 3º | ❌ errou |
| 13:17 Dunstall Park | Padrão | 5 Roseville Rex | 3 Eagles Ebz | 70% | 8 | 1º | 2º | ✅ acertou |
| 13:17 Dunstall Park | Padrão | 4 Last Dance Hoffa | 3 Eagles Ebz | 69% | 7 | 3º | 2º | ❌ errou |
| 13:29 Youghal | Padrão | 6 Corrin Dorothy | 2 Slaneyside Noir | 68% | 8 | 5º | 2º | ❌ errou |
| 13:33 Dunstall Park | Padrão | 4 Barnagrane Dream | 6 Daring Smurf | 78% | 8 | 4º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 3 Blazeaway Tee | 6 Daring Smurf | 77% | 8 | 2º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 1 Flyhigh Birdseye | 6 Daring Smurf | 75% | 8 | 3º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 5 Kellsboro Cilla | 6 Daring Smurf | 74% | 8 | 1º | 5º | ✅ acertou |
| 13:47 Youghal | Padrão | 4 Bitter Bryan | 3 Carefree Swift | 76% | 7 | 1º | 4º | ✅ acertou |
| 13:47 Youghal | Padrão | 2 Brisbane Boys | 3 Carefree Swift | 70% | 6 | 6º | 4º | ❌ errou |
| 13:47 Youghal | Padrão | 4 Bitter Bryan | 2 Brisbane Boys | 69% | 8 | 1º | 6º | ✅ acertou |
| 13:47 Youghal | Padrão | 6 Sirius Beau | 3 Carefree Swift | 69% | 6 | 2º | 4º | ✅ acertou |
| 13:47 Youghal | Padrão | 5 Lucky Heather | 3 Carefree Swift | 68% | 6 | 5º | 4º | ❌ errou |
| 13:51 Dunstall Park | Padrão | 3 Bombay Tilda | 6 Midget Lee | 68% | 8 | 6º | 2º | ❌ errou |
| 13:59 Romford | Padrão | 2 Bensourboy | 3 Cofam Sylvia Sue | 68% | 7 | 2º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 6 Blue Shine | 3 Cofam Sylvia Sue | 66% | 7 | 1º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 1 Minnie Majestic | 3 Cofam Sylvia Sue | 66% | 7 | 4º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 5 Tromora Lake | 3 Cofam Sylvia Sue | 66% | 6 | 3º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 4 Fire Knot | 3 Cofam Sylvia Sue | 63% | 6 | 5º | 6º | ✅ acertou |
| 14:07 Dunstall Park | Padrão | 6 Porthall Island | 3 Unknown Larry | 68% | 8 | 1º | 5º | ✅ acertou |
| 14:11 Harlow | Padrão | 6 Edermine Bucks | 5 Ferndale Ha Ha | 68% | 8 | 4º | 6º | ✅ acertou |
| 14:14 Romford | Padrão | 2 Miami Yeats | 1 Zenith Ottoman | 67% | 8 | 6º | 1º | ❌ errou |
| 14:14 Romford | Padrão | 2 Miami Yeats | 5 Tommys Amber | 65% | 8 | 6º | 3º | ❌ errou |
| 14:48 Sunderland | Padrão | 5 Bathams Panther | 6 Untold Kaspa | 70% | 7 | 1º | 2º | ✅ acertou |
| 14:48 Sunderland | Padrão | 1 Crokers Derek | 6 Untold Kaspa | 69% | 7 | 4º | 2º | ❌ errou |
| 14:48 Sunderland | Padrão | 5 Bathams Panther | 2 Zesty Lime | 68% | 7 | 1º | 5º | ✅ acertou |
| 14:54 Central Park | Padrão | 2 Glenrock Cash | 5 Jaguar Enable | 67% | 7 | 2º | 4º | ✅ acertou |
| 14:54 Central Park | Padrão | 6 Insane Investa | 5 Jaguar Enable | 66% | 7 | 1º | 4º | ✅ acertou |
| 14:54 Central Park | Padrão | 3 Hollyoak Siobhan | 5 Jaguar Enable | 66% | 8 | 5º | 4º | ❌ errou |
| 14:54 Central Park | Padrão | 2 Glenrock Cash | 4 Savana Georgia | 65% | 8 | 2º | 3º | ✅ acertou |
| 14:54 Central Park | Padrão | 3 Hollyoak Siobhan | 4 Savana Georgia | 63% | 8 | 5º | 3º | ❌ errou |
| 14:54 Central Park | Padrão | 6 Insane Investa | 4 Savana Georgia | 63% | 8 | 1º | 3º | ✅ acertou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 1 Heaven Reversed | 72% | 6 | 1º | 2º | ✅ acertou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 6 Bealtaine | 70% | 7 | 1º | 3º | ✅ acertou |
| 15:01 Monmore | Padrão | 4 Swift Zappy | 1 Heaven Reversed | 69% | 6 | 5º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 2 Aero Evie | 68% | 7 | 1º | 4º | ✅ acertou |
| 15:01 Monmore | Padrão | 3 Yankee Tipp | 1 Heaven Reversed | 67% | 6 | 6º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 3 Yankee Tipp | 67% | 8 | 1º | 6º | ✅ acertou |
| 15:01 Monmore | Padrão | 2 Aero Evie | 1 Heaven Reversed | 67% | 7 | 4º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 4 Swift Zappy | 66% | 7 | 1º | 5º | ✅ acertou |
| 15:03 Doncaster | Padrão | 6 Up North | 3 Club Dream | 71% | 8 | 4º | 1º | ❌ errou |
| 15:03 Doncaster | Padrão | 1 Razldazl Ella | 3 Club Dream | 69% | 8 | 5º | 1º | ❌ errou |
| 15:07 Sunderland | Padrão | 5 Sarahs Hope | 3 Ballyquin Izzy | 66% | 6 | 4º | 1º | ❌ errou |
| 15:07 Sunderland | Padrão | 5 Sarahs Hope | 6 Eviesteel Hope | 65% | 6 | 4º | 3º | ❌ errou |
| 15:13 Central Park | Padrão | 4 Emjay Flyer | 5 Rocket Rose | 70% | 7 | 2º | 6º | ✅ acertou |
| 15:13 Central Park | Padrão | 2 Swift Vacation | 5 Rocket Rose | 69% | 7 | 1º | 6º | ✅ acertou |
| 15:13 Central Park | Padrão | 3 Yassoo Gee One | 5 Rocket Rose | 67% | 7 | 4º | 6º | ✅ acertou |
| 15:22 Doncaster | Padrão | 1 Tommys Dolly | 2 Grouchos Davy | 68% | 8 | 4º | 3º | ❌ errou |
| 15:26 Sunderland | Padrão | 5 Rising Delight | 2 Charge It | 66% | 7 | 5º | 1º | ❌ errou |
| 15:32 Central Park | Padrão | 2 Beach Bonzo | 5 Bowes Hill News | 72% | 7 | 1º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 1 Ballydoyle Boo | 5 Bowes Hill News | 71% | 8 | 5º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 3 Mole Or Toad | 5 Bowes Hill News | 69% | 6 | 2º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 4 Ivy Hill Ariel | 5 Bowes Hill News | 69% | 7 | 3º | 6º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 2 Kilara Marine | 70% | 7 | 5º | 3º | ❌ errou |
| 15:44 Sunderland | Padrão | 4 Mallogs Gracie | 2 Kilara Marine | 70% | 8 | 1º | 3º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 3 Dromulton Dream | 70% | 8 | 5º | 2º | ❌ errou |
| 15:44 Sunderland | Padrão | 4 Mallogs Gracie | 3 Dromulton Dream | 69% | 7 | 1º | 2º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 6 Missing Toe | 68% | 8 | 5º | 6º | ✅ acertou |
| 15:44 Sunderland | Padrão | 1 Ballinulty Sue | 2 Kilara Marine | 68% | 8 | 4º | 3º | ❌ errou |
| 15:51 Central Park | Padrão | 1 Innfield Speed | 4 Cronody Hendrika | 71% | 8 | 2º | 6º | ✅ acertou |
| 15:51 Central Park | Padrão | 1 Innfield Speed | 3 Insane Ace | 70% | 6 | 2º | 5º | ✅ acertou |
| 15:59 Doncaster | Padrão | 4 Donishall Free | 1 Duggies Dance | 67% | 8 | 3º | 2º | ❌ errou |
| 16:09 Central Park | Padrão | 1 Swervetheissue | 6 Always Harlow | 70% | 8 | 3º | 6º | ✅ acertou |
| 16:09 Central Park | Padrão | 3 Imokilly Cassie | 6 Always Harlow | 69% | 8 | 1º | 6º | ✅ acertou |
| 16:09 Central Park | Padrão | 2 Robinsons Clan | 6 Always Harlow | 69% | 6 | 2º | 6º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 6 Solo | 68% | 8 | 2º | 4º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 1 Midian Lass | 68% | 8 | 2º | 3º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 2 Mahomes | 65% | 8 | 2º | 5º | ✅ acertou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 5 Oakfield Lass | 66% | 8 | 3º | 2º | ❌ errou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 2 Kanturk Bella | 66% | 8 | 3º | 4º | ✅ acertou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 4 Soapy Bubbles | 66% | 6 | 3º | 5º | ✅ acertou |
| 16:41 Sunderland | Padrão | 4 Balmoral Ada | 3 Cantcallhimaero | 73% | 6 | 5º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 6 Linton Reginald | 3 Cantcallhimaero | 72% | 8 | 2º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 5 Watermill Aurora | 3 Cantcallhimaero | 72% | 6 | 4º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 4 Balmoral Ada | 2 Pickoftheparish | 68% | 7 | 5º | 1º | ❌ errou |
| 16:41 Sunderland | Padrão | 6 Linton Reginald | 2 Pickoftheparish | 67% | 7 | 2º | 1º | ❌ errou |
| 16:41 Sunderland | Padrão | 5 Watermill Aurora | 2 Pickoftheparish | 67% | 7 | 4º | 1º | ❌ errou |
| 16:56 Doncaster | Padrão | 6 Redbrick Daisy | 3 Keady Storm | 73% | 8 | 3º | 5º | ✅ acertou |
| 16:56 Doncaster | Padrão | 6 Redbrick Daisy | 2 Ballinderry Luna | 71% | 8 | 3º | 1º | ❌ errou |
| 16:56 Doncaster | Padrão | 4 Busy Cailin | 3 Keady Storm | 70% | 8 | 4º | 5º | ✅ acertou |
| 16:56 Doncaster | Padrão | 5 Redbrick Beckham | 3 Keady Storm | 68% | 8 | 2º | 5º | ✅ acertou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 2 Las Vegas | 73% | 6 | 3º | 4º | ✅ acertou |
| 16:59 Sunderland | Padrão | 5 Mid Tipp Fran | 2 Las Vegas | 71% | 7 | 1º | 4º | ✅ acertou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 4 Sooty View | 71% | 8 | 3º | 2º | ❌ errou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 6 Slanestown Bear | 70% | 7 | 3º | 5º | ✅ acertou |
| 16:59 Sunderland | Padrão | 6 Slanestown Bear | 2 Las Vegas | 66% | 6 | 5º | 4º | ❌ errou |
| 17:14 Doncaster | Padrão | 6 Redbrick Nuke | 4 Millhouse Ian | 70% | 7 | 5º | 4º | ❌ errou |
| 17:18 Sunderland | Padrão | 3 Autumn Athlete | 2 Balmoral Michael | 68% | 7 | 4º | 3º | ❌ errou |
| 17:18 Sunderland | Padrão | 4 Barnfield Muffin | 1 Matts Thunder | 66% | 8 | 6º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 6 Watermill Wendy | 1 Matts Thunder | 66% | 8 | 5º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 3 Autumn Athlete | 1 Matts Thunder | 65% | 8 | 4º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 5 Halo Stephen | 1 Matts Thunder | 63% | 8 | 1º | 2º | ✅ acertou |
| 17:24 Central Park | Padrão | 3 Rylane Lady | 4 Bucks Queen | 72% | 8 | 4º | 5º | ✅ acertou |
| 17:24 Central Park | Padrão | 3 Rylane Lady | 6 Hollyoak Talia | 71% | 7 | 4º | 2º | ❌ errou |
| 17:37 Sunderland | Padrão | 1 Westforth Swift | 6 Take A Risk | 66% | 7 | 2º | 5º | ✅ acertou |
| 17:46 Doncaster | Padrão | 3 Ivy Hill Stella | 2 Droopys Halley | 67% | 8 | 2º | 1º | ❌ errou |
| 17:49 Monmore | Padrão | 4 Yama Witch | 2 Ballinaglerablue | 69% | 8 | 1º | 2º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Aughermon Pat | 2 Plenty Of Trend | 73% | 8 | 4º | 3º | ❌ errou |
| 18:11 Harlow | Padrão | 3 Aughermon Pat | 6 Hi Tonto | 66% | 7 | 4º | 5º | ✅ acertou |
| 18:37 Nottingham | Padrão | 1 Hinault Mcrow | 2 Adamant Storm | 71% | 7 | 2º | 4º | ✅ acertou |
| 18:37 Nottingham | Padrão | 6 Honeyhill Lottie | 2 Adamant Storm | 69% | 7 | 3º | 4º | ✅ acertou |
| 18:48 Yarmouth | Padrão | 5 Savana Mist | 1 Gudhandfreebie | 71% | 8 | 1º | 5º | ✅ acertou |
| 18:53 Nottingham | Padrão | 6 Honeyhill Olivia | 2 Rosie Jackell | 70% | 6 | 6º | 2º | ❌ errou |
| 18:53 Nottingham | Padrão | 5 Honeygar Bessy | 2 Rosie Jackell | 70% | 7 | 3º | 2º | ❌ errou |
| 18:53 Nottingham | Padrão | 4 Mid Tipp Maggie | 2 Rosie Jackell | 66% | 7 | 4º | 2º | ❌ errou |
| 19:06 Yarmouth | Padrão | 3 Backing It Up | 1 Camden Oreo | 68% | 8 | 3º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 4 Mustang Miamar | 2 Blue Robin | 74% | 7 | 1º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 4 Mustang Miamar | 6 Beaming Duke | 73% | 6 | 1º | 3º | ✅ acertou |
| 19:16 Towcester | Padrão | 3 Hitthelids Kiley | 2 Blue Robin | 72% | 8 | 2º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 3 Hitthelids Kiley | 6 Beaming Duke | 71% | 7 | 2º | 3º | ✅ acertou |
| 19:16 Towcester | Padrão | 5 Hitthelids Bono | 2 Blue Robin | 71% | 7 | 4º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 5 Hitthelids Bono | 6 Beaming Duke | 71% | 6 | 4º | 3º | ❌ errou |
| 19:22 Yarmouth | Padrão | 4 Saleen Dubh | 6 Aero Swordsmith | 69% | 8 | 1º | 6º | ✅ acertou |
| 19:24 Harlow | Padrão | 5 Kilbride Duchess | 6 The Other Rafa | 68% | 7 | 1º | 4º | ✅ acertou |
| 19:42 Harlow | Padrão | 1 Luscious Linda | 6 Old Fort Mickmac | 73% | 8 | 3º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 2 Howsyerday Dolly | 6 Old Fort Mickmac | 69% | 8 | 4º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 4 Savana Marylou | 6 Old Fort Mickmac | 67% | 7 | 1º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 5 Savana Polly | 6 Old Fort Mickmac | 67% | 7 | 5º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 3 Toker Havana | 6 Old Fort Mickmac | 66% | 8 | 2º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 2 Howsyerday Dolly | 5 Savana Polly | 66% | 8 | 4º | 5º | ✅ acertou |
| 19:44 Nottingham | Padrão | 5 Nunos Nugget | 3 Salacres Seren | 70% | 7 | 1º | 3º | ✅ acertou |
| 19:49 Towcester | Padrão | 5 Toems Model | 1 Hitthelids Stevo | 72% | 7 | 2º | 4º | ✅ acertou |
| 19:56 Yarmouth | Padrão | 3 Venom Storm | 5 Mallogs Freddie | 68% | 8 | 3º | 5º | ✅ acertou |
| 19:56 Yarmouth | Padrão | 4 Easy Liberty | 5 Mallogs Freddie | 66% | 8 | 2º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 1 Jumbos Mia | 6 Townsend Cindy | 71% | 7 | 3º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 3 Ballybreen Zeta | 6 Townsend Cindy | 70% | 8 | 1º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 5 Tis The Time | 6 Townsend Cindy | 70% | 7 | 2º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 2 Dunbolg Sarah | 6 Townsend Cindy | 67% | 7 | 4º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 1 Da Fox | 6 Trapstyle Sneezy | 67% | 8 | 6º | 5º | ❌ errou |
| 20:07 Towcester | Padrão | 2 Makeit Lauren | 6 Trapstyle Sneezy | 66% | 8 | 4º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 1 Da Fox | 3 Burrow Hyundi | 66% | 8 | 6º | 3º | ❌ errou |
| 20:07 Towcester | Padrão | 5 Choices Jean | 6 Trapstyle Sneezy | 65% | 8 | 2º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 3 Burrow Hyundi | 6 Trapstyle Sneezy | 64% | 8 | 3º | 5º | ✅ acertou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 6 Azzas Angel | 69% | 6 | 4º | 5º | ✅ acertou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 3 Savana Robbie | 69% | 6 | 4º | 2º | ❌ errou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 1 Cape Bridge | 67% | 8 | 4º | 3º | ❌ errou |
| 20:16 Harlow | Padrão | 1 Keeppullin Smurf | 3 Yo Dolly | 73% | 8 | 3º | 4º | ✅ acertou |
| 20:16 Harlow | Padrão | 2 Aero Callie | 3 Yo Dolly | 69% | 8 | 5º | 4º | ❌ errou |
| 20:24 Towcester | Padrão | 2 Barnagrane Kid | 4 Monaghan Prince | 70% | 8 | 1º | 4º | ✅ acertou |
| 20:24 Towcester | Padrão | 2 Barnagrane Kid | 1 Great Time | 69% | 7 | 1º | 2º | ✅ acertou |
| 20:24 Towcester | Padrão | 3 Choices Mile | 4 Monaghan Prince | 68% | 8 | 3º | 4º | ✅ acertou |
| 20:24 Towcester | Padrão | 3 Choices Mile | 1 Great Time | 68% | 7 | 3º | 2º | ❌ errou |
| 20:31 Yarmouth | Padrão | 5 Swift Engine | 6 Solid Luna | 69% | 6 | 4º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 1 Razldazl Minty | 6 Solid Luna | 67% | 6 | 3º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 2 Glory Diamond | 6 Solid Luna | 67% | 6 | 2º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 3 Savana Clowns | 6 Solid Luna | 65% | 6 | 1º | 6º | ✅ acertou |
| 20:34 Harlow | Padrão | 1 Derry Rebel | 6 Kims Diamond | 75% | 8 | 3º | 4º | ✅ acertou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 6 Kims Diamond | 71% | 7 | 2º | 4º | ✅ acertou |
| 20:34 Harlow | Padrão | 1 Derry Rebel | 5 Shortwood Ally | 69% | 8 | 3º | 5º | ✅ acertou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 4 Yo Hunter | 68% | 8 | 2º | 1º | ❌ errou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 5 Shortwood Ally | 66% | 7 | 2º | 5º | ✅ acertou |
| 20:47 Yarmouth | Padrão | 1 Harlequin Eugene | 5 Silver Thread | 70% | 7 | 6º | 5º | ❌ errou |
| 20:47 Yarmouth | Padrão | 4 Dark Rum Chaser | 5 Silver Thread | 69% | 7 | 1º | 5º | ✅ acertou |
| 20:47 Yarmouth | Padrão | 1 Harlequin Eugene | 3 Good Queen | 64% | 7 | 6º | 4º | ❌ errou |
| 20:52 Harlow | Padrão | 2 Townsend Abby | 6 Keepers Notgrove | 65% | 7 | 5º | 4º | ❌ errou |
| 20:52 Harlow | Padrão | 3 Badminton Beach | 6 Keepers Notgrove | 65% | 7 | 2º | 4º | ✅ acertou |
| 20:54 Nottingham | Padrão | 2 Avarua Lake | 6 Shalefield Cunha | 72% | 7 | 2º | 5º | ✅ acertou |
| 20:54 Nottingham | Padrão | 3 The Other Tank | 6 Shalefield Cunha | 71% | 7 | 1º | 5º | ✅ acertou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 3 Mustang Mania | 74% | 8 | 2º | 3º | ✅ acertou |
| 20:59 Towcester | Padrão | 2 Cappa Gracie | 3 Mustang Mania | 72% | 8 | 1º | 3º | ✅ acertou |
| 20:59 Towcester | Padrão | 5 Turners Sky | 3 Mustang Mania | 69% | 8 | 4º | 3º | ❌ errou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 5 Turners Sky | 68% | 8 | 2º | 4º | ✅ acertou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 4 Ballyclearyflash | 66% | 8 | 2º | 5º | ✅ acertou |
| 20:59 Towcester | Padrão | 2 Cappa Gracie | 5 Turners Sky | 65% | 7 | 1º | 4º | ✅ acertou |
| 21:23 Yarmouth | Padrão | 1 In My Life | 3 Hunsdon Jimmy | 66% | 7 | 3º | 5º | ✅ acertou |
| 21:26 Harlow | Padrão | 2 Savana Empress | 3 Hollywood Athena | 73% | 8 | 4º | 3º | ❌ errou |
| 21:26 Harlow | Padrão | 2 Savana Empress | 6 Bisto Rio | 69% | 8 | 4º | 1º | ❌ errou |
| 21:46 Nottingham | Padrão | 6 Advantage Rule | 4 Deelish Kobe | 68% | 7 | 4º | 5º | ✅ acertou |
| 10:17 Doncaster | Padrão | 4 Private Soul | 2 Qwerty | 72% | 8 | 1º | 5º | ✅ acertou |
| 10:17 Doncaster | Padrão | 4 Private Soul | 1 Vixons Cocktail | 69% | 7 | 1º | 2º | ✅ acertou |
| 10:48 Doncaster | Padrão | 6 Dark Eddie | 5 Greenhill Mac | 68% | 8 | 3º | 4º | ✅ acertou |
| 10:48 Doncaster | Padrão | 6 Dark Eddie | 4 Millhouse Ian | 66% | 6 | 3º | 2º | ❌ errou |
| 10:49 Hove | Padrão | 6 Seefin Dot | 1 Burrows Titan | 69% | 7 | 2º | 3º | ✅ acertou |
| 11:03 Monmore | Padrão | 3 Clonearl Swift | 2 Battery Jack | 66% | 6 | 2º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 6 Razldazl Royco | 5 Amys Onthe Run | 68% | 7 | 5º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 2 Fabulous Opera | 5 Amys Onthe Run | 67% | 6 | 2º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 3 Coppice Denver | 5 Amys Onthe Run | 66% | 6 | 3º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 3 Coppice Denver | 1 Never Let Go | 65% | 8 | 3º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 3 Bet Shes No Fool | 4 Kingdom Galaxy | 73% | 7 | 2º | 4º | ✅ acertou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 4 Kingdom Galaxy | 73% | 7 | 1º | 4º | ✅ acertou |
| 11:09 Romford | Padrão | 2 Velvet Kaela | 4 Kingdom Galaxy | 71% | 7 | 5º | 4º | ❌ errou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 6 Da Capsule | 70% | 8 | 1º | 3º | ✅ acertou |
| 11:09 Romford | Padrão | 3 Bet Shes No Fool | 5 Carlow Road | 68% | 7 | 2º | 6º | ✅ acertou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 5 Carlow Road | 67% | 6 | 1º | 6º | ✅ acertou |
| 11:14 Nottingham | Padrão | 5 Proper Sandy | 4 Crafty Merino | 66% | 7 | 4º | 2º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 1 Westway Buzz | 71% | 7 | 5º | 2º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 5 Hawkfield Garry | 71% | 8 | 5º | 6º | ✅ acertou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 2 Marwell | 70% | 7 | 5º | 1º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 3 Backing It Up | 69% | 8 | 5º | 4º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 6 Coolruss Ronnie | 67% | 7 | 5º | 3º | ❌ errou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 1 Duggies Flyboy | 76% | 8 | 3º | 4º | ✅ acertou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 2 Tommys Flavour | 74% | 8 | 3º | 1º | ❌ errou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 4 Real Gone Kid | 72% | 7 | 3º | 5º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Beckham | 1 Duggies Flyboy | 71% | 8 | 2º | 4º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Beckham | 2 Tommys Flavour | 70% | 8 | 2º | 1º | ❌ errou |
| 11:25 Romford | Padrão | 1 Tasty Turkish | 6 Droopys Granny | 67% | 7 | 2º | 5º | ✅ acertou |
| 11:25 Romford | Padrão | 1 Tasty Turkish | 3 Lesleys Memory | 66% | 8 | 2º | 3º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 1 Crossfield Bella | 6 Aero Swordsmith | 68% | 8 | 1º | 4º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 1 Crossfield Bella | 2 Don Garyoni | 68% | 7 | 1º | 2º | ✅ acertou |
| 11:36 Monmore | Padrão | 1 Noruffsorscruffs | 5 Englewood | 70% | 7 | 3º | 5º | ✅ acertou |
| 11:36 Monmore | Padrão | 4 Aero Fuengi | 5 Englewood | 69% | 7 | 1º | 5º | ✅ acertou |
| 11:41 Romford | Padrão | 6 Houdini Lass | 2 Droopys Pedigree | 71% | 7 | 1º | 5º | ✅ acertou |
| 11:41 Romford | Padrão | 6 Houdini Lass | 3 Bedrock Bobby | 69% | 7 | 1º | 6º | ✅ acertou |
| 11:41 Romford | Padrão | 5 Surely Mad | 3 Bedrock Bobby | 66% | 8 | 4º | 6º | ✅ acertou |
| 11:46 Nottingham | Padrão | 3 Unlikely Tom | 6 Lavender Blue | 70% | 7 | 4º | 5º | ✅ acertou |
| 11:46 Nottingham | Padrão | 1 Tally Ho Molly | 6 Lavender Blue | 66% | 6 | 6º | 5º | ❌ errou |
| 11:51 Yarmouth | Padrão | 1 Lottie Blue | 5 Bookseller | 71% | 8 | 4º | 6º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 4 Cashed Irita | 71% | 8 | 2º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 1 Hello Youngfella | 69% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 3 Amka Raven | 66% | 8 | 2º | 5º | ✅ acertou |
| 11:54 Sheffield | Padrão | 1 Drumdoit Fern | 3 Slippy Keith | 70% | 8 | 4º | 3º | ❌ errou |
| 11:54 Sheffield | Padrão | 1 Drumdoit Fern | 4 Robbiethepostie | 70% | 8 | 4º | 2º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 1162/2345

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 128 | 41 (32%) | 80 (62%) |
| Clonmel | 30 | 5 (17%) | 16 (53%) |
| Cork | 16 | 5 (31%) | 12 (75%) |
| Doncaster | 141 | 40 (28%) | 99 (70%) |
| Dundalk | 24 | 8 (33%) | 13 (54%) |
| Dunstall Park | 82 | 20 (24%) | 54 (66%) |
| Enniscorthy | 20 | 7 (35%) | 17 (85%) |
| Galway | 23 | 10 (43%) | 19 (83%) |
| Harlow | 147 | 39 (27%) | 93 (63%) |
| Hove | 144 | 38 (26%) | 92 (64%) |
| Kilkenny | 33 | 9 (27%) | 22 (67%) |
| Kinsley | 97 | 20 (21%) | 55 (57%) |
| Lifford | 52 | 14 (27%) | 34 (65%) |
| Limerick | 45 | 9 (20%) | 29 (64%) |
| Monmore | 151 | 44 (29%) | 95 (63%) |
| Mullingar | 48 | 17 (35%) | 32 (67%) |
| Newbridge | 7 | 1 (14%) | 3 (43%) |
| Newcastle | 123 | 29 (24%) | 74 (60%) |
| Nottingham | 85 | 23 (27%) | 54 (64%) |
| Romford | 121 | 31 (26%) | 84 (69%) |
| Sheffield | 104 | 27 (26%) | 74 (71%) |
| Shelbourne Park | 39 | 6 (15%) | 25 (64%) |
| Star Pelaw | 58 | 17 (29%) | 38 (66%) |
| Sunderland | 103 | 24 (23%) | 64 (62%) |
| Thurles | 30 | 5 (17%) | 16 (53%) |
| Towcester | 149 | 49 (33%) | 105 (70%) |
| Tralee | 48 | 17 (35%) | 27 (56%) |
| Valley | 99 | 33 (33%) | 73 (74%) |
| Waterford | 48 | 13 (27%) | 30 (62%) |
| Yarmouth | 98 | 23 (23%) | 64 (65%) |
| Youghal | 52 | 17 (33%) | 34 (65%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 225 | 2 | 0 (0%) | 2 (100%) |
| 238 | 76 | 22 (29%) | 53 (70%) |
| 245 | 20 | 6 (30%) | 13 (65%) |
| 260 | 56 | 18 (32%) | 40 (71%) |
| 261 | 15 | 5 (33%) | 10 (67%) |
| 264 | 46 | 12 (26%) | 29 (63%) |
| 268 | 41 | 8 (20%) | 25 (61%) |
| 270 | 85 | 26 (31%) | 54 (64%) |
| 275 | 64 | 19 (30%) | 44 (69%) |
| 277 | 67 | 26 (39%) | 44 (66%) |
| 280 | 28 | 9 (32%) | 20 (71%) |
| 285 | 23 | 4 (17%) | 18 (78%) |
| 290 | 6 | 1 (17%) | 2 (33%) |
| 297 | 24 | 8 (33%) | 13 (54%) |
| 302 | 2 | 1 (50%) | 2 (100%) |
| 305 | 17 | 7 (41%) | 13 (76%) |
| 320 | 8 | 3 (38%) | 7 (88%) |
| 366 | 9 | 3 (33%) | 5 (56%) |
| 400 | 104 | 27 (26%) | 71 (68%) |
| 415 | 71 | 17 (24%) | 40 (56%) |
| 435 | 34 | 10 (29%) | 23 (68%) |
| 450 | 147 | 33 (22%) | 96 (65%) |
| 460 | 81 | 32 (40%) | 60 (74%) |
| 462 | 141 | 29 (21%) | 83 (59%) |
| 480 | 719 | 189 (26%) | 451 (63%) |
| 483 | 18 | 7 (39%) | 13 (72%) |
| 491 | 70 | 20 (29%) | 44 (63%) |
| 500 | 289 | 73 (25%) | 190 (66%) |
| 503 | 5 | 4 (80%) | 4 (80%) |
| 515 | 3 | 1 (33%) | 3 (100%) |
| 521 | 3 | 1 (33%) | 2 (67%) |
| 526 | 10 | 1 (10%) | 7 (70%) |
| 549 | 3 | 1 (33%) | 3 (100%) |
| 575 | 14 | 4 (29%) | 11 (79%) |
| 590 | 4 | 1 (25%) | 2 (50%) |
| 630 | 10 | 2 (20%) | 7 (70%) |
| 640 | 1 | 0 (0%) | 0 (0%) |
| 645 | 4 | 0 (0%) | 3 (75%) |
| 660 | 2 | 1 (50%) | 1 (50%) |
| 664 | 4 | 1 (25%) | 3 (75%) |
| 668 | 1 | 1 (100%) | 1 (100%) |
| 680 | 2 | 2 (100%) | 2 (100%) |
| 684 | 1 | 1 (100%) | 1 (100%) |
| 686 | 1 | 0 (0%) | 1 (100%) |
| 695 | 7 | 3 (43%) | 6 (86%) |
| 712 | 6 | 2 (33%) | 5 (83%) |
| 750 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 12 de 6760 (0%)
  - médio: 0 de 2863 (0%)
  - alto: 0 de 393 (0%)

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
| 13:26 Romford R9 | A3 400m | 5 Stonepark Susie 61p 37% > 1 Urry Up Topaz 54p 21% > 3 Droopys Sleeper 52p 21% | 5 Stonepark Susie 2/1 > 1 Urry Up Topaz 7/4 > 4 Jacktavern Luna 2/1 | ✅ | ✅ |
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
| 15:48 Newcastle R5 | A7 480m | 6 Lexis Bullet 59p 26% > 5 Strictly Vito 56p 21% > 3 Medusa 51p 17% | 5 Strictly Vito 9/2 > 3 Medusa 13/2 > 4 Garrisons Gunner 11/1 | ❌ | ✅ |
| 15:53 Youghal R1 | S1 297m | 3 Marys Wisdom 61p 29% > 4 Inniskeen Denis 58p 24% > 1 Seaview Hoffa 56p 21% | 4 Inniskeen Denis - > 6 Blanc - > 2 Seaview Sally - | ❌ | ✅ |
| 15:58 Towcester R6 | A7 500m | 5 Mums Image 55p 20% > 1 Trapstyle Hope 53p 19% > 6 Fierceness 51p 17% | 5 Mums Image 17/2 > 3 Frankton Dan 11/8 > 6 Fierceness 7/2 | ✅ | ✅ |
| 16:08 Newcastle R6 | A2 480m | 5 Charlies Top Gun 63p 34% > 4 Wipe The Slate 54p 20% > 1 Blackhouse Lewi 49p 16% | 3 Slingshot Louie 3/1 > 2 Greenwell Crazy 11/2 > 4 Wipe The Slate 9/2 | ❌ | ❌ |
| 16:18 Towcester R7 | D3 270m | 5 Frankton Poppy 61p 29% > 1 Cootehill 58p 26% > 4 Lion King 56p 18% | 5 Frankton Poppy 7/2 > 3 Choices Range 16/1 > 2 Monroe Bess 11/2 | ✅ | ✅ |
| 16:28 Newcastle R7 | A8 480m | 1 Brickkiln Matty 62p 31% > 6 Wraysbury Sunset 56p 20% > 2 Alnwick Jess 52p 15% | 6 Wraysbury Sunset 7/2 > 1 Brickkiln Matty 13/8 > 2 Alnwick Jess 7/4 | ❌ | ✅ |
| 16:38 Towcester R8 | A4 500m | 1 Miss Brillo 56p 29% > 2 Sals Simba 53p 24% > 5 Flitwick Del Boy 51p 24% | 2 Sals Simba 15/8 > 1 Miss Brillo 13/8 > 4 Savana Perama 9/2 | ❌ | ✅ |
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
| 18:04 Star Pelaw RStar Sports Maiden 435m Trophy | OR 435m | 6 Favourite Rogue 72p 55% > 4 Donishall Ajay 49p 15% > 1 Optic Seal 45p 10% | 6 Favourite Rogue 11/8 > 1 Optic Seal 11/8 > 5 Mitches Cocker 12/1 | ✅ | ✅ |
| 18:06 Hove RCoral Christmas 500 Bitches | OR 500m | 6 Epic Poppy 68p 40% > 4 Clairkeith Candy 59p 22% > 5 Bowmers Bullet 54p 14% | 6 Epic Poppy 1/3 > 2 Raebella Bullet 7/2 > 3 Clairekeith Mary 25/1 | ✅ | ✅ |
| 18:10 Central Park R3 | A1 491m | 6 Oioi Dannielle 61p 29% > 4 Ivy Hill Ariel 55p 22% > 2 Always Hoffa 54p 17% | 3 Miss Puddy 11/2 > 1 Swift Yesterday 9/4 > 2 Always Hoffa 5/1 | ❌ | ❌ |
| 18:11 Doncaster RDoncaster 483 Standard - Div | OR 483m | 1 Bellmore Whiskey 59p 44% > 2 Snazzy Bolger 53p 25% > 4 Good Hormuz 45p 19% | 2 Snazzy Bolger 5/1 > 3 Ballintubberstar 8/1 > 4 Good Hormuz 5/1 | ❌ | ✅ |
| 18:14 Monmore R1 | A4 480m | 1 Emers Julie 58p 34% > 4 Aero Sophie 51p 20% > 3 Macs Furtrappen 49p 19% | 1 Emers Julie 11/4 > 3 Macs Furtrappen 6/4 > 2 Clonkeen Terry 5/1 | ✅ | ✅ |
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
| 19:42 Romford R4 | A1 400m | 1 Inclement Shelby 61p 31% > 4 Highway Bobby 56p 23% > 6 Zenith Zaza 51p 18% | 1 Inclement Shelby 11/4 > 6 Zenith Zaza 4/1 > 2 Skylars Sonny 11/1 | ✅ | ✅ |
| 19:42 Shelbourne Park R1 | A1 480m | 5 Devalera 62p 31% > 4 Kobe The Star 60p 30% > 2 Tahina Luca 50p 19% | 1 No Other Way 3/1 > 4 Kobe The Star 3/1 > 3 Priceless Ron 2/1 | ❌ | ❌ |
| 19:45 Thurles R2 | A3 480m | 4 Kevinsfort Rusty 65p 35% > 2 Memories Lineout 59p 22% > 5 Rathfalla Salah 46p 13% | 6 Gunters Charlie - > 3 Try Again Ruby - > 5 Rathfalla Salah - | ❌ | ❌ |
| 19:46 Hove RCoral Christmas 695 Stayers Trophy - Heat 2 | OR3 695m | 5 Frankys Bullet 62p 40% > 6 Bubbly Evie 50p 22% > 4 Bella Bullet 49p 18% | 6 Bubbly Evie 11/10 > 5 Frankys Bullet 13/2 > 3 Sussex Villan 10/1 | ❌ | ✅ |
| 19:46 Tralee RKingdom Stadium Novice Stakes Round 2 Heat 1 | ON3 480m | 6 Court Pennie 59p 27% > 5 Rude Rebel 59p 23% > 3 Sir Jamie 53p 18% | 6 Court Pennie 2/1 > 5 Rude Rebel 2/1 > 3 Sir Jamie 1/2 | ✅ | ✅ |
| 19:48 Lifford R1 | ON2 480m | 1 Neon Storm 51p 22% > 3 Mineola Mover 47p 20% > 4 Elles Besties 40p 16% | 1 Neon Storm 6/4 > 2 Brazillan Rose Evs > 3 Mineola Mover 2/1 | ✅ | ✅ |
| 19:50 Central Park RJenningsbet Sprint Trophy | OR 277m | 6 Swithins Woolie 62p 25% > 3 Crossbar 60p 23% > 1 Hands Of Stone 55p 18% | 6 Swithins Woolie 10/11 > 5 Cronody Zuma 9/2 > 3 Crossbar 3/1 | ✅ | ✅ |
| 19:50 Cork R1 | A2 480m | 5 Ballymoon Rose 59p 22% > 2 Quivers Ringo 56p 19% > 6 Ballycowen Leah 52p 16% | 4 Pitch Cindy 4/1 > 1 Kilgarran Ram 5/2 > 5 Ballymoon Rose 5/1 | ❌ | ❌ |
| 19:50 Dundalk R1 | S2 366m | 5 China Bluey 61p 30% > 3 Bonnie Bill 50p 18% > 2 Cullmac Roney 50p 16% | 3 Bonnie Bill - > 1 Hearsay - > 4 Kilcarn Scobie - | ❌ | ✅ |
| 19:50 Galway RChristmas Nights @ Galway On2/on3 350 Semi-Final | ON2 320m | 3 Millbank Nala 61p 30% > 2 Ruffian Emma 58p 22% > 4 Astro Missile 56p 19% | 3 Millbank Nala 5/2 > 2 Ruffian Emma 3/1 > 1 Brickhill Paidi 4/5 | ✅ | ✅ |
| 19:50 Mullingar R1 | A7 480m | 5 Arty Mary 62p 29% > 6 Road West 61p 25% > 2 Autumn Prince 54p 19% | 1 Wicked Zoey 4/5 > 6 Road West 3/1 > 3 Killeshil Birch 5/4 | ❌ | ❌ |
| 19:50 Waterford R2 | A5 480m | 6 Bog Cush Billy 63p 35% > 5 Bogger Tess 50p 17% > 1 Skahanrane Paddy 50p 15% | 5 Bogger Tess 1/2 > 6 Bog Cush Billy 5/2 > 1 Skahanrane Paddy 4/1 | ❌ | ✅ |
| 19:51 Star Pelaw RStar Sports 435m Maiden Trophy Div B | OR 435m | 3 Rios July 62p 40% > 4 Greenmount Macho 55p 24% > 1 Fourpenny Glider 52p 18% | 3 Rios July 10/11 > 4 Greenmount Macho 5/2 > 6 Westfield Rosie 9/2 | ✅ | ✅ |
| 19:54 Monmore RHappy Christmas From Gloucester North Posties | OR 630m | 2 Aero Cor Blimey 35p 67% > 5 Frederico 26p 33% > 1 Novak Dogovic 0p 0% | 1 Novak Dogovic 9/2 > 4 Ballymac Axel 5/1 > 6 Jazzy Dancer 10/11 | ❌ | ✅ |
| 19:55 Limerick R2 | A8 480m | 2 Roman Flyer 54p 22% > 5 Nuke Signet 50p 17% > 4 Lingrawn Julie 49p 16% | 6 Money Spider 3/1 > 1 Mellon Tiger 2/1 > 2 Roman Flyer 5/4 | ❌ | ❌ |
| 19:58 Doncaster RDoncaster 450 Maiden | OR 450m | 6 Droopys Bluberry 66p 46% > 5 Cracking Cody 48p 14% > 1 Maglass Rambler 47p 14% | 6 Droopys Bluberry 1/5 > 4 Caseys Hoffa 16/1 > 5 Cracking Cody 9/2 | ✅ | ✅ |
| 19:58 Dunstall Park R6 | D3 270m | 5 Bower Bliss 62p 35% > 2 Longrange Comet 57p 28% > 6 Moulton Gracie 47p 18% | 5 Bower Bliss 7/4 > 4 Raha Bua 9/4 > 6 Moulton Gracie 9/2 | ✅ | ✅ |
| 19:59 Yarmouth R4 | A5 462m | 4 Bright Layla 66p 41% > 5 Cryptography 53p 16% > 6 Aero Swordsmith 52p 14% | 3 Curraleigh Rose 13/2 > 5 Cryptography 5/2 > 1 Glory Diamond 11/2 | ❌ | ❌ |
| 20:00 Shelbourne Park R2 | A1 480m | 4 Itsnotanoption 61p 30% > 1 Highview Rob 55p 23% > 3 Old Cairo 55p 19% | 1 Highview Rob 4/7 > 2 Burgess Banker 10/1 > 4 Itsnotanoption 10/1 | ❌ | ✅ |
| 20:00 Thurles R3 | A3 480m | 1 Ballysloe Max 59p 26% > 6 Excess Cash 58p 24% > 4 Two Shores 52p 16% | 6 Excess Cash - > 4 Two Shores - > 1 Ballysloe Max - | ❌ | ✅ |
| 20:01 Tralee RKingdom Stadium Novice Stakes Round 2 Heat 2 | ON3 480m | 6 Alison Queen 60p 32% > 5 Starson Lady 60p 31% > 1 Cantankerous 46p 11% | 6 Alison Queen 1/2 > 5 Starson Lady 5/4 > 2 Kingdom Pear 5/2 | ✅ | ✅ |
| 20:02 Romford R5 | A3 400m | 1 Paradise Clover 63p 47% > 4 Jacquesinthebox 56p 29% > 3 Droopys Nanette 44p 14% | 4 Jacquesinthebox 8/11 > 3 Droopys Nanette 10/3 > 2 My Agne 5/1 | ❌ | ✅ |
| 20:04 Lifford R2 | S6 297m | 2 Goodbye Blue Sky 53p 25% > 4 Really Well 51p 21% > 3 My Favourite Bro 48p 21% | 2 Goodbye Blue Sky 2/1 > 6 Braveheart Star 4/5 > 3 My Favourite Bro 6/1 | ✅ | ✅ |
| 20:04 Sheffield R3 | A8 500m | 1 Catunda Esme 55p 47% > 2 Catunda Con 51p 32% > 4 Crystal Callie 44p 21% | 6 Colrose Flyer 5/1 > 4 Crystal Callie 7/4 > 2 Catunda Con 5/4 | ❌ | ❌ |
| 20:05 Dundalk R2 | A3 480m | 4 Ravenswood Boss 63p 31% > 6 Aunt Venus 59p 29% > 2 Smurfing Legacy 51p 15% | 4 Ravenswood Boss - > 3 Horseleap Lilly - > 2 Smurfing Legacy - | ✅ | ✅ |
| 20:05 Waterford R3 | A3 526m | 1 Eyup Sam 44p 21% > 2 Brand New Gal 42p 20% > 5 Gymstar Jimball 40p 20% | 5 Gymstar Jimball - > 1 Eyup Sam - > 3 Almighty Laura - | ❌ | ✅ |
| 20:06 Hove RCoral Olympic - First Semi-Final | OR1 515m | 1 Forgottotellya 60p 27% > 2 Droopys Plunge 57p 24% > 4 Gav Nificent 51p 18% | 2 Droopys Plunge 10/11 > 1 Forgottotellya 15/8 > 4 Gav Nificent 10/3 | ❌ | ✅ |
| 20:09 Cork R1 | A3 526m | 2 Senahel Katie 59p 26% > 6 Skeough Maid 54p 21% > 3 Butterbridge Jaz 50p 16% | 2 Senahel Katie 4/5 > 3 Butterbridge Jaz 3/1 > 6 Skeough Maid 5/1 | ✅ | ✅ |
| 20:09 Mullingar RDecember Unraced On2/on3 525 Round 1 Heat 1 | ON2 480m | 5 Knockmant Luna 49p 27% > 6 Wee Ava 46p 22% > 2 Cappaneale Nack 40p 15% | 6 Wee Ava 2/1 > 5 Knockmant Luna 3/1 > 2 Cappaneale Nack 6/4 | ❌ | ✅ |
| 20:09 Star Pelaw RStar Sports Sprint Trophy | OR 245m | 4 Clonlost Dexter 62p 36% > 2 Fruity Flyer 56p 26% > 1 Revilo Lisa 50p 20% | 4 Clonlost Dexter 1/4 > 5 Mitches Marra 12/1 > 2 Fruity Flyer 11/2 | ✅ | ✅ |
| 20:10 Central Park RLatters Metal Stakes | OR 491m | 6 Butterbridge Seb 57p 26% > 1 Mount Juliet 57p 25% > 3 Barnfield Tonic 53p 25% | 2 Isabellas Bullet 13/8 > 6 Butterbridge Seb 3/1 > 1 Mount Juliet 13/8 | ❌ | ❌ |
| 20:10 Galway RChristmas Nights @ Galway On2/on3 350 Semi-Final | ON2 320m | 4 Starson Belle 66p 36% > 5 Summerfield Gem 62p 30% > 3 Astro Ace 53p 16% | 5 Summerfield Gem 4/5 > 1 Rattling Gerry 5/2 > 2 Paradise Dani 7/2 | ❌ | ✅ |
| 20:11 Limerick R3 | A3 480m | 5 Dunarus Jack 63p 33% > 4 Private Star 54p 19% > 2 Rockmount Kismet 53p 15% | 6 Tyrap Duke 9/4 > 3 Groovy Gerry 6/4 > 5 Dunarus Jack Evs | ❌ | ❌ |
| 20:14 Monmore RCheck Them Bets- Happy 50th Ricky Knight | OR 480m | 5 Dapper Grace 68p 49% > 1 Early Tiger 55p 19% > 2 Ballymac Mitch 51p 18% | 2 Ballymac Mitch 15/8 > 5 Dapper Grace 5/4 > 1 Early Tiger 11/8 | ❌ | ✅ |
| 20:15 Thurles R4 | A4 480m | 2 Carneys Firmino 65p 36% > 4 Supersonic Tess 53p 16% > 6 Grimbot Laya 52p 15% | 6 Grimbot Laya - > 4 Supersonic Tess - > 5 Bull Run Buggy - | ❌ | ✅ |
| 20:16 Doncaster RDoncaster 450 Standard - Div | OR 450m | 5 Butterbride Fiz 55p 31% > 2 Fourpenny Gift 53p 23% > 1 Caseys Jake 49p 19% | 3 Ballintee Roxy 6/5 > 4 Coonough Scobie 8/1 > 5 Butterbride Fiz 9/4 | ❌ | ❌ |
| 20:16 Tralee RKingdom Stadium Novice Stakes Round 2 Heat 3 | ON3 480m | 1 Balliston Star 65p 36% > 6 Cashen Susie 57p 20% > 5 Slippy Dave 54p 18% | 4 Rafas Ruby 6/4 > 2 Bellamac Lady 5/2 > 1 Balliston Star Evs | ❌ | ❌ |
| 20:17 Yarmouth R5 | A2 462m | 1 Swift Jericho 55p 27% > 3 Golden Hare 55p 25% > 4 Move Over Smokie 54p 23% | 2 Too Wright 5/2 > 4 Move Over Smokie 13/8 > 1 Swift Jericho 4/1 | ❌ | ❌ |
| 20:18 Dunstall Park R7 | D2 270m | 1 Transfusion 61p 32% > 5 Noels Wizard 56p 23% > 4 Swift Vein 54p 16% | 5 Noels Wizard 9/2 > 4 Swift Vein 5/2 > 6 Skinnylittlemiss 10/1 | ❌ | ✅ |
| 20:18 Shelbourne Park RBernard Barry Xmas Oaks Starts Next Week AA0 Bitch 525 | OR 480m | 4 Town Kitten 64p 35% > 2 Comeon Me Girl 57p 21% > 6 Drumdoit Audrey 49p 12% | 1 Riverside Ariel 6/4 > 4 Town Kitten 4/1 > 3 Ashleen Sublime 5/1 | ❌ | ❌ |
| 20:20 Dundalk R3 | A2 480m | 2 Kilcarn Chloe 57p 25% > 5 Makedatup 54p 21% > 4 Duggies Angel 53p 20% | 6 Fercullen Hope - > 2 Kilcarn Chloe - > 5 Makedatup - | ❌ | ❌ |
| 20:21 Lifford R3 | A6 480m | 6 High Risk Pilot 57p 28% > 1 Equity Cross 54p 23% > 5 Strike It Dolly 52p 21% | 2 Infinitys Got It 2/1 > 6 High Risk Pilot 6/4 > 1 Equity Cross 4/1 | ❌ | ❌ |
| 20:21 Sheffield R4 | D4 280m | 5 Nans Miguel 54p 33% > 1 Epic Estimate 52p 27% > 3 Terrys Tommy 46p 24% | 5 Nans Miguel 7/2 > 1 Epic Estimate 5/4 > 2 Battstreet Rebel 5/4 | ✅ | ✅ |
| 20:22 Romford R6 | S3 575m | 1 Lego 64p 47% > 3 Newinn Tinkerbel 49p 19% > 2 Old Fort Jiver 48p 14% | 5 Coloured Magic 11/1 > 6 Lavan Minstrelle 13/8 > 4 Snoopys Star 13/2 | ❌ | ❌ |
| 20:22 Waterford RPaula Bergin Memorial A2 Stake Round 1 Heat 1 | A2 480m | 5 Hooky Handicap 60p 32% > 1 Soldier In Milan 51p 15% > 2 Tinahue Skylark 48p 14% | 4 Comanche Hero 3/1 > 6 Toms John Deere 6/4 > 3 Slaneyside Alan 4/1 | ❌ | ❌ |
| 20:26 Hove RCoral Olympic - Second Semi-Final | OR1 515m | 4 Scooby Mustang 67p 42% > 6 Behemoth 53p 18% > 2 Droopys Graph 53p 14% | 4 Scooby Mustang 11/8 > 2 Droopys Graph 10/3 > 5 Candolim Typhoon 20/1 | ✅ | ✅ |
| 20:26 Star Pelaw R10 | D4 245m | 1 Hi Tyson 59p 28% > 4 Lucy Jay 53p 20% > 6 Phantasma 50p 17% | 4 Lucy Jay 10/11 > 1 Hi Tyson 5/4 > 2 Ballyquin Ginny 25/1 | ❌ | ✅ |
| 20:27 Cork RChristmas Party Nights On2 Stake Final | ON2 480m | 2 Drive On Spy 63p 38% > 4 Malibu Sky 51p 16% > 6 Ballinahinch Jet 49p 14% | 2 Montana Rio 6/4 > 5 Oh My Island Evs > 4 Malibu Sky 3/1 | ✅ | ✅ |
| 20:27 Limerick R4 | A3 480m | 4 Tally Ho Storm 68p 45% > 1 Highview Elegant 57p 20% > 6 Class Spirit 47p 11% | 6 Class Spirit 3/1 > 4 Tally Ho Storm 2/1 > 2 Knockanoura Jet 3/1 | ❌ | ✅ |
| 20:28 Mullingar RDecember Unraced On2/on3 525 Round 1 Heat 2 | ON2 480m | 1 Bold 50p 29% > 2 Creevy Pal 45p 20% > 5 Liffeyside Sedge 43p 18% | 1 Bold 4/6 > 2 Creevy Pal 3/1 > 5 Liffeyside Sedge 3/1 | ✅ | ✅ |
| 20:30 Central Park RJenningsbet Standard Trophy Div 1 | OR 491m | 6 Amazing Chief 63p 38% > 3 Brunch Pal 60p 30% > 5 Watcha Gotcookin 52p 16% | 2 Ballymac Blanco 9/2 > 6 Amazing Chief 7/4 > 3 Brunch Pal Evs | ❌ | ❌ |
| 20:30 Galway RPaddy O'gorman Memorial A3/A4 525 Round 2 Heat 1 | A3 480m | 5 Paradise Honk 67p 44% > 2 Killaruss Jet 51p 15% > 3 No Nuggets 49p 15% | 5 Paradise Honk Evs > 1 Ozark Magic 4/1 > 3 No Nuggets 3/1 | ✅ | ✅ |
| 20:30 Thurles RDinny Mackey Memorial 2026 A3 Final | A3 480m | 5 Whirl 60p 28% > 4 Oriental Moon 59p 24% > 2 Coolroo Jet 55p 21% | 5 Whirl - > 4 Oriental Moon - > 1 Code Twister - | ✅ | ✅ |
| 20:31 Tralee RKingdom Stadium Novice Stakes Round 2 Heat 4 | ON3 480m | 5 Gentle Lexi 62p 30% > 1 Cashen Izzie 60p 26% > 6 Ardrahan Tom Boy 58p 20% | 5 Gentle Lexi 4/6 > 6 Ardrahan Tom Boy 6/4 > 3 Samba Enya 2/1 | ✅ | ✅ |
| 20:34 Monmore RLadbrokes 480 Maiden | OR 480m | 3 Slippy Bernard 57p 28% > 6 Whisky Hunter 51p 18% > 1 Parkview Rebel 49p 16% | 6 Whisky Hunter 11/8 > 3 Slippy Bernard 2/1 > 1 Parkview Rebel 10/1 | ❌ | ✅ |
| 20:35 Dundalk RTrack Supporters Club A4 525 Semi-Final | A4 480m | 4 Beretta Tanya 65p 38% > 6 Gagaman 56p 17% > 1 Tahina Deano 52p 14% | 2 Tempered Soul - > 6 Gagaman - > 1 Tahina Deano - | ❌ | ❌ |
| 20:36 Shelbourne Park RGo greyhound Racing A0 (nb) 525 Semi-Final | OR 480m | 1 King Urban 68p 39% > 5 Orderly Queue 62p 26% > 3 Danikas Wildcat 53p 13% | 5 Orderly Queue 4/1 > 2 Max Bandit 3/1 > 4 Snooze Button 6/1 | ❌ | ✅ |
| 20:37 Lifford R4 | A5 480m | 3 Aghaburren Emily 66p 34% > 2 Gael Again 66p 34% > 5 Knocknadoguesad 47p 10% | 3 Aghaburren Emily Evs > 2 Gael Again 3/1 > 6 Marinas Shadow 2/1 | ✅ | ✅ |
| 20:37 Yarmouth R6 | A1 462m | 5 Royal Hotshot 63p 36% > 2 Lottie Blue 55p 17% > 4 Rosshill Storm 51p 15% | 1 Wait For This 2/1 > 2 Lottie Blue 13/8 > 5 Royal Hotshot 5/1 | ❌ | ❌ |
| 20:38 Dunstall Park R8 | D3 270m | 2 Moulton Issy 55p 28% > 1 Final Opal 53p 26% > 5 Crokers Taylor 51p 20% | 3 Drahbeg Della 11/10 > 1 Final Opal 7/4 > 2 Moulton Issy 7/2 | ❌ | ❌ |
| 20:38 Sheffield R5 | A5 500m | 3 Cloondarone Ken 55p 28% > 4 Teasys Pet 53p 22% > 1 Millroad Dynamo 52p 20% | 4 Teasys Pet 2/1 > 5 Crystal Jet 4/1 > 2 Jess Blue 5/2 | ❌ | ✅ |
| 20:40 Waterford RPaula Bergin Memorial A2 Stake Round 1 Heat 2 | A2 480m | 3 Harlequin Arrow 53p 24% > 2 Slaneyside Tegan 51p 18% > 6 Crohane Ripple 48p 17% | 2 Slaneyside Tegan 4/1 > 1 Knockdrinna Cara 5/2 > 3 Harlequin Arrow 5/2 | ❌ | ✅ |
| 20:42 Romford R7 | A5 400m | 3 Jan Jan 58p 26% > 5 Droopys Chef 53p 21% > 6 Four Votes 52p 17% | 6 Four Votes 7/2 > 1 Dellser Clara 2/1 > 2 Hillslot Salah 11/2 | ❌ | ✅ |
| 20:43 Star Pelaw RStar Sports 435m Standard Trophy | OR 435m | 3 Jacktavern Remi 70p 58% > 4 Laylas Legend 47p 14% > 2 Popper Jon 47p 12% | 4 Laylas Legend 10/3 > 3 Jacktavern Remi 11/10 > 5 The Other Cruz 33/1 | ❌ | ✅ |
| 20:44 Limerick RCon Murphy Bookmakers A1 525 Semi-Final | A1 480m | 4 Ballymac Conrad 63p 33% > 6 Fourbellsup 62p 32% > 2 Boozed Foxy 40p 10% | 6 Fourbellsup 3/1 > 4 Ballymac Conrad 1/2 > 3 Memories Future 6/1 | ❌ | ✅ |
| 20:45 Cork R4 | A2 480m | 1 Corrough Sam 57p 23% > 3 Broken Best 56p 20% > 5 Millridge Patsy 54p 18% | 4 Cronody Nova 4/1 > 5 Millridge Patsy 5/2 > 3 Broken Best 3/1 | ❌ | ❌ |
| 20:45 Thurles R6 | A7 480m | 4 Millsy 66p 37% > 2 Oakvale Singer 63p 29% > 5 Lonesome Day 50p 14% | 5 Lonesome Day - > 4 Millsy - > 2 Oakvale Singer - | ❌ | ✅ |
| 20:46 Hove RCoral Olympic - Third Semi-Final | OR1 515m | 3 Scooby The Lady 68p 41% > 6 Smokestack Saxon 62p 25% > 4 Croydon Treaty 54p 13% | 6 Smokestack Saxon 10/3 > 1 Bubbly Kingdom 5/1 > 2 Carmac Cash 28/1 | ❌ | ✅ |
| 20:46 Tralee RR.C.E.T.S Traceability App Novice Stakes Round 1 Heat 1 | ON2 480m | 2 Millridge Ciri 45p 26% > 6 Ardrahan Tilly 42p 21% > 3 Kingdom Rex 39p 18% | 6 Ardrahan Tilly 6/4 > 2 Millridge Ciri 6/4 > 5 Hunca Munca Evs | ❌ | ✅ |
| 20:47 Mullingar RDecember Unraced On2/on3 525 Round 1 Heat 3 | ON2 480m | 2 Some Bassett 47p 32% > 4 Knockmant Layla 42p 23% > 5 Creevy Robin 39p 19% | 2 Some Bassett 4/6 > 3 Wych Elm 3/1 > 5 Creevy Robin 2/1 | ✅ | ✅ |
| 20:50 Central Park RArc Bitches Trophy | OR 491m | 4 Barnfield Story 57p 25% > 2 Shes A Gooner 57p 21% > 5 Ballydoyle Megan 54p 20% | 2 Shes A Gooner 9/4 > 1 Zenith Impact 2/1 > 3 Roxys Sunshine 6/1 | ❌ | ✅ |
| 20:50 Dundalk RTrack Supporters Club A4 525 Semi-Final | A4 480m | 6 Ravenswood Riot 63p 35% > 4 Liscarnan Rocket 52p 17% > 5 Tahina Bucko 49p 14% | 4 Liscarnan Rocket - > 6 Ravenswood Riot - > 2 Anochtagahocht - | ❌ | ✅ |
| 20:50 Galway RPaddy O'gorman Memorial A3/A4 525 Round 2 Heat 2 | A3 480m | 6 Crafty Superhero 65p 37% > 4 Company Man 61p 23% > 2 Pierview Big Rob 47p 14% | 6 Crafty Superhero 1/5 > 4 Company Man 4/1 > 2 Pierview Big Rob 7/1 | ✅ | ✅ |
| 20:52 Lifford R5 | S3 297m | 1 Dungannon Harry 61p 46% > 3 Derryreeno 49p 17% > 5 Bit Of Cheddar 43p 16% | 3 Derryreeno 6/4 > 1 Dungannon Harry 2/1 > 4 Online Today 10/1 | ❌ | ✅ |
| 20:54 Monmore RMonmore 1000 Winter Series 630 Final | OR3 630m | 5 Bluejig Outlaw 54p 20% > 1 Velvet Joe 52p 20% > 2 Zenith Jet 50p 18% | 1 Velvet Joe 2/1 > 2 Zenith Jet 9/2 > 3 Drombeg Flash 5/2 | ❌ | ✅ |
| 20:54 Shelbourne Park RGo greyhound Racing A0 (nb) 525 Semi-Final | OR 480m | 3 Company Sargent 59p 28% > 2 Dippy 56p 22% > 1 Ceekay Susie 53p 18% | 1 Ceekay Susie 5/4 > 5 Lie On Lilly 8/1 > 6 Fercullen Ryan 4/1 | ❌ | ✅ |
| 20:55 Sheffield R6 | D4 280m | 2 Speck Of Light 58p 26% > 1 Ronpauls Lass 51p 19% > 5 Crystal Winston 50p 16% | 2 Speck Of Light 7/4 > 1 Ronpauls Lass 3/1 > 4 Seans Chance 6/1 | ✅ | ✅ |
| 20:56 Yarmouth R7 | D4 277m | 5 Savana Tango 58p 28% > 1 Gudhandfreebie 51p 21% > 6 Savana Buzz 51p 21% | 5 Savana Tango 5/6 > 6 Savana Buzz 7/2 > 3 Ardagio 4/1 | ✅ | ✅ |
| 20:58 Dunstall Park R9 | A3 480m | 4 Undo 66p 47% > 1 Canya Yesican 48p 16% > 5 Bower Lioness 46p 13% | 5 Bower Lioness 11/4 > 1 Canya Yesican 13/2 > 6 Eyrehill Samson 5/1 | ❌ | ✅ |
| 20:58 Waterford RPaula Bergin Memorial A2 Stake Round 1 Heat 3 | A2 480m | 5 Swift Legend 62p 30% > 1 Cloneen Alainn 59p 28% > 2 Rosegarland Mist 51p 16% | 5 Swift Legend 3/1 > 2 Rosegarland Mist 6/4 > 1 Cloneen Alainn 3/1 | ✅ | ✅ |
| 21:00 Limerick RCon Murphy Bookmakers A1 525 Semi-Final | A1 480m | 2 Tyrap Malachi 59p 26% > 1 Boylesports Paul 57p 23% > 3 Lucky Darragh 49p 17% | 1 Boylesports Paul 1/2 > 2 Tyrap Malachi 5/1 > 3 Lucky Darragh 5/1 | ❌ | ✅ |
| 21:00 Thurles R7 | A5 480m | 5 Scamp 62p 35% > 4 Tourniquet 50p 18% > 1 Skirk Sapphire 49p 17% | 1 Skirk Sapphire - > 5 Scamp - > 4 Tourniquet - | ❌ | ✅ |
| 21:00 Tralee RR.C.E.T.S Traceability App Novice Stakes Round 1 Heat 2 | ON2 480m | 2 Nice Guy David 45p 24% > 1 Coolavanny Force 42p 19% > 4 Ardrahan Samba 42p 19% | 2 Nice Guy David 4/6 > 1 Coolavanny Force 6/4 > 3 Confident Gemma 5/2 | ✅ | ✅ |
| 21:01 Star Pelaw R12 | A5 435m | 2 Hello Me Man 55p 28% > 4 Catunda Leo 54p 25% > 5 Keefill Digger 51p 19% | 2 Hello Me Man 4/5 > 4 Catunda Leo 2/1 > 6 Rapid Rascal 5/1 | ✅ | ✅ |
| 21:02 Romford R8 | A11 400m | 6 Blue Shine 69p 48% > 4 Tip Top Diva 51p 14% > 5 Mollycoddle 50p 11% | 3 Minnies Sofia 9/2 > 4 Tip Top Diva Evs > 5 Mollycoddle 16/1 | ❌ | ❌ |
| 21:03 Cork RCurraheen Park Supporters Club A3 525 Stake Final | A3 480m | 2 Mumhan Ri 68p 42% > 5 Curragh Rankin 56p 17% > 4 Rock Angel 51p 15% | 2 Mumhan Ri 1/2 > 4 Rock Angel 4/1 > 3 Broken Magic 5/1 | ✅ | ✅ |
| 21:05 Dundalk R6 | A1 480m | 2 Monleek El Paso 59p 29% > 6 Drumnafern Orey 57p 23% > 3 Duty First 47p 16% | 1 Stefans Dash - > 3 Tollstone Flash - > 2 Monleek El Paso - | ❌ | ❌ |
| 21:06 Hove RCoral Christmas 500 Maiden Trophy - Heat 1 | OR3 500m | 3 Bubbly Charmer 58p 28% > 2 Blanca Bullet 57p 27% > 4 Montalto Mist 57p 26% | 1 Cuile Line Bucko 4/6 > 2 Blanca Bullet 9/4 > 3 Bubbly Charmer 4/1 | ❌ | ❌ |
| 21:07 Lifford RShay Rooney Memorial A2/A3 525 Round 2 Heat 1 | A2 480m | 5 Reenaderry Ellie 65p 41% > 4 Bobby Boucher 51p 16% > 6 Rossmore Nessa 51p 14% | 5 Reenaderry Ellie 5/4 > 3 Polish Faith 4/1 > 6 Rossmore Nessa 3/1 | ✅ | ✅ |
| 21:07 Mullingar RMullingar Track Supporters A1/A2 600 Final | A1 549m | 1 Drinane Pippa 59p 28% > 6 Picadero 59p 24% > 5 Kuma Bushra 58p 22% | 5 Kuma Bushra 4/1 > 2 Pretty Babe 4/1 > 1 Drinane Pippa 3/1 | ❌ | ✅ |
| 21:10 Central Park RJenningsbet Standard Trophy Div 2 | OR 491m | 1 Donishall Sam 64p 36% > 6 Alright Twinkle 54p 17% > 3 Ever So Cheerio 51p 15% | 1 Donishall Sam 4/7 > 2 Slaneyside Ross 8/1 > 5 Valleymountshane 4/1 | ✅ | ✅ |
| 21:10 Galway RPaddy O'gorman Memorial A3/A4 525 Round 2 Heat 3 | A3 480m | 6 Menlo Bishop 61p 29% > 5 Balure Diamond 58p 24% > 3 Drombeg Milo 56p 20% | 1 Yup Isaid 5/2 > 5 Balure Diamond 4/1 > 4 Pierview Rocko 5/2 | ❌ | ❌ |
| 21:12 Sheffield R7 | D5 280m | 4 Tribal Code 59p 28% > 2 Drumdoit Sarabi 59p 22% > 3 Rowington Rebel 58p 21% | 2 Drumdoit Sarabi 4/6 > 3 Rowington Rebel 7/4 > 4 Tribal Code 3/1 | ❌ | ✅ |
| 21:12 Shelbourne Park RUpcoming Sweepstakes A0 Bitch 525 | OR 480m | 1 Ballymac Jayah 55p 23% > 6 Rolo Eugenie 53p 22% > 2 Early Home 50p 19% | 4 Highview Slot 4/1 > 5 Oakwood Trent 3/1 > 1 Ballymac Jayah 2/1 | ❌ | ❌ |
| 21:14 Monmore RMonmore 1000 Winter Series 480 - Heat 1 | OR3 480m | 1 Headford Dane 64p 46% > 2 Vixons Hitman 48p 15% > 6 Rubys Rocket Boy 46p 14% | 1 Headford Dane 8/11 > 2 Vixons Hitman 10/3 > 3 Magical Hawk 11/2 | ✅ | ✅ |
| 21:14 Yarmouth R8 | A1 462m | 2 Montana Tiger 59p 26% > 3 My Name Siddy 58p 23% > 1 Outdoor Cracker 55p 18% | 2 Montana Tiger 9/4 > 1 Outdoor Cracker 10/3 > 5 Kilara Reaper 14/1 | ✅ | ✅ |
| 21:15 Thurles R8 | A2 480m | 1 Cabra Keiser 60p 28% > 3 Too Easy 60p 23% > 2 Cabra Katara 58p 21% | 6 Whizzing Johnny - > 1 Cabra Keiser - > 2 Cabra Katara - | ❌ | ❌ |
| 21:16 Tralee R7 | S3 297m | 3 Bantog Lass 59p 29% > 1 Glendhu Frankie 53p 19% > 6 Maglass Hunter 52p 18% | 1 Glendhu Frankie 2/1 > 3 Were Back Again 6/4 > 5 Coill Bhui Daisy 3/1 | ❌ | ✅ |
| 21:16 Waterford RTime Greyhound Nutrition A3 Guys & Dolls Stake Final | A3 480m | 1 Kooga Koko 57p 26% > 3 Rains Phia 55p 23% > 5 Rains Benny Boy 53p 20% | 4 Triangle Musashi 2/1 > 6 Almighty Pete 6/1 > 5 Rains Benny Boy 4/1 | ❌ | ❌ |
| 21:17 Limerick RLimerick & Clare Goba A0 525 Semi-Final | OR 480m | 2 Shinwell 57p 23% > 5 Magical Fiona 56p 22% > 1 Blastoff Music 53p 22% | 4 Newbridge Flare 9/2 > 2 Shinwell 2/1 > 1 Blastoff Music 2/1 | ❌ | ❌ |
| 21:18 Dunstall Park R10 | A5 480m | 3 Sister Grace 58p 31% > 2 Mercia Raven 57p 26% > 4 Wingates Woody 45p 17% | 2 Mercia Raven 7/2 > 1 Moulton Melanie 10/1 > 3 Sister Grace 9/4 | ❌ | ✅ |
| 21:18 Star Pelaw R13 | A4 435m | 3 Rapid Trapper 59p 31% > 2 Am The Gaffer 52p 23% > 5 Rapid Bea Beau 52p 19% | 3 Rapid Trapper 10/11 > 4 Untold Flare 7/1 > 1 Fruity Nugget 5/2 | ✅ | ✅ |
| 21:20 Cork R6 | A1 480m | 6 Millridge Ziva 57p 25% > 1 Bregogue Allie 56p 21% > 5 Blueway Vinnie 52p 21% | 5 Blueway Vinnie 5/1 > 6 Millridge Ziva 3/1 > 2 Clonavanny Blue 6/4 | ❌ | ✅ |
| 21:20 Dundalk R7 | A3 549m | 2 Derrytagh Pallas 52p 38% > 4 Blackberry Lass 41p 19% > 5 Coolemount Blaze 40p 13% | 5 Coolemount Blaze - > 2 Derrytagh Pallas - > 3 Smurfing Gamer - | ❌ | ✅ |
| 21:22 Lifford RShay Rooney Memorial A2/A3 525 Round 2 Heat 2 | A2 480m | 4 Ravenswood Cass 63p 37% > 6 Tralee Warrior 54p 18% > 5 Highview Flare 49p 13% | 5 Highview Flare 5/4 > 4 Ravenswood Cass 2/1 > 1 Cavies Jet 4/1 | ❌ | ✅ |
| 21:22 Romford R9 | A9 400m | 6 Seomra Oyster 63p 34% > 1 Whitehartwinter 58p 23% > 5 Flacos Flyer 52p 17% | 1 Whitehartwinter 5/1 > 3 Yahoo Jimmy 12/1 > 6 Seomra Oyster 5/1 | ❌ | ✅ |
| 21:25 Mullingar R6 | A2 480m | 4 Coolnahay 56p 22% > 2 Bawn Jet 54p 22% > 1 Another Jimjoe 54p 20% | 5 Home Oonagh 7/1 > 3 Killeshil Ranger 3/1 > 1 Another Jimjoe 4/5 | ❌ | ❌ |
| 21:26 Hove RCoral Christmas 500 Maiden Trophy - Heat 2 | OR3 500m | 4 Epic Evie 67p 49% > 3 Bowmers Skippy 54p 19% > 1 Croydon Pine 52p 19% | 4 Epic Evie 5/4 > 6 Droopys Harem 18/1 > 2 Dashing Millie 9/1 | ✅ | ✅ |
| 21:29 Sheffield R8 | A7 500m | 6 Swift Warmth 63p 34% > 1 Fire Lucy 58p 30% > 2 Coleridge Waves 51p 17% | 6 Swift Warmth 5/4 > 1 Fire Lucy 9/4 > 2 Coleridge Waves 4/1 | ✅ | ✅ |
| 21:30 Central Park RJenningsbet Standard Trophy Div 3 | OR 491m | 1 Westwood Bill 52p 47% > 2 Distant Rover 41p 25% > 5 Zari Aki 40p 21% | 2 Distant Rover 7/2 > 6 Laughil Dan 22/1 > 3 Don Cici 7/2 | ❌ | ✅ |
| 21:30 Galway R6 | S1 320m | 6 Crafty Freddo 55p 23% > 4 Nashville 55p 22% > 2 Kirk Michael 53p 20% | 4 Nashville 3/1 > 3 Play Mate 6/4 > 1 Ballyea Jet 3/1 | ❌ | ✅ |
| 21:30 Shelbourne Park RChristmas Parties AA0 Maiden 525 Semi-Final | OR 480m | 6 Swords Robin 68p 40% > 3 Priceless Robbie 55p 19% > 1 Cash Buyer 54p 18% | 6 Swords Robin Evs > 4 Goldmine Diamond 10/1 > 1 Cash Buyer 7/4 | ✅ | ✅ |
| 21:30 Thurles R9 | A1 480m | 3 Lisdaleen Mona 62p 35% > 5 Holiday Robin 56p 19% > 6 Gortkelly Love 48p 15% | 2 Ebonys Music - > 6 Gortkelly Love - > 5 Holiday Robin - | ❌ | ❌ |
| 21:31 Star Pelaw R14 | D2 245m | 3 Loughside Roisin 58p 33% > 4 Burgess Siun 55p 21% > 5 Shesasassylassy 54p 21% | 2 Brindle Diva Evs > 1 Cherry Darling 7/1 > 5 Shesasassylassy 5/2 | ❌ | ❌ |
| 21:31 Tralee RR.C.E.T.S Traceability App Novice Stakes Round 1 Heat 3 | ON2 480m | 2 Coolaheen Lady 48p 29% > 1 Hype Reaction 43p 20% > 4 Bobsleigh Net 39p 16% | 1 Hype Reaction 4/6 > 3 Benmore Lassie 5/2 > 6 Ardrahan Hotspot 2/1 | ❌ | ✅ |
| 21:32 Yarmouth R9 | D2 277m | 5 Avrils Daughter 64p 42% > 3 Morning Delight 57p 23% > 4 Drombeg Lyra 51p 18% | 5 Avrils Daughter 5/6 > 1 Two Slip Jigs 15/2 > 4 Drombeg Lyra 3/1 | ✅ | ✅ |
| 21:33 Limerick RLimerick & Clare Goba A0 525 Semi-Final | OR 480m | 6 Doonmore Dream 51p 22% > 3 Drombeg King 49p 20% > 5 Text Amiright 49p 18% | 6 Doonmore Dream 3/1 > 5 Text Amiright 6/4 > 2 Candys Widget 4/1 | ✅ | ✅ |
| 21:34 Monmore RMonmore 1000 Winter Series 480- Heat 2 | OR3 480m | 2 Moanteen Hatton 68p 45% > 1 Droopys Vicar 54p 18% > 3 Zenith Imminent 51p 16% | 1 Droopys Vicar 5/2 > 2 Moanteen Hatton 1/3 > 5 Speedy Teddy Mac 33/1 | ❌ | ✅ |
| 21:34 Waterford RPaula Bergin Memorial A2 Stake Round 1 Heat 4 | A2 480m | 2 Lucky Mover 64p 34% > 3 Marlhill Jenny 59p 22% > 5 Zippy Kolbe 56p 17% | 6 Darocketman 3/1 > 1 Up The Duffs 6/4 > 5 Zippy Kolbe 5/1 | ❌ | ❌ |
| 21:35 Dundalk RTrack Supporters Club Open 400 | OR 366m | 4 Clona Comet 65p 38% > 1 De Bull 57p 22% > 6 Dear Sir 48p 16% | 1 De Bull - > 3 Changethesubject - > 5 Hawkfield Derby - | ❌ | ✅ |
| 21:37 Cork RElite Contracting Design Open 575 Round 1 Heat 1 | OR 526m | 6 Bundle Of Fivers 59p 32% > 2 Highbury Days 57p 25% > 4 Skywalker Bruno 53p 19% | 5 Faypoint Mickey 9/2 > 2 Highbury Days Evs > 4 Skywalker Bruno 6/4 | ❌ | ❌ |
| 21:37 Lifford R8 | A3 480m | 3 Moyola Has It 59p 32% > 4 Baddabong 55p 29% > 2 Cloneden Shadow 44p 15% | 4 Baddabong 3/1 > 3 Moyola Has It 5/2 > 1 Mineola Killian 2/1 | ❌ | ✅ |
| 21:38 Dunstall Park R11 | D4 270m | 6 Colliers Flight 63p 34% > 3 Crokers Bank 57p 19% > 2 Moyar Ivy 50p 17% | 4 Swift Ida 9/4 > 6 Colliers Flight 11/4 > 3 Crokers Bank 2/1 | ❌ | ❌ |
| 21:42 Romford R10 | A12 400m | 4 Snoopys Ren 59p 32% > 2 Tuna No Crust 57p 26% > 3 Bedrock Elsa 49p 19% | 3 Bedrock Elsa 11/4 > 4 Snoopys Ren 9/4 > 5 Saleen Blaze 10/3 | ❌ | ✅ |
| 21:44 Mullingar R7 | A5 480m | 3 Caulry Buzz 63p 33% > 1 Revilo Niall 55p 19% > 2 Sligo Sky 52p 19% | 1 Revilo Niall 5/4 > 2 Sligo Sky 3/1 > 3 Caulry Buzz 4/6 | ❌ | ✅ |
| 21:46 Hove RCoral Christmas 500 Maiden Trophy - Heat 3 | OR3 500m | 3 Droopys Delux 64p 53% > 2 Kevinsfort Away 50p 20% > 1 Droopys Sense 43p 14% | 3 Droopys Delux 13/8 > 1 Droopys Sense 2/1 > 4 Work Her Head 18/1 | ✅ | ✅ |
| 21:46 Sheffield R9 | A5 500m | 2 Autumn Dancer 56p 29% > 6 Golden Lion 56p 23% > 3 Cavies Orla 54p 22% | 6 Golden Lion 4/5 > 2 Autumn Dancer 4/1 > 4 Finnery Wendy 3/1 | ❌ | ✅ |
| 21:46 Tralee R9 | A5 480m | 3 Killahan Charlie 65p 32% > 6 Doggyinthewindow 60p 25% > 2 Knocknaboul Sky 51p 15% | 5 Coolemore Gabby 4/6 > 1 Glendhu Lola 2/1 > 6 Doggyinthewindow 2/1 | ❌ | ❌ |
| 21:48 Shelbourne Park RChristmas Parties AA0 Maiden 525 Semi-Final | OR 480m | 5 Bushpark Lennie 56p 25% > 6 Droopys Quickpic 52p 18% > 4 Ballymac Whistle 48p 16% | 5 Bushpark Lennie Evs > 6 Droopys Quickpic 3/1 > 4 Ballymac Whistle 6/1 | ✅ | ✅ |
| 21:48 Yarmouth R10 | A7 462m | 3 Lansycomerlin 57p 28% > 4 Angel Delight 56p 27% > 5 Harlequin Essex 51p 18% | 6 American Aray 7/2 > 4 Angel Delight 9/1 > 1 Seeyouatlake 5/1 | ❌ | ❌ |
| 21:50 Dundalk R9 | A2 480m | 3 Frisky Ruby 60p 26% > 6 Drumnafern Balor 58p 22% > 2 Grove Bella 51p 18% | 6 Drumnafern Balor - > 2 Grove Bella - > 4 Da Puca - | ❌ | ✅ |
| 21:50 Galway RStephen Molloy Memorial A1/A2 525 Semi-Final | A1 480m | 4 Lodge Kiwi 63p 38% > 5 Hollywell Rhino 54p 18% > 1 Portumna Amber 47p 13% | 5 Hollywell Rhino 7/2 > 4 Lodge Kiwi 2/1 > 2 Laois Lightning 5/2 | ❌ | ✅ |
| 21:50 Limerick R9 | A2 480m | 4 Coolemount Shine 66p 35% > 2 Kevinsfort Hardy 59p 22% > 1 Tyrap Noel 57p 21% | 2 Kevinsfort Hardy 9/4 > 1 Tyrap Noel 6/4 > 5 Alleen Grove 4/1 | ❌ | ✅ |
| 21:50 Monmore RLadbrokes 480 Bitches | OR 480m | 1 Venetian Jojo 61p 33% > 5 Annadown Wendy 52p 18% > 3 Ballymac Dixie 51p 17% | 1 Venetian Jojo 11/8 > 5 Annadown Wendy 9/2 > 4 Magical Faye 2/1 | ✅ | ✅ |
| 21:52 Lifford RShay Rooney Memorial A2/A3 525 Round 2 Heat 3 | A2 480m | 3 On The Wire 64p 37% > 4 Fridays Taylor 52p 17% > 2 Drumlough Flyer 48p 13% | 4 Fridays Taylor 4/1 > 3 On The Wire 2/1 > 5 Glengar Blitz 2/1 | ❌ | ✅ |
| 21:52 Waterford RPaula Bergin Memorial A2 Stake Round 1 Heat 5 | A2 480m | 4 Lulubelle 68p 44% > 6 Blackstone Jade 58p 22% > 3 Gymstar Supremo 48p 12% | 4 Lulubelle 4/6 > 3 Gymstar Supremo 3/1 > 1 Zanoosh 3/1 | ✅ | ✅ |
| 21:54 Dunstall Park R12 | A6 480m | 3 Elemjay Lass 61p 27% > 5 Hello Mate 55p 22% > 1 Al Be Chloe 53p 19% | 2 Unknown Harry 11/10 > 6 Moyar Gossip 18/1 > 1 Al Be Chloe 13/2 | ❌ | ❌ |
| 21:55 Cork RElite Contracting Design Open 575 Round 1 Heat 2 | OR 526m | 2 Riverside Rex 60p 31% > 4 Danish Doug 53p 23% > 1 Blastoff Heffo 52p 18% | 4 Danish Doug 4/1 > 2 Riverside Rex 4/5 > 1 Blastoff Heffo 2/1 | ❌ | ✅ |
| 22:01 Tralee R10 | A1 480m | 5 Lissycasey Liam 55p 25% > 6 Garrison Bridge 52p 19% > 4 Millridge Mal 52p 18% | 3 Kilmoyley Sonny 2/1 > 5 Lissycasey Liam 5/2 > 4 Millridge Mal 6/4 | ❌ | ❌ |
| 22:02 Romford R11 | A3 400m | 4 Hollywood Bullet 59p 34% > 5 Highway Bullet 57p 29% > 3 Endova Swift 54p 23% | 5 Highway Bullet Evs > 1 Stouke Henry 17/2 > 3 Endova Swift 5/2 | ❌ | ✅ |
| 22:03 Mullingar R8 | A4 480m | 4 Bandit Ella 64p 34% > 1 Koolio Cormac 58p 24% > 6 Star Tom 56p 17% | 4 Bandit Ella 5/1 > 5 Glenmina 5/2 > 3 Ratava 5/4 | ✅ | ✅ |
| 22:03 Sheffield R10 | D3 280m | 3 Finnery Cecil 59p 42% > 5 March On Kit 49p 19% > 4 Feora Sara 48p 19% | 3 Finnery Cecil 7/4 > 4 Feora Sara 4/1 > 1 Autumn Anne 5/2 | ✅ | ✅ |
| 22:05 Dundalk RGood Night & Safe Home To You A0 525 | OR 480m | 1 Ravenswood Dalas 57p 25% > 4 Gallant Captain 54p 20% > 2 Brayview Sophie 48p 18% | 1 Ravenswood Dalas - > 4 Gallant Captain - > 6 Grondo Harry - | ✅ | ✅ |
| 22:06 Limerick R10 | A2 480m | 2 Tyrap Bubbles 63p 35% > 5 Right Lively 54p 17% > 1 Whizzing Sally 46p 14% | 4 Private Lola 3/1 > 5 Right Lively 3/1 > 1 Whizzing Sally 3/1 | ❌ | ❌ |
| 22:06 Shelbourne Park RSafe Journey Home AA0 Bitch 525 | OR 480m | 2 Berry On Faya 63p 41% > 6 Gealltanas Grace 52p 19% > 1 Lennies Ash 49p 13% | 2 Berry On Faya 7/2 > 5 Orlas Melody 4/1 > 6 Gealltanas Grace 6/1 | ✅ | ✅ |
| 22:09 Lifford RShay Rooney Memorial A2/A3 525 Round 2 Heat 4 | A2 480m | 1 Bronx Express 63p 31% > 5 Forest Freya 62p 28% > 6 Hey Connie 47p 14% | 4 Double Drop 4/1 > 3 Flashing Chief 4/1 > 1 Bronx Express 2/1 | ❌ | ❌ |
| 22:10 Cork RElite Contracting Design Open 575 Round 1 Heat 3 | OR 526m | 2 Timmys Bucks 46p 25% > 4 Faypoint Nemo 45p 25% > 3 Ballyhooly Bruno 42p 18% | 4 Faypoint Nemo 2/1 > 1 Millridge Cindy 3/1 > 5 Barnfield Jigger 10/1 | ❌ | ✅ |
| 22:10 Galway RStephen Molloy Memorial A1/A2 525 Semi-Final | A1 480m | 5 Breaghmore Joeys 66p 32% > 6 Lissatouk Robbie 64p 28% > 1 Skirk Bud 55p 19% | 1 Skirk Bud 3/1 > 5 Breaghmore Joeys 5/2 > 6 Lissatouk Robbie 5/4 | ❌ | ✅ |
| 22:10 Waterford RTime Greyhound 18 525 | OR 480m | 5 Hotshot Toby 52p 25% > 1 Daring Diamond 52p 23% > 4 Gaston 52p 19% | 6 Mystical Ranger 4/1 > 5 Hotshot Toby 4/1 > 4 Gaston 6/4 | ❌ | ❌ |
| 22:16 Tralee R11 | A7 480m | 1 Myahs Rocket 70p 46% > 2 Sundew Shane 55p 16% > 5 Silver Bouquet 52p 14% | 2 Sundew Shane 6/4 > 3 Oak Janet 3/1 > 6 Steeple Rd Poppy 2/1 | ❌ | ✅ |
| 22:20 Romford R12 | S4 575m | 6 Droopys Peru 69p 50% > 4 You Kidding Me 57p 20% > 5 Tommys Amber 47p 15% | 5 Tommys Amber 4/1 > 4 You Kidding Me 15/8 > 3 Swabys Romily 17/2 | ❌ | ✅ |
| 22:22 Lifford R11 | A4 480m | 1 Boltoflightning 59p 32% > 2 Kimcat 49p 17% > 5 Mineola Man From 48p 17% | 1 Boltoflightning 2/1 > 5 Mineola Man From 4/1 > 6 Longvale Axel 6/4 | ✅ | ✅ |
| 22:35 Lifford RGoodnight & Safe Home Ss0 325 | OR 297m | 1 Anothercupoftea 61p 32% > 6 Velvet Samba 60p 30% > 2 Onward Upward 51p 15% | 1 Anothercupoftea 5/4 > 6 Velvet Samba 6/4 > 3 Hereforthecrack 6/1 | ✅ | ✅ |
| 10:11 Valley R1 | A6 460m | 6 Affleck Airborne 57p 24% > 1 Spice Bag 56p 20% > 4 Arrigle Buster 53p 20% | 4 Arrigle Buster 5/2 > 3 Slid John 6/1 > 6 Affleck Airborne 11/4 | ❌ | ✅ |
| 10:26 Valley R2 | D3 260m | 4 Da Bold Paris 61p 22% > 1 Wings Of War 60p 22% > 2 Shunters Peace 58p 21% | 4 Da Bold Paris 4/6 > 1 Wings Of War 15/8 > 2 Shunters Peace 8/1 | ✅ | ✅ |
| 10:32 Doncaster R1 | B2 450m | 1 Cockneys Gals 60p 35% > 4 Real Gone Kid 51p 18% > 2 Have You Heard 49p 16% | 1 Cockneys Gals 6/4 > 4 Real Gone Kid 10/3 > 2 Have You Heard 11/4 | ✅ | ✅ |
| 10:41 Valley R3 | A5 460m | 3 Trionas Tangle 60p 29% > 6 Hawkfield Jazz 58p 28% > 4 Gizmo Cashout 51p 21% | 4 Gizmo Cashout 8/15 > 3 Trionas Tangle 5/2 > 6 Hawkfield Jazz 3/1 | ❌ | ✅ |
| 10:48 Doncaster R2 | B2 450m | 5 Redbrick Beckham 61p 34% > 1 Duggies Flyboy 49p 20% > 4 Rebel Vienna 47p 17% | 5 Redbrick Beckham 11/8 > 4 Rebel Vienna 15/8 > 1 Duggies Flyboy 7/1 | ✅ | ✅ |
| 10:57 Valley RValley Stayers Open | OR 645m | 5 Droopys Fearless 69p 51% > 2 Baggios Wildcat 51p 16% > 6 Ashway Joe 45p 13% | 2 Baggios Wildcat 5/6 > 1 Grovenor Anna 7/1 > 3 Baggios Raha 25/1 | ❌ | ✅ |
| 11:01 Yarmouth R1 | A2 462m | 5 Brendas Bluebell 60p 31% > 4 Backing It Up 60p 28% > 2 Chelms Charmer 56p 23% | 2 Chelms Charmer 6/4 > 4 Backing It Up 11/8 > 5 Brendas Bluebell 9/4 | ❌ | ✅ |
| 11:04 Doncaster R3 | D4 275m | 1 Razldazl Ella 59p 24% > 6 Jazza Belle 54p 24% > 2 Grouchos Eubank 46p 18% | 2 Grouchos Eubank 2/1 > 1 Razldazl Ella 6/4 > 6 Jazza Belle 9/4 | ❌ | ✅ |
| 11:09 Sunderland R1 | A9 450m | 6 Lazy Loo 59p 21% > 1 Zesty Blueberry 58p 21% > 4 Barnfield Muffin 56p 21% | 1 Zesty Blueberry 5/2 > 5 Creevagh Boom 5/2 > 6 Lazy Loo 5/2 | ❌ | ✅ |
| 11:13 Valley RValley Standard Maiden | OR 460m | 3 Heres Tommy 55p 20% > 4 Beaming Kim 48p 19% > 1 Rory Bellows 47p 18% | 1 Rory Bellows 4/1 > 3 Heres Tommy 11/10 > 4 Beaming Kim 7/1 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A7 462m | 6 Sansonnet 61p 28% > 1 Murrow Toaster 54p 23% > 5 Isla Bonita 53p 21% | 2 Cherry Pie 10/11 > 6 Sansonnet 10/3 > 4 Perpendicular 7/1 | ❌ | ❌ |
| 11:21 Doncaster R4 | D3 275m | 3 Cockneys Zeus 60p 28% > 5 Miss Mini Lulu 54p 21% > 1 Grouchos Gail 48p 17% | 6 Killieford Zoe 6/1 > 4 Hollyhill Blake 11/10 > 5 Miss Mini Lulu 9/2 | ❌ | ❌ |
| 11:27 Sunderland R2 | A6 450m | 5 Watermill Aurora 63p 30% > 1 Regent Curious 53p 22% > 3 Charlies Maddie 49p 18% | 6 Kilara Viva 13/8 > 2 Fireball Simon 9/2 > 4 Vegas Good Night 2/1 | ❌ | ❌ |
| 11:29 Valley RValley Maidens Stayers | OR 645m | 3 Ashway Dolly 59p 65% > 5 Constitution 40p 35% > 2 Hawkfield Elvis 0p 0% | 4 Badminton Mahler 7/4 > 3 Ashway Dolly 7/4 > 2 Hawkfield Elvis 12/1 | ❌ | ❌ |
| 11:34 Yarmouth R3 | A7 462m | 3 Swift Airy 62p 27% > 5 Digby Girl 58p 24% > 4 Rosie Be Quick 45p 18% | 5 Digby Girl 4/6 > 1 Murrow Khatani 6/4 > 6 Somersham Sox 18/1 | ❌ | ✅ |
| 11:38 Doncaster R5 | D2 275m | 2 Donishall Emily 60p 28% > 4 Send For You 55p 23% > 3 Hawthorn Speed 54p 21% | 3 Hawthorn Speed 3/1 > 2 Donishall Emily 4/1 > 1 Duggies Dance 7/1 | ❌ | ✅ |
| 11:43 Sunderland R3 | A2 450m | 1 Strike It Ali 62p 29% > 2 Leos Loki 56p 23% > 4 Abbys Hope 44p 17% | 3 Antigua Iceman 11/2 > 2 Leos Loki 10/3 > 1 Strike It Ali 4/7 | ❌ | ❌ |
| 11:45 Valley RValley Sprint Open B | OR 260m | 4 First Sight 72p 32% > 6 Tri Bella 58p 20% > 5 Mynydd Frank 44p 15% | 2 Cathals Rock 25/1 > 1 Baggios Bliss 10/3 > 3 Burkos Buster 7/1 | ❌ | ❌ |
| 11:52 Yarmouth R4 | A4 462m | 4 Tigermilk 60p 21% > 6 Ballycowen Alfie 57p 20% > 5 Scam Dem Mick 55p 19% | 6 Ballycowen Alfie 9/2 > 5 Scam Dem Mick Evs > 3 Thymelea Swift 9/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | D3 275m | 3 Grouchos Holly 60p 27% > 6 Easy Who 52p 22% > 5 Skirk Mia 51p 21% | 1 Manx Saskia 11/4 > 5 Skirk Mia 7/1 > 2 Get Away Sadie 8/1 | ❌ | ❌ |
| 12:01 Sunderland R4 | HP 450m | 3 Lillys Red Hope 54p 36% > 4 Polerone Kop 50p 34% > 6 Droopys Marie 46p 30% | 2 As Mo Bhealach 5/2 > 1 Dirty Cash 4/6 > 3 Lillys Red Hope 9/2 | ❌ | ❌ |
| 12:04 Valley R8 | A5 460m | 5 Crokers Cian 62p 23% > 6 Honeygar Prince 54p 18% > 1 Ashway Granite 52p 17% | 2 Odds And Nods 8/1 > 3 Ashway Danny 4/7 > 1 Ashway Granite 8/1 | ❌ | ❌ |
| 12:09 Yarmouth R5 | A4 462m | 5 Headford Rose 53p 22% > 4 Slight Delay 53p 22% > 2 My Kneecap 52p 21% | 1 Naphill 11/2 > 4 Slight Delay 2/5 > 5 Headford Rose 5/1 | ❌ | ❌ |
| 12:12 Doncaster R7 | A1 483m | 4 Killduff Sasha 60p 25% > 5 Gotacrushonyou 57p 24% > 1 Fast And Fierce 56p 23% | 4 Killduff Sasha 6/4 > 5 Gotacrushonyou 6/5 > 1 Fast And Fierce 11/2 | ✅ | ✅ |
| 12:18 Sunderland R5 | A6 450m | 5 Croaghill Mandy 58p 22% > 3 Frankies Wildcat 54p 19% > 4 Easy Act 53p 18% | 2 Kildonogue Derek 3/1 > 4 Easy Act 10/1 > 6 Homework Diary 9/2 | ❌ | ❌ |
| 12:21 Valley RValley Sprint Open A | OR 260m | 6 Hawkfield Dash 59p 26% > 1 Random Vicky 53p 21% > 2 Crokers Sun 49p 21% | 5 Swift Kimberely 11/10 > 1 Random Vicky 11/4 > 6 Hawkfield Dash 5/4 | ❌ | ❌ |
| 12:26 Yarmouth R6 | A5 462m | 3 Good Pearl 60p 23% > 6 Ardera Abigail 55p 19% > 5 Crypto Wallet 53p 17% | 4 Fastnet Ranger 15/8 > 5 Crypto Wallet 8/1 > 3 Good Pearl 2/1 | ❌ | ❌ |
| 12:29 Doncaster R8 | B2 450m | 6 Redbrick Daisy 68p 35% > 2 Tommys Flavour 53p 21% > 4 Daleroad Dasher 48p 17% | 6 Redbrick Daisy 11/8 > 1 Ruffian Floss 7/1 > 3 Farney Sums 7/1 | ✅ | ✅ |
| 12:34 Sunderland R6 | A1 450m | 2 Strike It Odette 54p 23% > 3 Please Nancy 52p 22% > 6 Vale Bucko 51p 20% | 3 Please Nancy 7/2 > 4 Knockduff Auz 4/1 > 2 Strike It Odette 2/1 | ❌ | ✅ |
| 12:38 Valley RValley Monkey Standard Heat 1 | OR 460m | 5 Face The Storm 76p 34% > 6 Vanessas Tiger 60p 21% > 2 Ohtherejet 47p 13% | 5 Face The Storm 1/5 > 3 Determined Orla 10/1 > 4 Epic Evelyn 7/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A2 462m | 3 Roro Coco 60p 28% > 5 Easy Liberty 50p 19% > 4 Romantic Storm 49p 19% | 4 Romantic Storm 3/1 > 5 Easy Liberty 4/1 > 3 Roro Coco 8/11 | ❌ | ✅ |
| 12:46 Doncaster R9 | B3 450m | 4 Delightful Molly 61p 26% > 2 Gethoffame 55p 24% > 3 Zari Sam 51p 20% | 5 Droopys Podium 6/4 > 1 Good Berry 5/1 > 2 Gethoffame 11/4 | ❌ | ❌ |
| 12:51 Sunderland R7 | A4 450m | 1 Skeard Betty 56p 19% > 2 Glideaway Ellie 54p 18% > 6 Speedy Rita 53p 18% | 1 Skeard Betty 2/1 > 2 Glideaway Ellie 9/2 > 3 Liberty Jess 7/2 | ✅ | ✅ |
| 12:54 Valley RValley Monkey Standard Heat 2 | OR 460m | 2 Droopys Edit 62p 28% > 6 Roanna Justin 51p 20% > 4 Fastlane George 48p 20% | 6 Roanna Justin 10/3 > 4 Fastlane George 5/2 > 2 Droopys Edit 13/8 | ❌ | ✅ |
| 12:59 Yarmouth R8 | A3 462m | 1 Somersham Wolf 60p 21% > 6 Queen Gracie 58p 21% > 2 Moneypoint Band 56p 19% | 3 Infortherun 9/4 > 5 Bookseller 22/1 > 6 Queen Gracie 3/1 | ❌ | ❌ |
| 13:03 Doncaster R10 | B3 450m | 6 Footfield Nala 60p 32% > 2 Donishall Vicki 52p 25% > 3 Ballinabola Moly 47p 23% | 1 Hasty Sam 7/2 > 2 Donishall Vicki 7/4 > 6 Footfield Nala 3/1 | ❌ | ❌ |
| 13:08 Sunderland R8 | A5 450m | 5 Fagans Diva 54p 18% > 3 Bawn Whisper 53p 18% > 4 Farnahoe Pearl 52p 17% | 4 Farnahoe Pearl 11/2 > 1 Balmoral Lucy 9/1 > 2 Seefin Bobby 9/2 | ❌ | ✅ |
| 13:12 Valley RValley Maiden Sprint | OR 260m | 2 Lucky Luciano 63p 29% > 4 Thirty Seconds 57p 23% > 6 Hawkfield Tweeny 47p 17% | 6 Hawkfield Tweeny 6/5 > 5 Crokers Lola 7/2 > 2 Lucky Luciano 5/4 | ❌ | ✅ |
| 13:17 Yarmouth R9 | A3 462m | 5 Head And Tales 64p 28% > 4 Murrow Catatumbo 56p 23% > 1 Slaneyside News 53p 21% | 5 Head And Tales 11/8 > 2 Westway Buzz 7/1 > 3 Somersham Faith 10/1 | ✅ | ✅ |
| 13:19 Doncaster R11 | B4 450m | 4 Flosses Fendi 57p 25% > 5 Easy Guy 57p 23% > 6 Swift Homer 52p 21% | 2 Times Are Bad 11/4 > 6 Swift Homer 9/4 > 3 Lonsome Boatman 3/1 | ❌ | ❌ |
| 13:26 Sunderland R9 | A5 450m | 4 Whitburnwarriors 61p 22% > 2 Kilara Accord 60p 21% > 6 Fredas Kahlo 53p 19% | 2 Kilara Accord 7/4 > 6 Fredas Kahlo 9/4 > 5 Strike It Hannah 9/1 | ❌ | ✅ |
| 13:29 Valley RValley Standard Open | OR 460m | 1 Ashway Diva 56p 30% > 2 Grovenor Sienna 50p 24% > 6 Good Streak 47p 24% | 5 Kingsholm Road 4/6 > 1 Ashway Diva 7/2 > 2 Grovenor Sienna 9/2 | ❌ | ❌ |
| 13:33 Yarmouth R10 | A9 462m | 6 Silver Thread 62p 26% > 3 Nanna Jean 57p 25% > 2 Danielles Pride 50p 19% | 1 Alberts Pat 5/4 > 2 Danielles Pride 7/4 > 6 Silver Thread 6/1 | ❌ | ❌ |
| 13:42 Sunderland R10 | D4 261m | 1 Manor Wife 61p 24% > 5 Canya Peggy 58p 20% > 6 Hollyhill Dave 56p 20% | 6 Hollyhill Dave 11/4 > 5 Canya Peggy 6/4 > 1 Manor Wife 3/1 | ❌ | ✅ |
| 13:47 Valley R14 | A4 460m | 3 Glynnscross Buzz 61p 26% > 2 Cefn Osian 60p 25% > 4 Saratoga 48p 17% | 2 Cefn Osian 4/7 > 1 Affleck Henbit 7/1 > 5 Swift Backround 10/1 | ❌ | ✅ |
| 13:51 Yarmouth R11 | A6 462m | 3 Rules Dont Apply 62p 29% > 6 Nova Boots 50p 21% > 1 Tetra Kenny 49p 18% | 3 Rules Dont Apply 15/8 > 2 Bingo Jean 11/4 > 1 Tetra Kenny 5/1 | ✅ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 3 Archers Lane 54p 23% > 2 Fagans Rachel 53p 22% > 4 Hollyhill Layla 49p 19% | 1 Lacken Fun 11/8 > 3 Archers Lane 2/1 > 4 Hollyhill Layla 13/2 | ❌ | ❌ |
| 14:07 Yarmouth R12 | A8 462m | 4 Murrow Tambora 73p 31% > 6 Lady Wright 54p 17% > 3 Oh Vienna 53p 16% | 6 Lady Wright 9/4 > 3 Oh Vienna 13/8 > 4 Murrow Tambora 11/4 | ❌ | ✅ |
| 14:14 Sunderland R12 | A7 450m | 5 Endova Chance 61p 23% > 4 Baby Centurion 56p 20% > 2 An Gaoithe Rua 55p 19% | 5 Endova Chance 11/10 > 2 An Gaoithe Rua 2/1 > 3 Ballyquin Ash 10/1 | ✅ | ✅ |
| 14:23 Hove R1 | A1 500m | 2 Letter Eileen 55p 25% > 6 Bu Han Tag 55p 22% > 3 Slick Scout 50p 19% | 3 Slick Scout 10/3 > 1 Sussex Cyclone 10/11 > 6 Bu Han Tag 4/1 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 3 Rathore Star 70p 30% > 4 Sniper Leo Messi 54p 18% > 2 Ballinulty Brick 49p 15% | 1 Chancer Jim 4/1 > 2 Ballinulty Brick 3/1 > 6 Fridays Fort 5/1 | ❌ | ❌ |
| 14:29 Sheffield ROwlerton 2026 Maiden 500 | IV 500m | 2 Trickys Matilda 65p 27% > 1 Shirehill Mona 57p 22% > 3 Mahomes Magic 48p 17% | 6 Aayamza Hawk 13/2 > 5 Fortanach Jim 15/2 > 1 Shirehill Mona 9/4 | ❌ | ❌ |
| 14:36 Towcester R1 | A1 500m | 5 Jazzy Soul 60p 27% > 6 Knockard Joe 58p 25% > 3 Dunbolg Formula 51p 19% | 2 Droopys Erlybird 2/1 > 1 Hackney Toast 13/2 > 3 Dunbolg Formula 7/4 | ❌ | ❌ |
| 14:41 Hove R2 | A10 500m | 6 Sharp Surprise 59p 22% > 5 Reefer Madness 59p 22% > 4 Yougo First 51p 17% | 6 Sharp Surprise 3/1 > 4 Yougo First 10/3 > 5 Reefer Madness 2/1 | ✅ | ✅ |
| 14:44 Lifford R2 | A7 480m | 4 Droopys Azalea 59p 23% > 6 Fridays Van Gaal 53p 19% > 5 Tippenyaki 52p 18% | 3 Nonie 6/1 > 5 Tippenyaki 7/2 > 6 Fridays Van Gaal 11/4 | ❌ | ❌ |
| 14:48 Sheffield ROwlerton Stadium 480 Competition Final | OR3 480m | 6 Terrys Belle 60p 28% > 4 Tiermana Rocky 58p 24% > 1 Grouchos Frank 53p 21% | 1 Grouchos Frank 1/4 > 4 Tiermana Rocky 15/2 > 2 Good Molly 15/2 | ❌ | ✅ |
| 14:54 Towcester RBetway Maiden | OR 500m | 6 No Jockey Needed 64p 26% > 4 Annual Bucko 59p 24% > 5 Chaise Lorraine 41p 13% | 4 Annual Bucko 1/5 > 2 Wee Mac Kate 28/1 > 1 Romeo Shadow 18/1 | ❌ | ✅ |
| 15:01 Hove R3 | A6 500m | 5 Lupi Lopez 60p 22% > 3 Sharp Monty 52p 18% > 1 Ballyhimikin Pat 51p 18% | 4 Alright Grace 8/1 > 6 Mr Dreamaker 7/2 > 1 Ballyhimikin Pat 4/1 | ❌ | ❌ |
| 15:03 Lifford R3 | A5 480m | 1 Porthall Hannah 62p 25% > 4 Leannes Time 56p 18% > 3 Seomra Biscuit 49p 17% | 5 Geezer Mccool 9/2 > 1 Porthall Hannah 5/1 > 4 Leannes Time 9/4 | ❌ | ❌ |
| 15:07 Sheffield ROwlerton Stadium Stayers | IV 660m | 3 Betgoodwin Tutts 63p 30% > 1 Co Down Beauty 55p 26% > 2 Ivanhoe Rose 44p 17% | 3 Betgoodwin Tutts 1/5 > 6 Droopys Cardi 18/1 > 4 Romeo Talisker 7/2 | ✅ | ✅ |
| 15:13 Towcester R3 | A2 500m | 5 Jacktavern Susie 58p 25% > 3 Unlikely Nando 55p 21% > 1 Roanna Sharp 48p 20% | 1 Roanna Sharp 9/4 > 5 Jacktavern Susie 10/3 > 3 Unlikely Nando 7/2 | ❌ | ✅ |
| 15:19 Hove R4 | D4 285m | 5 Ardera Sal 61p 23% > 6 Flyers Geezer 56p 20% > 4 Small Boss 55p 20% | 6 Flyers Geezer 9/4 > 4 Small Boss 7/2 > 2 Blackheartedpunk 11/4 | ❌ | ✅ |
| 15:22 Lifford R4 | A6 480m | 1 Sally Mai 66p 27% > 2 Is Mise Connie 60p 20% > 5 Swift Knox 51p 16% | 5 Swift Knox 3/1 > 2 Is Mise Connie 3/1 > 1 Sally Mai 6/4 | ❌ | ✅ |
| 15:26 Sheffield ROwlerton Stadium Sprint  Maiden 2026 | IV 280m | 4 Droopys Role 68p 33% > 2 Newinn Polly 56p 25% > 6 Rozys Wild 47p 16% | 5 Howay Matteo 4/1 > 6 Rozys Wild 13/2 > 2 Newinn Polly 7/2 | ❌ | ❌ |
| 15:32 Towcester RBetway Standard | OR 500m | 4 Alright Precious 60p 29% > 3 Maree Shola 55p 24% > 2 Carrigoon Milo 45p 18% | 4 Alright Precious 5/2 > 2 Carrigoon Milo 11/4 > 1 Velvet Isabelle 7/1 | ✅ | ✅ |
| 15:38 Hove R5 | A3 500m | 6 Public Warning 61p 29% > 3 Cloheena Del Boy 52p 20% > 4 Swap Around 51p 20% | 1 Kerrs Soon 5/1 > 2 Silverhill Woody 11/2 > 4 Swap Around 9/2 | ❌ | ❌ |
| 15:41 Lifford R5 | A4 480m | 4 Kerryroad Laura 56p 21% > 3 Porthall Boatman 56p 19% > 5 False Rumour 55p 18% | 5 False Rumour 5/2 > 3 Porthall Boatman 15/8 > 2 Solo Mia 13/2 | ❌ | ✅ |
| 15:44 Sheffield ROwlerton Stadium Sprint | IV 280m | 4 Brickhill Patsy 68p 27% > 3 Trewmunt Slippy 59p 21% > 2 Blastoff Tiger 59p 20% | 1 Kanturk Ace 4/1 > 3 Trewmunt Slippy 2/1 > 6 Hawk So Black 11/2 | ❌ | ❌ |
| 15:51 Towcester R5 | B2 460m | 4 Toomevara Sheera 65p 38% > 2 Dreamin Francis 56p 28% > 1 Hansford Hero 40p 17% | 4 Toomevara Sheera 5/4 > 1 Hansford Hero 5/2 > 3 Fabulous Camilla 15/2 | ✅ | ✅ |
| 15:57 Hove R6 | A2 500m | 2 Burrows Dilemma 57p 24% > 6 Mertonaby Simon 51p 21% > 1 Shes Welcome 51p 21% | 3 Brideside Belle 13/2 > 2 Burrows Dilemma 3/1 > 1 Shes Welcome 9/2 | ❌ | ❌ |
| 15:59 Lifford R6 | A2 480m | 6 Highview Mike 59p 23% > 4 Ravenswood Kenny 57p 19% > 2 Moyola Sliabh 51p 18% | 1 Dilly Mac Best 6/1 > 6 Highview Mike 13/8 > 3 Duarigle Millie 6/1 | ❌ | ❌ |
| 16:03 Sheffield ROwlerton Stadium Standard | IV 500m | 2 Moss King 66p 28% > 3 Fortanach John 58p 21% > 6 Holding Blaze 54p 18% | 2 Moss King 2/1 > 5 Ballymac Kandoo 40/1 > 4 Grouchos Cossie 4/1 | ✅ | ✅ |
| 16:09 Towcester RBetway 460 Maiden | OR 460m | 6 Headford Shelby 59p 22% > 3 Neat Replica 51p 19% > 5 Fabulous Geneva 51p 17% | 6 Headford Shelby Evs > 3 Neat Replica 11/2 > 5 Fabulous Geneva 14/1 | ✅ | ✅ |
| 16:16 Hove R7 | A3 500m | 1 Seomra Gobi 61p 28% > 3 Newinn Ginger 50p 19% > 2 Saw Blaze 47p 18% | 1 Seomra Gobi 9/4 > 4 Droopys Prospect 15/8 > 2 Saw Blaze 6/4 | ✅ | ✅ |
| 16:18 Lifford R7 | A4 480m | 4 False Impression 61p 22% > 2 Solo Nia 58p 21% > 1 De Bonds Bend 56p 20% | 1 De Bonds Bend 3/1 > 4 False Impression 6/5 > 2 Solo Nia 3/1 | ❌ | ✅ |
| 16:22 Sheffield RBGBF British Bred Derby - Heat 1 | OR1 500m | 5 Made To Measure 63p 26% > 3 Anglesey Milo 53p 18% > 1 Romeo Sicario 52p 18% | 1 Romeo Sicario 7/4 > 2 Tre Cool 6/1 > 5 Made To Measure 11/2 | ❌ | ✅ |
| 16:28 Towcester R7 | S2 712m | 4 Glencoe Queen 62p 29% > 6 Ashway Marshy 61p 27% > 2 Coffee Time Guys 48p 18% | 3 Fabulous Miley 5/1 > 1 Ballycowen Lil 5/1 > 6 Ashway Marshy 3/1 | ❌ | ❌ |
| 16:30 Limerick R1 | A8 480m | 2 Astro Belle 59p 22% > 5 Lingrawn Bonnie 56p 20% > 3 Asiam Wild 53p 19% | 1 Tally Ho Belle - > 5 Lingrawn Bonnie - > 3 Asiam Wild - | ❌ | ❌ |
| 16:34 Hove R8 | A6 500m | 2 Speedy Sadie 57p 25% > 3 Turbine Tilly 55p 23% > 6 Kates Bart 54p 22% | 1 Spot On Tpol 7/1 > 2 Speedy Sadie 11/4 > 3 Turbine Tilly 7/1 | ❌ | ❌ |
| 16:37 Lifford R8 | A5 480m | 6 Swift Calm 58p 21% > 1 Do It Sal 56p 19% > 2 Kiskeam Alice 56p 18% | 6 Swift Calm 7/2 > 1 Do It Sal 7/4 > 2 Kiskeam Alice 9/4 | ✅ | ✅ |
| 16:41 Sheffield RBGBF British Bred Derby - Heat 2 | OR1 500m | 3 Romeo Arran 62p 26% > 5 Signet Nayla 57p 22% > 2 Shes Gone 48p 16% | 4 King Aaron 5/1 > 5 Signet Nayla 1/2 > 3 Romeo Arran 16/1 | ❌ | ❌ |
| 16:45 Limerick R2 | A6 480m | 4 Missouri Live 62p 24% > 5 Roscomroe Regie 61p 22% > 1 Lickadoon Range 47p 15% | 5 Roscomroe Regie 9/4 > 3 Brickfield Fin 3/1 > 1 Lickadoon Range 5/2 | ❌ | ✅ |
| 16:53 Hove R9 | D3 285m | 3 Riambo Lily 55p 25% > 4 The Hill 51p 22% > 2 Mob Momentum 48p 19% | 2 Mob Momentum 11/2 > 6 Portobello Quay 9/2 > 1 Lets Go Yankees 7/2 | ❌ | ✅ |
| 16:56 Lifford R9 | A6 480m | 4 Snipernoreenbawn 62p 24% > 2 Larkintheevening 61p 23% > 6 Ballycowen Izzy 46p 14% | 4 Snipernoreenbawn 6/4 > 3 Slanestown Harry 7/2 > 5 Fridays Verve 4/1 | ✅ | ✅ |
| 16:59 Sheffield RBGBF British Bred Derby - Heat 3 | OR1 500m | 3 Jazzy Design 60p 24% > 6 Romeo Tomcat 52p 18% > 4 Romeo Liberty 47p 17% | 2 King Nilsson 11/2 > 6 Romeo Tomcat 4/7 > 4 Romeo Liberty 10/3 | ❌ | ❌ |
| 17:00 Limerick R3 | A6 480m | 3 Hidden Jake 64p 25% > 1 Balistic John 56p 18% > 6 Easky 54p 17% | 6 Easky 5/2 > 2 Drumgeely Boy 2/1 > 3 Hidden Jake 9/4 | ❌ | ✅ |
| 17:06 Towcester R9 | B5 460m | 6 Garnacho Girl 67p 25% > 4 Vinegarhill Bell 58p 22% > 3 Doohoma Sam 53p 16% | 4 Vinegarhill Bell 3/1 > 6 Garnacho Girl 7/4 > 2 Fabulous Kaydee 11/4 | ❌ | ✅ |
| 17:12 Hove R10 | A4 500m | 3 Gingers Paddy 62p 28% > 1 Yankee Molly 58p 23% > 5 Window Rattler 51p 21% | 3 Gingers Paddy 11/10 > 5 Window Rattler 9/4 > 2 Fabulous Opera 7/1 | ✅ | ✅ |
| 17:14 Lifford R10 | A7 480m | 5 Sniper Rianna 69p 33% > 6 Shes A Showgirl 57p 21% > 2 Elicit Danger 44p 17% | 2 Elicit Danger 8/1 > 6 Shes A Showgirl 7/4 > 5 Sniper Rianna Evs | ❌ | ✅ |
| 17:15 Limerick R4 | A4 480m | 2 Whats Up Lads 66p 26% > 6 Grouchos Optimum 56p 18% > 1 Curraghmorehoffa 49p 16% | 1 Curraghmorehoffa 3/1 > 6 Grouchos Optimum Evs > 2 Whats Up Lads 3/1 | ❌ | ✅ |
| 17:18 Sheffield RBGBF British Bred Derby - Heat 4 | OR1 500m | 2 Romeo Empire 66p 27% > 3 Eagles Respect 57p 21% > 1 Aero Boris 46p 14% | 2 Romeo Empire 4/6 > 3 Eagles Respect 9/4 > 1 Aero Boris 25/1 | ✅ | ✅ |
| 17:24 Towcester R10 | D5 270m | 4 Homebound Blanko 62p 28% > 6 Tolpuddleduchess 57p 25% > 1 Sapphire Wolf 53p 20% | 3 Shramore Lady 11/8 > 4 Homebound Blanko 10/3 > 1 Sapphire Wolf 11/8 | ❌ | ❌ |
| 17:30 Limerick RIrish Retired Greyhound Trust A3 Novice 750 | OR 686m | 1 Hidden Romeo 0p 0% > 2 Bling Bling Mint 0p 0% > 3 Coolisteigeruby 0p 0% | 2 Bling Bling Mint 4/1 > 4 Clear Angel 4/5 > 6 Glamorous Jet 6/4 | ❌ | ✅ |
| 17:31 Hove R11 | A5 500m | 3 Seomra Pipp 62p 29% > 4 Azura Skye 54p 21% > 5 We Try Again 48p 18% | 1 First Chosen 9/4 > 2 Coolavanny Nancy 15/2 > 4 Azura Skye 7/2 | ❌ | ❌ |
| 17:37 Sheffield RBGBF British Bred Derby - Heat 5 | OR1 500m | 1 Countess Penny 64p 25% > 2 Sandwood Mia 59p 24% > 5 Malcolm Bosh 46p 14% | 2 Sandwood Mia 7/1 > 5 Malcolm Bosh 22/1 > 1 Countess Penny 11/10 | ❌ | ✅ |
| 17:43 Towcester R11 | A5 500m | 5 Adamant Hawk 63p 31% > 1 Moolah 51p 20% > 3 Fabulous Donna 46p 20% | 4 Hareofthebear 11/1 > 2 Flickering Belle 10/3 > 5 Adamant Hawk Evs | ❌ | ❌ |
| 17:45 Limerick R6 | A2 480m | 2 Ballygibbon Fury 63p 24% > 4 Snuggie Rhino 59p 21% > 3 Bright Mustang 57p 20% | 2 Ballygibbon Fury 2/1 > 3 Bright Mustang 3/1 > 4 Snuggie Rhino 3/1 | ✅ | ✅ |
| 17:49 Hove R12 | A8 500m | 1 Chisem Bubbles 54p 23% > 5 Leslies King 52p 22% > 2 Spot On Bud 51p 20% | 3 Finnery Nike 7/4 > 4 Ferryforth Bonny 9/2 > 5 Leslies King 10/3 | ❌ | ❌ |
| 17:56 Sheffield RBGBF British Bred Derby - Heat 6 | OR1 500m | 5 Keefill Teak 65p 27% > 3 Singalong Cherry 56p 20% > 1 Zappa 50p 16% | 6 Romeo Dutch 6/1 > 5 Keefill Teak 11/10 > 3 Singalong Cherry 13/8 | ❌ | ❌ |
| 18:00 Limerick R7 | A2 503m | 5 Snuggie Tasha 55p 24% > 2 Rallyingairfield 47p 21% > 1 Gortkelly Pixie 40p 17% | 4 Carrigmore Dawn 2/1 > 5 Snuggie Tasha 7/2 > 2 Rallyingairfield 5/2 | ❌ | ❌ |
| 18:02 Towcester R12 | A4 500m | 3 Unlikely Sadie 60p 34% > 6 Be More Ruthless 50p 24% > 1 Railwayclub Bob 47p 22% | 2 Easy Texas 4/1 > 6 Be More Ruthless 4/6 > 1 Railwayclub Bob 9/2 | ❌ | ❌ |
| 18:08 Kinsley R1 | D3 268m | 6 Hazelgrove Pearl 66p 31% > 2 Disengage 58p 23% > 3 Burgess Bingo 55p 22% | 4 Gizmo Panther 11/2 > 2 Disengage 11/4 > 3 Burgess Bingo 17/2 | ❌ | ❌ |
| 18:11 Clonmel R1 | A4 480m | 1 Chamberlain Sean 63p 25% > 4 Slaneyside Actor 57p 19% > 5 Samrose Express 54p 17% | 4 Slaneyside Actor 9/4 > 1 Chamberlain Sean 2/1 > 5 Samrose Express 4/1 | ❌ | ✅ |
| 18:15 Limerick R8 | A2 503m | 2 Bouncing Duchess 55p 24% > 5 Mojoe Express 44p 19% > 4 Roscomroe Ruban 42p 17% | 2 Bouncing Duchess 6/4 > 6 Malbay Mel 3/1 > 5 Mojoe Express 7/2 | ✅ | ✅ |
| 18:26 Kinsley R2 | A8 462m | 6 Backscratcher 54p 28% > 2 Blueview Sugger 52p 27% > 5 Norden Girl 51p 27% | 3 Hazelgrove Vixen 13/8 > 2 Blueview Sugger 11/4 > 5 Norden Girl 4/1 | ❌ | ❌ |
| 18:29 Clonmel R2 | A3 480m | 3 Chamberlain Suzy 58p 20% > 2 Cuteen Light 53p 19% > 4 Wilderness Tiger 52p 18% | 4 Wilderness Tiger 4/1 > 6 Emers April 9/4 > 1 Guts For Garters 11/4 | ❌ | ✅ |
| 18:30 Limerick R9 | A3 480m | 1 Susies Crackers 58p 20% > 4 Bright Pickle 56p 19% > 2 Highview Speck 54p 19% | 3 Vigorous Jazzy 5/2 > 6 Confused Dexter 3/1 > 2 Highview Speck 9/4 | ❌ | ❌ |
| 18:42 Kinsley R3 | A8 462m | 1 Mohican Yoshi 59p 23% > 6 Crystal Aurora 58p 20% > 5 Laylas Friend 54p 18% | 5 Laylas Friend 8/1 > 2 Shady Della 11/2 > 1 Mohican Yoshi 3/1 | ❌ | ✅ |
| 18:45 Limerick R10 | A1 480m | 6 Clashroe Ted 69p 29% > 5 Highview Ben 56p 18% > 4 Gortkelly Ely 47p 14% | 6 Clashroe Ted - > 1 Vigorous Polly - > 5 Highview Ben - | ✅ | ✅ |
| 18:46 Clonmel R3 | A5 480m | 6 Pops Lottie 57p 20% > 2 North Nifty 55p 20% > 4 Circus Mist 53p 19% | 3 Mylane Peppy 13/2 > 1 Gerpats Jackpot 100/30 > 2 North Nifty 9/4 | ❌ | ❌ |
| 18:59 Kinsley R4 | A5 462m | 5 Romantic River 57p 23% > 2 Tommys Nifty 54p 22% > 3 Hazelgrove Dawn 53p 22% | 5 Romantic River 5/2 > 1 Disco Kate 5/2 > 3 Hazelgrove Dawn 7/4 | ✅ | ✅ |
| 19:04 Clonmel R4 | A1 480m | 1 Glenbervie Jess 64p 25% > 4 Foxrock Sandy 58p 22% > 3 Springwood Ten 53p 16% | 6 Emers Paddy 11/2 > 1 Glenbervie Jess 7/4 > 3 Springwood Ten 3/1 | ❌ | ❌ |
| 19:16 Kinsley R5 | D5 268m | 6 Swift Lambada 57p 19% > 2 Dromana Milo 54p 19% > 3 Killieford Razor 53p 18% | 2 Dromana Milo 11/4 > 3 Killieford Razor 3/1 > 6 Swift Lambada 11/4 | ❌ | ✅ |
| 19:24 Clonmel R5 | A2 480m | 3 Miss Jelly Beans 63p 25% > 4 Marlfield Kiki 54p 18% > 6 Noneithernomore 53p 17% | 3 Miss Jelly Beans 11/8 > 1 Fagans Bianco 5/1 > 4 Marlfield Kiki 4/1 | ✅ | ✅ |
| 19:33 Kinsley R6 | A6 462m | 2 Zebedee Vienna 69p 28% > 3 Killieford Alpha 55p 19% > 6 Swift Paulina 46p 16% | 3 Killieford Alpha 5/4 > 2 Zebedee Vienna 10/3 > 1 Golan Zoe 13/2 | ❌ | ✅ |
| 19:42 Clonmel R6 | A6 480m | 2 Chamberlain Ruby 63p 23% > 1 Cuteen Harry 60p 21% > 3 Please Kitty 52p 16% | 2 Chamberlain Ruby 6/4 > 3 Please Kitty 7/2 > 6 Phantom Cerberus 4/1 | ✅ | ✅ |
| 19:49 Kinsley R7 | D5 268m | 4 Mansy 58p 26% > 5 Clay Twister 54p 22% > 6 Crystal Buck 52p 20% | 3 Swift Office 7/1 > 6 Crystal Buck 13/8 > 4 Mansy 5/2 | ❌ | ❌ |
| 19:58 Clonmel RSporting Press On Line Edition Open 525 | OR 480m | 3 Slaneyside Cyril 62p 24% > 2 Daketchupman 58p 22% > 5 Freeway Max 58p 19% | 1 Vivaro Warrior 7/2 > 3 Slaneyside Cyril 5/1 > 5 Freeway Max 11/4 | ❌ | ❌ |
| 20:07 Kinsley R8 | A7 462m | 2 Eagles Magic 63p 23% > 1 Bushpark Maggie 54p 20% > 5 Coola Vega 49p 15% | 5 Coola Vega 10/3 > 2 Eagles Magic 9/2 > 4 Hazelgrove Siren 11/2 | ❌ | ✅ |
| 20:16 Clonmel R8 | A2 480m | 6 Highview Magical 70p 27% > 2 Rathdown Lucy 60p 21% > 4 Cuteen View 47p 16% | 2 Rathdown Lucy 7/4 > 5 Chamberlain Skye 5/1 > 4 Cuteen View 4/1 | ❌ | ✅ |
| 20:24 Kinsley R9 | D4 268m | 5 Accumulate 63p 22% > 6 Lynnway Again 59p 20% > 3 Real Queen 56p 20% | 2 Treanmanagh Ruby 5/1 > 3 Real Queen 9/2 > 5 Accumulate 11/8 | ❌ | ❌ |
| 20:34 Clonmel R9 | A3 480m | 6 Slaneyside Slide 57p 20% > 4 Candy Froma Baby 56p 19% > 3 Aces Young 51p 17% | 6 Slaneyside Slide 100/30 > 1 Dakota Spirit 9/4 > 5 Cloheena Tommy 5/2 | ✅ | ✅ |
| 20:41 Kinsley R10 | A5 462m | 3 Hazelgrove Pixie 57p 26% > 4 Betweenthe Lines 52p 20% > 2 Crystal Jess 49p 20% | 1 Aurora Queen 11/10 > 6 Step The Beat 13/2 > 3 Hazelgrove Pixie 7/2 | ❌ | ❌ |
| 20:52 Clonmel R10 | A1 480m | 6 Mustang Havoc 69p 29% > 3 Kerryroad Pa 53p 18% > 4 Ivy Ace 50p 15% | 2 Foxrock Donna 7/2 > 3 Kerryroad Pa 3/1 > 6 Mustang Havoc 6/5 | ❌ | ❌ |
| 20:59 Kinsley R11 | D5 268m | 2 Deelish Honey 62p 23% > 6 Gazes Boby 60p 23% > 1 Treamanagh Star 49p 16% | 6 Gazes Boby 7/2 > 2 Deelish Honey 5/4 > 3 Killieford Echo 15/2 | ❌ | ✅ |
| 21:09 Clonmel R11 | A4 480m | 6 Minor Bale 76p 34% > 2 Tournareekcuckoo 48p 15% > 5 Glenbervie Chubs 48p 15% | 3 Pepe Nero 11/2 > 6 Minor Bale 13/8 > 4 Slaneyside Badge 4/1 | ❌ | ❌ |
| 21:16 Kinsley R12 | A7 462m | 2 Carra Em 63p 28% > 3 Elite Lizzie 52p 22% > 5 Deecee Alpha 51p 19% | 1 Dairyland Jose 13/8 > 2 Carra Em 9/4 > 6 Rackethall Angel 4/1 | ❌ | ❌ |
| 21:26 Clonmel R12 | A5 480m | 3 Breakaway Snooks 63p 23% > 5 Minor Cashout 58p 22% > 4 Circus Boy 52p 18% | 1 Stephens Ghost 7/2 > 4 Circus Boy 7/2 > 6 Amaretti Kidz 6/1 | ❌ | ❌ |
| 10:32 Harlow R1 | D5 238m | 2 Soldeu 58p 20% > 1 Salems Gladiator 54p 19% > 3 Campside Nelly 52p 18% | 4 Tullymurry Croft 15/8 > 1 Salems Gladiator 5/4 > 6 Westfield Aida 5/1 | ❌ | ❌ |
| 10:48 Harlow R2 | D5 238m | 4 Flyers Lily 67p 31% > 5 Boreen Pearl 61p 28% > 2 Oakgrove Dandy 42p 14% | 6 Ferndale Kit 5/1 > 1 Makeit Sway 8/1 > 2 Oakgrove Dandy 11/2 | ❌ | ❌ |
| 11:00 Youghal R1 | ON3 480m | 1 Hollyhill Dizzy 50p 23% > 4 Glenfinn Wild 47p 21% > 2 Hollyhill Verona 40p 17% | 3 Charlie Sid - > 6 Lagile Bolger - > 2 Hollyhill Verona - | ❌ | ❌ |
| 11:01 Dunstall Park R1 | D2 270m | 4 Timahoe Rocky 66p 32% > 6 Elsies Aoife 60p 25% > 2 Belindas Royal 44p 15% | 6 Elsies Aoife 15/8 > 2 Belindas Royal 17/2 > 5 Quivers Jazz 4/1 | ❌ | ✅ |
| 11:04 Harlow R3 | A7 415m | 4 Cofam Princess 63p 36% > 3 Me Bundee 52p 26% > 1 Glynnscross Blue 42p 20% | 1 Glynnscross Blue 4/1 > 6 Ravestock Mason 6/1 > 2 Ballinulty Jess 11/8 | ❌ | ✅ |
| 11:09 Romford R1 | A12 400m | 1 Burgess Sharon 61p 27% > 5 Yahoo Elsie 57p 25% > 2 Sweet Tea 44p 18% | 5 Yahoo Elsie 8/11 > 2 Sweet Tea 8/1 > 1 Burgess Sharon 11/4 | ❌ | ✅ |
| 11:13 Youghal R1 | A6 480m | 4 Witches Giza 63p 23% > 6 Lady Bing 60p 20% > 3 Carefree Raven 54p 19% | 6 Lady Bing 5/2 > 4 Witches Giza 9/2 > 1 Band Of Velvet 9/2 | ❌ | ✅ |
| 11:18 Dunstall Park R2 | A5 480m | 3 Bannan Dubhg 63p 27% > 4 Headford Minella 58p 25% > 5 Racecourse Pluto 55p 21% | 1 Roanna Dizzy 16/1 > 4 Headford Minella 2/1 > 3 Bannan Dubhg 15/8 | ❌ | ❌ |
| 11:21 Harlow R4 | D5 238m | 6 Edermine Bucks 59p 27% > 5 Classic Turbo 57p 25% > 1 Antalya 49p 18% | 3 Ballybrennan Tim 8/1 > 1 Antalya 9/2 > 5 Classic Turbo 11/4 | ❌ | ❌ |
| 11:27 Romford R2 | A6 400m | 1 Young Sienna 59p 26% > 2 Roxana 58p 24% > 5 Lollipop Lucy 48p 18% | 5 Lollipop Lucy 13/8 > 4 Thread Of Hope 2/1 > 2 Roxana 5/2 | ❌ | ✅ |
| 11:29 Youghal R2 | A4 480m | 5 Lavish Lady 69p 29% > 4 Witches Alison 57p 20% > 3 Dower Dasher 52p 17% | 5 Lavish Lady 15/8 > 6 Knockglass Anton 11/2 > 4 Witches Alison 7/2 | ✅ | ✅ |
| 11:34 Dunstall Park R3 | A3 480m | 2 Sporting Mate 63p 25% > 1 Porthall Lucia 58p 20% > 3 Ivy Hill Archie 48p 15% | 1 Porthall Lucia 9/4 > 4 Sister Lizzie 10/1 > 2 Sporting Mate 13/8 | ❌ | ✅ |
| 11:38 Harlow R5 | A7 415m | 4 Browns Barbie 59p 33% > 1 Cofam Girl 53p 26% > 3 Tommys Birdy 45p 21% | 2 Highview Guid 7/2 > 1 Cofam Girl 5/2 > 6 Smiling Ollie 9/4 | ❌ | ❌ |
| 11:43 Romford R3 | A9 400m | 2 Chapel Gardens 57p 25% > 6 Orange Ryan 53p 20% > 1 Minnie Majestic 53p 20% | 6 Orange Ryan 9/4 > 1 Minnie Majestic 3/1 > 3 Jeopardy Venus 11/2 | ❌ | ✅ |
| 11:45 Youghal R3 | A5 480m | 6 Shlowdown Ranger 66p 26% > 4 Witches Pip 57p 19% > 3 Corrin Danny 54p 17% | 5 Farout Duke 9/4 > 1 Lyreen Tommo 3/1 > 3 Corrin Danny 15/2 | ❌ | ❌ |
| 11:52 Dunstall Park R4 | D3 270m | 1 Babbaloola 58p 27% > 5 Society Paddy 51p 21% > 3 Flowerpot Bingo 51p 20% | 5 Society Paddy 3/1 > 2 Maddies Lass 7/2 > 3 Flowerpot Bingo 17/2 | ❌ | ✅ |
| 11:54 Harlow R6 | D4 238m | 4 Pro Flo 57p 31% > 6 Essjay Tornado 48p 25% > 1 Maxgrove Diamond 48p 22% | 2 Union Finale 8/1 > 4 Pro Flo 5/4 > 1 Maxgrove Diamond 13/8 | ❌ | ❌ |
| 12:01 Romford R4 | A9 400m | 6 False Time 58p 25% > 1 Smashing Major 54p 23% > 4 Whizzy Nocashout 50p 21% | 4 Whizzy Nocashout 11/2 > 1 Smashing Major 11/10 > 6 False Time 7/2 | ❌ | ✅ |
| 12:04 Youghal R4 | A3 480m | 2 Slaneyside Rian 60p 23% > 4 Corrin Dorothy 59p 19% > 1 Shanbally Gem 53p 17% | 2 Slaneyside Rian 13/8 > 4 Corrin Dorothy 11/2 > 1 Shanbally Gem 9/4 | ✅ | ✅ |
| 12:09 Dunstall Park R5 | A4 480m | 5 Drombeg Abby 58p 19% > 2 Lynnia Da Devil 56p 19% > 3 Last Dance Hoffa 54p 19% | 6 Midget Lee 15/8 > 5 Drombeg Abby 9/2 > 4 Darbys Harlie 4/1 | ❌ | ❌ |
| 12:12 Harlow R7 | A7 415m | 6 Ballintine Ten 60p 29% > 2 Day Tripper 55p 23% > 3 My Fancy Ways 48p 18% | 4 Ballybrennan Joe 3/1 > 6 Ballintine Ten Evs > 1 Faces And Places 6/1 | ❌ | ❌ |
| 12:18 Romford R5 | A11 400m | 5 Cowboy Terry 65p 31% > 4 Four Under Par 56p 23% > 6 Fastlane Betty 51p 19% | 4 Four Under Par 4/5 > 3 Gothic Angel 6/1 > 2 Young Dance 14/1 | ❌ | ✅ |
| 12:21 Youghal R5 | A5 480m | 1 Slaneyside Ella 70p 28% > 6 Gucci Machine 54p 19% > 2 Black Deise 48p 16% | 1 Slaneyside Ella 11/8 > 4 Shlowdown King 5/2 > 2 Black Deise 13/2 | ✅ | ✅ |
| 12:26 Dunstall Park R6 | D4 270m | 1 Flyhigh Sienna 55p 29% > 3 Hollyhill Ger 54p 28% > 2 Hillend Julie 54p 28% | 3 Hollyhill Ger 5/4 > 1 Flyhigh Sienna 13/2 > 4 Fast Walk 15/8 | ❌ | ✅ |
| 12:29 Harlow R8 | D5 238m | 2 Knotmor Oscar 74p 31% > 3 Velvet Carla 55p 20% > 6 Savourtheflavour 49p 15% | 3 Velvet Carla 10/11 > 4 Besties Boy 11/2 > 1 Tapa Torpedo 8/1 | ❌ | ✅ |
| 12:34 Romford R6 | A5 400m | 5 Bubbly Everest 67p 30% > 3 Crafty Boyo 60p 26% > 4 Deelish Lenny 47p 18% | 5 Bubbly Everest 6/4 > 3 Crafty Boyo 9/4 > 4 Deelish Lenny 9/4 | ✅ | ✅ |
| 12:38 Youghal R6 | A7 480m | 4 Caireal Gold 66p 26% > 3 Dukes Ronnie 58p 22% > 2 Slaneyside Croi 55p 17% | 1 Hollyhill Bill 9/2 > 6 Witches Bonga 4/1 > 4 Caireal Gold 2/1 | ❌ | ❌ |
| 12:42 Dunstall Park R7 | A5 480m | 3 Kilwest Ruby 63p 23% > 1 Ivys Holly 55p 20% > 2 Mercia Uhtred 53p 17% | 1 Ivys Holly 7/2 > 2 Mercia Uhtred 15/8 > 4 Camp Seanie 11/2 | ❌ | ✅ |
| 12:46 Harlow R9 | A7 415m | 3 Gothic Lucretia 57p 20% > 1 Rathbally Anna 57p 19% > 2 Long Ago Fado 55p 19% | 2 Long Ago Fado 11/4 > 4 Salems Pernod 4/1 > 1 Rathbally Anna 10/3 | ❌ | ✅ |
| 12:51 Romford R7 | A10 400m | 3 Underground Zeus 61p 26% > 1 Sparkling Katie 57p 22% > 4 Almahmoud 48p 20% | 1 Sparkling Katie 2/1 > 3 Underground Zeus 10/3 > 2 Noreason Amelia 7/1 | ❌ | ✅ |
| 12:54 Youghal R7 | A4 480m | 6 Mary Jo 59p 21% > 5 Witches North 59p 20% > 4 Ballydorgan Ruby 52p 19% | 4 Ballydorgan Ruby 9/4 > 3 Ashville Gem 11/2 > 6 Mary Jo 7/2 | ❌ | ✅ |
| 12:59 Dunstall Park R8 | D4 270m | 2 Six Seven 58p 21% > 5 Jimmys Gadgets 56p 20% > 4 Work Mate 51p 16% | 2 Six Seven 4/9 > 5 Jimmys Gadgets 10/3 > 6 Brosna Dave 12/1 | ✅ | ✅ |
| 13:03 Harlow R10 | D4 238m | 6 Tanvalley Robin 58p 23% > 1 Lye In Wait 53p 18% > 5 Doggy Parton 52p 17% | 4 Random Izzy 10/3 > 1 Lye In Wait 11/4 > 6 Tanvalley Robin 10/3 | ❌ | ❌ |
| 13:08 Romford R8 | A10 400m | 4 Chasing Liam 62p 28% > 1 Aero Sasha 50p 21% > 5 Crafty San Siro 48p 20% | 1 Aero Sasha 10/11 > 2 Noreason Jess 8/1 > 4 Chasing Liam 13/8 | ❌ | ✅ |
| 13:12 Youghal R8 | A2 480m | 1 Witches Adam 64p 24% > 3 Wagga Carr On 61p 22% > 4 Hangover Girl 53p 17% | 4 Hangover Girl 8/1 > 6 Slaneyside Jen 9/2 > 1 Witches Adam 14/1 | ❌ | ✅ |
| 13:17 Dunstall Park R9 | A6 480m | 5 Swift Wife 56p 21% > 6 Lynnia Trubbys 53p 18% > 4 Swift Wander 52p 17% | 2 Lizies Legacy 3/1 > 1 Tantalising Joy 9/4 > 6 Lynnia Trubbys 13/2 | ❌ | ❌ |
| 13:19 Harlow R11 | A6 415m | 6 For Noreen 59p 27% > 5 Westway Nelson 51p 22% > 4 Cofam Spurs 47p 18% | 3 Nipper 10/3 > 6 For Noreen 6/4 > 1 Likeyoustoleit 9/4 | ❌ | ❌ |
| 13:26 Romford R9 | A7 400m | 5 Constantly 64p 29% > 1 Lemming Panna 56p 21% > 3 Altesse Orchid 50p 21% | 5 Constantly 10/11 > 3 Altesse Orchid 11/8 > 1 Lemming Panna 6/1 | ✅ | ✅ |
| 13:33 Dunstall Park R10 | A7 480m | 6 Shockwave Sirius 57p 25% > 2 Taffy Gwenllian 53p 22% > 5 Swift Olympia 51p 19% | 6 Shockwave Sirius 11/8 > 5 Swift Olympia 4/1 > 3 Croaghill Essie 6/1 | ✅ | ✅ |
| 13:37 Harlow R12 | D5 238m | 3 Bolt Chiefwisdom 62p 29% > 6 Knotmor Blake 56p 24% > 4 Foxrock Bell 50p 18% | 2 Fenview Ladygrey 6/1 > 3 Bolt Chiefwisdom 7/1 > 4 Foxrock Bell 15/8 | ❌ | ❌ |
| 13:42 Romford R10 | A7 400m | 5 Pitchestoriches 64p 28% > 1 Olwinn Seen It 58p 24% > 4 Kingdom Galaxy 49p 20% | 5 Pitchestoriches 6/5 > 6 Ashbury Woody 5/1 > 4 Kingdom Galaxy 9/2 | ✅ | ✅ |
| 13:51 Dunstall Park R11 | D3 270m | 3 Breakaway Grace 66p 27% > 1 Blue Banana 60p 21% > 2 Porthall Foyle 47p 15% | 5 Ballygur Holly 9/4 > 6 Cross Keys Vixon 13/2 > 3 Breakaway Grace 7/4 | ❌ | ❌ |
| 13:54 Harlow R13 | A7 415m | 4 Everleys Emerald 61p 27% > 2 Burkos Destiny 58p 24% > 6 Salems Mickey 55p 23% | 3 Paradise Liberty 9/2 > 2 Burkos Destiny 9/4 > 1 Speedy Gene 9/2 | ❌ | ❌ |
| 13:59 Romford R11 | A11 400m | 3 Lazlos Babe 68p 31% > 5 Swift Accomplish 49p 21% > 2 Scooby Rembrandt 46p 17% | 3 Lazlos Babe 11/4 > 1 Luminous Flyer 4/1 > 2 Scooby Rembrandt 10/11 | ✅ | ✅ |
| 14:07 Dunstall Park R12 | A7 480m | 4 Rockmount Raven 63p 24% > 1 Flyhigh Sophie 50p 17% > 5 Springfield Ella 50p 17% | 6 Porthall Island 4/1 > 5 Springfield Ella 11/8 > 4 Rockmount Raven 3/1 | ❌ | ❌ |
| 14:11 Harlow R14 | D5 238m | 1 Sunnyside Ellie 58p 26% > 6 Minnies Oaleg 58p 23% > 4 Catunda Remi 51p 20% | 1 Sunnyside Ellie 2/1 > 3 Alfies Jet 9/4 > 4 Catunda Remi 8/1 | ✅ | ✅ |
| 14:14 Romford R12 | A4 400m | 1 Ink Black Honey 66p 27% > 3 Young Beat 56p 20% > 2 Ballinabola Ruth 47p 16% | 6 Headford Srange 5/1 > 2 Ballinabola Ruth 5/2 > 1 Ink Black Honey 7/4 | ❌ | ❌ |
| 14:23 Monmore R1 | A6 480m | 4 Newinn Magico 58p 25% > 5 Peace O Mind 56p 22% > 1 Hello Youngfella 54p 22% | 4 Newinn Magico 10/11 > 5 Peace O Mind 2/1 > 1 Hello Youngfella 4/1 | ✅ | ✅ |
| 14:26 Doncaster R1 | B1 450m | 1 Moss Boss 59p 25% > 3 Redbrick Asp 52p 22% > 6 Easy Way 50p 22% | 3 Redbrick Asp 4/11 > 1 Moss Boss 7/1 > 4 Good Lossie 7/1 | ❌ | ✅ |
| 14:29 Sunderland R1 | A8 450m | 5 Cyclers Deran 62p 23% > 2 Neon Whisper 62p 22% > 6 Shalefield Azure 53p 18% | 1 Laurens Ladygaga 9/4 > 5 Cyclers Deran 5/1 > 2 Neon Whisper 2/1 | ❌ | ❌ |
| 14:36 Central Park R1 | D2 277m | 4 Rudy Milly 62p 23% > 5 Cyclers Storm 55p 20% > 6 Fawkham Sunrise 54p 18% | 4 Rudy Milly 11/10 > 6 Fawkham Sunrise 13/8 > 5 Cyclers Storm 5/1 | ✅ | ✅ |
| 14:41 Monmore R2 | D3 264m | 1 Whisky Ernest 64p 25% > 2 Slippy Syd 62p 24% > 5 Jayjays Ace 48p 16% | 2 Slippy Syd 6/5 > 6 Soap Box Surfer 3/1 > 1 Whisky Ernest 2/1 | ❌ | ✅ |
| 14:44 Doncaster R2 | B4 450m | 1 Cricket Bank 61p 27% > 3 Thirty Bear 60p 25% > 2 Comer Penny 49p 19% | 1 Cricket Bank 5/6 > 2 Comer Penny 9/2 > 6 Devilsbit Rose 5/2 | ✅ | ✅ |
| 14:48 Sunderland R2 | HP 450m | 6 Hot Sully 65p 38% > 2 Allowdale Bono 48p 24% > 5 Whyaye King Kai 42p 20% | 1 Ballyquin Niamh 4/1 > 2 Allowdale Bono 7/4 > 6 Hot Sully 2/1 | ❌ | ❌ |
| 14:54 Central Park R2 | A1 491m | 4 Lets Go Johnny 62p 28% > 5 Mohican Lucy 62p 27% > 3 Insane Gee Two 55p 21% | 5 Mohican Lucy 9/4 > 3 Insane Gee Two 6/1 > 2 Capel Icon 9/1 | ❌ | ✅ |
| 15:01 Monmore R3 | A4 480m | 6 Droopys Expected 65p 24% > 1 Phoenix Posh 52p 17% > 4 Droopys Fusion 52p 17% | 6 Droopys Expected 2/1 > 5 Jaykay Fury 5/4 > 4 Droopys Fusion 8/1 | ✅ | ✅ |
| 15:03 Doncaster R3 | B3 450m | 4 Sparta Knight 55p 28% > 5 Greenhill Mac 54p 27% > 3 Skidrow Candace 49p 23% | 2 Abigail Surprise 7/4 > 4 Sparta Knight 11/4 > 5 Greenhill Mac 3/1 | ❌ | ❌ |
| 15:07 Sunderland R3 | A7 450m | 3 Mallogs Gracie 65p 25% > 5 Millroad Max 58p 19% > 6 Missing Toe 54p 19% | 4 Fercullen Dodge 9/2 > 3 Mallogs Gracie 15/8 > 1 Midsummer Boy 5/2 | ❌ | ❌ |
| 15:13 Central Park R3 | D2 277m | 1 Harlequin Upbeat 68p 33% > 6 Rising Molly 54p 23% > 4 Short And Honest 45p 17% | 1 Harlequin Upbeat 4/5 > 4 Short And Honest 6/4 > 5 Glosha Sally 33/1 | ✅ | ✅ |
| 15:19 Monmore R4 | D2 264m | 4 Hollywell Sky 69p 29% > 5 Mr Brightside 54p 17% > 6 Remarkable Scamp 47p 14% | 2 Whelan 5/2 > 5 Mr Brightside 5/2 > 4 Hollywell Sky 5/1 | ❌ | ❌ |
| 15:22 Doncaster R4 | B6 450m | 4 Droopys Advance 60p 22% > 1 Grouchos Ivy 58p 19% > 6 Gordons Bennett 53p 18% | 2 Hawkfield Kopek 6/5 > 1 Grouchos Ivy 11/2 > 3 Beepers Maverick 25/1 | ❌ | ❌ |
| 15:26 Sunderland R4 | A6 450m | 4 Ambers Hope 64p 28% > 6 Colrose Lady 55p 21% > 2 Zesty Lime 47p 18% | 4 Ambers Hope 13/8 > 5 Hollyhill Beauty 8/1 > 6 Colrose Lady 13/8 | ✅ | ✅ |
| 15:32 Central Park R4 | A4 491m | 6 Insane Investa 62p 23% > 1 Turbulent Teddy 59p 21% > 2 Harlequin Flick 52p 17% | 3 Midian Pearl 6/1 > 1 Turbulent Teddy 6/5 > 2 Harlequin Flick 7/1 | ❌ | ❌ |
| 15:38 Monmore R5 | A7 480m | 5 Hawkfield Noah 57p 21% > 4 Kemosabe 56p 19% > 1 Cosmic Mia 50p 17% | 3 Soapbox Hope 7/2 > 1 Cosmic Mia 7/4 > 5 Hawkfield Noah 13/2 | ❌ | ❌ |
| 15:41 Doncaster R5 | A2 483m | 5 Keady Cashout 65p 30% > 2 Cockneys Sal 55p 22% > 6 Transfer Girl 47p 19% | 4 Canageo 13/8 > 2 Cockneys Sal 5/4 > 3 Grouchos Emily 7/1 | ❌ | ❌ |
| 15:44 Sunderland R5 | A3 450m | 5 Shanmoyle Mary 62p 25% > 6 Westforth Avayla 53p 17% > 2 Sophias Hope 53p 17% | 4 Havana Loved Up 11/8 > 6 Westforth Avayla 7/1 > 5 Shanmoyle Mary 4/1 | ❌ | ❌ |
| 15:51 Central Park R5 | D3 277m | 1 Aphantasia 67p 30% > 5 Lilywhite Sparks 49p 21% > 3 Scilly Willow 47p 18% | 1 Aphantasia 6/4 > 5 Lilywhite Sparks 11/4 > 6 Barnfield Yvonne 10/3 | ✅ | ✅ |
| 15:57 Monmore R6 | A5 480m | 5 Bealad Martyn 61p 23% > 2 Swift Jenkins 54p 18% > 6 Definitely Gone 51p 16% | 5 Bealad Martyn 5/2 > 3 Croaghill Macy 5/1 > 2 Swift Jenkins 9/4 | ✅ | ✅ |
| 15:59 Doncaster R6 | D4 275m | 3 Rapido Ramona 64p 27% > 5 Cockneys Cosma 58p 25% > 1 Alno Dee 49p 18% | 4 Club Dream 11/8 > 3 Rapido Ramona 7/4 > 5 Cockneys Cosma 11/8 | ❌ | ❌ |
| 16:03 Sunderland R6 | HP 450m | 5 Neon Rebel 62p 33% > 6 Kittys The Boss 57p 28% > 2 Swift Neutral 45p 23% | 6 Kittys The Boss 6/4 > 1 Droopys History 6/1 > 2 Swift Neutral 9/4 | ❌ | ✅ |
| 16:09 Central Park R6 | A2 491m | 5 Pretty Epic 62p 27% > 2 Ocean Summer 53p 22% > 3 Whosdogisthat 50p 21% | 6 Hollyoak Talia 3/1 > 1 King Cobain 5/1 > 5 Pretty Epic 14/1 | ❌ | ❌ |
| 16:16 Monmore R7 | A7 480m | 1 Aero Bluebell 64p 25% > 6 Winterfield Bird 53p 19% > 3 Painters Money 52p 16% | 4 Cashed Irita 3/1 > 3 Painters Money 11/2 > 1 Aero Bluebell 7/4 | ❌ | ❌ |
| 16:18 Doncaster R7 | D1 275m | 2 Oi Oi John 61p 28% > 3 Blackshore 56p 22% > 1 Hollyhill Sandy 52p 19% | 2 Oi Oi John Evs > 3 Blackshore 7/2 > 1 Hollyhill Sandy 7/1 | ✅ | ✅ |
| 16:22 Sunderland R7 | D2 261m | 5 Tullymurry Peg 69p 33% > 4 Lukes Stellar 55p 21% > 1 Essex Jewel 50p 20% | 6 Cape Quest 6/1 > 2 Jessabelle Lizzy 11/4 > 1 Essex Jewel 7/1 | ❌ | ❌ |
| 16:28 Central Park R7 | D3 277m | 3 Insane Marshall 59p 21% > 1 Always Bright 52p 17% > 4 Front Layyah 50p 16% | 6 Chrissys Dixie 4/1 > 4 Front Layyah 3/1 > 3 Insane Marshall 6/1 | ❌ | ❌ |
| 16:34 Monmore R8 | A6 480m | 1 Newinn Rocky 55p 19% > 5 Phoenix Diva 52p 17% > 3 Lay Down Sally 51p 17% | 5 Phoenix Diva 7/2 > 2 Amidus Oisin 9/2 > 6 Dogforallpockets 4/1 | ❌ | ✅ |
| 16:37 Doncaster R8 | D4 275m | 1 Midian Lass 60p 27% > 2 Mahomes 58p 24% > 3 Savana Trike 54p 21% | 2 Mahomes 3/1 > 4 Good Azzaro 4/1 > 5 Hawkfield Impact 6/4 | ❌ | ✅ |
| 16:41 Sunderland R8 | A5 450m | 2 Hands Off Enda 60p 23% > 3 Louies Lass 59p 22% > 4 Romantic Jake 54p 17% | 2 Hands Off Enda 2/1 > 1 Balmoral Ella 10/3 > 5 Linton Reginald 17/2 | ✅ | ✅ |
| 16:47 Central Park R8 | A3 491m | 5 Batter Away 62p 23% > 6 Charity 62p 23% > 3 Hollyoak Siobhan 47p 15% | 4 Mole Or Toad 6/5 > 2 Deelish Nice 14/1 > 6 Charity 5/1 | ❌ | ❌ |
| 16:53 Monmore R9 | D4 264m | 1 Tromora Finn 67p 27% > 5 Bang On Hollie 54p 18% > 6 Yama Queen 51p 17% | 5 Bang On Hollie 9/2 > 6 Yama Queen 3/1 > 2 Monument Valley 4/1 | ❌ | ✅ |
| 16:56 Doncaster R9 | B2 450m | 3 Knockdrum Crypto 67p 39% > 2 Kanturk Bella 53p 27% > 6 Dark Eddie 46p 20% | 6 Dark Eddie 4/1 > 4 Millhouse Ian 7/1 > 3 Knockdrum Crypto 10/11 | ❌ | ✅ |
| 16:59 Sunderland R9 | D3 261m | 3 Ballyroe Blue 62p 28% > 2 Helicopter Lotty 52p 22% > 4 Ballyquin Pedro 52p 21% | 2 Helicopter Lotty 13/2 > 1 Lillys A Lady 9/2 > 6 Wraysbury Rhyme 11/2 | ❌ | ✅ |
| 17:06 Central Park R9 | D2 277m | 4 Ivy Hill Angel 58p 24% > 1 Doug Squirrel 56p 22% > 3 Autumn Jane 50p 20% | 4 Ivy Hill Angel 5/6 > 2 Mustang Melody 5/2 > 3 Autumn Jane 3/1 | ✅ | ✅ |
| 17:12 Monmore R10 | A10 480m | 1 Ballymac Babe 65p 31% > 6 Yama Sweetie 54p 21% > 4 First Dates 53p 20% | 3 Swift Zappy Evs > 1 Ballymac Babe 7/2 > 5 Paper Over Crack 20/1 | ❌ | ❌ |
| 17:14 Doncaster R10 | B2 450m | 4 Ruffian Kimber 56p 25% > 2 Limerick Boy 56p 24% > 6 Walks The Talk 55p 23% | 1 Magical Boss 9/2 > 6 Walks The Talk 5/6 > 2 Limerick Boy 11/4 | ❌ | ❌ |
| 17:18 Sunderland R10 | A9 450m | 6 Happenedwas 62p 24% > 4 Neon Noble 53p 17% > 3 Doubtful Lizzy 51p 16% | 4 Neon Noble 11/2 > 6 Happenedwas Evs > 1 Grouchos Petsy 9/2 | ❌ | ✅ |
| 17:24 Central Park R10 | A3 491m | 4 Bucks Queen 70p 28% > 6 Lazlos Chels 56p 19% > 1 Socrates Smiled 49p 17% | 4 Bucks Queen 6/5 > 2 Robinsons Clan 9/2 > 3 Hollyoak Lisa 10/1 | ✅ | ✅ |
| 17:29 Doncaster R11 | B4 450m | 4 Redbrick Gerrard 62p 26% > 3 Listen Rosie 52p 22% > 2 Deecee Zoe 51p 21% | 4 Redbrick Gerrard 13/8 > 2 Deecee Zoe 6/5 > 3 Listen Rosie 6/1 | ✅ | ✅ |
| 17:31 Monmore R11 | A8 480m | 2 Aero Evie 65p 25% > 6 Swift Depend 56p 20% > 5 Kurious George 55p 19% | 2 Aero Evie 3/1 > 6 Swift Depend 11/8 > 1 Winterfield Nina 2/1 | ✅ | ✅ |
| 17:37 Sunderland R11 | A4 450m | 5 Blackeyed Keyes 61p 23% > 2 People Watching 59p 21% > 6 Vegas Kemosabe 55p 20% | 3 Westforth Calvin 5/1 > 2 People Watching 5/1 > 1 Moulton Debbie 10/3 | ❌ | ❌ |
| 17:43 Central Park R11 | D1 277m | 5 Intrinsic 62p 25% > 3 Emjay Flyer 58p 20% > 2 Front Shani 52p 16% | 4 Tickets Jake 5/4 > 5 Intrinsic 6/1 > 6 Earls Rosie 15/2 | ❌ | ❌ |
| 17:46 Doncaster R12 | B4 450m | 5 Tromora Cherish 61p 28% > 1 Redbrick Rose 57p 24% > 6 Easy Chloe 52p 19% | 5 Tromora Cherish 8/15 > 1 Redbrick Rose 3/1 > 3 Easy Ozzie 4/1 | ✅ | ✅ |
| 17:49 Monmore R12 | A9 480m | 5 Kinaffe Star 59p 25% > 4 Yama Turkey 58p 25% > 3 Winterfield Boom 52p 19% | 4 Yama Turkey 4/6 > 3 Winterfield Boom 11/2 > 5 Kinaffe Star 9/1 | ❌ | ✅ |
| 17:56 Sunderland R12 | A7 450m | 5 Swift Valve 63p 25% > 2 Pickoftheparish 55p 20% > 1 Crokers Derek 54p 17% | 4 Linton Lucy 17/2 > 6 Untold Kaspa 11/2 > 1 Crokers Derek 4/1 | ❌ | ❌ |
| 17:59 Doncaster R13 | B5 450m | 4 Cockneys Zara 63p 28% > 5 Easy Amber 60p 25% > 3 Grouchos Poppy 51p 18% | 3 Grouchos Poppy 7/1 > 6 Hawkfield King 6/5 > 4 Cockneys Zara 5/2 | ❌ | ✅ |
| 18:02 Central Park R12 | A5 491m | 5 Glenrock Prince 63p 24% > 2 Rosstemple Chase 56p 20% > 3 Up Ta Hill 52p 17% | 5 Glenrock Prince Evs > 1 Eire Liz 7/1 > 2 Rosstemple Chase 5/2 | ✅ | ✅ |
| 18:08 Towcester R1 | D4 270m | 2 Lady Wiva Ruby 76p 34% > 4 Savana Moo 51p 16% > 6 Cockneyloudmouth 45p 14% | 5 Amka Bandit 4/1 > 2 Lady Wiva Ruby 10/11 > 4 Savana Moo 7/2 | ❌ | ❌ |
| 18:11 Harlow R1 | A7 415m | 5 Tis The Time 57p 25% > 2 Glenadda Lily 56p 23% > 1 Jumbos Mia 51p 19% | 6 Leathems Bingo 15/8 > 3 Plenty Of Trend 8/1 > 2 Glenadda Lily 9/2 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A3 462m | 4 Hunsdon Jimmy 59p 23% > 5 Golden Dewdrop 57p 19% > 2 Golden Passion 48p 16% | 6 Droopys Timeline 13/8 > 2 Golden Passion 9/2 > 1 Savana Cosmic 7/2 | ❌ | ❌ |
| 18:26 Towcester R2 | D4 270m | 2 El Prez Elsie 65p 29% > 4 Fabulous Leia 59p 26% > 3 Rheas Choice 49p 19% | 1 Ballyquinsheldon 5/2 > 6 Cragbrien Hero 17/2 > 5 Fabulous Lara 7/1 | ❌ | ❌ |
| 18:29 Harlow R2 | D5 238m | 3 Cree Lullaby 64p 24% > 4 Burgess Doireann 52p 17% > 1 Derry Rebel 49p 15% | 3 Cree Lullaby 4/7 > 2 Small But Speedy 10/3 > 4 Burgess Doireann 8/1 | ✅ | ✅ |
| 18:31 Yarmouth R2 | A1 462m | 6 Murrow Pinatubo 63p 27% > 2 Kilcash Happy 55p 22% > 5 Clonroosk Dan 50p 20% | 5 Clonroosk Dan 11/4 > 4 Kilara Rolex 11/4 > 2 Kilcash Happy 9/2 | ❌ | ✅ |
| 18:37 Nottingham R1 | A2 500m | 6 Tiznow 62p 22% > 5 Hollyhill Bullet 54p 18% > 1 Halfway Ruby 53p 17% | 6 Tiznow 7/2 > 2 Platinumsunshine 3/1 > 3 Soapbox Keli 4/1 | ✅ | ✅ |
| 18:42 Towcester R3 | B4 460m | 2 Amka Wolf 62p 48% > 4 Freeway Dotty 43p 29% > 3 Darraghs Dream 40p 24% | 4 Freeway Dotty 8/11 > 2 Amka Wolf 6/4 > 3 Darraghs Dream 4/1 | ❌ | ✅ |
| 18:46 Harlow R3 | A7 415m | 5 Kilbride Duchess 56p 30% > 1 Yo Jonny 53p 26% > 3 Naughty Liv 53p 25% | 6 Hi Tonto 4/1 > 4 Carlow Pest 3/1 > 1 Yo Jonny 3/1 | ❌ | ❌ |
| 18:48 Yarmouth R3 | D2 277m | 1 Savana Pepsi 61p 29% > 2 Browns Beauty 52p 20% > 3 Dellser Paidi 51p 20% | 1 Savana Pepsi 2/1 > 5 Lady Szarbo 8/1 > 4 Daisys Blueboy 8/1 | ✅ | ✅ |
| 18:53 Nottingham R2 | A3 500m | 6 Roanna Ash 58p 21% > 5 Farneys Tilly 57p 20% > 3 Skeard Noah 56p 19% | 4 Broomfleet Flyer 10/3 > 5 Farneys Tilly 10/3 > 2 Mid Tipp Festy 5/2 | ❌ | ❌ |
| 18:59 Towcester R4 | D5 270m | 6 Vivlinles 57p 26% > 3 Glenvale Jake 56p 24% > 1 Makeit Power 55p 22% | 3 Glenvale Jake 6/4 > 5 Makeit Juice 8/1 > 6 Vivlinles 12/1 | ❌ | ✅ |
| 19:04 Harlow R4 | D5 238m | 3 Romeo Reign 69p 42% > 1 Townsend Tonya 45p 20% > 2 Rathmeehan Suzy 44p 19% | 4 Links Aphrodite 5/1 > 1 Townsend Tonya 7/1 > 6 Devon Ruth 5/6 | ❌ | ❌ |
| 19:06 Yarmouth R4 | D2 277m | 5 Foxrock Sive 53p 23% > 2 Whisper Dolly 52p 21% > 4 Radical Bear 52p 21% | 2 Whisper Dolly 9/4 > 3 Savana Robbie 9/2 > 6 Foxrock Sarrita 2/1 | ❌ | ✅ |
| 19:11 Nottingham RArena Racing Company Stayers Trophy | OR 680m | 5 Bombay Nutty 65p 26% > 6 Sambar Dream 59p 24% > 1 Tromora Jenny 43p 13% | 5 Bombay Nutty 8/15 > 6 Sambar Dream 9/1 > 1 Tromora Jenny 8/1 | ✅ | ✅ |
| 19:16 Towcester R5 | D3 270m | 2 Syonara 56p 20% > 6 Foulkscourtstorm 53p 19% > 4 Swift Quill 52p 17% | 3 Melbury Meteor 7/1 > 6 Foulkscourtstorm 5/2 > 5 Trapstyle Dopey 10/3 | ❌ | ❌ |
| 19:22 Yarmouth R5 | A1 462m | 4 Whyaye Lass 68p 40% > 1 Clonbrien Ruby 54p 26% > 3 Thunder Dance 44p 18% | 4 Whyaye Lass 7/4 > 3 Thunder Dance 10/3 > 1 Clonbrien Ruby 11/10 | ✅ | ✅ |
| 19:24 Harlow R5 | A7 415m | 4 Joyces Sadie 52p 54% > 1 Yo Ranger 48p 46% > 2 Howsyerday Dolly 0p 0% | 4 Joyces Sadie 7/1 > 1 Yo Ranger 3/1 > 6 Mulrankin Raven 4/7 | ✅ | ✅ |
| 19:27 Nottingham RArc Maiden 480m Trophy Final | OR3 480m | 3 Biblical 76p 34% > 5 Lisnakill Donnie 53p 18% > 1 Beaming Rogaire 46p 15% | 5 Lisnakill Donnie 7/1 > 6 Salacres Nando 22/1 > 2 Blastoff Tony 10/1 | ❌ | ✅ |
| 19:33 Towcester R6 | D5 270m | 6 Killaheen Beauty 59p 21% > 2 Kilmoney Champ 55p 20% > 3 Eileens Run 51p 19% | 5 Hiya Carneiro 10/1 > 6 Killaheen Beauty 15/2 > 4 Magical Pippa 4/1 | ❌ | ❌ |
| 19:39 Yarmouth R6 | A2 462m | 1 Swift You 68p 34% > 6 Fastnet Freeze 49p 18% > 4 Deelish Jack 49p 17% | 1 Swift You 5/4 > 4 Deelish Jack 9/2 > 6 Fastnet Freeze 4/1 | ✅ | ✅ |
| 19:42 Harlow R6 | D4 238m | 3 Brandywell King 68p 34% > 2 Savana Ohmy Jo 54p 21% > 5 Foxrock Cupatae 46p 16% | 3 Brandywell King 6/1 > 5 Foxrock Cupatae 13/8 > 1 Fastlane Lilly 7/1 | ✅ | ✅ |
| 19:44 Nottingham RArena Racing Company Maiden 480m Trophy | OR 480m | 6 Droopys Chiesa 57p 24% > 4 Castell Hawk 53p 21% > 1 Salacres Merkel 46p 17% | 6 Droopys Chiesa 15/8 > 3 Busta Cherry 6/4 > 2 Playin A Blinder 7/2 | ✅ | ✅ |
| 19:49 Towcester R7 | B5 460m | 3 Footfield Mouse 57p 21% > 6 Quest Master 55p 19% > 2 Great Time 54p 19% | 4 Eire Katie 9/2 > 5 Susie Gun 13/8 > 6 Quest Master 11/2 | ❌ | ❌ |
| 19:56 Yarmouth R7 | D1 277m | 6 Decoy Luca 62p 23% > 4 Jenesaisquoi 61p 23% > 5 All About Glory 55p 21% | 4 Jenesaisquoi 11/10 > 2 Tommys Miss 40/1 > 6 Decoy Luca 7/4 | ❌ | ✅ |
| 19:58 Harlow R7 | A6 415m | 2 My Ballymac 59p 33% > 1 Shockwave Sekani 52p 25% > 6 Shivery Pants 45p 22% | 2 My Ballymac 15/8 > 6 Shivery Pants 11/4 > 4 Snoozing Dracula 5/4 | ✅ | ✅ |
| 20:01 Nottingham RArc National Sprint - Heat 1 | OR1 305m | 1 Shadow Storm 69p 31% > 6 Turnthemagicon 54p 18% > 4 Newinn Bachelor 48p 18% | 1 Shadow Storm 4/9 > 2 Vernon Mist 15/2 > 6 Turnthemagicon 5/2 | ✅ | ✅ |
| 20:07 Towcester R8 | D5 270m | 5 Choices Jean 55p 20% > 2 Trapstyle Fury 54p 19% > 1 Junior Flores 54p 19% | 5 Choices Jean 11/10 > 6 Charter Billy 6/1 > 2 Trapstyle Fury 11/4 | ✅ | ✅ |
| 20:13 Yarmouth R8 | A4 462m | 4 Essjay Whisper 65p 25% > 3 Notworthitbob 56p 19% > 2 Droopys Mamie 53p 17% | 3 Notworthitbob 5/4 > 2 Droopys Mamie 5/1 > 4 Essjay Whisper 10/3 | ❌ | ✅ |
| 20:16 Harlow R8 | D5 238m | 2 Savana Max 65p 30% > 3 Yo Savana 54p 22% > 1 Kilgarran Rub 52p 19% | 1 Kilgarran Rub 5/1 > 3 Yo Savana 5/2 > 2 Savana Max 7/4 | ❌ | ✅ |
| 20:19 Nottingham RArc National Sprint - Heat 2 | OR1 305m | 2 The Other Tank 59p 26% > 3 Shelt Hill Rosie 57p 26% > 4 Ballymac Gian 57p 24% | 2 The Other Tank 4/5 > 4 Ballymac Gian 7/2 > 3 Shelt Hill Rosie 5/2 | ✅ | ✅ |
| 20:24 Towcester R9 | D5 270m | 5 Rosegarland Gina 67p 31% > 1 Makeit Lauren 57p 24% > 2 Burrow Hyundi 45p 18% | 5 Rosegarland Gina 3/1 > 1 Makeit Lauren 2/1 > 2 Burrow Hyundi 5/1 | ✅ | ✅ |
| 20:31 Yarmouth R9 | A2 462m | 6 Fleetwood Breeze 66p 25% > 4 Made Of Stone 60p 21% > 5 Easy Nancy 50p 16% | 1 Decoy Cruz 13/8 > 5 Easy Nancy 12/1 > 6 Fleetwood Breeze 9/4 | ❌ | ❌ |
| 20:34 Harlow R9 | A7 415m | 2 Townsend Abby 58p 40% > 3 Badminton Beach 53p 34% > 6 Keepers Notgrove 39p 26% | 6 Keepers Notgrove 7/4 > 2 Townsend Abby 9/2 > 4 Hollywood Jive 9/2 | ❌ | ✅ |
| 20:36 Nottingham RArc National Sprint - Heat 3 | OR1 305m | 2 Magic Bus 59p 28% > 4 Jazzy George 53p 24% > 3 Vialli 46p 17% | 2 Magic Bus 8/11 > 3 Vialli 13/2 > 6 Shalefield Cunha 12/1 | ✅ | ✅ |
| 20:41 Towcester R10 | B5 460m | 6 Run Kirstie Run 64p 29% > 4 Mustang Miamar 57p 24% > 2 Swift Undergo 53p 19% | 5 Loher Mag Evs > 2 Swift Undergo 15/8 > 4 Mustang Miamar 5/1 | ❌ | ❌ |
| 20:47 Yarmouth R10 | D3 277m | 1 Mystical Luke 61p 23% > 2 Browns Swifties 55p 18% > 3 Savana Ribena 51p 16% | 2 Browns Swifties 5/2 > 6 Rumour Has It 6/4 > 1 Mystical Luke 7/4 | ❌ | ✅ |
| 20:52 Harlow R10 | D5 238m | 4 My Bella Rose 64p 25% > 2 Savanalittlelegs 56p 18% > 1 Luscious Linda 50p 17% | 5 Skidrow Maria 11/8 > 6 Bisto Rio 11/2 > 1 Luscious Linda 14/1 | ❌ | ❌ |
| 20:54 Nottingham RArc National Sprint - Heat 4 | OR1 305m | 3 Gallant Star 58p 23% > 6 Ballinakill Liam 52p 17% > 2 Avarua Lake 49p 17% | 2 Avarua Lake 11/8 > 6 Ballinakill Liam 3/1 > 4 Good Acclaim 11/8 | ❌ | ✅ |
| 20:59 Towcester R11 | D4 270m | 3 Da Foggy Dew 55p 21% > 2 Choices Bronte 52p 19% > 4 Brinkleys Lila 51p 18% | 5 Trapstyle Wee 11/4 > 4 Brinkleys Lila 2/1 > 6 Essex Abbie 15/2 | ❌ | ❌ |
| 21:04 Yarmouth R11 | A7 462m | 3 Essjay Starlet 57p 20% > 4 Swift Jordana 56p 19% > 6 Browns Bruce 52p 17% | 3 Essjay Starlet 11/8 > 1 Galinism 10/3 > 2 Miss Titanic 11/1 | ✅ | ✅ |
| 21:09 Harlow R11 | A7 415m | 5 Thisismykingdom 61p 27% > 6 The Other Rafa 51p 22% > 3 Savana Trigger 50p 20% | 5 Thisismykingdom 6/5 > 1 Keeppullin Smurf 15/8 > 3 Savana Trigger 9/2 | ✅ | ✅ |
| 21:11 Nottingham RArc National Sprint - Heat 5 | OR1 305m | 3 Nunos Nugget 55p 26% > 1 Twenty Fourseven 51p 22% > 6 Jacktavern Ringo 48p 20% | 5 Scooby Diamond 5/2 > 3 Nunos Nugget 7/2 > 4 Rosstemple Vivo 9/1 | ❌ | ❌ |
| 21:16 Towcester R12 | D3 270m | 5 Coolmeen Jack 58p 31% > 2 Ceallaighs Boy 52p 28% > 4 Anything Strange 49p 23% | 6 Romeo Arrow 9/2 > 2 Ceallaighs Boy 7/2 > 1 Adachi Red Devil 4/1 | ❌ | ❌ |
| 21:23 Yarmouth R12 | A8 462m | 2 Harlequin Rose 69p 29% > 3 Yummy Yummy 55p 17% > 6 Solana Jet 54p 17% | 3 Yummy Yummy 2/1 > 6 Solana Jet 7/4 > 5 Mac Darraghs Lad 6/1 | ❌ | ✅ |
| 21:28 Nottingham RArc National Sprint - Heat 6 | OR1 305m | 3 Magical Jason 57p 21% > 5 Smarters Pro 56p 21% > 1 Unanimous Leo 56p 20% | 4 Headford Cian 7/1 > 6 Returning Storm 10/1 > 1 Unanimous Leo 28/1 | ❌ | ❌ |
| 21:46 Nottingham RArena Racing Company Standard Trophy | OR 500m | 6 True Trend 55p 24% > 3 Kilara Kopeck 54p 23% > 2 Aegean Song 49p 21% | 1 Skeard Daisy May 7/2 > 6 True Trend 2/7 > 3 Kilara Kopeck 12/1 | ❌ | ❌ |
| 11:01 Sheffield R1 | A6 500m | 5 Timeless Truth 111p 28% > 4 Frantic Friday 98p 22% > 3 Get Up Paddy 89p 18% | 2 Chiltern Truffle 5/2 > 4 Frantic Friday 10/3 > 5 Timeless Truth 6/1 | ❌ | ❌ |
| 11:09 Newcastle R1 | A4 480m | 6 Canny Smokey 112p 27% > 4 Text Noah 103p 22% > 3 Santas Hurricane 87p 16% | 4 Text Noah 6/4 > 3 Santas Hurricane 5/1 > 1 Blackhouse Love 17/2 | ❌ | ✅ |
| 11:13 Tralee R1 | A3 480m | 4 Steeple Rd Rhys 116p 33% > 5 Toremore Fortune 92p 21% > 2 Quiet Consort 87p 19% | 3 Marlon Brandog 11/4 > 2 Quiet Consort 11/4 > 4 Steeple Rd Rhys 6/5 | ❌ | ❌ |
| 11:18 Sheffield R2 | D4 280m | 4 Lightfoot Angel 128p 41% > 1 Keady Sapphire 99p 22% > 5 Footfield Lottie 74p 14% | 2 Keady Dinger 5/4 > 5 Footfield Lottie 9/1 > 6 Catunda Sniper 15/2 | ❌ | ❌ |
| 11:27 Newcastle R2 | A4 480m | 2 Bramble Angel 109p 25% > 5 Don Pawblo 107p 24% > 6 Alnwick River 95p 19% | 2 Bramble Angel 9/2 > 6 Alnwick River 9/2 > 4 Alnwick Hawk 4/1 | ✅ | ✅ |
| 11:29 Tralee R2 | A7 480m | 3 Samrose Bonnie 103p 23% > 6 Millridge Mick 103p 23% > 2 Avenue Coco 99p 22% | 5 Caoimhes Choice 5/2 > 6 Millridge Mick 8/1 > 3 Samrose Bonnie 5/2 | ❌ | ❌ |
| 11:34 Sheffield R3 | D3 280m | 5 Vegas Maggie 115p 38% > 6 Queen Farrah 84p 21% > 1 Drumdoit Rosie 82p 20% | 1 Drumdoit Rosie 5/2 > 5 Vegas Maggie 15/8 > 6 Queen Farrah 9/4 | ❌ | ✅ |
| 11:43 Newcastle R3 | D3 290m | 1 Solway Ocean 93p 33% > 4 Bramble Idris 84p 27% > 6 Moyvane Emotions 77p 24% | 2 Rushmoor Denny 5/1 > 4 Bramble Idris 6/4 > 1 Solway Ocean 2/1 | ❌ | ❌ |
| 11:45 Tralee R3 | A5 480m | 1 Killahan Ozzy 105p 24% > 6 Millridge Nando 102p 23% > 3 Confident Kemp 87p 17% | 6 Millridge Nando 2/1 > 1 Killahan Ozzy 11/8 > 3 Confident Kemp 100/30 | ❌ | ✅ |
| 11:52 Sheffield R4 | HP 500m | 3 Coonough Sheila 106p 52% > 6 Conlig Boy 70p 25% > 2 Slippy Shane 42p 14% | 3 Coonough Sheila 4/6 > 1 Stouke Lulu 2/1 > 4 Text Roisin 11/2 | ✅ | ✅ |
| 12:01 Newcastle R4 | HP 480m | 5 El Mirador 80p 41% > 3 Wraysbury Silver 58p 26% > 2 Springwell Ruby 30p 15% | 2 Springwell Ruby 9/4 > 6 Ambers Hero 5/2 > 1 Alnwick Kenny 7/4 | ❌ | ✅ |
| 12:04 Tralee R4 | A6 480m | 3 Meatballmaachina 111p 28% > 5 Conaicview Lexi 106p 25% > 6 Mosko Wosko 77p 14% | 3 Meatballmaachina 3/1 > 4 Garrison Carisle 5/1 > 5 Conaicview Lexi 11/8 | ✅ | ✅ |
| 12:09 Sheffield R5 | A3 500m | 1 Russanda Fire 147p 46% > 5 Avongate Gloss 97p 17% > 3 Small Fun 88p 14% | 3 Small Fun 6/5 > 2 Coleridge Jet 11/2 > 1 Russanda Fire 7/2 | ❌ | ✅ |
| 12:18 Newcastle R5 | A5 480m | 5 Romeo Justice 114p 28% > 6 Joannes Hope 102p 23% > 4 Maria The Miller 100p 22% | 4 Maria The Miller 6/4 > 2 Solway Maggie 6/1 > 6 Joannes Hope 13/2 | ❌ | ✅ |
| 12:21 Tralee R5 | A4 480m | 6 Daleroad Decade 127p 32% > 3 Shronedraugh Ten 98p 18% > 5 Outer Banks 94p 16% | 6 Daleroad Decade 11/8 > 3 Shronedraugh Ten 3/1 > 4 Sporting Citizen 4/1 | ✅ | ✅ |
| 12:26 Sheffield R6 | HP 500m | 1 Keplar Banshee 115p 50% > 4 Diamond Santa 107p 43% > 3 Drumdoit Minnie 13p 7% | 1 Keplar Banshee 11/8 > 2 Coleridge Hunter 9/4 > 5 Avongate Flare 9/1 | ✅ | ✅ |
| 12:34 Newcastle R6 | HP 480m | 5 Droopys Coach 46p 29% > 3 Fabulous Lakota 23p 19% > 4 Jacktavern Jax 14p 15% | 4 Jacktavern Jax 7/2 > 2 Shadow Jasmine 9/4 > 3 Fabulous Lakota 10/1 | ❌ | ✅ |
| 12:38 Tralee R6 | A3 480m | 6 Daleroad Poppy 115p 27% > 5 Renasup Ciara 103p 21% > 2 Lassinagh Dream 97p 18% | 1 Bounard Joanie 13/2 > 6 Daleroad Poppy 5/6 > 4 Letterbox Shelia 7/2 | ❌ | ❌ |
| 12:42 Sheffield R7 | A5 500m | 1 Miller Ned 106p 30% > 4 Drumdoit Lyra 94p 23% > 5 Windgap Frost 89p 21% | 4 Drumdoit Lyra 6/4 > 3 Coleridgekingdom 15/2 > 6 Swift Step 5/1 | ❌ | ✅ |
| 12:51 Newcastle R7 | A6 480m | 3 Geordie Gordon 120p 34% > 6 Clerical Error 95p 20% > 2 Quivers Rolex 74p 13% | 1 Actofinnocence 5/4 > 6 Clerical Error 4/1 > 3 Geordie Gordon 6/5 | ❌ | ❌ |
| 12:54 Tralee R7 | A5 480m | 3 Beginish Fizz 116p 34% > 5 Ailleacht Dubh 95p 23% > 4 Count Victoria 90p 21% | 2 Stayaway Ruby 9/2 > 3 Beginish Fizz 9/4 > 6 Steeple Rd Rose 7/2 | ❌ | ❌ |
| 12:59 Sheffield R8 | A7 500m | 6 Slippy Daniel 113p 34% > 5 Easy Mix 93p 23% > 4 Whizz Kaz 91p 22% | 5 Easy Mix 6/4 > 4 Whizz Kaz 11/8 > 6 Slippy Daniel 12/1 | ❌ | ✅ |
| 13:08 Newcastle R8 | A7 480m | 6 Swift Enjoy 100p 25% > 4 Johnny Chase 87p 20% > 5 Southwind Joy 85p 19% | 6 Swift Enjoy 3/1 > 5 Southwind Joy 4/6 > 3 Stormy Vegas 7/1 | ✅ | ✅ |
| 13:12 Tralee R8 | A2 480m | 3 Headleys Ronnie 115p 26% > 1 Comical Duke 110p 24% > 4 Solid Tornado 101p 20% | 1 Comical Duke 15/8 > 3 Headleys Ronnie 2/1 > 5 Conaicview Daisy 7/1 | ❌ | ✅ |
| 13:17 Sheffield R9 | D3 280m | 6 Mid Tipp Sarah 93p 28% > 4 Inca Willow 79p 21% > 2 Pelorus Jack 74p 19% | 1 Easy Euros 5/1 > 4 Inca Willow 9/4 > 2 Pelorus Jack 4/1 | ❌ | ❌ |
| 13:26 Newcastle R9 | A6 480m | 5 Halfway Kiki 118p 36% > 6 Vote For Amber 90p 21% > 1 Shorten The Tale 77p 16% | 5 Halfway Kiki 11/10 > 3 Village Prophet 11/8 > 6 Vote For Amber 9/1 | ✅ | ✅ |
| 13:29 Tralee R9 | A3 480m | 6 Killduff Jacko 129p 45% > 5 Ballygibba Glory 110p 31% > 1 Emilys Rosie 67p 13% | 6 Killduff Jacko Evs > 5 Ballygibba Glory 6/4 > 2 Ballinabola Tom 5/1 | ✅ | ✅ |
| 13:33 Sheffield R10 | A4 500m | 4 Drumdoit Juniper 120p 35% > 6 Blake Delight 103p 25% > 1 Lets Get Smashed 98p 23% | 1 Lets Get Smashed 2/1 > 4 Drumdoit Juniper 9/4 > 2 Another Syd 5/2 | ❌ | ✅ |
| 13:42 Newcastle R10 | A7 480m | 6 Droopys Hanora 96p 23% > 3 Solway Ruby 91p 20% > 2 Alnwick News 88p 20% | 6 Droopys Hanora 10/3 > 5 Grouchos Sinatra 3/1 > 3 Solway Ruby 10/3 | ✅ | ✅ |
| 13:47 Tralee R10 | A5 480m | 5 Millridge Athena 110p 26% > 1 Quiet Seacrest 100p 21% > 6 Teevee Shadow 94p 18% | 2 Cassie Be Good 13/2 > 1 Quiet Seacrest 7/2 > 5 Millridge Athena 6/4 | ❌ | ❌ |
| 13:49 Valley R1 | D6 260m | 2 Hawkfield Nina 114p 36% > 4 Droopys Glaze 108p 32% > 3 Flomur Smokie 64p 13% | 4 Droopys Glaze 11/10 > 2 Hawkfield Nina Evs > 5 Cashback Express 8/1 | ❌ | ✅ |
| 13:51 Sheffield R11 | D2 280m | 6 Muldona Diamond 102p 28% > 3 Shesdaguvnor 80p 18% > 5 Coonough Poppy 78p 17% | 5 Coonough Poppy 5/2 > 6 Muldona Diamond 5/1 > 4 Drumdoit Bono 12/1 | ❌ | ✅ |
| 13:59 Newcastle R11 | A9 480m | 3 Mister Dipper 122p 35% > 1 Puckane Light 105p 24% > 5 Swift Hairy 78p 14% | 4 Solway Charm 17/2 > 3 Mister Dipper 3/1 > 2 Onyergostar 15/2 | ❌ | ❌ |
| 14:03 Tralee R11 | A4 480m | 4 Avenue Mazza 106p 24% > 2 Beginish Danns 96p 20% > 5 Rockbarton Dream 94p 19% | 2 Beginish Danns 13/8 > 6 Flashing Inferno 15/8 > 4 Avenue Mazza 4/1 | ❌ | ✅ |
| 14:07 Sheffield R12 | A3 500m | 1 Ballymac Lulamba 112p 28% > 2 Marlfield Ada 109p 26% > 6 Easy Next One 86p 17% | 6 Easy Next One 10/1 > 4 Slippy Patsy 4/1 > 1 Ballymac Lulamba 5/1 | ❌ | ✅ |
| 14:08 Valley R2 | D5 260m | 5 Crokers Maple 99p 34% > 2 Boglane Joe 91p 29% > 3 Hawkfield Ellie 82p 24% | 1 Tickets Holly 7/1 > 2 Boglane Joe Evs > 3 Hawkfield Ellie 11/2 | ❌ | ❌ |
| 14:14 Newcastle R12 | A9 480m | 3 Blackhouse Bolt 124p 36% > 1 Coppice Cochise 111p 28% > 2 Strictly Motsi 68p 12% | 5 Solway Bluebell 2/1 > 6 Wraysbury Artist 17/2 > 1 Coppice Cochise 6/4 | ❌ | ❌ |
| 14:23 Romford R1 | A4 400m | 5 Aint Bothered 142p 43% > 1 Jeopardy Panther 90p 15% > 3 Finbarrs Laugh 90p 15% | 3 Finbarrs Laugh 2/1 > 1 Jeopardy Panther 7/1 > 4 Blackburny Storm 2/1 | ❌ | ✅ |
| 14:26 Valley R3 | A6 460m | 3 Shes Dramatic 121p 36% > 6 Metric Buster 106p 27% > 4 Kansas City Life 86p 18% | 3 Shes Dramatic 5/4 > 5 Confey Sile 8/1 > 4 Kansas City Life 4/1 | ✅ | ✅ |
| 14:31 Monmore R1 | A7 480m | 5 Do Gooder 104p 37% > 2 Rushmoor Erney 82p 24% > 1 Sporting Inca 74p 20% | 5 Do Gooder 3/1 > 4 Ballyboy News 11/4 > 2 Rushmoor Erney 7/2 | ✅ | ✅ |
| 14:41 Romford R2 | A9 400m | 3 Ashwood Links 112p 32% > 6 Droopys Cassia 87p 19% > 1 Scooby Dior 83p 18% | 6 Droopys Cassia 5/2 > 1 Scooby Dior 6/4 > 5 Fastlane Frankie 20/1 | ❌ | ✅ |
| 14:44 Valley R4 | D4 260m | 5 Hawkfield Taken 112p 44% > 6 Affleck Nashwan 79p 23% > 4 Faradays Larry 71p 19% | 2 Evies Choice 3/1 > 5 Hawkfield Taken 5/1 > 4 Faradays Larry 11/8 | ❌ | ❌ |
| 14:49 Monmore R2 | A8 480m | 2 Return Fire 123p 37% > 3 Tommys Grace 90p 19% > 4 Mags Bolger 75p 14% | 5 Aurora Sky 5/1 > 6 Aero Superstar 9/2 > 3 Tommys Grace 10/1 | ❌ | ❌ |
| 15:01 Romford R3 | A10 400m | 3 Pretty Boy Roy 116p 45% > 6 Booklet 96p 30% > 1 Attykitt Lady 60p 15% | 4 Fire Knot 3/1 > 1 Attykitt Lady 11/2 > 3 Pretty Boy Roy 5/6 | ❌ | ❌ |
| 15:03 Valley R5 | A4 460m | 5 Burkos Delaney 103p 28% > 2 Rollaway Willow 96p 24% > 4 Chadwell Emra 78p 17% | 5 Burkos Delaney 5/6 > 1 Nitro Nova 4/1 > 2 Rollaway Willow 4/1 | ✅ | ✅ |
| 15:09 Monmore R3 | A9 480m | 1 Good Luna 109p 28% > 5 Aero Bassett 101p 24% > 3 Remarkable Force 97p 22% | 2 Jams Dodger 9/4 > 1 Good Luna 7/4 > 4 Pleasantsurprise 9/1 | ❌ | ❌ |
| 15:19 Romford R4 | A2 400m | 2 Droopys Strike 118p 35% > 5 Raha Stevie 104p 26% > 1 Distant Eve 85p 18% | 2 Droopys Strike 5/4 > 5 Raha Stevie 9/4 > 1 Distant Eve 4/1 | ✅ | ✅ |
| 15:22 Valley R6 | D3 260m | 6 Hawkfield Faith 116p 35% > 5 Ashway Cruiser 80p 17% > 1 Hawkfield Bailey 79p 17% | 6 Hawkfield Faith 8/13 > 3 Coding 5/2 > 5 Ashway Cruiser 4/1 | ✅ | ✅ |
| 15:27 Monmore R4 | D3 264m | 2 Sugar Sherbut 108p 30% > 6 Longacres Bertie 108p 29% > 4 Tullymurry Floss 69p 14% | 6 Longacres Bertie 15/8 > 2 Sugar Sherbut 5/4 > 1 Knockroe Emma 10/3 | ❌ | ✅ |
| 15:38 Romford R5 | A6 400m | 2 Bee Inmy Bonnet 116p 34% > 4 Broadway Reggie 113p 32% > 1 Bonfire Bullet 65p 12% | 5 Yahoo Orla 4/1 > 3 Master Stroke 9/4 > 4 Broadway Reggie 5/2 | ❌ | ❌ |
| 15:41 Valley R7 | A5 460m | 5 Ashway Molly 125p 32% > 6 Crokers Grayson 109p 23% > 4 Back Ofthe Net 100p 20% | 5 Ashway Molly 4/7 > 1 Da Pickpocket 7/1 > 6 Crokers Grayson 9/4 | ✅ | ✅ |
| 15:47 Monmore R5 | A5 480m | 5 Droopys Melon 122p 34% > 6 Tullymurry Skies 100p 22% > 3 Aero Wipeout 72p 13% | 2 Vixons Matt 5/1 > 5 Droopys Melon 11/4 > 3 Aero Wipeout 6/4 | ❌ | ❌ |
| 15:57 Romford R6 | S4 575m | 6 Sunshine Lass 122p 47% > 2 Razldazl Barkley 102p 31% > 3 Ten Pound 68p 16% | 2 Razldazl Barkley 5/2 > 4 Yahoo Aoife 7/2 > 6 Sunshine Lass 7/4 | ❌ | ✅ |
| 15:59 Valley R8 | D4 260m | 5 Livingonaprayer 119p 43% > 3 Miss Eske 101p 30% > 1 Dees Lad 85p 22% | 6 Crokers Ocean 1/5 > 3 Miss Eske 7/1 > 5 Livingonaprayer 7/1 | ❌ | ❌ |
| 16:04 Monmore R6 | D2 264m | 4 Paradise Gomez 123p 45% > 1 Swift Aoife 108p 33% > 6 Oblivion 72p 16% | 3 Spots Of Money 7/4 > 1 Swift Aoife 11/4 > 4 Paradise Gomez 11/4 | ❌ | ❌ |
| 16:16 Romford R7 | A8 400m | 4 Keiths Prezzie 121p 38% > 5 Rapido Tinny 105p 28% > 3 Union Reever 72p 14% | 4 Keiths Prezzie 9/2 > 3 Union Reever 10/3 > 5 Rapido Tinny 2/1 | ✅ | ✅ |
| 16:18 Valley R9 | A3 460m | 1 Bells Babe 104p 23% > 4 Tenoutof Ten 102p 23% > 5 Pandy Chris 94p 19% | 4 Tenoutof Ten 7/1 > 1 Bells Babe 6/5 > 5 Pandy Chris 9/4 | ❌ | ✅ |
| 16:24 Monmore R7 | A4 480m | 6 Carmac Pete 105p 33% > 3 Annie Up 95p 27% > 4 Longacres Trixie 93p 25% | 4 Longacres Trixie 7/2 > 1 Anglesey Prime 3/1 > 6 Carmac Pete 6/1 | ❌ | ✅ |
| 16:34 Romford R8 | A4 400m | 1 Pawed And Bowled 117p 29% > 6 Razldazl Layla 113p 27% > 4 Emersons Pearl 94p 18% | 6 Razldazl Layla 9/4 > 3 Good Striker 3/1 > 2 Hesarightbucko 9/2 | ❌ | ✅ |
| 16:37 Valley R10 | D4 260m | 4 Home Grainne 108p 41% > 5 Taxi Joe 88p 28% > 2 Tiny Dancer 66p 18% | 3 Reel Beretta 3/1 > 4 Home Grainne 7/4 > 5 Taxi Joe 6/5 | ❌ | ❌ |
| 16:42 Monmore R8 | S3 630m | 3 Eternal Spirit 140p 49% > 2 Makeit A Breeze 137p 46% > 6 Swift Leitrim 29p 5% | 4 Aero Mockery 2/1 > 2 Makeit A Breeze 9/2 > 1 Aero Irruption 5/4 | ❌ | ❌ |
| 16:53 Romford R9 | A7 400m | 4 Woodcliff Tahiti 93p 21% > 1 Hannipaul Lecter 92p 20% > 6 Distant Diana 88p 19% | 5 Razldazl Tully 10/3 > 2 Aero Buster 7/2 > 1 Hannipaul Lecter 9/4 | ❌ | ❌ |
| 17:01 Monmore R9 | A3 480m | 2 Newinn Velvet 130p 45% > 4 Whisky Ava 81p 17% > 6 Aero Storm 76p 15% | 2 Newinn Velvet Evs > 5 Ballymac Bardo 10/3 > 1 Rackit Up Franco 15/8 | ✅ | ✅ |
| 17:12 Romford R10 | A10 400m | 4 Drovers Violet 110p 34% > 5 Sporting Aduri 109p 33% > 6 Tea Leaf Thor 61p 13% | 6 Tea Leaf Thor 5/1 > 4 Drovers Violet 5/6 > 2 Underground Debs 13/2 | ❌ | ✅ |
| 17:19 Monmore R10 | A4 480m | 1 Joes Luck 123p 35% > 2 Zenith Dazzler 120p 33% > 5 Zenith Hero 72p 13% | 2 Zenith Dazzler 10/1 > 1 Joes Luck 8/11 > 5 Zenith Hero 17/2 | ❌ | ✅ |
| 17:31 Romford R11 | A1 400m | 6 Romantic Romeo 98p 24% > 2 Crossfield Finn 96p 23% > 3 Heroic King 94p 22% | 5 Another Solution 3/1 > 6 Romantic Romeo 11/2 > 1 Lavan Jet 7/4 | ❌ | ❌ |
| 17:37 Monmore R11 | A4 480m | 1 Ballymac Reeves 96p 21% > 5 Longacres Jet 93p 20% > 4 Common Canter 87p 18% | 1 Ballymac Reeves 10/11 > 6 Ivy Hill Viper 9/4 > 4 Common Canter 16/1 | ✅ | ✅ |
| 17:49 Romford R12 | S1 575m | 5 Unmistakeable 135p 71% > 3 Yahoo Cleo 65p 18% > 4 Bushpark Cathal 44p 12% | 6 Kilbride Office Evs > 2 Teejays Chelms 4/1 > 1 Zenith Ottoman 9/1 | ❌ | ❌ |
| 17:57 Monmore R12 | A6 480m | 3 Aero Benny 112p 38% > 2 Moorstown Brae 98p 29% > 5 Longacres Bocko 78p 19% | 5 Longacres Bocko 2/1 > 1 Westway Kai 11/4 > 3 Aero Benny 11/10 | ❌ | ✅ |
| 18:08 Towcester R1 | A7 500m | 6 Moredramakirstie 95p 25% > 2 Cappa Gracie 91p 24% > 1 Parties Choice 81p 19% | 1 Parties Choice 7/1 > 6 Moredramakirstie 3/1 > 5 Camp Charlie 13/2 | ❌ | ✅ |
| 18:11 Star Pelaw R1 | A3 435m | 6 Cream Biscuit 129p 40% > 1 Millroad Rain 100p 22% > 4 Daring Poppy 99p 22% | 3 Blackstone Senna 2/1 > 4 Daring Poppy 9/2 > 1 Millroad Rain 15/8 | ❌ | ❌ |
| 18:14 Central Park R1 | D2 277m | 5 Double Parked 112p 33% > 3 Knockroe Lucy 87p 20% > 6 Speedy Bas 78p 17% | 5 Double Parked 10/3 > 3 Knockroe Lucy 11/2 > 1 Innfield Hunter 5/1 | ✅ | ✅ |
| 18:26 Towcester R2 | B2 460m | 3 Melbury Rocket 91p 32% > 2 Sovereign Tifosi 84p 28% > 4 Baran Tombstone 70p 21% | 5 Salthill Selby 15/8 > 4 Baran Tombstone 4/1 > 3 Melbury Rocket 7/2 | ❌ | ❌ |
| 18:29 Star Pelaw R2 | D5 245m | 3 Releaseyawiggle 96p 28% > 2 Philipstown Tomo 95p 27% > 5 Untold Franc 89p 24% | 2 Philipstown Tomo 10/1 > 1 Fruity Malibu 7/1 > 4 Fruity Bacardi 4/6 | ❌ | ✅ |
| 18:31 Central Park R2 | A2 491m | 1 Imokilly Arminta 114p 27% > 6 Harriestown Lee 99p 20% > 5 Earls Jester 93p 18% | 5 Earls Jester 2/1 > 1 Imokilly Arminta 7/2 > 6 Harriestown Lee 9/2 | ❌ | ✅ |
| 18:37 Sunderland R1 | A3 450m | 2 Tommys Picture 104p 25% > 6 Roanna Chance 103p 25% > 1 Timmys Duo 100p 24% | 1 Timmys Duo 9/4 > 2 Tommys Picture 10/3 > 6 Roanna Chance 5/4 | ❌ | ✅ |
| 18:42 Towcester R3 | A4 500m | 5 All About Rosie 121p 45% > 3 Gladys All Over 97p 27% > 2 Dunbolg Grove 68p 15% | 5 All About Rosie Evs > 1 Ernie Webb Mate 4/1 > 3 Gladys All Over 10/3 | ✅ | ✅ |
| 18:46 Star Pelaw R3 | A6 435m | 5 Glengiblin Bella 95p 25% > 6 Fruity Bullion 94p 25% > 4 Devon Lucky 94p 25% | 5 Glengiblin Bella 2/1 > 1 Rocking Skye 7/1 > 2 Footfield Angel 6/1 | ✅ | ✅ |
| 18:48 Central Park R3 | D3 277m | 5 Catunda Miley 98p 25% > 1 Princess Pipsie 90p 21% > 6 Pearces Turbo 84p 19% | 5 Catunda Miley 7/2 > 3 Stophers Pumpkin 13/8 > 4 Barnora Kerry 17/2 | ✅ | ✅ |
| 18:53 Sunderland R2 | A3 450m | 4 Pookies Ushuaia 124p 39% > 2 Untold Kava 95p 22% > 3 Deelish Rocky 76p 15% | 3 Deelish Rocky 7/2 > 1 Crossfield Harry 5/2 > 2 Untold Kava 9/4 | ❌ | ✅ |
| 18:59 Towcester R4 | S3 712m | 5 Antigua Bubble 117p 36% > 1 Hitthelids Stevo 105p 28% > 4 Inniskeen Flash 87p 20% | 4 Inniskeen Flash 10/3 > 5 Antigua Bubble 9/4 > 1 Hitthelids Stevo 9/2 | ❌ | ✅ |
| 19:04 Star Pelaw R4 | A5 435m | 6 Grouchos Benn 118p 38% > 2 Briar Lane Jim 107p 30% > 3 Ballinabola Syd 66p 13% | 6 Grouchos Benn 2/1 > 4 Mall Could Do 9/4 > 2 Briar Lane Jim 2/1 | ✅ | ✅ |
| 19:06 Central Park R4 | A1 491m | 6 Simon John 110p 34% > 3 Snowdon Mel 103p 29% > 5 Speedy Gojo Fast 92p 24% | 5 Speedy Gojo Fast 6/4 > 2 Bonville Betty 10/3 > 1 Our Girl Kels 3/1 | ❌ | ✅ |
| 19:11 Sunderland R3 | A2 450m | 6 Highview Exotic 124p 32% > 4 Parkfield Bella 105p 22% > 5 Amidus Call 88p 16% | 6 Highview Exotic 11/4 > 4 Parkfield Bella 4/9 > 3 Real Action 18/1 | ✅ | ✅ |
| 19:16 Towcester R5 | D4 270m | 1 Choices Jess 92p 27% > 4 Greencroft Rico 80p 21% > 5 Greencroft Ice 80p 21% | 1 Choices Jess 9/4 > 4 Greencroft Rico 11/4 > 2 Athy Town 4/1 | ✅ | ✅ |
| 19:22 Central Park R5 | D2 277m | 1 King Deano 101p 30% > 3 Pearces Rose 96p 28% > 5 Rydons Dream 78p 19% | 1 King Deano 8/13 > 3 Pearces Rose 5/1 > 5 Rydons Dream 20/1 | ✅ | ✅ |
| 19:24 Star Pelaw R5 | A2 435m | 6 Spy Master 118p 35% > 5 Trimmer Thunder 94p 22% > 2 Brassneck Usyk 75p 15% | 3 Imokilly Tara 6/5 > 4 Mcdara Bella 3/1 > 6 Spy Master 11/2 | ❌ | ❌ |
| 19:27 Sunderland R4 | A7 450m | 1 Donegal Cashout 109p 28% > 4 Kilteely Glory 99p 24% > 3 Dromulton Dream 76p 15% | 1 Donegal Cashout 11/4 > 3 Dromulton Dream 5/1 > 5 Corbrack Ryan 18/1 | ✅ | ✅ |
| 19:33 Towcester R6 | D2 270m | 3 Twilight Times 101p 27% > 6 Unknown Fever 86p 20% > 2 Peacock Express 76p 16% | 3 Twilight Times 3/1 > 2 Peacock Express 5/2 > 6 Unknown Fever 4/1 | ✅ | ✅ |
| 19:39 Central Park R6 | A1 491m | 5 Half Jarred 116p 32% > 6 Swift Dallas 107p 27% > 2 Kitmins Kate 96p 22% | 2 Kitmins Kate 3/1 > 4 Ballymac Pyramid 7/1 > 5 Half Jarred 10/11 | ❌ | ✅ |
| 19:42 Star Pelaw R6 | D1 245m | 5 Quivers View 115p 36% > 2 Wanted Louise 89p 22% > 4 Coolavannydelboy 87p 21% | 2 Wanted Louise 10/11 > 3 Dairyland Champ 14/1 > 5 Quivers View 5/4 | ❌ | ✅ |
| 19:44 Sunderland R5 | A4 450m | 3 Up From Eskragh 104p 27% > 5 Aughabeg Glory 97p 24% > 1 Happywood 88p 20% | 1 Happywood 11/4 > 2 Mustang Titan 15/8 > 4 Ballyquin Izzy 3/1 | ❌ | ✅ |
| 19:49 Towcester R7 | B3 460m | 2 Trapstyle Bluey 144p 46% > 3 Slick Suir 89p 15% > 1 Salthill Joker 81p 13% | 3 Slick Suir 2/1 > 4 Tall Trees 15/2 > 5 Kranky Paddy 9/2 | ❌ | ✅ |
| 19:56 Central Park R7 | D1 277m | 4 Echo Milan 125p 41% > 5 Keefill Zeus 98p 24% > 6 Swift Michael 93p 22% | 4 Echo Milan 7/2 > 6 Swift Michael 7/4 > 1 Lady Kitty 13/2 | ✅ | ✅ |
| 19:58 Star Pelaw R7 | D2 245m | 2 Violets Girl 107p 28% > 4 Society Scary 106p 27% > 3 Enchanting Tommy 83p 17% | 2 Violets Girl 6/4 > 5 Get Thumper 7/1 > 4 Society Scary 5/1 | ✅ | ✅ |
| 20:01 Sunderland R6 | HP 450m | 6 Listen Tilly 41p 35% > 3 Zari Wild 6p 17% > 5 Mustang Poppy 5p 17% | 3 Zari Wild 9/4 > 6 Listen Tilly 8/13 > 1 Laurens Bella 12/1 | ❌ | ✅ |
| 20:07 Towcester R8 | D3 270m | 6 Marians Hero 100p 32% > 1 Choices Bev 86p 24% > 4 Trapstyle Grumpy 71p 18% | 4 Trapstyle Grumpy 2/1 > 6 Marians Hero 11/10 > 2 Holmleigh Julie 13/2 | ❌ | ✅ |
| 20:13 Central Park R8 | A3 491m | 6 Roaming Polly 118p 32% > 5 Notorious Sue 112p 28% > 1 Swervetheissue 85p 16% | 2 Rallying Lucy 5/2 > 6 Roaming Polly 5/2 > 1 Swervetheissue 13/2 | ❌ | ❌ |
| 20:16 Star Pelaw R8 | A3 435m | 2 Ma Darlin 110p 33% > 4 Fruity Aye Aye 105p 31% > 5 Mossend Jan 90p 23% | 5 Mossend Jan Evs > 2 Ma Darlin 15/8 > 4 Fruity Aye Aye 10/3 | ❌ | ✅ |
| 20:19 Sunderland R7 | A8 450m | 4 Debbies Hope 113p 41% > 6 Freeway Sky 100p 31% > 3 Westforth Lynett 60p 14% | 3 Westforth Lynett 11/4 > 4 Debbies Hope 6/5 > 1 Balmoral Hollie 5/1 | ❌ | ✅ |
| 20:24 Towcester R9 | B5 460m | 5 Hitthelids Bono 101p 28% > 1 Canvas Beauty 90p 22% > 4 Rockstar Zoey 79p 18% | 1 Canvas Beauty 15/8 > 5 Hitthelids Bono 11/8 > 2 Deelish Lily 11/2 | ❌ | ✅ |
| 20:31 Central Park R9 | D1 277m | 6 Chelms Lambo 109p 30% > 5 Cloheena Bully 92p 21% > 4 Ask Julie 80p 17% | 6 Chelms Lambo 9/4 > 1 Bumble Brie 7/2 > 3 Snowdon Clyde 8/1 | ✅ | ✅ |
| 20:34 Star Pelaw R9 | A4 435m | 6 Haywards Ava 131p 50% > 2 Cornforth Mist 98p 26% > 1 Glengiblin Dave 73p 16% | 6 Haywards Ava 7/4 > 2 Cornforth Mist 5/6 > 4 Wor Bobbie 10/1 | ✅ | ✅ |
| 20:36 Sunderland R8 | A1 450m | 3 Charlottes Hope 115p 30% > 2 Hollyhill Hunter 95p 20% > 4 Ballymac Deboss 86p 17% | 1 Highmeadow Henry 6/1 > 6 Brother Patrick 6/4 > 3 Charlottes Hope 7/1 | ❌ | ❌ |
| 20:41 Towcester R10 | A8 500m | 5 Toems Model 118p 32% > 1 Hitthelids Miley 109p 26% > 6 Hitthelids Kaley 97p 21% | 5 Toems Model 13/8 > 4 Ambys Princess 9/1 > 1 Hitthelids Miley 6/4 | ✅ | ✅ |
| 20:47 Central Park R10 | A3 491m | 5 Greatdown Lad 134p 80% > 6 Jaguar Enable 64p 20% > 1 Harlequin Cindy 0p 0% | 1 Harlequin Cindy 4/1 > 3 Noire Bella 6/5 > 5 Greatdown Lad 5/2 | ❌ | ✅ |
| 20:54 Sunderland R9 | A6 450m | 1 Wishful Nancy 104p 26% > 4 Boozed Trouble 100p 24% > 5 Flying Bocko 75p 14% | 4 Boozed Trouble 5/4 > 3 Balmoral Ada 4/1 > 1 Wishful Nancy 5/2 | ❌ | ✅ |
| 20:59 Towcester R11 | B5 460m | 1 Trapstyle Bunny 96p 25% > 4 Hitthelids Kiley 92p 23% > 5 Pullinamixer 80p 18% | 1 Trapstyle Bunny 7/1 > 5 Pullinamixer 7/1 > 4 Hitthelids Kiley 6/4 | ✅ | ✅ |
| 21:04 Central Park R11 | D1 277m | 3 Yassoo Gee One 113p 44% > 2 Swift Vacation 89p 27% > 1 Snowdon Bonnie 61p 15% | 5 Bonville Secret 13/2 > 1 Snowdon Bonnie 11/2 > 2 Swift Vacation 7/2 | ❌ | ❌ |
| 21:11 Sunderland R10 | A4 450m | 3 Burkos Wicked 112p 26% > 6 False Witness 111p 26% > 4 Reagrove Remy 84p 15% | 2 Reneas Boy 15/8 > 1 Nellys Magoo 13/2 > 4 Reagrove Remy 7/2 | ❌ | ❌ |
| 21:16 Towcester R12 | B4 460m | 3 Droopys Mikayla 111p 33% > 4 Vinies Pet 77p 17% > 5 Fabulous Maudie 75p 16% | 2 Gurtnacrehy Noah 11/2 > 5 Fabulous Maudie 9/2 > 4 Vinies Pet 3/1 | ❌ | ❌ |
| 21:23 Central Park R12 | A1 491m | 2 Millbank Rocco 132p 42% > 1 Insane Cuddles 100p 22% > 5 Speedy Simone 92p 19% | 6 Devonshire Ace 12/1 > 3 Bonvillefavorite 15/8 > 1 Insane Cuddles 7/2 | ❌ | ❌ |
| 21:28 Sunderland R11 | A5 450m | 3 Dairyland Maeve 118p 36% > 1 Black Rikke 99p 24% > 2 Moonveen Hijack 76p 15% | 5 Donishall Ring 5/2 > 3 Dairyland Maeve 5/2 > 1 Black Rikke 3/1 | ❌ | ❌ |
| 21:46 Sunderland R12 | A6 450m | 2 Groovy Ellie 103p 24% > 6 Grouchos Luigi 102p 24% > 4 Dashing Elvis 85p 17% | 2 Groovy Ellie 7/1 > 5 Sarahs Hope 16/1 > 6 Grouchos Luigi 5/4 | ✅ | ✅ |
| 10:32 Harlow R1 | A7 415m | 2 Fenview Luca 128p 38% > 6 Front Boo 82p 15% > 5 Cofam Tiger 81p 15% | 6 Front Boo 9/4 > 1 Havana Belle 7/4 > 5 Cofam Tiger 11/4 | ❌ | ✅ |
| 10:48 Harlow R2 | D5 238m | 5 Likely Lads 90p 23% > 1 Kicking Bird 86p 21% > 4 Traptoline Elena 86p 21% | 1 Kicking Bird 6/4 > 5 Likely Lads 4/1 > 3 Salems Sangria 10/3 | ❌ | ✅ |
| 10:57 Kilkenny R1 | A6 480m | 4 Feed Me Cadburys 101p 22% > 6 Kits Smacker 93p 19% > 5 One Barney 92p 19% | 5 One Barney 3/1 > 6 Kits Smacker 7/2 > 4 Feed Me Cadburys 2/1 | ❌ | ✅ |
| 11:03 Monmore R1 | D4 264m | 4 Miss You Lou 97p 28% > 1 Whisky Time 90p 25% > 5 Slipalong Lotto 89p 24% | 4 Miss You Lou 4/11 > 6 Whisky Insta 9/1 > 5 Slipalong Lotto 7/2 | ✅ | ✅ |
| 11:04 Harlow R3 | A6 415m | 5 Blundel Croia 103p 29% > 4 Spring Thing 96p 25% > 2 Moaning Martini 87p 21% | 1 Blue Gemstone 7/1 > 6 Moaning Mojito 9/4 > 2 Moaning Martini 4/1 | ❌ | ❌ |
| 11:09 Nottingham R1 | A2 500m | 1 Churchill Boy 128p 37% > 3 Saleen Swan 115p 29% > 5 Mallogs Miley 86p 16% | 3 Saleen Swan 5/2 > 2 Pennylane Ya Ya 6/1 > 5 Mallogs Miley 11/4 | ❌ | ✅ |
| 11:13 Kilkenny R2 | A5 480m | 4 Hillroad Melia 133p 40% > 1 Crossleigh Janey 86p 16% > 5 No Revolut 78p 13% | 5 No Revolut 3/1 > 3 One Dothat 4/1 > 4 Hillroad Melia 9/4 | ❌ | ✅ |
| 11:14 Kinsley R1 | D4 268m | 6 Twoshookmen 129p 45% > 1 Markstreet Barry 110p 31% > 4 Romantic Ben 48p 9% | 6 Twoshookmen 4/1 > 2 Catunda Nova 7/2 > 1 Markstreet Barry 5/4 | ✅ | ✅ |
| 11:19 Monmore R2 | A10 480m | 3 Blue Woody 121p 42% > 5 Swift Style 81p 19% > 6 Chilledout Chick 69p 15% | 4 Swift Jam 10/3 > 3 Blue Woody 4/6 > 1 Tommys Luna 5/1 | ❌ | ❌ |
| 11:21 Harlow R4 | D5 238m | 2 Comer Canal 123p 45% > 5 Battle Matty 66p 14% > 6 Darver Casemiro 66p 14% | 4 Edanmount Lady 2/1 > 5 Battle Matty 4/1 > 2 Comer Canal 7/2 | ❌ | ❌ |
| 11:25 Nottingham R2 | A3 500m | 6 Loxleys Wildcat 102p 22% > 5 Kinielty Bex 100p 22% > 3 Mossrich Sally 99p 21% | 5 Kinielty Bex 9/2 > 3 Mossrich Sally 6/4 > 6 Loxleys Wildcat 11/4 | ❌ | ✅ |
| 11:29 Kilkenny R3 | A5 480m | 5 Foulkscourt Pet 123p 31% > 1 Giddyup Joe 103p 21% > 4 Ballygur Michael 95p 18% | 5 Foulkscourt Pet 5/2 > 1 Giddyup Joe 3/1 > 3 Feed Me Cupcakes 9/4 | ✅ | ✅ |
| 11:30 Kinsley R2 | A8 462m | 6 Alno Duke 111p 33% > 2 Hazelgrove Flash 95p 24% > 5 Coolavanny Nano 70p 15% | 6 Alno Duke 2/1 > 2 Hazelgrove Flash 11/4 > 5 Coolavanny Nano 11/2 | ✅ | ✅ |
| 11:36 Monmore R3 | D3 264m | 1 Beating Statues 127p 42% > 5 Kittys Shop 74p 14% > 3 Velvet Fernando 71p 13% | 4 Dapper Addy 9/2 > 3 Velvet Fernando 9/4 > 5 Kittys Shop 11/2 | ❌ | ❌ |
| 11:38 Harlow R5 | A4 415m | 6 Salems Amaretto 137p 50% > 5 Swift Opel 90p 19% > 3 Miss Pepsi 72p 13% | 6 Salems Amaretto 4/11 > 3 Miss Pepsi 8/1 > 5 Swift Opel 11/2 | ✅ | ✅ |
| 11:41 Nottingham R3 | A6 500m | 6 Westfield Rosie 125p 37% > 2 Millroad Mystery 86p 17% > 4 Alien Emma 82p 15% | 6 Westfield Rosie 5/6 > 5 Loco Les 11/1 > 3 Furcombe Hall 6/1 | ✅ | ✅ |
| 11:45 Kilkenny R4 | A7 480m | 2 Kiltegan Shiv 119p 33% > 4 Hillroad Belle 93p 20% > 5 Abigails Magpie 78p 15% | 6 Meggy Munch 6/1 > 2 Kiltegan Shiv 9/4 > 3 Diddley Doda 5/1 | ❌ | ❌ |
| 11:46 Kinsley R3 | A6 462m | 5 Fridays Finn 118p 39% > 2 Tomahurra Winter 110p 34% > 4 Hazelgrove Raven 82p 19% | 4 Hazelgrove Raven 9/4 > 1 Flyers Lemon 7/2 > 3 Snazzy Roadwheel 3/1 | ❌ | ✅ |
| 11:52 Monmore R4 | A10 480m | 5 Flyhigh Spinner 137p 45% > 6 Butterbean 90p 18% > 3 Whats Up Mac 90p 18% | 6 Butterbean 7/4 > 3 Whats Up Mac 4/1 > 2 Bombay Lucky 28/1 | ❌ | ✅ |
| 11:54 Harlow R6 | A7 415m | 1 Mykindaguy 109p 32% > 4 Tiermana Sally 105p 29% > 6 Castlehill Jet 84p 19% | 3 Pearseys Dasher 9/2 > 4 Tiermana Sally 3/1 > 6 Castlehill Jet 10/11 | ❌ | ❌ |
| 11:58 Nottingham R4 | A4 500m | 5 Wolf Midnight 107p 27% > 3 Unlikely Tom 85p 17% > 4 Thats No Joke 83p 17% | 5 Wolf Midnight 9/2 > 2 Salacres Pip 5/2 > 3 Unlikely Tom 11/8 | ✅ | ✅ |
| 12:03 Kinsley R4 | D3 268m | 5 Deecee Phoenix 109p 31% > 1 Da Boy Frank 89p 21% > 3 Russian Doctor 79p 17% | 1 Da Boy Frank 6/5 > 5 Deecee Phoenix 11/2 > 2 Fire Wind 11/4 | ❌ | ✅ |
| 12:04 Kilkenny R5 | A6 480m | 2 Hillroad Bandit 118p 32% > 1 Abigails Pal 91p 19% > 4 Kevinsfort Gun 88p 18% | 2 Hillroad Bandit 11/8 > 3 Ratchies Dancer 6/1 > 5 Scotrath Wiseone 10/1 | ✅ | ✅ |
| 12:09 Monmore R5 | D4 264m | 3 Flyhigh Bel Air 116p 39% > 2 Aero Zanzibar 93p 25% > 6 Aero Sonny 69p 15% | 6 Aero Sonny 11/4 > 3 Flyhigh Bel Air 10/11 > 4 Cazzers Margo 11/2 | ❌ | ✅ |
| 12:12 Harlow R7 | D3 238m | 5 Moaning Gabriel 117p 49% > 4 Sloyans Ace 71p 19% > 3 Very Busy 68p 18% | 3 Very Busy 8/1 > 1 Headford Cooper 7/2 > 4 Sloyans Ace 10/1 | ❌ | ✅ |
| 12:14 Nottingham R5 | A5 500m | 3 Swift Lama 109p 26% > 6 Macash Rose 107p 24% > 4 Hollys Magic 101p 22% | 4 Hollys Magic 9/4 > 6 Macash Rose 5/2 > 2 Platinum Honey 7/2 | ❌ | ✅ |
| 12:20 Kinsley R5 | A5 462m | 3 Ninja Berkley 135p 46% > 4 Crossfield Nora 99p 22% > 1 Zebedee Paphos 82p 16% | 5 Sporting Buchan 3/1 > 1 Zebedee Paphos 9/2 > 3 Ninja Berkley 5/6 | ❌ | ❌ |
| 12:21 Kilkenny R6 | A7 480m | 4 Barra Sapphire 100p 25% > 3 Scotrath Star 97p 24% > 2 Giddyup Tess 75p 15% | 4 Barra Sapphire 11/4 > 1 Ratchies Maddie 11/8 > 3 Scotrath Star 7/2 | ✅ | ✅ |
| 12:26 Monmore R6 | A9 480m | 4 Longacres Bigtee 115p 35% > 3 Sugar Gold 98p 25% > 2 Ropewalk Star 85p 19% | 4 Longacres Bigtee 11/10 > 1 Lady Luck 10/1 > 6 Final Fernandes 5/1 | ✅ | ✅ |
| 12:29 Harlow R8 | A7 415m | 2 Soggy Runner 89p 21% > 1 Budge Up 87p 20% > 6 Classic Lisa 84p 18% | 6 Classic Lisa 10/3 > 2 Soggy Runner Evs > 1 Budge Up 10/3 | ❌ | ✅ |
| 12:31 Nottingham R6 | A4 500m | 2 Sky Blue Jeff 112p 29% > 1 Ballymac Selma 96p 21% > 5 Lavender Blue 83p 16% | 3 Salacres Prodigy 3/1 > 2 Sky Blue Jeff 16/1 > 1 Ballymac Selma 15/8 | ❌ | ❌ |
| 12:37 Kinsley R6 | A5 462m | 6 Revilo Eagle 103p 30% > 1 Jennywins 100p 27% > 3 Scorching Desert 74p 16% | 1 Jennywins 9/4 > 2 Glenbrookdiamond 9/4 > 5 Ventry Oracle 5/2 | ❌ | ✅ |
| 12:38 Kilkenny R7 | A7 480m | 4 Ring Bridget 109p 29% > 2 Kits Choice 101p 24% > 6 Comer Margo 82p 17% | 5 Deckos Cloe 13/2 > 1 Abigails Alfie 8/1 > 4 Ring Bridget 5/2 | ❌ | ❌ |
| 12:42 Monmore R7 | D4 264m | 4 Vixons Vanilla 121p 37% > 3 Vixons Cruise 120p 36% > 2 Stormy Bonito 69p 13% | 4 Vixons Vanilla 4/5 > 3 Vixons Cruise 10/11 > 2 Stormy Bonito 20/1 | ✅ | ✅ |
| 12:46 Harlow R9 | A5 415m | 1 Hollywell Orchid 122p 40% > 3 Moaning Tom 96p 24% > 4 Jayar Rogue 83p 18% | 4 Jayar Rogue 2/1 > 1 Hollywell Orchid 11/4 > 2 Old Fort Oak 8/1 | ❌ | ✅ |
| 12:48 Nottingham R7 | A3 500m | 4 Skyfall Orna 103p 35% > 2 Whoops Larry 93p 28% > 5 Droopys Treat 77p 21% | 3 Salacres Sahara 4/1 > 2 Whoops Larry 9/4 > 5 Droopys Treat 5/1 | ❌ | ❌ |
| 12:53 Kinsley R7 | D3 268m | 6 Darbys Bud 101p 34% > 4 Swift Loch 99p 33% > 3 Mingdrum Focus 71p 19% | 6 Darbys Bud 15/8 > 2 Coastal Fever 5/2 > 5 Glenvale Dave 7/2 | ✅ | ✅ |
| 12:54 Kilkenny R8 | A7 480m | 5 Chiltern Emmie 113p 29% > 4 Quattro Molly 110p 27% > 6 One Lulu 78p 14% | 4 Quattro Molly 100/30 > 6 One Lulu 100/30 > 1 Charming Prince 5/2 | ❌ | ✅ |
| 12:59 Monmore R8 | A7 480m | 6 El Barno Blitz 110p 33% > 2 Aero Greatest 98p 26% > 1 Cazzers Bassey 79p 18% | 1 Cazzers Bassey 5/2 > 2 Aero Greatest 3/1 > 3 Hawkfield Zoey 7/4 | ❌ | ✅ |
| 13:03 Harlow R10 | D5 238m | 6 Olwinn Jackson 117p 39% > 5 Market 91p 23% > 1 Salems Anise 76p 17% | 5 Market 9/4 > 6 Olwinn Jackson 9/4 > 2 Oak Grove Thor 25/1 | ❌ | ✅ |
| 13:06 Nottingham R8 | A5 500m | 3 Newland Bear 115p 29% > 5 Clonlost Deedee 101p 22% > 6 Dynamite Blue 87p 17% | 3 Newland Bear 11/4 > 5 Clonlost Deedee 15/8 > 2 Inclement Dream 12/1 | ✅ | ✅ |
| 13:11 Kinsley R8 | A6 462m | 3 Golan Hazel 118p 44% > 6 Da Maureens Star 84p 22% > 5 Mandeville Mist 74p 19% | 2 Highview Arrow 3/1 > 3 Golan Hazel 10/3 > 5 Mandeville Mist 6/4 | ❌ | ❌ |
| 13:12 Kilkenny R9 | A6 480m | 3 Kiltegan Lucy 114p 27% > 2 Field Lane 100p 21% > 6 Feed Me Whiskey 94p 18% | 1 Comer Sky 9/2 > 5 Max Treasure 9/2 > 4 Cashel Bob 100/30 | ❌ | ❌ |
| 13:16 Monmore R9 | D4 264m | 3 Yama Chicken 98p 36% > 6 Mucky Danno 86p 28% > 5 Killimor Canya 73p 22% | 3 Yama Chicken 8/11 > 4 Exhilarated 12/1 > 2 Elderberry Mhysa 8/1 | ✅ | ✅ |
| 13:19 Harlow R11 | A7 415m | 3 Ruadhans Boy 103p 30% > 4 Catunda Harrison 97p 26% > 1 Tally Ho Rogue 82p 19% | 3 Ruadhans Boy 9/4 > 1 Tally Ho Rogue 3/1 > 2 Moaning Digger 11/2 | ✅ | ✅ |
| 13:21 Nottingham R9 | A7 500m | 4 Wolf Flare 125p 39% > 6 Bub Huddy 116p 33% > 1 Millroad Heidi 64p 12% | 6 Bub Huddy 2/1 > 3 Burrows Conquer 12/1 > 1 Millroad Heidi 12/1 | ❌ | ✅ |
| 13:26 Kinsley R9 | A8 462m | 2 Caras Silverlady 100p 31% > 5 Teddys Beauty 99p 31% > 4 Swift Salem 97p 30% | 3 Killieford Remei 11/4 > 4 Swift Salem 4/1 > 2 Caras Silverlady 4/5 | ❌ | ❌ |
| 13:29 Kilkenny R10 | A5 480m | 6 Cashel Blue Boy 91p 20% > 5 Kiltegansurprise 89p 20% > 1 Jackis Knight 87p 19% | 4 Ring Jay Kay 3/1 > 6 Cashel Blue Boy 9/4 > 5 Kiltegansurprise 6/1 | ❌ | ❌ |
| 13:31 Monmore R10 | S4 630m | 5 Aero Deploy 135p 57% > 3 Flying Calvn 96p 26% > 6 Speedy Dog 48p 10% | 1 Marinas Victoria 8/11 > 5 Aero Deploy 10/3 > 2 Sugar Rose 6/1 | ❌ | ❌ |
| 13:36 Nottingham R10 | B4 480m | 6 Bredinthe Purple 103p 48% > 1 Ruths Lass 83p 32% > 2 Dower Holly 58p 20% | 1 Ruths Lass 11/8 > 2 Dower Holly 11/2 > 5 Salacres Lanark 9/2 | ❌ | ✅ |
| 13:37 Harlow R12 | D4 238m | 5 Jamaica Smiles 116p 36% > 3 Doreens Poppy 73p 16% > 1 Moaning Thelma 71p 15% | 5 Jamaica Smiles 15/8 > 1 Moaning Thelma 9/4 > 3 Doreens Poppy 7/2 | ✅ | ✅ |
| 13:41 Kinsley R10 | D5 268m | 6 Swift Perry 113p 33% > 2 Crystal Twodots 92p 22% > 4 Westfield Ramfis 86p 19% | 6 Swift Perry 3/1 > 2 Crystal Twodots 3/1 > 1 She Will Do 7/2 | ✅ | ✅ |
| 13:46 Monmore R11 | A10 480m | 3 Hillend Rachel 101p 29% > 5 Roulette 96p 26% > 1 Deelish Jerry 92p 24% | 3 Hillend Rachel 11/10 > 4 Sugar Request 10/1 > 2 Freyas Fancy 10/1 | ✅ | ✅ |
| 13:47 Kilkenny R11 | A7 480m | 5 Scotrath Bleu 113p 29% > 2 Chiltern Jasmine 107p 25% > 6 A Lucky Rover 83p 16% | 2 Chiltern Jasmine 9/4 > 4 Sum It Up 6/1 > 6 A Lucky Rover 2/1 | ❌ | ✅ |
| 13:49 Valley R1 | D6 260m | 1 Afan Louie 96p 29% > 3 Tobergal Denise 94p 27% > 4 Dry Morning 82p 21% | 1 Afan Louie Evs > 5 Hawkfield Zippy 6/1 > 3 Tobergal Denise 3/1 | ✅ | ✅ |
| 13:52 Nottingham R11 | A2 500m | 5 Roanna Grout 123p 31% > 4 Headford Tara 98p 19% > 3 Hollywell Flint 91p 16% | 3 Hollywell Flint 3/1 > 2 Basaljett 10/3 > 4 Headford Tara 9/4 | ❌ | ✅ |
| 13:54 Harlow R13 | A7 415m | 4 Da Danna 102p 28% > 1 Swift Waffle 100p 27% > 3 Townsend Peggy 91p 22% | 2 Salems Banshee 11/4 > 4 Da Danna 6/5 > 1 Swift Waffle 7/2 | ❌ | ❌ |
| 13:58 Kinsley R11 | A7 462m | 3 Catunda Mila 117p 43% > 5 Backdrop 98p 30% > 1 Millroad Fifi 59p 14% | 4 Ballintuber Eve 5/1 > 1 Millroad Fifi 4/1 > 5 Backdrop 13/8 | ❌ | ❌ |
| 14:03 Kilkenny R12 | A7 480m | 6 Scotchrath Diva 118p 30% > 3 Abigails Duke 107p 24% > 2 Chiltern Stella 91p 17% | 6 Scotchrath Diva 7/2 > 3 Abigails Duke 6/4 > 4 Gerrys The Man 6/1 | ✅ | ✅ |
| 14:04 Monmore R12 | D4 264m | 4 Caseys World 118p 39% > 1 Longacres Senna 95p 25% > 2 Glavin Wild 76p 17% | 2 Glavin Wild 11/4 > 1 Longacres Senna 8/13 > 4 Caseys World 7/2 | ❌ | ✅ |
| 14:08 Valley R2 | D5 260m | 2 Indian Night 96p 25% > 6 Mohican Carly 83p 19% > 5 Breffni Tina 78p 17% | 5 Breffni Tina 1/2 > 6 Mohican Carly 5/2 > 4 Flomur Fiona 8/1 | ❌ | ✅ |
| 14:09 Nottingham R12 | A3 500m | 3 Darley Fatty 107p 29% > 1 Puckane Emma 102p 26% > 6 Honeyhill Olivia 83p 18% | 6 Honeyhill Olivia 10/3 > 1 Puckane Emma 11/4 > 2 Lynnia Queen 15/2 | ❌ | ✅ |
| 14:11 Harlow R14 | D5 238m | 6 Absconder 96p 25% > 1 Brosna Star 85p 20% > 4 Crying Jonesy 78p 18% | 6 Absconder 11/8 > 5 Dynamic Logan 7/1 > 1 Brosna Star 5/1 | ✅ | ✅ |
| 14:14 Kinsley R12 | A7 462m | 5 Crystal Xena 121p 37% > 2 Crystal Ranger 113p 32% > 4 Zaconey Venus 74p 15% | 5 Crystal Xena 4/6 > 6 Bells Meadow 14/1 > 2 Crystal Ranger 13/2 | ✅ | ✅ |
| 14:23 Hove R1 | A4 500m | 4 Marvellous Mabel 98p 26% > 1 Westwind Ace 84p 20% > 3 Outdoor Molly 84p 20% | 5 Rickys Gunner 2/1 > 4 Marvellous Mabel 9/2 > 3 Outdoor Molly 4/1 | ❌ | ❌ |
| 14:26 Valley R3 | D3 260m | 4 No Dont Panic 114p 32% > 2 Bale Out Lucy 90p 20% > 1 Country Skipper 90p 20% | 6 Ballyhealy Zip 8/13 > 4 No Dont Panic 5/4 > 5 Trionas Destiny 14/1 | ❌ | ❌ |
| 14:29 Newcastle R1 | A7 480m | 6 Crokers Mimi 111p 29% > 4 Do It Zara 98p 22% > 3 Velocity Daisy 83p 16% | 2 Billys Baker 15/8 > 1 Alnwick Abby 4/1 > 6 Crokers Mimi 13/2 | ❌ | ❌ |
| 14:33 Doncaster R1 | A1 483m | 6 Bombay Fantasy 149p 53% > 3 Droopys Halley 84p 14% > 4 Ivy Hill Stella 82p 14% | 6 Bombay Fantasy 1/3 > 1 Ferryforth Cody 8/1 > 4 Ivy Hill Stella 9/2 | ✅ | ✅ |
| 14:36 Sunderland R1 | A2 450m | 1 Zesty Raspberry 113p 31% > 6 Kilwest Joss 95p 21% > 3 Knockduff Boss 83p 17% | 3 Knockduff Boss 3/1 > 6 Kilwest Joss 11/8 > 4 Marchon Kittymae 7/2 | ❌ | ✅ |
| 14:41 Hove R2 | D1 285m | 2 Why So Blue 103p 33% > 6 Oziblue 79p 20% > 3 Highfield Lass 71p 18% | 5 Breakout Bullet 3/1 > 6 Oziblue 3/1 > 3 Highfield Lass 9/1 | ❌ | ❌ |
| 14:44 Valley R4 | A6 460m | 5 Roanna Jack 126p 38% > 4 Ballyregan Niamh 115p 30% > 2 Ballinabola Phil 71p 12% | 1 Sawpit Stanley 15/8 > 5 Roanna Jack 7/4 > 3 Pure Panfila 20/1 | ❌ | ❌ |
| 14:48 Newcastle R2 | A4 480m | 3 Greenwell Tessa 97p 21% > 5 Fabulous Kira 96p 20% > 1 Swish Swish Bish 94p 20% | 3 Greenwell Tessa 6/5 > 4 Hollywell Candy 9/4 > 1 Swish Swish Bish 15/2 | ✅ | ✅ |
| 14:52 Doncaster R2 | B1 450m | 3 Cockney Donaghey 129p 54% > 2 Stoney Bono 82p 21% > 4 Soapy Bubbles 58p 13% | 2 Stoney Bono 6/5 > 3 Cockney Donaghey 7/1 > 6 Two Headcases 5/2 | ❌ | ✅ |
| 14:54 Sunderland R2 | HP 450m | 5 Millies Wood 104p 42% > 6 Shinjim Magic 102p 41% > 4 Marwood Magic 40p 12% | 1 Neon Blinder 15/8 > 5 Millies Wood 11/8 > 4 Marwood Magic 10/3 | ❌ | ❌ |
| 15:01 Hove R3 | A4 500m | 1 Cloud Blue 119p 32% > 3 Rory The Arb 91p 19% > 5 Roses Dapper 76p 14% | 4 Silverhill Ducky 5/2 > 1 Cloud Blue 5/2 > 2 Clairkeith Penny 9/4 | ❌ | ❌ |
| 15:03 Valley R5 | D5 260m | 4 Roseberry Beanri 117p 47% > 5 Mid West Daisy 82p 23% > 2 Halfway Tiger 76p 21% | 5 Mid West Daisy 6/1 > 3 Evening Blues 11/10 > 4 Roseberry Beanri 6/4 | ❌ | ✅ |
| 15:07 Newcastle R3 | A5 480m | 1 Private Express 103p 25% > 6 Alright Alright 101p 24% > 5 Canny Orla 79p 16% | 2 Blackhouse Cat 4/1 > 3 Annies Wildcat 9/4 > 5 Canny Orla 9/2 | ❌ | ❌ |
| 15:11 Doncaster R3 | D2 275m | 2 Canya Tick 115p 39% > 3 Cockneys Shearer 83p 21% > 5 Natural Clover 80p 19% | 1 Another Phoenix Evs > 2 Canya Tick 11/8 > 5 Natural Clover 5/1 | ❌ | ❌ |
| 15:13 Sunderland R3 | A8 450m | 2 Whitburn Jolly 100p 28% > 5 Ravens Girl 87p 22% > 1 Devon Dash 85p 21% | 2 Whitburn Jolly 11/4 > 3 Linton Diva 11/2 > 1 Devon Dash 5/4 | ✅ | ✅ |
| 15:19 Hove R4 | A3 500m | 5 Kamikaze Star 140p 42% > 1 Romeo Havok 88p 15% > 6 Punkrock Mercury 80p 13% | 5 Kamikaze Star 7/2 > 3 Wee Miss Badger 9/2 > 2 Swift Zane 15/2 | ✅ | ✅ |
| 15:22 Valley R6 | D4 260m | 3 Baggios Gizmo 109p 34% > 5 My Little Farmer 107p 33% > 4 Mohican Ramsey 62p 13% | 3 Baggios Gizmo Ev > 5 My Little Farmer 5/6 > 2 Crokers Lisa 5/1 | ✅ | ✅ |
| 15:26 Newcastle R4 | HP 640m | 6 Fabulous Myoki 6p 20% > 4 Anglesey Savana 6p 20% > 2 Days Lashing 5p 20% | 3 Slippy Poppy 9/4 > 4 Anglesey Savana 4/1 > 2 Days Lashing 12/1 | ❌ | ❌ |
| 15:29 Doncaster R4 | D3 275m | 3 Duggies Donny 103p 28% > 5 Archies Gamble 98p 25% > 4 Cockneys Shiloh 80p 17% | 1 Maybe Sydney 7/2 > 4 Cockneys Shiloh 10/3 > 3 Duggies Donny 2/1 | ❌ | ❌ |
| 15:32 Sunderland R4 | A4 450m | 4 Donegal Tiara 124p 37% > 3 My Solitude 110p 28% > 6 Ridgemount Ruth 84p 17% | 2 Strike It Freya 11/4 > 5 Hollyhill Wolfe 10/1 > 4 Donegal Tiara 8/1 | ❌ | ❌ |
| 15:38 Hove R5 | A5 500m | 3 Au Revoir 93p 25% > 4 Pomba Alan 84p 21% > 5 Swift Vest 82p 20% | 4 Pomba Alan 11/8 > 1 Lose Control 3/1 > 5 Swift Vest 13/2 | ❌ | ✅ |
| 15:41 Valley R7 | D4 260m | 5 Cill Dubh Cohal 94p 29% > 3 Crokers Emily 80p 22% > 2 Kippagh Epic 77p 20% | 5 Cill Dubh Cohal 9/4 > 2 Kippagh Epic 6/5 > 4 Hawkfield Jasmin 9/2 | ✅ | ✅ |
| 15:44 Newcastle R5 | A4 480m | 6 Crokers Luna 127p 34% > 1 Tyne Tees Richie 94p 18% > 2 So Its Lillie 90p 16% | 2 So Its Lillie 5/2 > 6 Crokers Luna 9/4 > 5 Alnwick Tornado 5/1 | ❌ | ✅ |
| 15:49 Doncaster R5 | D3 275m | 1 Abigails Sunny 94p 25% > 6 Cockneys Gunner 86p 22% > 3 Theresas Diamond 75p 17% | 6 Cockneys Gunner 4/1 > 1 Abigails Sunny 4/1 > 2 Hazelhill Breeze 9/4 | ❌ | ✅ |
| 15:51 Sunderland R5 | A6 450m | 5 Autumn Meadow 106p 29% > 6 Gemmas Hope 99p 25% > 3 Rosstemple Ben 92p 22% | 4 Hawkfield Torino 9/4 > 3 Rosstemple Ben 2/1 > 5 Autumn Meadow 10/3 | ❌ | ❌ |
| 15:57 Hove R6 | D2 285m | 4 Gin For Lisa 140p 55% > 6 Miss Swift 68p 13% > 5 Barley Mo 62p 12% | 5 Barley Mo 2/1 > 6 Miss Swift 6/1 > 3 Mustang Abigail 7/1 | ❌ | ✅ |
| 15:59 Valley R8 | A5 460m | 5 Memories Clash 117p 28% > 1 Sawpit Seagull 106p 23% > 4 Mossend Bute 102p 21% | 1 Sawpit Seagull 6/4 > 2 Tra Bhui 8/1 > 4 Mossend Bute Evs | ❌ | ✅ |
| 16:03 Newcastle R6 | A6 480m | 4 Rowington Ruby 106p 25% > 6 Hurry Up Ivy 93p 20% > 3 Wraysbury Daisy 88p 18% | 2 Sivako 9/4 > 5 Ekitike 16/1 > 1 Swift Frills 5/1 | ❌ | ❌ |
| 16:07 Doncaster R6 | D2 275m | 1 Favourite Place 98p 28% > 4 Shackelton Ace 96p 27% > 5 Jazza Rooney 96p 27% | 6 Lily Sixtyeight 10/1 > 1 Favourite Place 7/4 > 3 Cockneys Charm 25/1 | ❌ | ❌ |
| 16:09 Sunderland R6 | A5 450m | 6 Eviesteel Hope 119p 30% > 3 Drish River 107p 23% > 4 Rosie Get Up 98p 20% | 4 Rosie Get Up 6/5 > 1 Noirs Rita 5/2 > 5 Rein Back 11/1 | ❌ | ✅ |
| 16:16 Hove R7 | A1 500m | 4 My Tiny Trainer 116p 29% > 1 Bridies Show 96p 19% > 6 Seomra Benji 90p 17% | 6 Seomra Benji 5/4 > 5 Clonkeen Jim 4/1 > 1 Bridies Show 15/2 | ❌ | ✅ |
| 16:18 Valley R9 | D4 260m | 4 Roanna Smiley 114p 38% > 2 Sawpit Sable 92p 25% > 5 Knockmant Zee 65p 14% | 4 Roanna Smiley 4/5 > 5 Knockmant Zee 11/4 > 2 Sawpit Sable 2/1 | ✅ | ✅ |
| 16:22 Newcastle R7 | A3 480m | 2 Crooks Sambuca 116p 28% > 1 Howay Ramsey 102p 21% > 6 Withme Withoutme 92p 17% | 2 Crooks Sambuca 15/8 > 1 Howay Ramsey 13/2 > 3 Highview Disco 7/2 | ✅ | ✅ |
| 16:26 Doncaster R7 | D2 275m | 2 Nothing In Ya 110p 34% > 3 Silver Spec 105p 31% > 6 Tommys Crown 78p 18% | 2 Nothing In Ya 11/8 > 3 Silver Spec 2/1 > 4 Gizmo Robin 6/1 | ✅ | ✅ |
| 16:28 Sunderland R7 | A6 450m | 1 Ballyhooly Rory 109p 28% > 5 Neon Extreme 97p 22% > 6 Botswana Jack 79p 15% | 1 Ballyhooly Rory 7/4 > 2 Aero Donishall 17/2 > 3 Cantcallhimaero 17/2 | ✅ | ✅ |
| 16:34 Hove R8 | A9 500m | 5 Drive On Annie 111p 34% > 6 Harley Quinn 102p 28% > 4 Burrows Bluebell 82p 19% | 4 Burrows Bluebell 9/4 > 1 Clairekeith Kiki 11/4 > 5 Drive On Annie 7/2 | ❌ | ✅ |
| 16:37 Valley R10 | D3 260m | 4 Comer Sue 92p 33% > 6 Hawkfield Zoom 87p 30% > 1 Crokers Venus 68p 20% | 4 Comer Sue 3/1 > 1 Crokers Venus 3/1 > 3 Loughiney Magic 10/1 | ✅ | ✅ |
| 16:41 Newcastle R8 | HP 480m | 6 Ballyhimikin Meg 10p 52% > 2 Quivers Haka 5p 48% > 1 Stormy Petra 0p 0% | 3 Fern Blitz 7/1 > 1 Stormy Petra 13/8 > 4 Bramble Harvey 9/2 | ❌ | ❌ |
| 16:44 Doncaster R8 | D2 275m | 2 Luminous Dream 102p 27% > 5 Lightupthedark 100p 27% > 6 Hollyhill Ciara 78p 17% | 2 Luminous Dream 9/4 > 1 Corcass Moll 4/1 > 3 Hasty Sheila 8/1 | ✅ | ✅ |
| 16:47 Sunderland R8 | A9 450m | 4 Nickos Hunter 114p 31% > 6 Watermill Wendy 101p 24% > 3 Easy Caoimhe 89p 19% | 6 Watermill Wendy 3/1 > 2 Balmoral Michael 15/8 > 4 Nickos Hunter 5/2 | ❌ | ✅ |
| 16:53 Hove R9 | A7 500m | 4 Mad Mouse 113p 34% > 2 Manley Stanley 81p 18% > 5 Ashwood Shelby 76p 16% | 4 Mad Mouse 9/4 > 2 Manley Stanley 11/4 > 5 Ashwood Shelby 2/1 | ✅ | ✅ |
| 16:59 Newcastle R9 | A3 480m | 5 Crooks Nottofar 125p 38% > 6 Moyvane Taylor 102p 24% > 1 Evening Call 78p 15% | 1 Evening Call 10/3 > 6 Moyvane Taylor 5/1 > 2 Dunelm Le Fee 8/1 | ❌ | ✅ |
| 17:03 Doncaster R9 | D4 275m | 6 Baran Ghost 117p 42% > 5 Baran Brady 86p 23% > 3 Cockneychampagne 69p 16% | 3 Cockneychampagne 6/4 > 5 Baran Brady 11/8 > 6 Baran Ghost 2/1 | ❌ | ✅ |
| 17:06 Sunderland R9 | D4 261m | 4 Rising Delight 112p 35% > 5 Hollyhill Gaby 106p 32% > 2 Harpoon 69p 15% | 6 Slanestown Bear 9/4 > 2 Harpoon 11/2 > 1 Kellsboro Jess 9/2 | ❌ | ❌ |
| 17:12 Hove R10 | A2 500m | 6 Boom Boom Bullet 129p 40% > 1 Straight Shot 102p 23% > 2 Leras Gem 89p 18% | 6 Boom Boom Bullet 7/4 > 2 Leras Gem 9/1 > 4 Chain Of Hope 7/2 | ✅ | ✅ |
| 17:18 Newcastle R10 | A5 480m | 2 Trevorfoot 96p 22% > 4 Blackhousereggie 90p 19% > 3 Sixsevensixseven 89p 19% | 6 Katies Captain 10/3 > 1 Thetimetoshine 9/2 > 3 Sixsevensixseven 5/1 | ❌ | ❌ |
| 17:21 Doncaster R10 | D4 275m | 3 Grouchos Links 87p 25% > 4 Fond Favourite 81p 22% > 2 Jacko Carvoeiro 77p 20% | 2 Jacko Carvoeiro 7/2 > 5 Up North 8/11 > 3 Grouchos Links 4/1 | ❌ | ✅ |
| 17:24 Sunderland R10 | A7 450m | 4 Bathams Panther 121p 34% > 1 Ballinulty Sue 94p 20% > 6 Mikeyknowsbest 82p 16% | 1 Ballinulty Sue 9/4 > 2 Harlequin Ada 9/2 > 5 Chiltern Lily 5/1 | ❌ | ✅ |
| 17:31 Hove R11 | A8 500m | 5 Courty Ash 136p 40% > 2 Draconian Times 117p 27% > 6 Coppice Gemini 76p 12% | 5 Courty Ash 7/4 > 3 Courancove Cat 11/1 > 6 Coppice Gemini 5/1 | ✅ | ✅ |
| 17:37 Newcastle R11 | A7 480m | 6 Swift Leon 118p 33% > 4 Vinny Chase 96p 21% > 1 Woe Colette 72p 13% | 4 Vinny Chase 13/8 > 2 Mos Aoibh 17/2 > 6 Swift Leon 10/3 | ❌ | ✅ |
| 17:39 Doncaster R11 | D3 275m | 5 Galloway Gracie 136p 63% > 1 Stonepark James 69p 17% > 2 Cockneys Elsa 54p 12% | 1 Stonepark James Ev > 5 Galloway Gracie 5/6 > 2 Cockneys Elsa 7/1 | ❌ | ✅ |
| 17:43 Sunderland R11 | D3 261m | 3 Scarty Finnoula 107p 31% > 5 Sooty View 86p 20% > 6 Mid Tipp Fran 74p 16% | 3 Scarty Finnoula 9/4 > 4 Timahoe Shark 5/1 > 6 Mid Tipp Fran 4/1 | ✅ | ✅ |
| 17:49 Hove R12 | A4 500m | 3 Ghost Of Winter 98p 29% > 4 Adamant Star 98p 28% > 1 Flojo 97p 28% | 3 Ghost Of Winter 9/4 > 6 Punkrock Inuendo 13/8 > 1 Flojo 9/2 | ✅ | ✅ |
| 17:56 Newcastle R12 | A6 480m | 6 Coppice Kaiser 108p 29% > 3 Cals Thunder 104p 27% > 4 Five Alley Luna 90p 21% | 3 Cals Thunder 7/4 > 1 Midtown Romeo 7/1 > 6 Coppice Kaiser 15/8 | ❌ | ✅ |
| 18:02 Sunderland R12 | A3 450m | 5 Boom Boom Kenny 95p 23% > 1 Grove Lass 94p 23% > 3 Lynnia Ranger 93p 23% | 3 Lynnia Ranger 11/2 > 5 Boom Boom Kenny 3/1 > 2 Linton Ralph 4/1 | ❌ | ✅ |
| 18:11 Harlow R1 | A7 415m | 3 Townsend Daisy 102p 29% > 2 Forest Mark 91p 23% > 6 Townsend Cindy 91p 23% | 4 Tullycanna Sadie 7/2 > 2 Forest Mark 4/1 > 3 Townsend Daisy 4/1 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A9 462m | 4 Make Sail 104p 31% > 6 Savana Macey 89p 22% > 1 Wachovia Manor 81p 19% | 4 Make Sail 9/4 > 1 Wachovia Manor 5/2 > 6 Savana Macey 10/3 | ✅ | ✅ |
| 18:21 Mullingar R1 | A5 480m | 3 Scary Journey 132p 38% > 5 Mothers Mink 87p 16% > 4 Kilbride Fork 82p 14% | 3 Scary Journey 2/1 > 1 Salsa Venus 9/2 > 5 Mothers Mink 5/2 | ✅ | ✅ |
| 18:26 Romford R1 | A5 400m | 2 Inclement Motion 119p 31% > 6 False Tears 96p 20% > 4 Droopys Chef 91p 18% | 6 False Tears 9/4 > 5 Roxys Ruth 7/2 > 1 Bloos Mr Maguire 11/2 | ❌ | ✅ |
| 18:29 Harlow R2 | D4 238m | 2 Aero Callie 88p 25% > 4 Savana Beth 87p 25% > 6 Raytown Diogo 74p 19% | 3 Amorim 7/2 > 6 Raytown Diogo 13/8 > 4 Savana Beth 6/1 | ❌ | ❌ |
| 18:31 Yarmouth R2 | D2 277m | 2 Blackrose Blue 103p 39% > 1 Savana Bo Peep 81p 25% > 6 Savana Flamma 74p 22% | 5 Romantic Jack 11/4 > 1 Savana Bo Peep 13/8 > 6 Savana Flamma 11/4 | ❌ | ❌ |
| 18:37 Dunstall Park R1 | A7 480m | 5 Rapido Beat 116p 31% > 6 Shanmoyle Pat 93p 20% > 1 Mercia Diana 77p 14% | 4 Batmans Gift 4/1 > 6 Shanmoyle Pat 5/2 > 3 Brosna Pine 10/1 | ❌ | ❌ |
| 18:39 Mullingar R2 | A4 480m | 3 Lahinch Toby 120p 27% > 5 Home Chase 113p 24% > 2 Klombo 112p 24% | 2 Klombo 13/2 > 1 Bawn Paul 2/1 > 5 Home Chase 15/8 | ❌ | ✅ |
| 18:42 Romford RWinner Of One Standard | OR 400m | 3 Card Or Cash 112p 40% > 6 Louises Summer 96p 29% > 1 Inclement Shelby 77p 20% | 1 Inclement Shelby 11/8 > 4 Skylars Sonny 12/1 > 5 Keefill Bluey 5/1 | ❌ | ✅ |
| 18:46 Harlow R3 | A6 415m | 1 Old Fort Lakota 130p 43% > 5 Gagas Merry 96p 22% > 4 Aughermon Pat 89p 19% | 2 Blitz Hurricane 7/2 > 6 Ballinabola Vol 5/2 > 5 Gagas Merry 4/1 | ❌ | ❌ |
| 18:48 Yarmouth R3 | A2 462m | 5 Emers Honeybee 125p 43% > 6 Oh So Lucky 110p 32% > 2 Airport Merry 67p 14% | 3 Illumination 11/8 > 5 Emers Honeybee 11/10 > 2 Airport Merry 5/1 | ❌ | ❌ |
| 18:53 Dunstall Park RArena Racing Company Maiden Dash | OR 270m | 6 Droopys Index 0p 100% > 1 Mr Fraser 0p 0% > 3 Elsies Champ 0p 0% | 4 Sharkeys Slough 3/1 > 1 Mr Fraser 12/1 > 6 Droopys Index 18/1 | ❌ | ❌ |
| 18:56 Mullingar R3 | A7 480m | 3 Salsa Dream 117p 30% > 5 Crackon Angie 102p 22% > 2 Trapper Morgan 96p 20% | 2 Trapper Morgan 7/4 > 3 Salsa Dream 11/8 > 5 Crackon Angie 3/1 | ❌ | ✅ |
| 18:59 Romford R3 | A6 400m | 5 Carlow Road 105p 35% > 1 Easy Flossy 104p 34% > 4 Twizzle 72p 18% | 3 Roxys Moonlight 9/4 > 4 Twizzle 6/1 > 5 Carlow Road 10/3 | ❌ | ❌ |
| 19:04 Harlow R4 | D5 238m | 4 Jumbos Toffee 94p 32% > 1 Yo Twilight 92p 31% > 3 Macrompian Maid 67p 19% | 4 Jumbos Toffee 15/8 > 6 Signet Toofy 4/1 > 3 Macrompian Maid 6/1 | ✅ | ✅ |
| 19:06 Yarmouth R4 | A7 462m | 5 Swift Bachelor 114p 34% > 1 Followdelite 95p 23% > 2 Brownsdon Lexi 85p 19% | 5 Swift Bachelor 2/1 > 4 Royalblueronnie 15/2 > 2 Brownsdon Lexi 5/2 | ✅ | ✅ |
| 19:11 Dunstall Park RArena Racing Company Bitches Div 2 | OR 480m | 4 Zenith Sunrise 111p 50% > 1 Aero Hope 101p 40% > 3 Flyers Minnie 32p 10% | 1 Aero Hope 8/11 > 4 Zenith Sunrise 7/2 > 3 Flyers Minnie 13/2 | ❌ | ✅ |
| 19:14 Mullingar R4 | A3 480m | 3 Bawn Knockard 114p 27% > 1 Lahinch Molly 107p 24% > 6 Shelone Yankee 87p 16% | 3 Bawn Knockard 5/2 > 1 Lahinch Molly 15/8 > 2 Phoenix Duke 5/2 | ✅ | ✅ |
| 19:16 Romford RRomford Greyhound Owners Association Maiden | OR 400m | 1 Deelish Flight 100p 45% > 3 Itsur View 86p 34% > 2 Bubbly Bluey 64p 22% | 4 Bacon Surprise 9/2 > 1 Deelish Flight 4/1 > 5 Bump N Run 11/8 | ❌ | ❌ |
| 19:22 Yarmouth R5 | A5 462m | 4 Saleen Dubh 121p 31% > 5 Wachovia Design 109p 25% > 3 Curraleigh Rose 80p 14% | 5 Wachovia Design 9/4 > 4 Saleen Dubh 11/4 > 1 Beatle Juice 9/4 | ❌ | ✅ |
| 19:24 Harlow R5 | A7 415m | 1 Yo Dutchess 110p 32% > 2 Marys Glen 100p 26% > 3 Ballybreen Zeta 86p 20% | 1 Yo Dutchess 11/4 > 6 Valley Rockstar 9/4 > 3 Ballybreen Zeta 5/1 | ✅ | ✅ |
| 19:27 Dunstall Park RArena Racing Company Dash | OR 270m | 1 Heathmill Nidge 70p 50% > 6 Magical Sparkle 36p 25% > 2 Blackstone Ten 0p 12% | 6 Magical Sparkle 15/8 > 3 Got The Large 11/2 > 2 Blackstone Ten 12/1 | ❌ | ✅ |
| 19:31 Mullingar R5 | A6 480m | 4 Kuma Daenerys 122p 33% > 2 Fahy Shop 87p 17% > 6 Bogcross Pronto 83p 15% | 6 Bogcross Pronto 5/1 > 3 Home Mairead 11/4 > 1 Bottle Banker 7/2 | ❌ | ✅ |
| 19:33 Romford RGreyhoundhominguk.com Sprint | OR 225m | 5 Headford Eimear 136p 89% > 3 Bacon Burrger 30p 11% > 1 Cash Pop Out 0p 0% | 1 Cash Pop Out 7/2 > 6 Union Bandit 11/1 > 5 Headford Eimear 4/7 | ❌ | ✅ |
| 19:39 Yarmouth R6 | A9 462m | 6 Swift Livia 103p 30% > 5 Adamant Olaf 97p 27% > 2 Homesick Blues 79p 19% | 6 Swift Livia 11/10 > 2 Homesick Blues 15/2 > 4 Good Queen 4/1 | ✅ | ✅ |
| 19:42 Harlow R6 | D5 238m | 6 Yo Rons Wrecker 124p 43% > 3 Ballybrennan Pat 90p 22% > 1 Nolas Bigfoot 79p 17% | 4 Minnies Volga 11/8 > 1 Nolas Bigfoot 16/1 > 6 Yo Rons Wrecker 11/8 | ❌ | ❌ |
| 19:44 Dunstall Park R5 | D3 270m | 5 Dapper Chunky 86p 25% > 2 Crokers Dawn 84p 24% > 6 Walking Nunez 77p 21% | 1 Jackos Dog 7/1 > 4 Mainoos Girl 5/1 > 5 Dapper Chunky 2/1 | ❌ | ❌ |
| 19:49 Romford R6 | S4 575m | 6 Keefill Darwin 138p 45% > 2 New Start 91p 17% > 5 Da Young Lad 86p 16% | 5 Da Young Lad 7/2 > 2 New Start 3/1 > 3 Fastlane Pam 17/2 | ❌ | ✅ |
| 19:51 Mullingar R6 | A5 480m | 2 Burj Azizi 132p 42% > 6 Lahinch Blaze 95p 20% > 4 Liffeyside Midi 80p 15% | 3 Koolio Cormac 13/8 > 5 Thanks Da 5/2 > 2 Burj Azizi 6/4 | ❌ | ❌ |
| 19:56 Yarmouth R7 | A3 462m | 6 Saleen Ace 110p 27% > 3 Mallogs Freddie 90p 18% > 5 Ballycowen Harry 82p 15% | 4 Miss Massie 10/11 > 2 Winniewinebottle 12/1 > 1 Camden Oreo 4/1 | ❌ | ❌ |
| 19:58 Harlow R7 | A5 415m | 6 Running Slim 124p 44% > 2 Coolemore Azzabi 112p 34% > 4 Front Milo 62p 13% | 2 Coolemore Azzabi 7/4 > 6 Running Slim 13/8 > 4 Front Milo 11/4 | ❌ | ✅ |
| 20:01 Dunstall Park RArena Racing Company Standard | OR 480m | 3 Goldcash Warrior 106p 28% > 6 Grouchos Simon 93p 22% > 4 Aero Razorwind 82p 17% | 1 Kick On Archie 9/1 > 2 Bogger Bob 11/2 > 4 Aero Razorwind 12/1 | ❌ | ❌ |
| 20:07 Romford RUndergroundnicky Hat Trick | OR 400m | 1 Undergroundnicky 106p 38% > 4 Bombay Buck 98p 33% > 6 Zenith Zaza 65p 17% | 6 Zenith Zaza 8/1 > 4 Bombay Buck 8/13 > 1 Undergroundnicky 11/4 | ❌ | ✅ |
| 20:09 Mullingar R7 | A3 480m | 6 Kuma Muezza 145p 49% > 1 Scaldy Ella 91p 16% > 2 Delvin Man 89p 16% | 6 Kuma Muezza 4/11 > 2 Delvin Man 11/4 > 1 Scaldy Ella 7/1 | ✅ | ✅ |
| 20:13 Yarmouth R8 | D3 277m | 6 Nomore Liberties 117p 35% > 4 Farneys Links 89p 20% > 3 Olwinn Again 85p 19% | 4 Farneys Links 11/4 > 1 Lady Mist 2/1 > 6 Nomore Liberties 2/1 | ❌ | ✅ |
| 20:16 Harlow R8 | D4 238m | 1 Kender 115p 45% > 2 Front Asha 81p 23% > 4 Outdoor Tunnes 70p 18% | 1 Kender 11/10 > 4 Outdoor Tunnes 6/1 > 2 Front Asha 5/1 | ✅ | ✅ |
| 20:19 Dunstall Park RArena Racing Company Bitches Div 1 | OR 480m | 2 Sams Magic 136p 71% > 1 Clona Crystal 80p 23% > 6 Moanteen Mimi 7p 5% | 2 Sams Magic 1/4 > 1 Clona Crystal 13/2 > 6 Moanteen Mimi 11/1 | ✅ | ✅ |
| 20:24 Romford RFrom Traps To Triumph Stakes Stayers | OR 575m | 3 Bellini Bullet 78p 30% > 4 My Storm Libby 77p 29% > 1 Izzys Tenpin 62p 22% | 1 Izzys Tenpin 4/1 > 5 The Other Winx 4/5 > 3 Bellini Bullet 4/1 | ❌ | ✅ |
| 20:26 Mullingar R8 | A4 480m | 6 Riviera Richie 115p 27% > 4 Tabasco 114p 26% > 1 Liffeyside Mini 100p 20% | 4 Tabasco - > 5 Brynoffa Samuel - > 6 Riviera Richie - | ❌ | ✅ |
| 20:31 Yarmouth R9 | A8 462m | 6 Masha 107p 33% > 3 Wachovia Blaze 94p 25% > 4 Bish Bosh Bashy 76p 17% | 6 Masha 6/5 > 4 Bish Bosh Bashy 3/1 > 1 Onthebeeragain 5/2 | ✅ | ✅ |
| 20:34 Harlow R9 | A6 415m | 6 Annadown Debbie 104p 46% > 5 Mickey Tee 85p 31% > 3 Foxrock Alfie 67p 22% | 5 Mickey Tee 4/1 > 1 Colliers Lucky 5/4 > 2 Laughil Emma 4/1 | ❌ | ✅ |
| 20:36 Dunstall Park RArc Winner Of Three Or Less Final | OR3 480m | 4 Whisky Man 127p 44% > 1 Bonville Paddy 92p 22% > 6 Longacres Doctor 83p 18% | 5 Droopys Pioneer 11/4 > 6 Longacres Doctor 10/3 > 1 Bonville Paddy 2/1 | ❌ | ❌ |
| 20:41 Romford R9 | A4 400m | 2 Strideaway Jamie 125p 38% > 6 Four Votes 109p 28% > 3 Yahoo Bree 83p 17% | 1 Alana The Second 5/2 > 4 Silvertown Blues 11/2 > 3 Yahoo Bree 5/1 | ❌ | ❌ |
| 20:47 Yarmouth R10 | A6 462m | 2 Harlequin Brinn 110p 28% > 6 A Simple Favour 99p 22% > 4 Lilac Lady 81p 16% | 2 Harlequin Brinn 11/2 > 6 A Simple Favour 6/4 > 3 Savana Clowns 3/1 | ✅ | ✅ |
| 20:52 Harlow R10 | D5 238m | 4 Mulrankin Hill 133p 44% > 6 Tobergal Poppy 97p 21% > 5 Tobergal Millie 64p 11% | 4 Mulrankin Hill 5/2 > 5 Tobergal Millie 9/4 > 3 Yo Dolly 7/4 | ✅ | ✅ |
| 20:54 Dunstall Park R9 | D3 270m | 2 Sparta Bell 129p 45% > 5 Shockwave Salina 100p 26% > 3 Cockneys Cracker 70p 14% | 5 Shockwave Salina 5/4 > 1 Miss Tibbs 15/8 > 4 Roanna Panther 12/1 | ❌ | ✅ |
| 20:59 Romford RHome Straight Showdown 3 Or Less | OR 400m | 5 Underground Adz 111p 49% > 6 Stormy Pat 60p 18% > 4 Bubbly Charger 53p 15% | 6 Stormy Pat 11/4 > 3 Droopys Gabby 13/2 > 1 Milton Ariel 11/2 | ❌ | ✅ |
| 21:04 Yarmouth R11 | A3 462m | 2 Marwell 126p 33% > 4 Essjay Lola 104p 22% > 6 Mystical Otis 91p 17% | 3 Laugh Alot 6/4 > 1 Loverly Jubley 10/1 > 2 Marwell 7/4 | ❌ | ❌ |
| 21:09 Harlow R11 | A7 415m | 2 Savana Rip 112p 31% > 3 Sallins Flyer 112p 31% > 6 Alno Sue 91p 20% | 1 Savana Ripple 7/1 > 2 Savana Rip 3/1 > 3 Sallins Flyer 15/8 | ❌ | ❌ |
| 21:11 Dunstall Park R10 | A5 480m | 3 Camp Robin 108p 31% > 2 Unknown Harry 107p 31% > 6 Inclementweather 70p 15% | 2 Unknown Harry 10/11 > 5 Quivers Gemini 5/2 > 6 Inclementweather 14/1 | ❌ | ✅ |
| 21:16 Romford RHRH Romford Maiden Stayers | OR 575m | 3 Ballycian Alva 103p 52% > 4 Lava Ace 74p 29% > 5 Coloured Magic 29p 12% | 3 Ballycian Alva 4/9 > 4 Lava Ace 10/3 > 5 Coloured Magic 20/1 | ✅ | ✅ |
| 21:23 Yarmouth R12 | A6 462m | 5 Laughil Pippa 126p 41% > 2 Glory Diamond 98p 23% > 4 Cansherun 80p 16% | 3 Monroe Daisy 15/2 > 2 Glory Diamond 6/4 > 5 Laughil Pippa 10/11 | ❌ | ❌ |
| 11:03 Sheffield R1 | A5 500m | 6 Feora Cora 130p 42% > 3 Da Safety Net 95p 21% > 2 Trickysteddybear 78p 15% | 6 Feora Cora 7/4 > 3 Da Safety Net 5/2 > 2 Trickysteddybear 10/3 | ✅ | ✅ |
| 11:09 Nottingham R1 | A3 500m | 6 Headford Angela 118p 31% > 5 Proper Sandy 111p 27% > 3 Spagbol 99p 21% | 6 Headford Angela 5/4 > 1 Dixie Again 13/2 > 5 Proper Sandy 5/2 | ✅ | ✅ |
| 11:13 Waterford R1 | A7 480m | 1 Slaneyside Max 123p 35% > 4 Risk It Duke 89p 18% > 2 Fly Swift 79p 15% | 4 Risk It Duke 5/1 > 3 Clogga Blackbird 5/2 > 1 Slaneyside Max 7/4 | ❌ | ✅ |
| 11:14 Kinsley R1 | D2 268m | 1 Grovenor Jessie 109p 27% > 4 Brumbys Best 108p 27% > 2 Setthealarm 97p 21% | 2 Setthealarm 11/2 > 5 Grovenor Zoomie 7/2 > 6 Bellmore Ozzy 5/1 | ❌ | ✅ |
| 11:19 Sheffield R2 | A4 500m | 5 Jaykay Seven 119p 32% > 2 Anglesey Shadow 107p 25% > 3 Emers Lola 91p 18% | 3 Emers Lola 3/1 > 4 Mucky Trump 7/4 > 5 Jaykay Seven 2/1 | ❌ | ✅ |
| 11:25 Nottingham R2 | A1 500m | 4 Skyfall Kitzie 138p 40% > 3 Hardy Bucko 121p 29% > 5 Barntick Tiger 80p 12% | 3 Hardy Bucko 13/8 > 1 Kellies Emerald 10/3 > 2 Bellmore Queen 14/1 | ❌ | ✅ |
| 11:29 Waterford R2 | A4 480m | 2 Knockduff Wild 117p 28% > 6 Nans Ziggy 117p 28% > 4 Chiltern Boom 83p 14% | 3 Slaneyside Fame 9/2 > 6 Nans Ziggy 15/8 > 1 Blue Bucko 4/1 | ❌ | ❌ |
| 11:30 Kinsley R2 | D5 268m | 1 Treamanagh Star 138p 52% > 5 Bens Nellie 99p 24% > 6 Scotrath Kiki 68p 13% | 1 Treamanagh Star 11/10 > 3 Hazelgrove Petra 4/1 > 2 A Lucky Tom 5/1 | ✅ | ✅ |
| 11:36 Sheffield R3 | A6 500m | 1 Catunda Trixie 120p 36% > 3 Ast Milgi Du 106p 27% > 4 Lexis Gloria 78p 15% | 3 Ast Milgi Du 7/4 > 5 Harton Apple 13/8 > 2 Killeacle Cher 5/1 | ❌ | ✅ |
| 11:41 Nottingham R3 | HP 500m | 5 Fortanach Elsie 86p 37% > 4 Triller 63p 23% > 6 Lightfoot Vogue 44p 16% | 2 Ferryforth Mary 6/1 > 3 Nidderdale Kiln 17/2 > 6 Lightfoot Vogue 11/2 | ❌ | ❌ |
| 11:45 Waterford R3 | A7 480m | 2 Slaneyside Ethan 99p 22% > 4 Jumbos Ziggy 97p 22% > 1 Whiteys Belle 90p 19% | 3 Forge Tara 4/1 > 1 Whiteys Belle 3/1 > 2 Slaneyside Ethan 5/2 | ❌ | ❌ |
| 11:46 Kinsley R3 | A4 462m | 5 Swift Chico 94p 23% > 4 Grumpy Walter 90p 21% > 3 Critical Katie 86p 20% | 1 Crossfield Reba 9/4 > 6 Julies Treat 9/1 > 5 Swift Chico 15/8 | ❌ | ❌ |
| 11:52 Sheffield R4 | A7 500m | 2 Fire Lucy 119p 33% > 1 Mistley Memory 87p 18% > 3 Helicopter Wilma 79p 15% | 6 Drumdoit Belle 15/8 > 2 Fire Lucy 13/2 > 1 Mistley Memory 2/1 | ❌ | ❌ |
| 11:58 Nottingham R4 | HP 500m | 3 Firebird Queenie 106p 53% > 5 Runforlucy 72p 27% > 4 Mon Visage 37p 13% | 6 Vale Bluebell 8/1 > 1 Westfield Sioux 9/1 > 4 Mon Visage 11/8 | ❌ | ❌ |
| 12:03 Kinsley R4 | D4 268m | 2 Grumpy Rupert 122p 32% > 1 Hazelgrove Sara 98p 20% > 4 Mandeville Elsie 84p 15% | 2 Grumpy Rupert 10/11 > 1 Hazelgrove Sara 15/8 > 3 Fairyhill Daisy 12/1 | ✅ | ✅ |
| 12:04 Waterford R4 | A6 480m | 2 Almighty Orla 110p 28% > 4 Fly Boyo 87p 18% > 1 Tycoon Gorm 87p 17% | 4 Fly Boyo 4/1 > 1 Tycoon Gorm 5/1 > 2 Almighty Orla 2/1 | ❌ | ✅ |
| 12:09 Sheffield R5 | HP 500m | 6 Tumbledown 56p 58% > 4 Priceless Juliet 5p 21% > 1 Critical Anja 4p 21% | 1 Critical Anja 15/8 > 4 Priceless Juliet 6/4 > 6 Tumbledown 9/2 | ❌ | ✅ |
| 12:14 Nottingham R5 | A6 500m | 6 Noelles Pelo 111p 36% > 4 Skyfall Bliss 95p 26% > 5 Dairyland Roxy 87p 23% | 6 Noelles Pelo 5/2 > 3 Swift Sale 4/1 > 2 Slipalong Mai 11/8 | ✅ | ✅ |
| 12:20 Kinsley R5 | D2 268m | 4 Take Top Spot 138p 36% > 6 Nurney Sniper 126p 28% > 5 Aghaburren Fuse 83p 12% | 1 Ballymac Alyssa 4/1 > 6 Nurney Sniper 5/1 > 3 Hidden John 13/2 | ❌ | ❌ |
| 12:21 Waterford R5 | A7 480m | 3 Bisto Bucks 112p 29% > 1 Giddyup Bee 104p 25% > 5 Unspeakable 84p 16% | 3 Bisto Bucks 9/4 > 4 Avalon Killian 3/1 > 2 Ballybrazil Lane 8/1 | ✅ | ✅ |
| 12:26 Sheffield R6 | D3 280m | 2 Oglala Ondo 147p 43% > 1 Dashgrove Hilda 107p 19% > 3 Drumdoit Eva 81p 12% | 2 Oglala Ondo 5/4 > 1 Dashgrove Hilda 7/4 > 4 Feora Sara 22/1 | ✅ | ✅ |
| 12:31 Nottingham R6 | A7 500m | 2 Swift Herman 102p 32% > 4 Juicy Fruity 96p 29% > 5 Basic Instinct 88p 25% | 3 Harwell Blondie 7/1 > 1 Nidderdale Aonb 11/1 > 4 Juicy Fruity Evs | ❌ | ❌ |
| 12:37 Kinsley R6 | A5 462m | 6 Killieford Kayla 118p 36% > 1 Scuba Stevie 86p 19% > 4 Droopys Willya 83p 18% | 1 Scuba Stevie 13/8 > 4 Droopys Willya 11/2 > 3 Cotswold Milady 5/1 | ❌ | ✅ |
| 12:38 Waterford R6 | A3 480m | 1 Eyup Bumble 138p 36% > 2 Nans Lark 122p 26% > 4 Classy Wild 96p 15% | 3 Slaneyside Ace 4/1 > 4 Classy Wild 6/1 > 6 Bing Khaya 11/2 | ❌ | ❌ |
| 12:42 Sheffield R7 | HP 500m | 5 Dusty Path 73p 51% > 4 Gurtnacrehy Rhys 29p 21% > 3 Gangster Wildcat 11p 15% | 3 Gangster Wildcat 2/1 > 4 Gurtnacrehy Rhys 4/1 > 6 Romeo Zone 3/1 | ❌ | ✅ |
| 12:48 Nottingham R7 | A4 500m | 6 Honeyhill Lottie 127p 37% > 5 Micks Missile 112p 27% > 1 Hinault Mcrow 84p 16% | 3 Longacres Smoke 7/2 > 1 Hinault Mcrow 11/2 > 4 Vair Twinkletoes 5/2 | ❌ | ❌ |
| 12:53 Kinsley R7 | D3 268m | 6 Monbeg Shark 121p 33% > 3 Bruis Trend 103p 23% > 1 Westfield Frank 95p 20% | 4 Deelish Lucy 5/2 > 1 Westfield Frank 4/1 > 6 Monbeg Shark 7/2 | ❌ | ❌ |
| 12:54 Waterford R7 | A4 480m | 1 Forge Tory 93p 20% > 3 Jumbos Epic 89p 18% > 6 Slaneyside Flo 86p 17% | 6 Slaneyside Flo 9/4 > 1 Forge Tory 6/1 > 2 Danehill 5/1 | ❌ | ✅ |
| 12:59 Sheffield R8 | A3 500m | 3 Blanch Bull 137p 40% > 4 Mr Handsome 110p 23% > 1 Knockbroganexile 100p 19% | 1 Knockbroganexile Evs > 5 Rossa Zinnia 13/2 > 3 Blanch Bull 2/1 | ❌ | ✅ |
| 13:06 Nottingham R8 | D1 305m | 4 Klassical Davy 146p 87% > 5 Favourite Rogue 53p 13% > 2 Michelle My Bell 0p 0% | 3 Charcoal 4/1 > 2 Michelle My Bell 4/6 > 5 Favourite Rogue 11/2 | ❌ | ❌ |
| 13:11 Kinsley R8 | A6 462m | 3 Zebedee Vienna 116p 33% > 1 Grumpy Adagio 100p 24% > 4 Unknown Daisy 86p 18% | 4 Unknown Daisy 11/2 > 1 Grumpy Adagio 15/8 > 2 Caulry Ella 5/1 | ❌ | ✅ |
| 13:12 Waterford R8 | A7 480m | 2 Risk Management 115p 29% > 6 Mrs Hoffa 114p 28% > 3 Lisnakill Louise 86p 16% | 5 Shantla 5/1 > 6 Mrs Hoffa 7/4 > 2 Risk Management 100/30 | ❌ | ❌ |
| 13:16 Sheffield R9 | D2 280m | 5 Tee Emgee Foxy 125p 36% > 4 Rewind Tommy 105p 24% > 1 Sigh Of Relief 81p 15% | 4 Rewind Tommy 7/4 > 2 Wake Up Lukasz 7/2 > 5 Tee Emgee Foxy 5/2 | ❌ | ✅ |
| 13:21 Nottingham R9 | D4 305m | 2 Invincia Jewel 108p 29% > 6 Shortwood Model 99p 24% > 5 Come On Babe 91p 21% | 3 Devilgate Lass 9/1 > 1 Sudoky Zoom 28/1 > 2 Invincia Jewel 9/4 | ❌ | ❌ |
| 13:26 Kinsley R9 | A4 462m | 1 Slanestown Cindy 108p 30% > 4 Southwind Twirl 103p 27% > 2 Hazelgrove Dusk 76p 15% | 4 Southwind Twirl 7/2 > 1 Slanestown Cindy 5/1 > 2 Hazelgrove Dusk 11/4 | ❌ | ✅ |
| 13:29 Waterford R9 | A5 480m | 5 Tycoon Trio 104p 24% > 4 Crack On Sadie 89p 18% > 6 Whiteys Rockstar 87p 17% | 3 Four Monkeys 9/4 > 4 Crack On Sadie 9/2 > 5 Tycoon Trio 4/1 | ❌ | ❌ |
| 13:31 Sheffield R10 | D4 280m | 5 Nathans Jet 118p 32% > 1 Chiltern Dreams 113p 29% > 2 Scarbados Susie 86p 17% | 2 Scarbados Susie 7/4 > 5 Nathans Jet 11/4 > 1 Chiltern Dreams 3/1 | ❌ | ✅ |
| 13:36 Nottingham R10 | D3 305m | 6 Sunset Years 130p 32% > 1 Swift Olivia 122p 27% > 5 Shortwood Quinn 97p 17% | 5 Shortwood Quinn 13/8 > 3 Harlequin Kobe 11/2 > 6 Sunset Years 5/1 | ❌ | ✅ |
| 13:41 Kinsley R10 | D4 268m | 2 Ballymac Frisby 144p 47% > 1 Westfield Wispa 97p 18% > 4 Toems Diva 97p 18% | 4 Toems Diva 9/2 > 1 Westfield Wispa 5/2 > 2 Ballymac Frisby 11/4 | ❌ | ✅ |
| 13:46 Sheffield R11 | A2 500m | 2 Westway Sailor 128p 38% > 3 Doubtful Diamond 103p 23% > 6 Nellies Charm 91p 18% | 2 Westway Sailor 6/4 > 1 Skidrow Sophie 5/2 > 3 Doubtful Diamond 11/2 | ✅ | ✅ |
| 13:47 Waterford R10 | A4 480m | 4 Crack On Ziggy 113p 28% > 2 Pearse Thecooper 102p 22% > 5 Nyro Bolt 82p 15% | 4 Crack On Ziggy 13/8 > 2 Pearse Thecooper 3/1 > 5 Nyro Bolt 100/30 | ✅ | ✅ |
| 13:52 Nottingham R11 | A4 500m | 2 Legion Cash Out 130p 39% > 5 Micks Barrett 103p 23% > 3 Newinn Rosie 93p 19% | 3 Newinn Rosie 9/4 > 5 Micks Barrett 3/1 > 1 Princes Legacy 6/1 | ❌ | ✅ |
| 13:58 Kinsley R11 | D3 268m | 1 Hollywell Gypsy 148p 48% > 4 Grovenor Apache 95p 17% > 3 Pro Cooper 90p 15% | 4 Grovenor Apache 2/1 > 2 Grumpy Florence 11/2 > 5 Drombeg Dolly 5/1 | ❌ | ✅ |
| 14:03 Waterford R11 | A6 480m | 1 Nyro Nitro 118p 31% > 6 Slanestown Davy 91p 18% > 5 Whitewood Echo 91p 18% | 2 Ballygur Diva 9/4 > 1 Nyro Nitro 6/5 > 3 Drop Out 8/1 | ❌ | ❌ |
| 14:04 Sheffield R12 | D5 280m | 4 Mymoneyson 116p 38% > 6 Vinnies Star 101p 28% > 2 Lexis Dunganon 91p 23% | 1 Wellfield Kismet 5/1 > 5 Drumdoit Kula 12/1 > 4 Mymoneyson Evs | ❌ | ❌ |
| 14:09 Nottingham R12 | A5 500m | 5 Blackfriars Gold 104p 24% > 3 Harwell Buster 99p 22% > 6 Vigorous Val 95p 20% | 4 Keefill Beth 9/4 > 1 Swift Cezar 15/8 > 3 Harwell Buster 10/3 | ❌ | ❌ |
| 14:14 Kinsley R12 | A7 462m | 6 Grumpy Baby Dave 117p 43% > 5 Ferndale Becky 81p 21% > 4 Alno Rose 73p 18% | 1 Grumpy Dizzy 5/2 > 6 Grumpy Baby Dave 7/4 > 3 Elite Lizzie 6/1 | ❌ | ❌ |
| 14:18 Waterford R12 | A3 480m | 3 Giddyup Duchess 126p 31% > 1 Almighty Laura 112p 24% > 2 Slaneyside Lane 98p 18% | 2 Slaneyside Lane 9/4 > 1 Almighty Laura 7/2 > 3 Giddyup Duchess 3/1 | ❌ | ✅ |
| 14:23 Central Park R1 | D3 277m | 6 Harlequin Junior 128p 32% > 5 Ask The Warden 112p 24% > 4 Autumn Annesley 94p 16% | 6 Harlequin Junior 11/4 > 3 Insane Jonny 9/2 > 4 Autumn Annesley 9/2 | ✅ | ✅ |
| 14:29 Dunstall Park R1 | D3 270m | 3 Lov De Nitelife 150p 69% > 4 Cara Trixie 91p 21% > 6 Shuffle The Deck 53p 10% | 3 Lov De Nitelife 2/1 > 6 Shuffle The Deck 7/1 > 5 Lynnia Cymru 18/1 | ✅ | ✅ |
| 14:36 Towcester R1 | A8 500m | 3 Runlike Skippy 137p 49% > 4 Brownsdon Max 92p 20% > 1 Blue Sparta 72p 13% | 3 Runlike Skippy 13/8 > 5 Homebound Blanko 9/2 > 4 Brownsdon Max 10/11 | ✅ | ✅ |
| 14:41 Central Park R2 | A2 491m | 6 Droopys Samara 153p 53% > 3 Roseville Icon 86p 14% > 2 Best Miney 82p 13% | 6 Droopys Samara 11/10 > 1 Clovers Princess 6/1 > 5 Bowes Hill News 3/1 | ✅ | ✅ |
| 14:48 Dunstall Park R2 | A8 480m | 4 Ohtheresally 118p 35% > 3 Listen Angie 95p 23% > 5 Ballymac Arbac 92p 21% | 4 Ohtheresally 1/3 > 6 Daring Smurf 20/1 > 2 Holeinmybucket 13/2 | ✅ | ✅ |
| 14:54 Towcester R2 | B4 460m | 6 Dreamin Santi 140p 46% > 5 Marshall Sam 103p 22% > 2 Card Counter 71p 12% | 6 Dreamin Santi 5/2 > 5 Marshall Sam 5/2 > 1 Romeo Martin 10/3 | ✅ | ✅ |
| 15:01 Central Park R3 | D1 277m | 3 Insane Mariela 129p 30% > 6 Angels Goold 120p 25% > 5 Rocket Rose 93p 15% | 6 Angels Goold 7/4 > 3 Insane Mariela Evs > 2 Honey Cash 22/1 | ❌ | ✅ |
| 15:03 Limerick R1 | A6 480m | 5 Ballyelan Sally 99p 22% > 3 Airfield Gayle 98p 22% > 6 Hazelhill Anna 95p 20% | 6 Hazelhill Anna 7/2 > 5 Ballyelan Sally 4/1 > 1 Shanakyle Turbo 3/1 | ❌ | ✅ |
| 15:07 Dunstall Park R3 | A7 480m | 5 Bluntys Blue Eye 109p 28% > 1 Burrows Shadow 89p 19% > 3 Swift Emery 85p 18% | 4 Mongys Emma 3/1 > 5 Bluntys Blue Eye 11/2 > 2 Crokers Heidi 3/1 | ❌ | ❌ |
| 15:13 Towcester R3 | D5 270m | 1 Fercullen Gold 112p 29% > 4 Greencroft Style 106p 26% > 2 Blue Robin 101p 24% | 3 Rockstar Lilly 8/1 > 4 Greencroft Style 2/1 > 1 Fercullen Gold 11/10 | ❌ | ❌ |
| 15:19 Central Park R4 | A1 491m | 5 Millroad Soda 102p 24% > 4 Bumble Freds 99p 22% > 6 King Pavarotti 96p 21% | 6 King Pavarotti 5/4 > 2 Bowes Hill Bocko 5/1 > 5 Millroad Soda 13/2 | ❌ | ✅ |
| 15:22 Limerick R2 | A3 480m | 4 Ballyregan Enid 120p 30% > 6 Scala Nora 93p 18% > 2 Knockbawn Lizzie 91p 17% | 1 Racy Roxy 11/2 > 3 Adamswood Wild 15/8 > 2 Knockbawn Lizzie 3/1 | ❌ | ❌ |
| 15:26 Dunstall Park R4 | A2 480m | 6 Dutch Caboom 125p 36% > 1 Southfield Ace 101p 22% > 4 Jab And Run 81p 15% | 1 Southfield Ace 11/4 > 2 Quivers Quest 5/2 > 3 Hi Ash 17/2 | ❌ | ✅ |
| 15:32 Towcester R4 | B4 460m | 1 Boherash Jani 111p 28% > 2 Swift Rally 107p 26% > 4 Ruby Blue 99p 22% | 4 Ruby Blue 8/11 > 5 Josies Angel 6/1 > 1 Boherash Jani 10/3 | ❌ | ✅ |
| 15:38 Central Park R5 | D2 277m | 1 Bawnfune Belle 117p 35% > 2 Hinton 116p 34% > 6 Hazelwood Mandy 86p 19% | 5 Blazeaway Kiss 16/1 > 2 Hinton 7/4 > 3 Reagrove Boyo 6/1 | ❌ | ❌ |
| 15:41 Limerick R3 | A7 480m | 6 Aqua Magnolia 115p 29% > 5 Painters Lucy 109p 26% > 2 Hidden Holly 85p 16% | 3 Coss Junior 5/1 > 6 Aqua Magnolia 9/4 > 2 Hidden Holly 6/5 | ❌ | ❌ |
| 15:44 Dunstall Park R5 | A4 480m | 1 Swift Wag 126p 34% > 6 Roanna Carty 122p 32% > 4 Woolleys Wonder 87p 16% | 6 Roanna Carty 5/2 > 1 Swift Wag 6/5 > 3 Eagles Ebz 13/2 | ❌ | ✅ |
| 15:51 Towcester R5 | D5 270m | 3 Trapstyle Mayer 104p 33% > 4 My Brindle Diva 97p 28% > 2 Trapstyle Dubois 85p 22% | 6 Rowington Ruse 4/6 > 4 My Brindle Diva 4/1 > 3 Trapstyle Mayer 4/1 | ❌ | ❌ |
| 15:57 Central Park R6 | A5 491m | 6 Roseville Comet 123p 32% > 3 Footfield Betsy 98p 19% > 5 Coillbhui Glas 94p 18% | 3 Footfield Betsy 10/1 > 6 Roseville Comet 10/11 > 2 Franco Devon 4/1 | ❌ | ✅ |
| 15:59 Limerick R4 | A4 480m | 3 Groovy Marina 111p 28% > 5 Ballygibba Champ 90p 18% > 1 Varra Whistler 90p 18% | 4 Thunderin Minnie 9/2 > 2 Coss Senorita 11/2 > 3 Groovy Marina 15/8 | ❌ | ❌ |
| 16:03 Dunstall Park R6 | D4 270m | 5 Saka Cracker 116p 30% > 4 Waittillwesee 109p 26% > 3 Brosna Wood 108p 26% | 3 Brosna Wood 11/8 > 6 Swift Elm 14/1 > 2 Kelseys Angel 4/1 | ❌ | ✅ |
| 16:09 Towcester R6 | A7 500m | 2 Slippy Debra 132p 38% > 5 Bellicus Breeze 105p 22% > 3 Speedy Painter 88p 16% | 2 Slippy Debra 11/8 > 5 Bellicus Breeze 7/4 > 4 Ballyclearyflash 18/1 | ✅ | ✅ |
| 16:16 Central Park R7 | D2 277m | 1 Canal River 123p 38% > 5 Nineteen Bold 115p 32% > 4 Ferndale Free 96p 22% | 5 Nineteen Bold 5/2 > 6 Jacobs Swanneck 9/2 > 3 Rushmoor Rosie 4/1 | ❌ | ✅ |
| 16:18 Limerick R5 | A5 480m | 6 Dixies Velvet 112p 27% > 5 Fast Fit Jewel 85p 16% > 3 Fast Fit Holly 84p 16% | 3 Fast Fit Holly 3/1 > 6 Dixies Velvet 100/30 > 4 Lodge Ava 11/8 | ❌ | ✅ |
| 16:22 Dunstall Park R7 | A5 480m | 1 Outa The Clouds 115p 31% > 5 Lynnia Rose 104p 25% > 4 Aldean Spice 84p 17% | 4 Aldean Spice 11/8 > 2 Moulton Melanie 6/1 > 6 Bundoran 7/1 | ❌ | ✅ |
| 16:28 Towcester R7 | A3 500m | 4 Adamant Finn 134p 36% > 3 Easy Texas 124p 29% > 2 Maggie Bombastic 77p 11% | 2 Maggie Bombastic 5/1 > 4 Adamant Finn 8/13 > 6 Clona Bingo 14/1 | ❌ | ✅ |
| 16:34 Central Park R8 | A3 491m | 5 Roaming Pilot 111p 28% > 4 Bombay Boss 104p 24% > 2 Hollyoakachilles 98p 21% | 6 Savana Mai 25/1 > 4 Bombay Boss 9/1 > 2 Hollyoakachilles 4/1 | ❌ | ❌ |
| 16:37 Limerick R6 | A4 480m | 1 Gortkelly Hazard 110p 25% > 3 Snuggie Benny 105p 22% > 4 Carrigmore Milo 90p 17% | 4 Carrigmore Milo 9/4 > 3 Snuggie Benny 6/1 > 5 Mollys Ambition 15/2 | ❌ | ✅ |
| 16:41 Dunstall Park R8 | A6 480m | 1 Limekiln Pam 123p 52% > 3 Taffy Tank 108p 38% > 5 Keplar Danzig 44p 11% | 3 Taffy Tank 7/4 > 1 Limekiln Pam 5/1 > 5 Keplar Danzig 6/1 | ❌ | ✅ |
| 16:47 Towcester R8 | A7 500m | 3 Melbury Galaxy 109p 28% > 2 Twominutes Ellie 92p 20% > 6 Fierceness 90p 19% | 6 Fierceness 9/4 > 5 Turners Sky 7/1 > 3 Melbury Galaxy 15/8 | ❌ | ✅ |
| 16:53 Central Park R9 | D1 277m | 3 Super Trick 116p 27% > 4 King Wilson 99p 19% > 1 Scilly Grace 95p 18% | 2 Stophers Witch 6/1 > 4 King Wilson 2/1 > 5 Imokilly King 14/1 | ❌ | ❌ |
| 16:56 Limerick R7 | A5 480m | 2 Lingrawn Focus 104p 23% > 4 Millmount Socks 102p 22% > 3 Tyrap Polly 101p 22% | 4 Millmount Socks 3/1 > 1 Passing Kate 5/2 > 5 Rathanny Rose 13/2 | ❌ | ✅ |
| 16:59 Dunstall Park R9 | A3 480m | 3 Whitewood Vinny 111p 30% > 6 Eyrehill Samson 105p 27% > 4 Mohican Ruby 92p 21% | 3 Whitewood Vinny 11/8 > 6 Eyrehill Samson 5/4 > 2 Roanna Koko 9/2 | ✅ | ✅ |
| 17:06 Towcester R9 | D5 270m | 5 Ballycleary Java 124p 33% > 6 Tolpuddleduchess 110p 24% > 1 Lady Wiva Jewel 85p 15% | 3 Ballycleary Diva 13/2 > 2 Wessex Lance 13/2 > 1 Lady Wiva Jewel 9/2 | ❌ | ❌ |
| 17:12 Central Park R10 | A4 491m | 4 Russmur Dancer 118p 33% > 2 Glenrock Cash 102p 24% > 5 Grouchos Bogger 95p 21% | 1 Weevil Knievel 18/1 > 6 Usain John 10/11 > 5 Grouchos Bogger 10/3 | ❌ | ❌ |
| 17:14 Limerick R8 | A5 480m | 1 Shanakyle Valley 117p 27% > 3 Tiermana Sky 106p 22% > 2 Millmount Rocky 105p 21% | 6 Riverdale Ash 11/2 > 2 Millmount Rocky 5/2 > 3 Tiermana Sky 100/30 | ❌ | ❌ |
| 17:18 Dunstall Park R10 | D2 270m | 1 Goulane Vegas 118p 31% > 2 Blazeaway Drip 105p 24% > 6 Skinnylittlemiss 92p 19% | 4 Showemyourtail 6/1 > 1 Goulane Vegas 10/11 > 6 Skinnylittlemiss 4/1 | ❌ | ❌ |
| 17:24 Towcester R10 | B2 460m | 5 Catunda Faye 153p 42% > 3 Johnie Oh 128p 26% > 6 Catunda Stella 89p 12% | 5 Catunda Faye 9/4 > 4 Conroy 4/1 > 3 Johnie Oh 9/4 | ✅ | ✅ |
| 17:29 Limerick R9 | A7 480m | 1 Cherrygrove Sun 100p 26% > 6 Nandina 98p 25% > 5 Ballygibba Rose 82p 18% | 1 Cherrygrove Sun 3/1 > 3 Kranky Nathan 2/1 > 4 Lickadoon Andy 7/2 | ✅ | ✅ |
| 17:31 Central Park R11 | A1 491m | 3 Coolside Spyman 128p 35% > 1 Ballydoyle Boo 118p 28% > 2 Always Hoffa 94p 17% | 2 Always Hoffa 10/3 > 5 Oioi Dannielle 9/2 > 4 Ivy Hill Ariel 5/2 | ❌ | ✅ |
| 17:37 Dunstall Park R11 | A4 480m | 5 We Dont Know 124p 32% > 1 Pharis Pearl 116p 27% > 2 Sporting Lovers 73p 12% | 1 Pharis Pearl 6/4 > 6 Lemon Rogue 6/1 > 3 Mercia Raven 15/2 | ❌ | ✅ |
| 17:43 Towcester R11 | D3 270m | 5 Coppice Thomas 119p 29% > 4 Greencroft Blaze 106p 23% > 3 Mums Jill 87p 15% | 3 Mums Jill 11/2 > 2 Ballyregan Sue 11/2 > 4 Greencroft Blaze 5/1 | ❌ | ✅ |
| 17:46 Limerick R10 | A3 480m | 6 Ready To Shine 114p 27% > 1 Snuggie Dash 90p 17% > 5 Feed Me Sorbet 88p 16% | 1 Snuggie Dash 7/2 > 3 Adamswood Duke 4/1 > 5 Feed Me Sorbet 7/4 | ❌ | ✅ |
| 17:49 Central Park R12 | A2 491m | 1 Devonshire Lad 127p 42% > 2 Foxwood Zach 104p 27% > 6 Chloes Lexie 82p 17% | 5 Laughil Dan 3/1 > 2 Foxwood Zach Evs > 1 Devonshire Lad 5/2 | ❌ | ❌ |
| 17:56 Dunstall Park R12 | D3 270m | 2 Moulton Issy 129p 35% > 5 Amys Star 110p 24% > 1 Ivys Violet 84p 14% | 5 Amys Star 7/4 > 1 Ivys Violet 25/1 > 2 Moulton Issy 8/15 | ❌ | ✅ |
| 18:02 Towcester R12 | D4 270m | 4 Coolmeen Chloe 140p 47% > 1 Temporary Fix 90p 17% > 5 Dublin Jimmy 89p 17% | 3 Greencroft Bruno 11/2 > 2 Adamant Dawn 10/1 > 6 Twolegsofour 7/4 | ❌ | ❌ |
| 18:08 Hove R1 | A7 500m | 2 Turbine Tilly 121p 36% > 1 Clairekeith Dexi 104p 25% > 5 Lupi Lopez 89p 19% | 2 Turbine Tilly 4/1 > 5 Lupi Lopez 3/1 > 1 Clairekeith Dexi 4/7 | ✅ | ✅ |
| 18:11 Valley R1 | D4 260m | 5 Crokers Lola 139p 42% > 4 Vixons Nala 118p 28% > 1 Ballymac Kuro 87p 15% | 1 Ballymac Kuro 5/6 > 4 Vixons Nala 16/1 > 5 Crokers Lola 10/11 | ❌ | ✅ |
| 18:14 Monmore R1 | A8 480m | 6 Noduff Delta 104p 26% > 1 Fourpenny Jack 89p 19% > 4 Aero Avalanche 85p 18% | 6 Noduff Delta 5/2 > 3 Lodge Lucy 12/1 > 5 Cazzers Ellie 5/2 | ✅ | ✅ |
| 18:26 Hove R2 | A1 500m | 1 Beaming Carly 115p 29% > 2 Ower Cracker 105p 23% > 4 Lemon Cliff 103p 22% | 3 Westwood Shay 9/2 > 2 Ower Cracker 9/4 > 1 Beaming Carly 5/2 | ❌ | ❌ |
| 18:29 Valley R2 | D5 260m | 5 Hawkfield Echo 113p 31% > 4 Ballygibba Liv 112p 30% > 1 Boherdota Angel 77p 15% | 3 Mylerstown Sage 11/2 > 2 Coolree Blue 10/1 > 1 Boherdota Angel 5/1 | ❌ | ❌ |
| 18:31 Monmore R2 | A6 480m | 2 Starmount Flash 110p 32% > 1 Anglesey Rebel 87p 20% > 6 Jacktavern Coco 76p 16% | 3 Ballinaglerablue Evs > 2 Starmount Flash 13/2 > 6 Jacktavern Coco 3/1 | ❌ | ❌ |
| 18:37 Newcastle RJimmy Wright Future Stars Heat 1 | OR2 480m | 5 Greenwell Gomez 118p 37% > 3 Wicky Tiger 97p 24% > 6 Betgoodwin Tom 82p 18% | 6 Betgoodwin Tom 7/2 > 5 Greenwell Gomez 8/11 > 1 Raha Shadow 16/1 | ❌ | ✅ |
| 18:42 Hove R3 | A2 500m | 2 Burrows Dilemma 105p 25% > 1 Rebel Charles 101p 23% > 4 Bruce The Boss 101p 23% | 1 Rebel Charles 11/8 > 2 Burrows Dilemma 3/1 > 3 Gingers Paddy 5/2 | ❌ | ✅ |
| 18:46 Valley R3 | A4 460m | 3 Baggios Bliss 148p 47% > 1 Baggios Raha 89p 14% > 4 Sudden Bolt 73p 11% | 3 Baggios Bliss 4/5 > 6 Crokers Pat 7/1 > 1 Baggios Raha 2/1 | ✅ | ✅ |
| 18:48 Monmore R3 | A7 480m | 6 Chuckies Angel 108p 28% > 2 Vampire Vic 94p 21% > 1 Aero Crumpet 80p 16% | 2 Vampire Vic 9/4 > 6 Chuckies Angel 11/2 > 3 Newinn Carole 5/2 | ❌ | ✅ |
| 18:53 Newcastle RJimmy Wright Future Stars Heat 2 | OR2 480m | 2 Friendcalledfire 92p 31% > 5 Epic Titan 73p 21% > 6 Grouchos Sparkle 65p 18% | 6 Grouchos Sparkle 7/2 > 4 Lenny The Bull 9/4 > 5 Epic Titan 5/2 | ❌ | ✅ |
| 18:56 Enniscorthy R1 | A1 480m | 1 Anthonys Way 107p 22% > 4 Seamount Joy 103p 21% > 5 Saunders Blue 101p 20% | 1 Anthonys Way 11/4 > 4 Seamount Joy 3/1 > 3 Karlow Flame 3/1 | ✅ | ✅ |
| 18:59 Hove R4 | D4 285m | 3 Mylane Curly 112p 29% > 1 Selker Bay Belle 108p 27% > 6 Suppress Success 104p 25% | 6 Suppress Success 11/10 > 1 Selker Bay Belle 7/2 > 2 Pass The Puck 22/1 | ❌ | ✅ |
| 19:04 Valley R4 | D2 260m | 5 Swift Kimberely 113p 34% > 3 Burkos Buster 110p 32% > 2 Crokers Sun 82p 18% | 5 Swift Kimberely 4/11 > 2 Crokers Sun 5/1 > 4 Hawkfield Irish 7/1 | ✅ | ✅ |
| 19:06 Monmore R4 | A2 480m | 5 Newinn Rex 122p 32% > 6 Longacres Boycie 116p 28% > 2 Datona Vamoose 99p 20% | 2 Datona Vamoose 5/4 > 6 Longacres Boycie 9/4 > 5 Newinn Rex 3/1 | ❌ | ✅ |
| 19:11 Newcastle RJimmy Wright Future Stars Heat 3 | OR2 480m | 6 Blacklisted 100p 38% > 3 Toddys Time 88p 30% > 1 Lunar Dash 73p 22% | 3 Toddys Time 8/13 > 6 Blacklisted 2/1 > 1 Lunar Dash 6/1 | ❌ | ✅ |
| 19:14 Enniscorthy R2 | A6 480m | 1 Neds Friend 141p 42% > 6 Marions Bingo 99p 18% > 2 Tobergal Rosie 92p 16% | 2 Tobergal Rosie 7/1 > 1 Neds Friend 8/11 > 6 Marions Bingo 5/2 | ❌ | ✅ |
| 19:16 Hove R5 | A4 500m | 2 Saw Blaze 130p 40% > 6 Kerrs Apex 100p 22% > 4 Millionairess 79p 14% | 4 Millionairess 7/2 > 1 Clairekeith Jago 6/4 > 3 As Happy As Bryn 6/1 | ❌ | ✅ |
| 19:22 Monmore R5 | D4 264m | 6 Titanium Annie 134p 42% > 1 Alien Brat 90p 18% > 3 Englewood 86p 16% | 6 Titanium Annie 5/4 > 3 Englewood 9/1 > 4 Seven Brent 9/4 | ✅ | ✅ |
| 19:24 Valley R5 | A3 460m | 5 Santas Ranger 119p 34% > 6 Devista 90p 19% > 4 Gwyn Robyn 90p 19% | 5 Santas Ranger 3/1 > 3 Dornoch 7/1 > 2 Ohtherejet 11/4 | ✅ | ✅ |
| 19:27 Newcastle RJimmy Wright Future Stars Heat 4 | OR2 480m | 3 Howay Miley 111p 31% > 2 Son Of Athena 81p 17% > 4 Greenwell Kelly 81p 17% | 5 Thanks Magic 6/5 > 4 Greenwell Kelly 4/1 > 6 Sunnyside Fergie 11/1 | ❌ | ❌ |
| 19:31 Enniscorthy R3 | A5 480m | 6 Chloes Minute 128p 34% > 1 Related Two 111p 24% > 2 Whitewood Murf 94p 17% | 2 Whitewood Murf 100/30 > 3 Battstreet Lady 4/1 > 1 Related Two 3/1 | ❌ | ✅ |
| 19:33 Hove R6 | A3 500m | 5 Seomra Hachi 106p 26% > 2 Ela Sniper 100p 24% > 4 Swap Around 91p 20% | 4 Swap Around 11/10 > 5 Seomra Hachi 3/1 > 2 Ela Sniper 4/1 | ❌ | ✅ |
| 19:39 Monmore R6 | A6 480m | 1 Bounceback Bucks 105p 43% > 6 Yama King 95p 36% > 5 Downmexicoway 70p 21% | 2 Aero Skidoo 4/11 > 5 Downmexicoway 7/2 > 6 Yama King 4/1 | ❌ | ❌ |
| 19:42 Shelbourne Park R1 | A6 480m | 4 Deckies Tornado 100p 54% > 5 Droopys Bibi 91p 46% > 1 A New Leaf 0p 0% | 2 Boystown 5/4 > 1 A New Leaf 5/2 > 6 Sheer Grit 3/1 | ❌ | ❌ |
| 19:42 Valley R6 | D3 260m | 1 Wings Of War 135p 36% > 3 Cathals Rock 110p 22% > 4 Wet Morning 99p 18% | 1 Wings Of War 5/6 > 3 Cathals Rock 15/8 > 5 Glengar Isla 7/1 | ✅ | ✅ |
| 19:44 Newcastle RJimmy Wright Future Stars Heat 5 | OR2 480m | 2 Lady Gambet 126p 44% > 3 Toddys Texas 82p 19% > 1 Longacres Dolly 77p 17% | 5 Ballymac Kopek 10/3 > 1 Longacres Dolly 17/2 > 2 Lady Gambet 6/4 | ❌ | ❌ |
| 19:49 Hove R7 | A1 500m | 4 Blarney Roy 134p 35% > 6 Annadown Jacob 107p 20% > 5 Westwood Ted 93p 15% | 1 Yougo Freddie 7/2 > 3 Brideside Belle 7/1 > 2 Backoftheline 18/1 | ❌ | ❌ |
| 19:51 Enniscorthy R4 | A5 480m | 6 Whisper Kiki 121p 31% > 1 Stripe Kitty 98p 19% > 3 Ballinabola Star 96p 19% | 6 Whisper Kiki 9/4 > 2 Monbeg Park 3/1 > 3 Ballinabola Star 100/30 | ✅ | ✅ |
| 19:56 Monmore R7 | A3 480m | 6 Ballymac Prada 128p 32% > 4 Sugar Candice 118p 26% > 2 Emers Julie 104p 19% | 5 Longacres 9/4 > 6 Ballymac Prada 9/4 > 1 Zenith Scorpion 11/2 | ❌ | ❌ |
| 19:58 Valley R7 | A5 460m | 4 Glory Goodtime 105p 24% > 6 Honeygar Prince 104p 23% > 5 A Touch Of Class 98p 21% | 4 Glory Goodtime 15/8 > 1 Ashway Granite 9/2 > 3 Odds And Nods 4/1 | ✅ | ✅ |
| 20:01 Newcastle R6 | OR2 480m | 1 Ballymac Bill 130p 40% > 3 Shelookslikefun 117p 31% > 2 My Twilight Zone 94p 19% | 2 My Twilight Zone 13/2 > 1 Ballymac Bill 10/3 > 3 Shelookslikefun 2/1 | ❌ | ✅ |
| 20:02 Shelbourne Park RDecember Monthly Novice On2/on3 525 Semi-Final | ON2 480m | 5 Drumcrow Magico 135p 33% > 1 Gealltanas Bill 121p 25% > 6 Badminton Grieg 109p 20% | 1 Gealltanas Bill Evs > 6 Badminton Grieg 6/4 > 2 Gealltanas Zach 8/1 | ❌ | ✅ |
| 20:07 Hove R8 | D3 285m | 1 Makeyamindup 106p 27% > 2 Ghost Mode 96p 22% > 3 Pocket Darcey 89p 19% | 1 Makeyamindup 6/5 > 2 Ghost Mode 11/2 > 6 Portobello Quay 9/2 | ✅ | ✅ |
| 20:09 Enniscorthy R5 | A4 480m | 6 Toker Bridge 112p 27% > 4 Cians Bucko 98p 20% > 1 Fairly Light 84p 15% | 4 Cians Bucko 4/1 > 6 Toker Bridge 7/2 > 2 Highview Trive 11/4 | ❌ | ✅ |
| 20:13 Monmore R8 | A1 480m | 2 Aero Molly 120p 49% > 5 Vampire Bob 98p 31% > 3 Shronedraug Tom 75p 20% | 1 Cashin Lee 8/15 > 2 Aero Molly 7/2 > 5 Vampire Bob 11/4 | ❌ | ❌ |
| 20:16 Valley R8 | S2 645m | 1 Mongys Sydney 0p 0% > 2 Hawkfield Elvis 0p 0% > 4 Ashway Joe 0p 0% | 4 Ashway Joe 1/2 > 2 Hawkfield Elvis 4/1 > 5 Crokers Cian 4/1 | ❌ | ✅ |
| 20:19 Newcastle RPremier Greyhound Racing All England Cup Heat 1 | OR1 480m | 5 Darcys Dude 141p 37% > 3 Grouchos Chief 119p 24% > 1 Droopys Bookem 99p 16% | 3 Grouchos Chief 5/4 > 2 Whyaye Mister 12/1 > 1 Droopys Bookem 13/2 | ❌ | ✅ |
| 20:22 Shelbourne Park RDecember Monthly Novice On2/on3 525 Semi-Final | ON2 480m | 1 Vixen Encounter 127p 30% > 4 Droopys Plucky 126p 29% > 5 Gallant Nugget 83p 12% | 1 Vixen Encounter 2/1 > 3 Ifthe Hat Fits 6/4 > 2 Yaya Wan More 3/1 | ✅ | ✅ |
| 20:24 Hove R9 | A8 500m | 6 Rifle Bullet 104p 26% > 2 Violet Freya 98p 23% > 3 Legacy 83p 17% | 6 Rifle Bullet 5/2 > 5 Feelin Luckypunk 3/1 > 4 Ferryforth Bonny 10/3 | ✅ | ✅ |
| 20:26 Enniscorthy R6 | A4 480m | 5 Ballinabola Sean 116p 27% > 4 Crehelp Rebel 110p 24% > 3 Cant Be Slow 109p 24% | 5 Ballinabola Sean 3/1 > 6 Pinturicchio 4/1 > 3 Cant Be Slow 11/2 | ✅ | ✅ |
| 20:31 Monmore R9 | D4 264m | 6 Pay On Time 133p 62% > 3 See The Risk 76p 20% > 5 Burnpark Amber 72p 18% | 3 See The Risk 3/1 > 6 Pay On Time 8/11 > 1 Still Moment 4/1 | ❌ | ✅ |
| 20:34 Valley R9 | D2 260m | 4 Gizmo Mysterious 122p 31% > 6 Ashway Blastoff 120p 30% > 3 Hawkfield Feral 91p 17% | 4 Gizmo Mysterious 10/11 > 6 Ashway Blastoff 10/11 > 5 Rollerball 7/1 | ✅ | ✅ |
| 20:36 Newcastle RPremier Greyhound Racing All England Cup Heat 2 | OR1 480m | 4 Naochra 139p 48% > 5 Santas Amigo 110p 27% > 2 Montana Secret 55p 9% | 2 Montana Secret 3/1 > 4 Naochra 7/4 > 5 Santas Amigo 5/4 | ❌ | ✅ |
| 20:41 Hove R10 | A1 500m | 2 Tea For Me 124p 33% > 1 Jacktavern Mojo 106p 23% > 4 Ambiguous 100p 21% | 3 Slick Scout 10/3 > 4 Ambiguous 4/1 > 6 Studley Dudley 6/1 | ❌ | ❌ |
| 20:42 Shelbourne Park RChristmas Is Coming A4/A5 525 Round 1 Heat 1 | A4 480m | 4 Klassy Lucy 111p 23% > 5 Rosies Cashout 107p 21% > 6 Distant Dynamo 107p 21% | 4 Kilmore Guinness 5/4 > 2 Banacek 5/1 > 1 Nushkas Madra 5/2 | ✅ | ✅ |
| 20:43 Enniscorthy R7 | A3 480m | 5 Cushie Capaldi 142p 41% > 2 Elsie Mischief 97p 17% > 4 Highview Corner 92p 15% | 2 Elsie Mischief 9/4 > 5 Cushie Capaldi 9/4 > 4 Highview Corner 7/2 | ❌ | ✅ |
| 20:47 Monmore R10 | S3 630m | 4 Derrymoyle Blue 150p 89% > 6 Droopys Vanity 46p 11% > 1 Dromano Echo 0p 0% | 1 Dromano Echo 7/1 > 5 Prince Danny 3/1 > 6 Droopys Vanity 7/4 | ❌ | ✅ |
| 20:52 Valley R10 | A6 460m | 5 Gavins Cake 133p 40% > 6 Swift Kadesha 124p 33% > 2 Slid John 71p 12% | 6 Swift Kadesha 5/4 > 5 Gavins Cake 5/6 > 1 Knockroe Ace 10/1 | ❌ | ✅ |
| 20:54 Newcastle RPremier Greyhound Racing All England Cup Heat 3 | OR1 480m | 3 Firstpastthepost 103p 34% > 1 Sure Exile 85p 24% > 5 Woltemade 55p 13% | 3 Firstpastthepost 6/4 > 5 Woltemade 4/5 > 4 Toddys Vision 12/1 | ✅ | ✅ |
| 20:59 Hove R11 | A3 500m | 4 Yougo Finn 116p 31% > 5 Burrows Sonic 99p 22% > 3 Cloheena Del Boy 93p 20% | 3 Cloheena Del Boy 6/5 > 5 Burrows Sonic 3/1 > 6 Dawncourt Dolly 6/1 | ❌ | ✅ |
| 21:01 Enniscorthy R8 | A3 480m | 3 Ravens Lady 122p 30% > 5 Nala Fizz 101p 20% > 4 Tomahurra Scar 95p 18% | 4 Tomahurra Scar 7/2 > 3 Ravens Lady 11/2 > 1 Murials Way 4/1 | ❌ | ✅ |
| 21:02 Shelbourne Park RChristmas Is Coming A4/A5 525 Round 1 Heat 2 | A4 480m | 6 Highview Focus 100p 34% > 1 Wiffens Gold 89p 28% > 4 Henrithesecond 81p 23% | 3 Cue The Blue Evs > 5 Ropewalk Eclipse 3/1 > 4 Taplagh Bonnie 6/1 | ❌ | ❌ |
| 21:04 Monmore R11 | D3 264m | 6 Lukey Bee 122p 31% > 2 Born Goddess 120p 29% > 4 Aero Fuengi 111p 25% | 1 Crossfield Jess 15/8 > 2 Born Goddess 9/2 > 4 Aero Fuengi 6/1 | ❌ | ❌ |
| 21:09 Valley R11 | D4 260m | 5 Affleck Salsabil 122p 35% > 2 Scotrath Buck 104p 25% > 3 Tagalong Jess 80p 15% | 5 Affleck Salsabil 4/5 > 3 Tagalong Jess 7/1 > 2 Scotrath Buck 16/1 | ✅ | ✅ |
| 21:11 Newcastle RPremier Greyhound Racing All England Cup Heat 4 | OR1 480m | 1 Grouchos Frank 116p 32% > 6 Droopys Buck 106p 27% > 3 Kilmore Cash 90p 19% | 1 Grouchos Frank 5/2 > 6 Droopys Buck 9/2 > 3 Kilmore Cash 9/2 | ✅ | ✅ |
| 21:12 Enniscorthy R1 | ON2 480m | 1 Stripe Aoife 0p 0% > 2 Gimont Belle 0p 0% > 3 Donishall Ace 0p 0% | 3 Donishall Ace 6/4 > 5 Ballinabola Lyla 2/1 > 2 Gimont Belle 3/1 | ❌ | ✅ |
| 21:16 Hove R12 | A3 500m | 3 Droopys Prospect 117p 40% > 6 Stan And Deliver 98p 27% > 2 Silverhill Woody 79p 18% | 6 Stan And Deliver 9/4 > 2 Silverhill Woody 10/11 > 4 Conscientious 12/1 | ❌ | ✅ |
| 21:22 Shelbourne Park RChristmas Is Coming A4/A5 525 Round 1 Heat 3 | A4 480m | 5 Darraghs Cashout 149p 51% > 1 Snazzy Black 118p 28% > 6 Kilmore Tomahawk 63p 9% | 6 Kilmore Tomahawk 7/4 > 3 Magicos Girl 3/1 > 4 Tommys Gift 2/1 | ❌ | ✅ |
| 21:23 Monmore R12 | S2 630m | 5 Ballybough Mikey 153p 48% > 1 Slick Sabre 126p 28% > 3 Longacres Diddy 87p 13% | 1 Slick Sabre 1/2 > 5 Ballybough Mikey 9/1 > 3 Longacres Diddy 5/1 | ❌ | ✅ |
| 21:25 Enniscorthy R2 | A6 480m | 3 Ballinabola Maya 50p 100% > 1 Stripe Yvonne 0p 0% > 2 Terrific Thief 0p 0% | 4 Ballinabola Rob 3/1 > 3 Ballinabola Maya 2/1 > 5 Could Be Ace 2/1 | ❌ | ❌ |
| 21:28 Newcastle RPremier Greyhound Racing All England Cup Heat 5 | OR1 480m | 2 Slingshot Poppy 100p 30% > 3 Kilara Charli 89p 24% > 1 Born Scooby 82p 21% | 2 Slingshot Poppy 1/6 > 1 Born Scooby 8/1 > 6 Fabulous Harmony 11/1 | ✅ | ✅ |
| 21:42 Shelbourne Park RChristmas Is Coming A4/A5 525 Round 1 Heat 4 | A4 480m | 4 Wishful Peggy 116p 30% > 3 Vale Raven 93p 19% > 5 At Large 91p 18% | 5 At Large 7/4 > 2 Beebolt Sky 4/1 > 3 Vale Raven 5/2 | ❌ | ✅ |
| 21:46 Newcastle RPremier Greyhound Racing All England Cup Heat 6 | OR1 480m | 1 Betgoodwin Eddy 156p 59% > 2 Droopys Trade 95p 17% > 5 Ballycian Boy 67p 10% | 6 Tanju Magic 6/4 > 4 Nitro Nylo 50/1 > 1 Betgoodwin Eddy 10/11 | ❌ | ❌ |
| 22:02 Shelbourne Park R8 | A3 480m | 2 She Takes Cash 126p 31% > 6 Pauls Pick 109p 22% > 4 Daithis Millie 94p 16% | 4 Daithis Millie 4/1 > 1 Aussie Eagle 6/1 > 2 She Takes Cash 6/4 | ❌ | ✅ |
| 10:32 Harlow R1 | A7 415m | 3 Hatmore Stockey 104p 35% > 2 Gothic Lucretia 99p 31% > 1 Moaning Medow 75p 19% | 5 Catunda Cash 11/4 > 2 Gothic Lucretia 2/1 > 4 Salems Pernod 5/2 | ❌ | ❌ |
| 10:48 Harlow R2 | D5 238m | 5 Yahoo Anna 108p 26% > 1 Tapa Torpedo 100p 22% > 6 Savourtheflavour 80p 15% | 6 Savourtheflavour 15/8 > 2 Fenview Ladygrey 10/1 > 3 Minnies Daria 11/4 | ❌ | ✅ |
| 11:01 Hove R1 | A9 500m | 5 Adalida 114p 37% > 3 Cloheena Rodney 84p 20% > 6 Sharp Surprise 72p 16% | 4 Stefans Bomb 10/1 > 3 Cloheena Rodney 5/1 > 2 Droopys Givitago 4/5 | ❌ | ❌ |
| 11:04 Harlow R3 | A7 415m | 4 Rathmeehan Judi 102p 28% > 6 Scroggy Moe 96p 25% > 1 Be The Key 82p 19% | 6 Scroggy Moe 2/1 > 2 Boswellion 6/4 > 4 Rathmeehan Judi 9/4 | ❌ | ✅ |
| 11:09 Central Park R1 | D4 277m | 1 Freda My Blondie 122p 27% > 5 Silver Trumpet 120p 26% > 6 Renaes Baby 103p 19% | 1 Freda My Blondie 5/2 > 3 Woodys Lover 9/2 > 2 Hollyoak Poppet 13/2 | ✅ | ✅ |
| 11:13 Mullingar R1 | A2 480m | 5 Sultao Queen 109p 23% > 1 Apache Gem 102p 21% > 2 Killeshil Callie 100p 20% | 3 Marinas Rocket 3/1 > 5 Sultao Queen 9/4 > 2 Killeshil Callie 4/1 | ❌ | ❌ |
| 11:18 Hove R2 | A2 500m | 5 Pour Decisions 115p 30% > 4 Montalto Mist 98p 22% > 2 Montalto Glory 96p 21% | 2 Montalto Glory 10/3 > 1 Ferndale Model 11/4 > 5 Pour Decisions 6/4 | ❌ | ✅ |
| 11:21 Harlow R4 | D4 238m | 6 Doggy Parton 107p 28% > 1 Rathmeehan Honey 95p 22% > 3 Moaning Taylor 93p 21% | 6 Doggy Parton 5/4 > 2 Black Len 11/4 > 1 Rathmeehan Honey 4/1 | ✅ | ✅ |
| 11:27 Central Park R2 | A4 491m | 3 Sterling Lady 126p 31% > 4 Shadow Warrior 118p 27% > 6 Aghaburren Pete 96p 17% | 4 Shadow Warrior 13/2 > 1 Beach Bum 9/1 > 5 Catunda Luca 11/2 | ❌ | ✅ |
| 11:29 Mullingar R2 | A4 480m | 5 Star Tom 106p 25% > 4 Purmac Paddy 97p 21% > 1 Nuns Beach 94p 20% | 1 Nuns Beach 13/8 > 6 Feora Jane 5/1 > 5 Star Tom 11/4 | ❌ | ✅ |
| 11:34 Hove R3 | A4 500m | 6 Razldazl Royco 109p 28% > 2 Coppeen Class 102p 25% > 1 Amazing Force 87p 18% | 3 Close To You 9/1 > 2 Coppeen Class 5/2 > 1 Amazing Force 9/4 | ❌ | ❌ |
| 11:38 Harlow R5 | A6 415m | 2 Highview Guid 103p 29% > 4 Moaning Gamble 102p 28% > 6 Miss Margaret 72p 15% | 3 Cofam Spurs 7/2 > 4 Moaning Gamble 2/1 > 1 Fenview Tammy 9/2 | ❌ | ❌ |
| 11:43 Central Park R3 | D1 277m | 6 King Iggy 131p 32% > 4 Swift United 109p 21% > 5 Rossa Annie 101p 18% | 4 Swift United 5/2 > 3 Genuine Sambuca 7/2 > 5 Rossa Annie 11/1 | ❌ | ✅ |
| 11:45 Mullingar R3 | A6 480m | 5 Revilo Grace 108p 28% > 4 Control Tower 84p 17% > 3 Tibbermore 81p 16% | 4 Control Tower 7/2 > 2 Monaco Jet 15/8 > 1 Snadger 7/1 | ❌ | ✅ |
| 11:52 Hove R4 | A5 500m | 2 Irrelevent 121p 30% > 5 Dinner Billycat 104p 22% > 6 Ballybob Curtis 94p 18% | 5 Dinner Billycat 9/4 > 3 Coolavanny Sissy 9/2 > 6 Ballybob Curtis 5/2 | ❌ | ✅ |
| 11:54 Harlow R6 | D5 238m | 4 Bambina 116p 28% > 2 Bit Of Cover 111p 25% > 6 Knotmor Blake 98p 20% | 5 Kiskillo 6/1 > 1 Battle Grace 11/2 > 4 Bambina 7/2 | ❌ | ❌ |
| 12:01 Central Park R4 | A2 491m | 5 Windsor Times 110p 33% > 4 Dapper Beth 103p 29% > 2 Sportsmans Jet 94p 24% | 2 Sportsmans Jet 11/8 > 1 Mydras Supreme 11/4 > 3 Beach Body 15/2 | ❌ | ✅ |
| 12:04 Mullingar R4 | A7 480m | 3 Bluejig Rose 104p 29% > 4 Salsa Joy 103p 28% > 2 Trapper Star 81p 18% | 3 Bluejig Rose 11/4 > 5 Autumn Prince 6/1 > 2 Trapper Star 6/4 | ✅ | ✅ |
| 12:09 Hove R5 | A4 500m | 6 Droopys Bafta 125p 36% > 2 Newinn Ginger 103p 23% > 4 Coppice Denver 79p 15% | 1 First Chosen 7/2 > 2 Newinn Ginger 7/4 > 6 Droopys Bafta 15/8 | ❌ | ❌ |
| 12:12 Harlow R7 | A7 415m | 6 Ballintine Ten 101p 28% > 1 Cofam Girl 86p 21% > 3 Stuckonthepuzzle 85p 21% | 1 Cofam Girl 9/4 > 2 Salems Disaronno 3/1 > 3 Stuckonthepuzzle 11/8 | ❌ | ✅ |
| 12:18 Central Park R5 | D2 277m | 5 Catunda Flo 127p 31% > 4 Ropewalk Flyte 120p 27% > 1 Hollyoak Maggie 91p 15% | 2 Barnfield Honey 11/4 > 5 Catunda Flo 11/8 > 1 Hollyoak Maggie 6/1 | ❌ | ❌ |
| 12:21 Mullingar R5 | A3 480m | 5 Rivendell Pixie 127p 33% > 3 Hotshot Shadow 110p 24% > 2 Breffni Katie 89p 15% | 6 Careful Prince 11/2 > 5 Rivendell Pixie 100/30 > 3 Hotshot Shadow 7/2 | ❌ | ❌ |
| 12:26 Hove R6 | A11 500m | 4 Punk Rock Picard 103p 28% > 2 Annie Eva Afta 97p 25% > 6 Gun Maker 72p 15% | 5 Crude Dude 7/1 > 1 Speed Time 7/1 > 3 Killeacle Nicky 9/2 | ❌ | ❌ |
| 12:29 Harlow R8 | D3 238m | 5 Barrington Chap 147p 51% > 6 Minnies Vika 87p 15% > 1 More Firepower 79p 13% | 3 Rains Bono 5/1 > 4 Moaning Saliba 10/11 > 5 Barrington Chap 5/2 | ❌ | ❌ |
| 12:34 Central Park R6 | A5 491m | 3 Beach Weather 105p 34% > 6 Beach Party 95p 27% > 1 Abbodabbo Emma 83p 22% | 3 Beach Weather 3/1 > 2 Bregogue Rachel 11/10 > 1 Abbodabbo Emma 11/2 | ✅ | ✅ |
| 12:38 Mullingar R6 | A6 480m | 5 Getup Me Moosh 102p 23% > 6 Clodcar Lilly 99p 22% > 2 Killeshil Hazel 89p 18% | 2 Killeshil Hazel 100/30 > 6 Clodcar Lilly 7/2 > 1 Julies Pat 6/1 | ❌ | ✅ |
| 12:42 Hove R7 | A5 500m | 6 Millers Gem 134p 45% > 3 Seomra Pipp 96p 21% > 4 Cant Hurry Love 79p 15% | 6 Millers Gem 15/8 > 3 Seomra Pipp 11/1 > 5 Real Diamond 13/8 | ✅ | ✅ |
| 12:46 Harlow R9 | A6 415m | 1 Moaning Simone 132p 53% > 6 For Noreen 79p 18% > 3 Salems Anarchy 73p 16% | 1 Moaning Simone 2/1 > 6 For Noreen 13/8 > 3 Salems Anarchy 13/8 | ✅ | ✅ |
| 12:51 Central Park R7 | D5 277m | 5 Barnora Alexa 132p 37% > 6 Closed Route 94p 17% > 1 Renaes Girl 92p 17% | 5 Barnora Alexa 6/5 > 6 Closed Route 7/2 > 1 Renaes Girl 15/2 | ✅ | ✅ |
| 12:54 Mullingar R7 | A4 480m | 3 Cushie Spitfire 107p 23% > 5 Breffni Sheila 107p 23% > 1 Mad About Rovers 101p 21% | 2 Balthasar 11/2 > 3 Cushie Spitfire 3/1 > 6 Keanos Magic 8/1 | ❌ | ❌ |
| 12:59 Hove R8 | D1 285m | 2 Bengals Champ 121p 68% > 5 Elite Liberty 84p 32% > 1 Dashing Millie 0p 0% | 6 Short Blue 6/1 > 4 Avarua Herbie 8/11 > 1 Dashing Millie 6/1 | ❌ | ❌ |
| 13:03 Harlow R10 | D5 238m | 3 Velvet Carla 123p 34% > 6 Tanvalley Robin 122p 33% > 4 Moaning Tini 87p 17% | 2 Moaning Mccoist 5/1 > 1 Klassical Mia 5/2 > 4 Moaning Tini 7/2 | ❌ | ❌ |
| 13:08 Central Park R8 | A1 491m | 2 Devonshire Lady 144p 38% > 5 Jumpstart Sarah 131p 29% > 6 Swift What 78p 10% | 4 Cold Blow Lane 6/1 > 6 Swift What 5/2 > 5 Jumpstart Sarah 5/2 | ❌ | ❌ |
| 13:12 Mullingar R1 | A5 480m | 1 Generationcash 117p 31% > 2 Lady Pretender 101p 22% > 5 Marinas Shadow 76p 14% | 3 Lightfoot Vine - > 5 Marinas Shadow - > 4 Exiles Bucko - | ❌ | ❌ |
| 13:17 Hove R9 | A11 500m | 5 Reefer Madness 105p 31% > 6 Airlie Coogee 105p 31% > 4 Punkrock Pitstop 78p 18% | 6 Airlie Coogee 3/1 > 3 Butterbridge Fiz 4/1 > 1 Fauna Rae 16/1 | ❌ | ✅ |
| 13:19 Harlow R11 | A7 415m | 2 Speedy Gene 97p 31% > 6 Salems Margarita 86p 25% > 5 Smiling Ollie 79p 22% | 3 Salems Ouzo 11/4 > 2 Speedy Gene 11/8 > 6 Salems Margarita 2/1 | ❌ | ❌ |
| 13:26 Central Park R9 | D5 277m | 4 Hollyoak Peace 119p 30% > 5 Hollyhill Ben 102p 21% > 6 Marinas Bubble 94p 18% | 3 Samrose Jet 7/2 > 4 Hollyoak Peace 4/1 > 5 Hollyhill Ben 7/2 | ❌ | ❌ |
| 13:33 Hove R10 | A2 500m | 3 Punk Rock Rose 128p 35% > 6 Mertonaby Simon 124p 33% > 2 Downsman Bowler 74p 12% | 1 Sheer Haze 5/2 > 6 Mertonaby Simon 3/1 > 2 Downsman Bowler 11/2 | ❌ | ❌ |
| 13:37 Harlow R12 | D4 238m | 1 Maxgrove Diamond 135p 60% > 6 Rapido Aria 98p 29% > 4 Juke Special 48p 11% | 1 Maxgrove Diamond 4/6 > 4 Juke Special 11/2 > 6 Rapido Aria 13/8 | ✅ | ✅ |
| 13:42 Central Park R10 | A2 491m | 4 Beach Time 128p 36% > 2 Hollyoak Bailey 109p 24% > 3 Hollyoak Pablo 95p 19% | 4 Beach Time 5/4 > 2 Hollyoak Bailey 11/8 > 6 Windsor Beauty 18/1 | ✅ | ✅ |
| 13:51 Hove R11 | D4 285m | 1 Punkrock Hotshot 101p 30% > 3 Small Boss 92p 25% > 4 Monbeg Mystery 90p 24% | 5 Herbanator 18/1 > 3 Small Boss 13/8 > 2 Okie Cokie 17/2 | ❌ | ❌ |
| 13:54 Harlow R13 | A7 415m | 3 Ballybrennan Tim 130p 44% > 1 Skidrow Jake 78p 16% > 2 Hes Always Right 78p 16% | 3 Ballybrennan Tim 3/1 > 2 Hes Always Right 2/1 > 1 Skidrow Jake 6/1 | ✅ | ✅ |
| 13:59 Central Park R11 | A1 491m | 3 Outdoor Annie 116p 46% > 2 Beach Bonzo 90p 27% > 1 Swift Yesterday 89p 27% | 4 Snowdon Champ Evs > 1 Swift Yesterday 13/8 > 2 Beach Bonzo 13/2 | ❌ | ❌ |
| 14:07 Hove R12 | A2 500m | 6 Vegan Warrior 121p 28% > 4 Kevinsfort Away 110p 23% > 3 Glideaway Joey 93p 16% | 5 Montalto Ranger 17/2 > 3 Glideaway Joey 2/1 > 6 Vegan Warrior 5/2 | ❌ | ❌ |
| 14:11 Harlow R14 | D5 238m | 4 Moaning Ross 102p 24% > 3 Catunda Remi 87p 18% > 5 Catunda Theo 86p 17% | 5 Catunda Theo 7/1 > 1 Battle Ariya 15/8 > 2 Adamant Breeze 10/1 | ❌ | ✅ |
| 14:14 Central Park R12 | A3 491m | 5 Swift Quail 119p 28% > 1 Swift Paxton 106p 21% > 6 Lemon Luna 103p 20% | 5 Swift Quail 12/1 > 3 Beach Trip 4/1 > 6 Lemon Luna 5/2 | ✅ | ✅ |
| 14:23 Towcester R1 | B4 460m | 6 Amka Bruce 125p 36% > 4 Miss Money Mad 109p 26% > 3 Ballymac Ventry 93p 19% | 4 Miss Money Mad 11/8 > 6 Amka Bruce 13/2 > 3 Ballymac Ventry 9/4 | ❌ | ✅ |
| 14:26 Star Pelaw R1 | HP 245m | 1 Hi Tyson 0p 0% > 2 Lucy Jay 0p 0% > 3 Loughside Roisin 0p 0% | 4 Shesasassylassy 10/3 > 1 Hi Tyson 5/4 > 5 Jolly Draw 7/1 | ❌ | ❌ |
| 14:29 Kinsley R1 | D3 268m | 5 Glenvale Jolly 152p 54% > 2 Grovenor Bigsox 87p 15% > 4 Deacon Hope 86p 14% | 5 Glenvale Jolly 11/4 > 2 Grovenor Bigsox 7/4 > 6 Swift Paddle 5/1 | ✅ | ✅ |
| 14:36 Newcastle R1 | A4 480m | 3 Droopys Renee 98p 20% > 4 Byebye Tonali 98p 20% > 2 Highmeadow Mover 97p 19% | 4 Byebye Tonali 11/4 > 2 Highmeadow Mover 7/2 > 5 Coolemount Raid 9/2 | ❌ | ✅ |
| 14:41 Towcester R2 | A6 500m | 1 Trapstylebashful 117p 31% > 5 Easy Links 88p 17% > 4 Vinegarhill Luna 82p 15% | 4 Vinegarhill Luna 5/1 > 6 Arrigle Blue 10/3 > 1 Trapstylebashful 10/3 | ❌ | ✅ |
| 14:44 Star Pelaw R2 | A6 435m | 4 Fenay Lane 115p 32% > 5 Triple Upgrade 112p 30% > 2 Kilbarry Limit 91p 20% | 5 Triple Upgrade 4/5 > 4 Fenay Lane 13/8 > 3 Hells Babe 6/1 | ❌ | ✅ |
| 14:48 Kinsley R2 | A5 462m | 3 Hazelgrove Pixie 125p 38% > 5 Romantic River 98p 22% > 1 Disco Kate 92p 20% | 2 Killieford Alpha 4/1 > 1 Disco Kate 15/8 > 3 Hazelgrove Pixie 3/1 | ❌ | ❌ |
| 14:54 Newcastle R2 | HP 480m | 6 A Bit Of Megan 106p 38% > 3 Newinn Zulu 84p 24% > 5 Vinegarhill Rhys 65p 17% | 1 Howay Angel 15/8 > 4 Grouchos George 9/2 > 6 A Bit Of Megan 9/4 | ❌ | ❌ |
| 15:01 Towcester R3 | D1 270m | 4 Vegas Chatter 115p 29% > 5 Under The Bridge 114p 28% > 2 Outback Outlaw 94p 19% | 2 Outback Outlaw 4/1 > 4 Vegas Chatter 5/2 > 1 Skilled Prince 7/1 | ❌ | ✅ |
| 15:03 Star Pelaw R3 | A2 435m | 1 Freedom Ozark 141p 35% > 6 Laylas Legend 138p 32% > 5 Affane Fox 93p 13% | 2 Badger Trippet 8/1 > 5 Affane Fox 5/6 > 6 Laylas Legend 5/2 | ❌ | ❌ |
| 15:07 Kinsley R3 | D2 268m | 5 Jella 115p 30% > 6 Me Birthday 114p 29% > 2 Deecee Gracie 84p 16% | 6 Me Birthday 2/1 > 4 Gizmo Panther 13/2 > 3 Ballymac Baxter 4/1 | ❌ | ✅ |
| 15:13 Newcastle R3 | A2 480m | 1 Good Teddy 111p 25% > 6 Droopys Blondie 100p 20% > 5 Tammy The Best 99p 19% | 1 Good Teddy 11/4 > 2 Aghadown Delek 15/2 > 3 Alnwick Nidge 9/2 | ✅ | ✅ |
| 15:19 Towcester R4 | D2 270m | 4 Amka Patch 142p 41% > 3 Longcroft Prince 94p 16% > 6 Frankton Poppy 89p 14% | 4 Amka Patch 8/11 > 3 Longcroft Prince 3/1 > 6 Frankton Poppy 5/1 | ✅ | ✅ |
| 15:22 Star Pelaw R4 | A3 435m | 1 Bisto Jayden 111p 33% > 4 Skilmafilly 103p 29% > 2 Links Ginola 85p 20% | 4 Skilmafilly 6/4 > 3 Rios July 6/4 > 2 Links Ginola 10/1 | ❌ | ✅ |
| 15:26 Kinsley R4 | A4 462m | 4 Norristown May 147p 51% > 5 Lundhill Alfie 86p 15% > 1 Ballymac Dalton 78p 13% | 3 Knotmor Ace 6/4 > 5 Lundhill Alfie 11/2 > 1 Ballymac Dalton 7/4 | ❌ | ❌ |
| 15:32 Newcastle R4 | A7 480m | 2 Greenhill Jazz 105p 25% > 3 Medusa 98p 22% > 4 Munoz Onthe Kop 92p 19% | 2 Greenhill Jazz 9/4 > 6 Easy Oz 20/1 > 1 Grouchos Saphire 5/4 | ✅ | ✅ |
| 15:38 Towcester R5 | B1 460m | 4 Toomevara Sheera 120p 29% > 3 Highview Conor 95p 18% > 1 Savana Devon 87p 15% | 4 Toomevara Sheera 3/1 > 2 Wentworth Derek 10/3 > 6 Mustang Fashion 5/2 | ✅ | ✅ |
| 15:41 Star Pelaw R5 | D4 245m | 6 Phantasma 130p 40% > 3 Westfield Cruse 101p 22% > 1 Ballyquin Ginny 91p 18% | 4 Cowboy Diego 6/1 > 6 Phantasma 10/11 > 1 Ballyquin Ginny 15/8 | ❌ | ❌ |
| 15:44 Kinsley R5 | A3 462m | 2 Butts Legend 113p 30% > 3 Aghaburren Lucas 103p 25% > 1 Lundhill Ellie 94p 20% | 2 Butts Legend 11/10 > 4 Grantstown Road 9/2 > 5 Amazing Molly 15/2 | ✅ | ✅ |
| 15:51 Newcastle R5 | A6 480m | 2 Vixons Eggshell 121p 31% > 4 Blackhouse Tom 102p 22% > 5 Blackhouse Peggy 97p 19% | 4 Blackhouse Tom 3/1 > 5 Blackhouse Peggy 7/2 > 3 Alnwick Nuke 10/3 | ❌ | ✅ |
| 15:57 Towcester R6 | D4 270m | 5 Beaming Duke 100p 22% > 6 Trapstyle Sleepy 94p 19% > 3 Swift Isla 93p 19% | 6 Trapstyle Sleepy 13/8 > 1 Michaels Wildcat 10/3 > 2 Scooby Van Gogh 20/1 | ❌ | ✅ |
| 15:59 Star Pelaw R6 | D2 245m | 5 Keefill Digger 117p 47% > 4 Glenbowen Mabel 94p 30% > 1 Cherry Darling 80p 23% | 5 Keefill Digger 8/1 > 6 Statsman 8/15 > 1 Cherry Darling 5/1 | ✅ | ✅ |
| 16:03 Kinsley R6 | A4 462m | 2 Grovenor Albie 137p 43% > 4 Conlig Annie 112p 26% > 1 Grovenor Lynx 75p 12% | 6 Da Man Joey 11/1 > 4 Conlig Annie 5/4 > 3 Hollywell Spice 4/1 | ❌ | ❌ |
| 16:28 Newcastle R7 | A2 480m | 4 A Bit Of Betty 120p 31% > 2 Crooks On Fire 116p 29% > 3 Wipe The Slate 91p 18% | 2 Crooks On Fire 8/11 > 5 Four Over 7/1 > 4 A Bit Of Betty 7/2 | ❌ | ✅ |
| 16:34 Towcester R8 | B2 460m | 6 Ballymac Andre 136p 36% > 4 Ballymac Debdeb 109p 21% > 2 Ballymac Dashel 89p 14% | 2 Ballymac Dashel 3/1 > 3 Limerick Quaid 9/4 > 6 Ballymac Andre 5/1 | ❌ | ✅ |
| 16:37 Star Pelaw R8 | A4 435m | 2 Am The Gaffer 115p 38% > 3 Rubber Ducky 103p 30% > 5 Baby Reindeer 97p 27% | 1 Bollinger Boy 7/2 > 3 Rubber Ducky 8/13 > 2 Am The Gaffer 5/1 | ❌ | ❌ |
| 16:41 Kinsley R8 | A5 462m | 1 Pretty Rosie 107p 28% > 5 Step The Beat 94p 22% > 4 Betweenthe Lines 93p 21% | 5 Step The Beat 8/1 > 4 Betweenthe Lines 5/1 > 3 Deecee Kara 7/2 | ❌ | ✅ |
| 16:47 Newcastle R8 | A6 480m | 5 A Bit Of Ebony 122p 33% > 6 Alnwick Barney 88p 17% > 3 Abit Of Silly 87p 17% | 4 Alnwick Gem 13/2 > 5 A Bit Of Ebony 11/8 > 2 Antepost Extra 13/2 | ❌ | ❌ |
| 16:53 Towcester R9 | B4 460m | 4 Ya Rite 112p 35% > 3 Topper Shea 107p 32% > 5 Bambis Miss 87p 21% | 4 Ya Rite 4/9 > 3 Topper Shea 3/1 > 5 Bambis Miss 6/1 | ✅ | ✅ |
| 16:59 Kinsley R9 | A6 462m | 1 Golan Zoe 110p 32% > 2 Dairyland Jose 97p 24% > 6 Swift Paulina 91p 22% | 2 Dairyland Jose 15/8 > 5 Mid Tipp Scar 9/2 > 6 Swift Paulina 5/2 | ❌ | ✅ |
| 17:06 Newcastle R9 | A3 480m | 1 Tinnock Sheba 105p 23% > 2 Hardwick Teddy 104p 22% > 3 Droopys Getin 92p 18% | 2 Hardwick Teddy 5/2 > 1 Tinnock Sheba 6/1 > 5 Blackhouse Flock 12/1 | ❌ | ✅ |
| 17:12 Towcester R10 | D3 270m | 2 Cootehill 109p 24% > 5 Coolavanny Steve 109p 24% > 4 Holmleigh Hailey 85p 15% | 6 Slaheny Storm 7/1 > 5 Coolavanny Steve 11/8 > 4 Holmleigh Hailey 9/1 | ❌ | ❌ |
| 17:18 Kinsley R10 | D4 268m | 5 Lynnway Again 107p 25% > 3 Real Queen 104p 24% > 4 Swift Office 79p 14% | 5 Lynnway Again 15/8 > 6 Crystal Buck 6/1 > 2 Caddells Pride 11/4 | ✅ | ✅ |
| 17:24 Newcastle R10 | A7 480m | 3 Under The Skin 106p 26% > 2 Grouchos Amigo 90p 19% > 5 Chamonix 89p 19% | 6 Girl Of Exile 13/2 > 1 Blackhouseharley 4/1 > 2 Grouchos Amigo 3/1 | ❌ | ❌ |
| 17:31 Towcester R11 | A5 500m | 5 Fabulous Allana 123p 36% > 4 Savana Perama 100p 23% > 3 Eagles Kraken 83p 16% | 4 Savana Perama 9/4 > 2 Ottawa Girl 11/10 > 5 Fabulous Allana 4/1 | ❌ | ✅ |
| 17:37 Kinsley R11 | A7 462m | 1 Carra Em 108p 31% > 2 Eagles Magic 97p 25% > 4 Hazelgrove Siren 90p 22% | 3 Hazelgrove Vixen 11/4 > 4 Hazelgrove Siren 10/3 > 6 Velvet Vicky 4/1 | ❌ | ❌ |
| 17:43 Newcastle R11 | A4 480m | 5 Dryland Velvet 122p 30% > 2 A Bit Of Maur 105p 21% > 6 Romeo Elite 105p 21% | 4 Fabulous Shona 4/1 > 2 A Bit Of Maur 11/10 > 6 Romeo Elite 6/1 | ❌ | ❌ |
| 17:49 Towcester R12 | D3 270m | 1 Monroe Bess 101p 22% > 5 Amka Jax 96p 20% > 3 Choices Range 89p 17% | 6 St Edmunds Dan 11/4 > 4 Creative Way 6/1 > 1 Monroe Bess 2/1 | ❌ | ❌ |
| 17:51 Harlow R1 | A7 415m | 5 Breakaway Bell 125p 38% > 1 Jumbos Mia 113p 30% > 4 Hollywood Athena 74p 14% | 1 Jumbos Mia 13/8 > 6 The Other Rafa 6/1 > 3 Ravenswood Blake 3/1 | ❌ | ✅ |
| 17:56 Kinsley R12 | D5 268m | 6 Swift Lambada 123p 35% > 2 Chamberlain Jet 105p 24% > 3 Swift Charlotte 105p 24% | 5 Laylas Friend 11/10 > 2 Chamberlain Jet 5/1 > 4 Killieford Hope 33/1 | ❌ | ❌ |
| 18:02 Newcastle R12 | A6 480m | 6 Drombeg Olive 101p 23% > 3 Stormy Kira 100p 22% > 1 Blackhousehariet 88p 18% | 6 Drombeg Olive 5/1 > 4 Lady Of Bebba 4/1 > 1 Blackhousehariet 11/8 | ✅ | ✅ |
| 18:08 Dunstall Park R1 | A8 480m | 5 Knock Voodoo 114p 35% > 1 Taffy Wrexham 100p 26% > 2 Kanturk Rural 74p 16% | 5 Knock Voodoo 6/4 > 1 Taffy Wrexham 9/4 > 2 Kanturk Rural 15/8 | ✅ | ✅ |
| 18:11 Harlow R2 | D5 238m | 4 Foxrock Bell 118p 39% > 2 Savanalittlelegs 110p 33% > 1 Small But Speedy 82p 19% | 4 Foxrock Bell 4/6 > 2 Savanalittlelegs 11/10 > 5 Shortwood Ally 25/1 | ✅ | ✅ |
| 09:45 Thurles R1 | A6 480m | 3 Bandit Maggie 118p 68% > 2 Gealltanas Alex 79p 32% > 1 Gediminas 0p 0% | 2 Gealltanas Alex - > 4 Brookstown Diva - > 3 Bandit Maggie - | ❌ | ✅ |
| 09:58 Thurles R2 | ON2 480m | 1 Bogger Digger 0p 0% > 2 Liberty Benson 0p 0% > 3 Drish Crescent 0p 0% | 6 Glengar Hercules - > 3 Drish Crescent - > 1 Bogger Digger - | ❌ | ❌ |
| 10:26 Thurles R1 | A7 480m | 1 Dafairatshinrone 123p 33% > 2 Millsy 98p 20% > 5 Cabra Flash 90p 17% | 1 Dafairatshinrone 11/8 > 3 Tonagha Nando 6/1 > 4 Botswana Jewel 11/2 | ✅ | ✅ |
| 10:32 Doncaster R1 | B2 450m | 4 Busy Cailin 120p 27% > 3 Daleroad Dasher 109p 22% > 5 Redbrick Beckham 96p 17% | 3 Daleroad Dasher 9/4 > 1 Cockneys Gals 5/2 > 5 Redbrick Beckham 4/1 | ❌ | ✅ |
| 10:41 Thurles R2 | A4 480m | 4 Anytime Hunter 137p 38% > 6 Rathfalla Salah 104p 20% > 2 Bull Run Buggy 93p 16% | 6 Rathfalla Salah 5/2 > 2 Bull Run Buggy 7/2 > 4 Anytime Hunter - | ❌ | ✅ |
| 10:48 Doncaster R2 | B4 450m | 1 Redbrick Rose 113p 28% > 4 Easy Guy 87p 17% > 3 Thirty Bear 87p 17% | 3 Thirty Bear 5/1 > 4 Easy Guy 15/8 > 2 Comer Penny 4/1 | ❌ | ✅ |
| 10:57 Thurles R3 | A3 480m | 1 Too Easy 141p 40% > 4 Cabra Rambo 119p 25% > 5 Rosmult Shorty 74p 10% | 6 Stephens Bliss 4/1 > 1 Too Easy - > 2 Tonagha Cabra 20/1 | ❌ | ❌ |
| 11:01 Monmore R1 | A9 480m | 2 Seven Stars 94p 23% > 3 Newinn Pauline 89p 20% > 1 Swift Cami 81p 18% | 2 Seven Stars 3/1 > 1 Swift Cami Evs > 3 Newinn Pauline 4/1 | ✅ | ✅ |
| 11:04 Doncaster R3 | D2 275m | 5 Gizmo Puma 106p 26% > 1 Manx Saskia 91p 20% > 2 Donishall Emily 90p 19% | 6 Hollyhill Mojo 7/2 > 1 Manx Saskia 7/2 > 4 Send For You 9/4 | ❌ | ❌ |
| 11:09 Romford R1 | A3 400m | 1 Churchfield King 122p 34% > 6 Kinstons Angel 100p 22% > 5 Yahoo Poppy 93p 19% | 6 Kinstons Angel 7/2 > 1 Churchfield King Evs > 4 Lil Bo Beep 10/3 | ❌ | ✅ |
| 11:13 Thurles R4 | A6 480m | 4 Billys Rocky 124p 35% > 1 Alien River 100p 22% > 3 Tonagha Whiskey 88p 17% | 5 Bull Run Red 5/2 > 2 Anytime Jessie 12/1 > 6 Fizzy Gees 5/1 | ❌ | ❌ |
| 11:18 Monmore R2 | D3 264m | 2 Mash Mad Bridie 140p 54% > 6 Like Lightning 91p 20% > 1 Casino Brody 76p 15% | 1 Casino Brody 5/2 > 3 Marsh Mello 11/4 > 2 Mash Mad Bridie 10/11 | ❌ | ✅ |
| 11:21 Doncaster R4 | D2 275m | 3 Hawthorn Speed 109p 23% > 2 Hut Fitter 109p 23% > 5 Donishall Diva 99p 18% | 4 Whitty Remark 9/4 > 3 Hawthorn Speed 5/2 > 5 Donishall Diva 4/1 | ❌ | ❌ |
| 11:27 Romford R2 | A7 400m | 1 Jogon Flo Joe 104p 26% > 4 Kingdom Galaxy 81p 17% > 6 Young Bert 78p 16% | 4 Kingdom Galaxy 9/2 > 1 Jogon Flo Joe 3/1 > 6 Young Bert 9/2 | ❌ | ✅ |
| 11:29 Thurles R5 | A6 480m | 2 Cabra Kostas 97p 22% > 1 Whizzing Jo Jo 90p 19% > 6 Rallying Rocket 87p 18% | 4 Bull Run Beast 9/2 > 2 Cabra Kostas 4/1 > 3 Giddyup Dash 4/1 | ❌ | ❌ |
| 11:34 Monmore R3 | A9 480m | 5 Green Road 115p 33% > 1 Blessed Star 86p 19% > 3 Tickets Bang 83p 18% | 5 Green Road 10/3 > 1 Blessed Star 11/4 > 4 Oreillys Ralph 11/10 | ✅ | ✅ |
| 11:38 Doncaster R5 | B3 450m | 1 Pulleen Princess 130p 38% > 5 Droopys Podium 105p 23% > 3 Zari Sam 96p 19% | 5 Droopys Podium 4/6 > 4 Skidrow Candace 7/1 > 1 Pulleen Princess 5/1 | ❌ | ✅ |
| 11:43 Romford R3 | A12 400m | 6 Rising Chimes 125p 44% > 3 Bedrock Pearl 88p 21% > 2 Tuna No Crust 84p 19% | 1 Nylas Dancer 9/4 > 3 Bedrock Pearl 3/1 > 6 Rising Chimes 5/4 | ❌ | ❌ |
| 11:45 Thurles R6 | A2 480m | 3 Cabra Keiser 125p 31% > 5 Cabra Chief 122p 29% > 6 Shoemakersfriend 80p 12% | 2 Cash Out Lad 12/1 > 3 Cabra Keiser 4/1 > 6 Shoemakersfriend 9/2 | ❌ | ❌ |
| 11:52 Monmore R4 | D3 264m | 4 Hollywell Sky 121p 32% > 2 Sugar Sherbut 105p 23% > 6 Aero Whisper 104p 23% | 6 Aero Whisper 11/10 > 4 Hollywell Sky 6/1 > 2 Sugar Sherbut 5/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | B4 450m | 4 Flosses Fendi 100p 26% > 5 Rebel Paris 94p 23% > 6 Malbay Thor 85p 19% | 3 Times Are Bad 2/1 > 5 Rebel Paris 13/8 > 6 Malbay Thor 9/4 | ❌ | ❌ |
| 12:04 Thurles R7 | A1 480m | 3 Lisdaleen Mona 126p 31% > 6 Aegean Panther 112p 24% > 1 Holiday Molly 87p 14% | 2 Ebonys Music 100/30 > 1 Holiday Molly 9/2 > 6 Aegean Panther 5/2 | ❌ | ❌ |
| 12:09 Monmore R5 | D2 264m | 4 Magical Be Swift 104p 25% > 3 Clonearl Swift 99p 23% > 2 Glasheen Eagle 96p 21% | 4 Magical Be Swift 2/1 > 2 Glasheen Eagle 2/1 > 6 Longacres Noah 9/1 | ✅ | ✅ |
| 12:12 Doncaster R7 | B5 450m | 6 Posh Scart 101p 25% > 4 Grouchos Poppy 92p 21% > 5 Easy Amber 86p 19% | 5 Easy Amber 3/1 > 2 Flosses Mcqueen 15/8 > 6 Posh Scart 5/2 | ❌ | ✅ |
| 12:18 Romford R5 | A8 400m | 3 Showgirl Lola 138p 48% > 5 Rapido Tinny 101p 23% > 2 Whitehartwinter 81p 15% | 4 Grouchos Panther 11/2 > 3 Showgirl Lola 4/1 > 5 Rapido Tinny 11/8 | ❌ | ❌ |
| 12:21 Thurles R8 | A4 480m | 4 Ballyduag Ruby 131p 36% > 1 Giddyup Cash 104p 21% > 6 Tourniquet 83p 14% | 4 Ballyduag Ruby 7/4 > 3 Rathfalla Swift 2/1 > 5 Menas Choice 9/2 | ✅ | ✅ |
| 12:26 Monmore R6 | A6 480m | 6 Love The Name 107p 30% > 1 Confident Ruby 90p 21% > 4 Cashed Irita 85p 19% | 6 Love The Name 4/9 > 4 Cashed Irita 6/1 > 3 Prove Em Wrong 17/2 | ✅ | ✅ |
| 12:29 Doncaster R8 | D1 275m | 2 Skidrow Luna 123p 34% > 1 Hollyhill Sandy 102p 23% > 3 Rumble Strip 90p 18% | 2 Skidrow Luna 4/5 > 1 Hollyhill Sandy 9/2 > 6 China Des 5/2 | ✅ | ✅ |
| 12:34 Romford R6 | A5 400m | 3 Crafty Boyo 121p 36% > 2 Hillslot Salah 94p 21% > 1 Underground Ruby 87p 18% | 5 Klassical Emily 8/1 > 4 Young Bubbles 5/1 > 3 Crafty Boyo 13/8 | ❌ | ❌ |
| 12:38 Thurles R4 | A5 480m | 6 Princess Molly 132p 36% > 2 Cabra Nyla 93p 17% > 5 Cabra Iris 92p 17% | 6 Princess Molly 5/4 > 4 Ridge Hill 100/30 > 3 Bull Run Bucko 7/2 | ✅ | ✅ |
| 12:42 Monmore R7 | D2 264m | 6 Mr Brightside 103p 22% > 2 Nametab Orion 99p 20% > 1 Jayavakno 88p 16% | 6 Mr Brightside 2/1 > 3 Aero Glengar 4/1 > 1 Jayavakno 7/4 | ✅ | ✅ |
| 13:10 Youghal RYTSC ON2/ON3 Stake Final Non SIS | ON2 480m | 3 Slaneyside Metal 146p 44% > 1 Prince Rory 88p 14% > 6 Beanos Alfie 87p 13% | 1 Prince Rory - > 3 Slaneyside Metal - > 2 Princess Laura - | ❌ | ✅ |
| 13:17 Monmore R9 | A8 480m | 5 Tiree 114p 37% > 1 Longacres Tommy 78p 18% > 4 Tell Me Nova 77p 18% | 3 Suave Scarlet 9/4 > 2 Bandit Poppy 7/1 > 5 Tiree 6/4 | ❌ | ❌ |
| 13:19 Doncaster R11 | D2 275m | 6 Mustang Mile 106p 25% > 5 Caher Rosie 103p 23% > 3 Sparks Charm 100p 22% | 6 Mustang Mile Evs > 5 Caher Rosie 7/1 > 3 Sparks Charm 7/1 | ✅ | ✅ |
| 13:22 Youghal R2 | S3 297m | 3 Ashville Flight 121p 39% > 5 Youre Bluffing 102p 27% > 4 Seaview King 93p 23% | 2 Yazia - > 3 Ashville Flight - > 4 Seaview King - | ❌ | ❌ |
| 13:26 Romford R9 | A3 400m | 1 Pin Point 133p 44% > 6 Kilara Zach 113p 30% > 3 Hollywood Bullet 80p 15% | 3 Hollywood Bullet 10/3 > 2 Tullymurry Bing 4/1 > 6 Kilara Zach 6/4 | ❌ | ✅ |
| 13:33 Monmore R10 | A6 480m | 1 Hollywell Cookie 112p 28% > 3 Dunstein 100p 22% > 5 Peace O Mind 89p 18% | 2 Romantic Love 11/2 > 3 Dunstein 5/2 > 1 Hollywell Cookie 10/3 | ❌ | ❌ |
| 13:36 Youghal R3 | A6 480m | 3 Glavin Shar 42p 100% > 1 Beth 0p 0% > 2 Beanos Tiara 0p 0% | 5 Slaneyside Bride - > 2 Beanos Tiara - > 4 Thorny Wire - | ❌ | ❌ |
| 13:42 Romford R10 | A9 400m | 3 Snoozing Bow 128p 45% > 1 Smashing Major 88p 20% > 2 Dots Petra 75p 16% | 2 Dots Petra 5/1 > 3 Snoozing Bow 5/4 > 1 Smashing Major 3/1 | ❌ | ✅ |
| 13:49 Youghal R1 | A3 480m | 5 Seaview Ally 118p 29% > 6 Its Paddys Wish 101p 21% > 1 Glenfinn Paddy 95p 18% | 3 Rallying Molly 11/4 > 6 Its Paddys Wish 5/4 > 4 Slaneyside Anna 11/2 | ❌ | ❌ |
| 13:51 Monmore R11 | A3 480m | 5 Ballymac Odin 128p 32% > 4 Catchem Flawless 115p 25% > 3 Hollywell Mave 90p 15% | 5 Ballymac Odin 6/5 > 3 Hollywell Mave 9/2 > 4 Catchem Flawless 9/4 | ✅ | ✅ |
| 13:59 Romford R11 | A6 400m | 5 Milltown Kim 108p 31% > 3 Thread Of Hope 101p 26% > 1 Young Sienna 81p 18% | 3 Thread Of Hope 5/4 > 2 Velvet Kaela 15/2 > 5 Milltown Kim 7/2 | ❌ | ✅ |
| 14:07 Monmore R12 | D4 264m | 6 Jayjays Ace 118p 29% > 3 Shadow Lord 100p 20% > 2 Monument Valley 89p 16% | 5 Clonroosk Tom 9/2 > 2 Monument Valley 4/1 > 6 Jayjays Ace 13/8 | ❌ | ❌ |
| 14:08 Youghal R2 | A5 480m | 4 Slaneyside Silk 108p 24% > 6 Slaheny Steeple 98p 20% > 2 Canvas Ellie 94p 19% | 4 Slaneyside Silk 6/5 > 2 Canvas Ellie 11/4 > 5 Roko 5/1 | ✅ | ✅ |
| 14:14 Romford R12 | A3 400m | 1 Jeopardy Jedi 132p 42% > 3 Chiltern Queen 89p 18% > 2 Crystal Cash 88p 17% | 1 Jeopardy Jedi 13/8 > 3 Chiltern Queen 11/8 > 2 Crystal Cash 9/1 | ✅ | ✅ |
| 14:18 Towcester R1 | A6 500m | 6 Ashway Marshy 128p 35% > 2 Flickering Belle 115p 27% > 3 Fabulous Donna 78p 13% | 3 Fabulous Donna 9/4 > 2 Flickering Belle 2/1 > 1 Trumpers Derek 13/2 | ❌ | ✅ |
| 14:26 Youghal R3 | A6 480m | 4 Rav Four 100p 22% > 5 Witches South 100p 22% > 6 Warriors Way 86p 17% | 4 Rav Four 9/4 > 1 Canvas Holly 6/4 > 2 Whitty Island 11/2 | ✅ | ✅ |
| 14:28 Newcastle R1 | A6 480m | 2 Onyago Kathy 110p 27% > 4 Texas Queen 95p 20% > 1 Bullyz Girl 86p 17% | 5 Solway Pearl 7/2 > 1 Bullyz Girl 11/8 > 4 Texas Queen 7/4 | ❌ | ❌ |
| 14:38 Towcester R2 | D3 270m | 1 Hitthelids Mateo 149p 88% > 3 Sonic Blitzen 47p 12% > 2 Graigues Downey 0p 0% | 3 Sonic Blitzen 9/2 > 5 Flitwick Trigger 8/15 > 1 Hitthelids Mateo 3/1 | ❌ | ✅ |
| 14:44 Youghal R4 | A6 480m | 4 Sirius Gal 109p 30% > 5 Canvas Gold 95p 23% > 1 Dellser Sunshine 85p 19% | 1 Dellser Sunshine 5/4 > 3 Inniskeen Pado 9/2 > 6 Joyces Melody 9/2 | ❌ | ✅ |
| 14:48 Newcastle R2 | HP 480m | 6 Work Ahead 68p 34% > 4 Clear Eyes 54p 26% > 5 Mossend Dan 44p 21% | 5 Mossend Dan 13/2 > 1 Wraysbury Queen 10/3 > 6 Work Ahead 5/2 | ❌ | ✅ |
| 14:58 Towcester R3 | A2 500m | 2 Dunbolg Sharon 112p 25% > 6 Knockard Joe 106p 22% > 3 Unlikely Nando 102p 20% | 5 Benjamin Barclay 6/1 > 6 Knockard Joe 10/1 > 1 Westwood Jack 5/1 | ❌ | ❌ |
| 15:03 Youghal R5 | A5 480m | 2 Joyces Mustang 132p 38% > 6 Garryvoe Dreamer 100p 20% > 4 Witches Larry 87p 15% | 5 Knockglass Sonic 11/2 > 1 Watch Out Holly 7/2 > 4 Witches Larry 4/1 | ❌ | ❌ |
| 15:08 Newcastle R3 | A2 480m | 1 Slingshot Nessy 127p 32% > 6 Charlies Top Gun 97p 18% > 5 Elena The Best 92p 16% | 5 Elena The Best 13/2 > 2 Abbeyside Enda 5/1 > 6 Charlies Top Gun 11/8 | ❌ | ✅ |
| 15:18 Towcester R4 | D2 270m | 3 Greencroft Jenga 132p 41% > 5 Jazzy Vibe 92p 19% > 6 Romeo Arrow 80p 15% | 3 Greencroft Jenga 11/8 > 2 Swift Flourish 9/4 > 5 Jazzy Vibe 6/1 | ✅ | ✅ |
| 15:22 Youghal R6 | A7 480m | 1 Whitty Mac 103p 24% > 3 Corrin Declan 96p 21% > 4 Slaneyside Alex 92p 19% | 4 Slaneyside Alex 11/8 > 5 Caireal Fire 7/2 > 1 Whitty Mac 2/1 | ❌ | ✅ |
| 15:28 Newcastle R4 | A5 480m | 1 Westons Skeleton 109p 26% > 4 Maries Hope 105p 23% > 5 Trinity Coco 92p 18% | 5 Trinity Coco 5/2 > 2 Wanted Bocko 4/1 > 3 Saleen Alainn 7/2 | ❌ | ✅ |
| 15:38 Towcester R5 | A8 500m | 5 Ballyea Hope 132p 50% > 4 Fabulous Leia 108p 31% > 2 Swift Delicious 58p 12% | 3 Doohoma Sonny 6/4 > 5 Ballyea Hope Evs > 2 Swift Delicious 11/2 | ❌ | ❌ |
| 15:41 Youghal R7 | A4 480m | 2 Newtown Minnie 108p 26% > 5 Ashville Gem 98p 21% > 3 Baunfaun Banana 81p 15% | 4 Cavies Champ 6/1 > 3 Baunfaun Banana 5/2 > 5 Ashville Gem Evs | ❌ | ❌ |
| 15:48 Newcastle R5 | A8 480m | 5 Emmas Teddy 88p 23% > 2 Wraysbury Poppy 88p 23% > 4 Rebel Euro 87p 22% | 2 Wraysbury Poppy 4/5 > 5 Emmas Teddy 5/1 > 1 Salahs The Goat 11/1 | ❌ | ✅ |
| 15:58 Towcester RProctor Ground Hogs | A1 500m | 2 Roanna Sharp 151p 59% > 4 Dunbolg Formula 87p 16% > 5 Jazzy Soul 84p 15% | 3 Jazzy Mia 11/4 > 5 Jazzy Soul 9/4 > 4 Dunbolg Formula 4/1 | ❌ | ❌ |
| 15:59 Youghal R8 | A7 480m | 3 Affane Fanta 108p 27% > 6 Witches Venus 98p 22% > 5 Only Jane 90p 19% | 2 Caireal Katie 100/30 > 6 Witches Venus 5/2 > 1 Opee Dasher 15/2 | ❌ | ❌ |
| 16:08 Newcastle R6 | A4 480m | 4 False Step 120p 30% > 2 Vixons Opaque 104p 22% > 1 Bramble Revel 98p 20% | 1 Bramble Revel 8/1 > 4 False Step 15/8 > 5 Lump On Col 12/1 | ❌ | ✅ |
| 16:18 Towcester R7 | D4 270m | 6 Jazzy Blues 123p 41% > 5 Choices Jean 102p 27% > 4 Shramore Lady 97p 25% | 2 Mayoareback 8/1 > 6 Jazzy Blues 13/8 > 4 Shramore Lady 10/3 | ❌ | ❌ |
| 16:28 Newcastle R7 | A5 480m | 1 Fine By Me 135p 39% > 4 London Girl 96p 18% > 2 Orchid Simone 84p 14% | 6 Swift Becca 4/1 > 5 Fwesh Bambino 10/1 > 3 Eileens Larue 9/4 | ❌ | ❌ |
| 16:38 Towcester R8 | A5 500m | 4 Freeway Dotty 111p 30% > 1 Ballycowen Lil 101p 24% > 5 Flitwick Del Boy 89p 19% | 6 Givemethemoney 10/11 > 2 Maglass Rambler 11/2 > 3 Denanval 9/1 | ❌ | ❌ |
| 16:48 Newcastle R8 | A3 480m | 4 Swift King 123p 31% > 5 Annadown Alice 98p 19% > 3 Amigan Nina 86p 15% | 4 Swift King 2/1 > 3 Amigan Nina 2/1 > 5 Annadown Alice 6/1 | ✅ | ✅ |
| 16:58 Towcester R9 | D5 270m | 2 Grayroy Duke 118p 34% > 5 Onthemissinglist 100p 24% > 3 Lady Wivasparkle 81p 16% | 4 Hitthelids Romeo 4/5 > 5 Onthemissinglist 9/2 > 2 Grayroy Duke 5/1 | ❌ | ❌ |
| 17:08 Newcastle R9 | A7 480m | 3 Blackhouse Sadie 109p 27% > 4 A Bit Of Hunter 100p 23% > 6 Lexis Bullet 85p 17% | 2 Highmeadow Cola 11/10 > 4 A Bit Of Hunter 6/1 > 1 Alnwick Teeny 12/1 | ❌ | ❌ |
| 17:18 Towcester R10 | B5 460m | 1 Trapstyle Pasha 122p 36% > 3 Doohoma Sam 104p 25% > 4 Joe Little 97p 21% | 1 Trapstyle Pasha 8/11 > 3 Doohoma Sam 11/4 > 2 Railwayclubbingo 22/1 | ✅ | ✅ |
| 17:24 Newcastle R10 | D3 290m | 5 Mount Ruby Ace 112p 28% > 3 Strictly Alexis 109p 26% > 1 Killeacle Amy 105p 24% | 4 Butterbridge Top 7/4 > 2 Bogger Tommy 4/1 > 3 Strictly Alexis 4/1 | ❌ | ❌ |
| 17:30 Central Park R1 | D4 277m | 4 Ask Carra 126p 32% > 2 Smooth As Satin 106p 22% > 5 Missouri Myth 84p 14% | 3 Insane Dani 5/1 > 4 Ask Carra 2/1 > 1 Five Alley Skye 5/1 | ❌ | ❌ |
| 17:36 Towcester R11 | D1 270m | 4 Strawberry Moon 123p 46% > 2 Mustang Razor 118p 41% > 1 Trapstyle Happy 58p 13% | 2 Mustang Razor 10/3 > 4 Strawberry Moon 8/13 > 1 Trapstyle Happy 2/1 | ❌ | ✅ |
| 17:43 Newcastle R11 | A3 480m | 3 Hollywell Ernie 109p 25% > 4 Fabulous Kimiko 103p 23% > 6 Dromana Kranky 89p 17% | 4 Fabulous Kimiko 9/4 > 2 Zenith Beauty 3/1 > 1 Fabulous Show 5/2 | ❌ | ✅ |
| 17:50 Central Park R2 | D3 277m | 1 Innfield Speed 122p 30% > 2 Insane Marshall 110p 23% > 6 Seefin Top 94p 17% | 6 Seefin Top 10/1 > 1 Innfield Speed 11/4 > 2 Insane Marshall 9/2 | ❌ | ✅ |
| 17:55 Towcester R12 | A5 500m | 5 Adamant Hawk 135p 52% > 3 Flitwick Raquel 80p 18% > 1 Policia 76p 16% | 3 Flitwick Raquel 5/4 > 5 Adamant Hawk 11/8 > 2 Goul River 11/2 | ❌ | ✅ |
| 18:01 Newcastle R12 | A7 480m | 3 Strictly Nancy 96p 22% > 1 Malt Sally 93p 21% > 4 Bedtimechats 91p 20% | 3 Strictly Nancy 3/1 > 2 Deepas The Ocean 9/4 > 1 Malt Sally 11/1 | ✅ | ✅ |
| 18:04 Star Pelaw R1 | A2 435m | 4 Tromora Grace 116p 35% > 3 Jaydee Baby 112p 32% > 5 Trimmer Thunder 89p 20% | 3 Jaydee Baby 5/2 > 1 Popper Jon 11/2 > 5 Trimmer Thunder 7/1 | ❌ | ✅ |
| 18:06 Hove RChristmas Sweepstake - Final | A4 500m | 5 Fastlane Reg 128p 34% > 6 Kamikaze Cowgirl 108p 23% > 4 Boomtown Buster 93p 17% | 6 Kamikaze Cowgirl 10/3 > 2 Ballydarley Jack 9/1 > 3 Miss Internet 9/2 | ❌ | ✅ |
| 18:10 Central Park R3 | A3 491m | 3 Reaveys Relish 107p 32% > 5 Pretty Epic 103p 30% > 1 Deelish Nice 85p 20% | 5 Pretty Epic 8/1 > 4 Cronody Ulysses 10/3 > 6 Charity 11/2 | ❌ | ✅ |
| 18:11 Doncaster RDoncaster 275 Maiden | OR 275m | 2 Hollyhill Kyle 0p 0% > 3 Swift Bizerk 0p 0% > 4 Ticket Back 0p 0% | 5 Roanna Nena 6/4 > 3 Swift Bizerk 14/1 > 6 Oakfield Lass 4/5 | ❌ | ❌ |
| 18:14 Monmore RLadbrokes 480 Bitches (duplicate) | OR 480m | 5 Dapper Grace 135p 46% > 2 Ballymac Dixie 95p 20% > 1 Aero Cor Blimey 77p 14% | 3 Venetian Jojo Evs > 6 Whisky Hunter 10/1 > 1 Aero Cor Blimey 6/1 | ❌ | ❌ |
| 18:20 Nottingham R1 | A5 500m | 1 Cooliodolly 109p 26% > 2 Swift Doireann 104p 24% > 4 Bradley Banana 81p 15% | 2 Swift Doireann 7/4 > 3 Our Moll 6/1 > 4 Bradley Banana 3/1 | ❌ | ✅ |
| 18:21 Star Pelaw RStar Sports Stayers Trophy | OR 590m | 2 Witton Gucci 128p 48% > 1 Cockneys Crafty 91p 23% > 5 Spy Master 57p 12% | 2 Witton Gucci 8/13 > 6 Keplar Venom 10/1 > 1 Cockneys Crafty 7/4 | ✅ | ✅ |
| 18:26 Hove RCoral Finals Night 500 Puppies | OR 500m | 6 Epic Hawk 130p 52% > 4 Bubbly Charmer 83p 21% > 3 No Jockey Needed 64p 14% | 6 Epic Hawk 11/10 > 3 No Jockey Needed 5/2 > 4 Bubbly Charmer 7/1 | ✅ | ✅ |
| 18:29 Doncaster RDoncaster 275 Standard | OR 275m | 2 Kanturk Ace 126p 37% > 6 Krak On Katie 110p 27% > 4 No Dreamers 92p 19% | 2 Kanturk Ace 5/6 > 1 Grovenor Sophie 7/1 > 3 Grumpy Amber 7/1 | ✅ | ✅ |
| 18:30 Central Park R4 | D2 277m | 5 Crossfield Breda 123p 32% > 6 Eire Force Two 119p 30% > 2 Barnfield Bonbon 81p 14% | 6 Eire Force Two 7/2 > 4 Dapple Rose 3/1 > 1 Hollyhill Shari 7/1 | ❌ | ✅ |
| 18:34 Monmore RLadbrokes 480 Maiden | OR 480m | 1 Slippy Bernard 93p 43% > 3 Swift Faelhem 84p 36% > 2 Fletch Stretcher 58p 21% | 6 Vixons Toaster 7/4 > 5 Macs Furtrappen 11/1 > 3 Swift Faelhem 5/1 | ❌ | ❌ |
| 18:38 Nottingham R2 | A7 500m | 3 Stellasbydesign 116p 32% > 4 Overtaker 103p 25% > 6 Silverwing 96p 22% | 6 Silverwing 6/1 > 1 Seaside Moo 2/1 > 2 Da Mighty Rebel 9/2 | ❌ | ✅ |
| 18:39 Star Pelaw RStar Sports 435m Standard Trophy | OR 435m | 5 Jacktavern Remi 102p 37% > 1 Here Comes Bob 86p 27% > 4 Francisco Bay 53p 14% | 5 Jacktavern Remi 7/2 > 1 Here Comes Bob 7/4 > 3 Loxleys Ace 11/2 | ✅ | ✅ |
| 18:42 Romford R1 | A4 400m | 6 Remember Ronnie 122p 35% > 3 Good Striker 97p 21% > 2 My Agne 95p 20% | 3 Good Striker 5/4 > 1 Stouke Henry 5/1 > 4 Hollywood Samba 9/2 | ❌ | ✅ |
| 18:43 Valley R1 | D6 260m | 4 Hawkfield Nina 125p 34% > 1 Miss Ball 102p 22% > 6 Battle Taylor 88p 16% | 1 Miss Ball 13/8 > 5 Cashback Express 7/1 > 2 Crokers Gloria 12/1 | ❌ | ✅ |
| 18:46 Doncaster RDoncaster 450 Maiden | OR 450m | 3 Caseys Hoffa 52p 100% > 1 Scary Sanctions 0p 0% > 2 Lightfoot Elle 0p 0% | 3 Caseys Hoffa 11/4 > 1 Scary Sanctions 9/2 > 2 Lightfoot Elle 5/4 | ✅ | ✅ |
| 18:46 Hove RScooby The Lady Retirement | OR 500m | 5 Epic Poppy 108p 36% > 6 Burrows Fizz 76p 19% > 3 Gingers Ada 60p 14% | 1 Strike It Skye 1/3 > 2 Bubbly Holly 50/1 > 6 Burrows Fizz 17/2 | ❌ | ❌ |
| 18:50 Central Park R5 | A2 491m | 4 Autumn Fleadh 119p 35% > 3 Insane Gee Two 111p 30% > 1 Capel Icon 98p 23% | 2 Butterbridge Guv 7/4 > 1 Capel Icon 8/1 > 3 Insane Gee Two 10/3 | ❌ | ❌ |
| 18:54 Monmore RLadbrokes 480 British Bred | OR 480m | 1 Anglesey Milo 135p 49% > 6 Untold Dinero 105p 27% > 4 Aero Noduff 82p 17% | 1 Anglesey Milo 8/13 > 6 Untold Dinero 11/8 > 4 Aero Noduff 9/1 | ✅ | ✅ |
| 18:56 Star Pelaw RStar Sports Maiden Stayers Trophy | OR 590m | 3 Cockneys Sal 81p 63% > 6 Wanganui Wanda 35p 25% > 2 Fruity Helper 0p 12% | 5 Tromora Sweetie 5/4 > 6 Wanganui Wanda 33/1 > 3 Cockneys Sal 5/1 | ❌ | ❌ |
| 18:58 Nottingham R3 | D2 305m | 2 Karaoke Kokey 108p 27% > 1 Crafty Coco 98p 22% > 5 Yankee Leader 93p 20% | 5 Yankee Leader 4/1 > 1 Crafty Coco 4/1 > 3 Vair Misinformed 5/2 | ❌ | ✅ |
| 19:02 Romford R2 | A5 400m | 2 Old Fort Wifi 118p 40% > 3 Kinielty Rosie 108p 33% > 5 Lollipop Lucy 79p 18% | 1 Bubbly Fury 5/2 > 2 Old Fort Wifi 4/1 > 3 Kinielty Rosie 7/4 | ❌ | ❌ |
| 19:02 Valley R2 | A5 460m | 4 Trionas Tangle 143p 51% > 3 Shes Dramatic 82p 15% > 2 Ashway Danny 78p 14% | 2 Ashway Danny 4/5 > 3 Shes Dramatic 8/1 > 1 Burgess Julie 14/1 | ❌ | ✅ |
| 19:04 Doncaster RDoncaster 483 Bitches | OR 483m | 6 Magical Harper 93p 36% > 2 Sandwood Gabby 89p 34% > 1 Rossa Abi 48p 15% | 2 Sandwood Gabby 5/4 > 4 Headford Megan 11/4 > 1 Rossa Abi 8/1 | ❌ | ✅ |
| 19:06 Hove RHove Home Of The Bonanza 695 Stayers | OR 695m | 1 Candolim Typhoon 151p 74% > 2 Exotic Princess 67p 14% > 5 Broncos Bullet 60p 12% | 1 Candolim Typhoon 1/2 > 5 Broncos Bullet 14/1 > 2 Exotic Princess 8/1 | ✅ | ✅ |
| 19:08 Yarmouth R1 | A3 462m | 1 Westway Buzz 107p 27% > 6 Ballycowen Alfie 104p 25% > 2 Ashwood Tuono 95p 21% | 1 Westway Buzz 6/4 > 2 Ashwood Tuono 7/2 > 6 Ballycowen Alfie 9/4 | ✅ | ✅ |
| 19:10 Central Park RSES Electrical Kent | OR 277m | 1 Rocket Tic 0p 0% > 2 Todo O Nada 0p 0% > 3 Stophers Spirit 0p 0% | 5 Myles Faster 10/3 > 4 Front Risk 2/1 > 6 Earls Diamond 12/1 | ❌ | ❌ |
| 19:14 Monmore RMonmore 1000 Winter Series Dual Distance Stayers - Heat 1 | OR3 630m | 1 Zenith Jet 52p 65% > 3 Newinn Jolie 21p 35% > 2 Innfield Fifi 0p 0% | 3 Newinn Jolie 10/3 > 4 Saqqara 33/1 > 5 Newinn Cloud 5/1 | ❌ | ✅ |
| 19:14 Star Pelaw R5 | HP 435m | 4 Dower Skippy 6p 100% > 1 Hello Me Man 0p 0% > 2 Gilberts Gift 0p 0% | 3 Untold Flare 7/4 > 2 Gilberts Gift 9/2 > 1 Hello Me Man 5/6 | ❌ | ❌ |
| 19:17 Valley RValley Sprint Open | OR 260m | 2 Sawpit Souffle 0p 0% > 3 Allowdale Bingo 0p 0% > 4 Rollaway Willow 0p 0% | 3 Allowdale Bingo 11/4 > 2 Sawpit Souffle 11/10 > 5 Hawkfield Faith 3/1 | ❌ | ✅ |
| 19:18 Nottingham R4 | A6 500m | 1 Fabulous Anika 0p 0% > 2 Swift Ursula 0p 0% > 3 Bene N Hot 0p 0% | 3 Bene N Hot 5/2 > 5 Kanturk Kin 10/3 > 6 Plaza Kathleen 13/8 | ❌ | ✅ |
| 19:22 Romford R3 | A7 400m | 4 Hammerette 41p 100% > 1 Swift Peach 0p 0% > 2 Aero Megan 0p 0% | 1 Swift Peach 5/2 > 3 Whizzy Dot 4/1 > 6 Da Capsule 7/4 | ❌ | ✅ |
| 19:24 Doncaster RDoncaster 450 Standard - Div | OR 450m | 4 Amazing Power 22p 40% > 5 Terrys Belle 16p 35% > 2 Tromora Cross 0p 25% | 2 Tromora Cross 10/3 > 5 Terrys Belle 14/1 > 6 Grovenor Ozzy 11/2 | ❌ | ✅ |
| 19:25 Yarmouth R2 | A4 462m | 4 Headford Rose 126p 39% > 2 Oldtrafford Girl 97p 22% > 3 Rosshill Diamond 82p 16% | 3 Rosshill Diamond 8/13 > 4 Headford Rose 5/1 > 1 Don Garyoni 4/1 | ❌ | ✅ |
| 19:26 Hove RCoral Christmas 500 Maiden Trophy Final | OR3 500m | 1 Droopys Sense 0p 0% > 2 Blanca Bullet 0p 0% > 3 Cuile Line Bucko 0p 0% | 2 Blanca Bullet 13/8 > 4 Epic Evie 11/8 > 3 Cuile Line Bucko 5/2 | ❌ | ✅ |
| 19:30 Central Park RGraham And Stace Gold Cup | OR 664m | 1 Droopys Topnotch 0p 0% > 2 Westwood Betty 0p 0% > 3 Woodys Banga 0p 0% | 4 Good Destiny 9/4 > 3 Woodys Banga 3/1 > 5 Scarty Mel 15/8 | ❌ | ❌ |
| 19:30 Sheffield R1 | A5 500m | 5 Windgap Frost 48p 100% > 1 Cavies Chloe 0p 0% > 3 Autumn Dancer 0p 0% | 3 Autumn Dancer 4/5 > 5 Windgap Frost 9/4 > 1 Cavies Chloe 2/1 | ❌ | ✅ |
| 19:31 Star Pelaw RStar Sports Maiden 435 Trophy Div 1 | OR 435m | 5 Donishall Ajay 36p 100% > 1 Friendcalled Sam 0p 0% > 2 Gymstar Cashin 0p 0% | 3 Glavin Maz Evs > 5 Donishall Ajay 6/1 > 4 Dairyland Champ 20/1 | ❌ | ❌ |
| 19:34 Monmore RLadbrokes 480 Bitches (dup) | OR 480m | 2 Cashin Nell 114p 64% > 6 Velvet Harper 84p 36% > 1 Bridefort Lady 0p 0% | 6 Velvet Harper 6/4 > 2 Cashin Nell 8/11 > 3 Aero Mockery 18/1 | ❌ | ✅ |
| 19:34 Valley R4 | A3 460m | 4 Badminton Mahler 109p 28% > 3 Ashway Dolly 108p 28% > 2 Taylors Magic 95p 21% | 1 Rory Bellows 3/1 > 2 Taylors Magic 11/8 > 4 Badminton Mahler 9/4 | ❌ | ❌ |
| 19:35 Cork RSanta Claus Is Coming To Town On3 525 Round 1 Heat 1 | ON3 480m | 1 Citizen Singer 0p 0% > 2 Blakefield Hanna 0p 0% > 3 Clongeel Galaxy 0p 0% | 3 Clongeel Galaxy 2/1 > 1 Citizen Singer 5/4 > 6 Ferryforth Grace 3/1 | ❌ | ✅ |
| 19:35 Waterford RRcets App On2 Stake Semi-Final | ON2 480m | 1 Geneva Puma 0p 0% > 2 Rockmount Debbie 0p 0% > 3 Pappys Peregrine 0p 0% | 3 Pappys Peregrine 1/2 > 4 Bogger Chappie 5/2 > 1 Geneva Puma 3/1 | ❌ | ✅ |
| 19:38 Nottingham R5 | A3 500m | 1 Ballybrazil Ace 0p 0% > 2 Unlikely Barry 0p 0% > 3 Bradley Bark Ola 0p 0% | 6 Swift Tax 2/1 > 4 Churchill Queen 9/4 > 1 Ballybrazil Ace 6/1 | ❌ | ❌ |
| 19:39 Limerick R1 | A4 480m | 1 Grouchos Iowa 21p 100% > 2 Bills Express 0p 0% > 3 Kitmins Amber 0p 0% | 6 Hollyhill Wispa 2/1 > 2 Bills Express 4/1 > 5 Athlacca Buzzard 2/1 | ❌ | ❌ |
| 19:40 Lifford RTownview Kennels On2/on3 325 Semi-Final 1 | ON2 297m | 1 Fridays Coco 0p 0% > 2 Roseville Bonnie 0p 0% > 3 Hangover Boy 0p 0% | 1 Fridays Coco 2/1 > 3 Hangover Boy 6/4 > 5 Hi Nowwetalkin 6/4 | ✅ | ✅ |
| 19:41 Yarmouth R3 | D2 277m | 1 Two Slip Jigs 127p 39% > 4 Drombeg Lyra 108p 27% > 3 Whisper Dolly 107p 26% | 1 Two Slip Jigs 9/2 > 4 Drombeg Lyra 7/4 > 3 Whisper Dolly 8/1 | ✅ | ✅ |
| 19:42 Doncaster RDoncaster 483 Standard | OR 483m | 6 Grouchos Champ 135p 63% > 4 Headford Asher 96p 29% > 3 Radical Poet 29p 8% | 2 Keefill Mo 4/1 > 3 Radical Poet 12/1 > 1 Bellmore Whiskey 2/1 | ❌ | ❌ |
| 19:42 Romford R4 | A12 400m | 1 Toems Jess 0p 0% > 2 Hellofanangel 0p 0% > 3 Gothic Angel 0p 0% | 1 Toems Jess 4/1 > 2 Hellofanangel 11/1 > 6 Fastlane Betty 10/3 | ✅ | ✅ |
| 19:42 Shelbourne Park R1 | A1 480m | 6 Smooth Sam 24p 100% > 1 Bricken Sober 0p 0% > 2 Droopys Jones 0p 0% | 1 Bricken Sober 5/2 > 4 Hawkfield Derby 3/1 > 5 Omey Fog 3/1 | ❌ | ✅ |
| 19:46 Hove RCoral Finals Night 285 Sprint | OR 285m | 4 Cloheena Boyce 83p 40% > 6 Seefin Dot 72p 32% > 1 Move Over Eva 66p 28% | 6 Seefin Dot 3/1 > 3 Burrows Aries 9/2 > 1 Move Over Eva 9/1 | ❌ | ✅ |
| 19:46 Sheffield R2 | A1 500m | 1 Ballymac Kind 53p 100% > 2 Allez Lula 0p 0% > 3 Honour Vacation 0p 0% | 4 Carrickhill View 5/4 > 1 Ballymac Kind 8/11 > 3 Honour Vacation 9/2 | ❌ | ❌ |
| 19:46 Tralee R1 | A7 480m | 1 Satellite Donna 20p 23% > 3 Cattle Dealer 14p 21% > 2 Lisselton Lady 11p 20% | 1 Satellite Donna 2/1 > 5 Daleroad Millie Evs > 2 Lisselton Lady 3/1 | ✅ | ✅ |
| 19:48 Valley R5 | D3 260m | 2 Shunters Peace 119p 37% > 6 Ashway Cruiser 115p 34% > 1 Hawkfield Bailey 85p 19% | 4 Evies Choice 8/1 > 5 Swift Backround 11/4 > 6 Ashway Cruiser 4/6 | ❌ | ❌ |
| 19:50 Central Park RPartridge In A Pear Tree Xmas Stakes | OR 491m | 1 Rising Poppy 0p 0% > 2 Ocean Summer 0p 0% > 3 Crossbar 0p 0% | 1 Rising Poppy 5/6 > 3 Crossbar 7/1 > 2 Ocean Summer 125/1 | ✅ | ✅ |
| 19:50 Dundalk RTrack Supporters Club A3 525 Semi-Final | A3 480m | 1 Freshly Squeezed 0p 0% > 2 Non Verbal 0p 0% > 3 Derrytagh Pallas 0p 0% | 5 Biddy Lane Lad - > 4 Ravenswood Boss - > 1 Freshly Squeezed - | ❌ | ❌ |
| 19:50 Galway R1 | A4 480m | 1 Grangeview Raz 0p 0% > 2 Hollywell Kitty 0p 0% > 3 Lady Belford 0p 0% | 4 Island Teddy 7/2 > 6 Menlo Bishop 6/4 > 1 Grangeview Raz 6/4 | ❌ | ❌ |
| 19:50 Mullingar RDecember Unraced On2/on3 525 Semi-Final | ON2 480m | 1 Bold 0p 0% > 2 Cappaneale Nack 0p 0% > 3 Gallant Oscar 0p 0% | 6 Wee Ava 4/6 > 1 Bold 2/1 > 3 Gallant Oscar 5/4 | ❌ | ❌ |
| 10:11 Valley R1 | D3 260m | 4 No Dont Panic 124p 34% > 5 Hawkfield Zoom 105p 24% > 3 Coding 102p 22% | 3 Coding Evs > 4 No Dont Panic 6/4 > 5 Hawkfield Zoom 7/2 | ❌ | ✅ |
| 10:26 Valley R2 | D6 260m | 5 Hawkfield Zippy 119p 44% > 3 Sheadogue Babs 86p 22% > 1 Captainannie 72p 17% | 1 Captainannie 7/1 > 5 Hawkfield Zippy 1/4 > 3 Sheadogue Babs 7/1 | ❌ | ✅ |
| 10:32 Doncaster R1 | D2 275m | 3 Hollyhill Tiny 117p 31% > 4 Private Soul 106p 25% > 6 Makeit Whisper 83p 16% | 3 Hollyhill Tiny 6/4 > 4 Private Soul 11/8 > 6 Makeit Whisper 7/1 | ✅ | ✅ |
| 10:41 Valley R3 | A6 460m | 4 Kansas City Life 119p 40% > 2 Spice Bag 117p 38% > 3 Breffni Tina 60p 12% | 4 Kansas City Life 4/5 > 1 Texas Dolly 14/1 > 2 Spice Bag 11/10 | ✅ | ✅ |
| 10:48 Doncaster R2 | B4 450m | 3 Listen Rosie 114p 27% > 1 Cricket Bank 110p 25% > 6 Swift Homer 90p 17% | 1 Cricket Bank 7/4 > 2 Lonsome Boatman 2/1 > 3 Listen Rosie 11/2 | ❌ | ✅ |
| 10:57 Valley RValley Sprint Open B | OR 260m | 6 Darbyshill Bono 118p 46% > 2 Vixons Cruise 95p 29% > 1 First Sight 74p 19% | 4 Mynydd Frank 15/8 > 1 First Sight 8/11 > 5 Pandy Chris 11/2 | ❌ | ❌ |
| 11:01 Yarmouth R1 | A5 462m | 4 Bright Layla 116p 30% > 5 Cryptography 107p 25% > 6 Digby Girl 77p 14% | 6 Digby Girl 9/2 > 2 Billy And Bob 12/1 > 1 Cherry Pie 4/1 | ❌ | ✅ |
| 11:04 Doncaster R3 | B2 450m | 4 Rebel Vienna 110p 28% > 2 Knockdrum Crypto 93p 20% > 1 Duggies Flyboy 92p 20% | 1 Duggies Flyboy 11/2 > 6 Ketchup On Me 12/1 > 3 Farney Sums 7/4 | ❌ | ✅ |
| 11:09 Sunderland R1 | A2 450m | 1 Strike It Minton 109p 27% > 4 Pretending 108p 27% > 3 Sunnyside Penny 90p 19% | 4 Pretending 7/2 > 1 Strike It Minton 2/1 > 5 Shelikethemother 10/3 | ❌ | ✅ |
| 11:13 Valley RValley Sprint Open A | OR 260m | 4 Sadele 106p 72% > 2 Crokers Venus 60p 28% > 3 Burkos Delaney 0p 0% | 3 Burkos Delaney 6/1 > 2 Crokers Venus 14/1 > 5 Da Bold Paris 4/9 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A3 462m | 2 Somersham Wolf 129p 34% > 3 Murrow Catatumbo 104p 21% > 5 Kilara Rodrigo 83p 14% | 4 Good Hero 4/7 > 6 Made Of Stone 11/2 > 2 Somersham Wolf 11/4 | ❌ | ❌ |
| 11:21 Doncaster R4 | B2 450m | 5 Redbrick Daisy 127p 35% > 2 Abigails Marina 116p 28% > 1 Magical Boss 85p 15% | 6 Two Headcases 5/1 > 5 Redbrick Daisy 9/4 > 2 Abigails Marina 5/1 | ❌ | ❌ |
| 11:27 Sunderland R2 | A8 450m | 2 Cagey Nancy 104p 30% > 5 Cyclers Deran 93p 24% > 1 Zesty Blueberry 83p 20% | 3 Balmoral Lacy Evs > 5 Cyclers Deran 6/4 > 1 Zesty Blueberry 15/2 | ❌ | ❌ |
| 11:29 Valley R6 | A5 460m | 5 Gizmo Cashout 124p 44% > 4 Crokers Grayson 98p 26% > 3 Trump World 73p 16% | 3 Trump World 8/1 > 5 Gizmo Cashout 4/9 > 4 Crokers Grayson 7/1 | ❌ | ✅ |
| 11:34 Yarmouth R3 | A7 462m | 2 Galinism 133p 48% > 5 Isla Bonita 81p 17% > 3 Rosie Be Quick 66p 12% | 5 Isla Bonita 5/1 > 2 Galinism 9/4 > 1 Murrow Khatani 2/1 | ❌ | ✅ |
| 11:38 Doncaster R5 | B3 450m | 3 Redbrick Beyonce 120p 34% > 4 Tromora Cherish 99p 22% > 2 Water Diviner 84p 17% | 6 Footfield Nala 7/1 > 3 Redbrick Beyonce 2/1 > 1 Droopys Trendy 4/1 | ❌ | ❌ |
| 11:43 Sunderland R3 | A6 450m | 4 Kildonogue Bucks 104p 28% > 1 Bawn Dawn 95p 23% > 6 Bangersandsmash 82p 18% | 1 Bawn Dawn 7/4 > 2 Ferndale Bucko 6/1 > 6 Bangersandsmash 12/1 | ❌ | ✅ |
| 11:45 Valley R7 | D4 260m | 3 Hawkfield Jasmin 133p 57% > 5 Mohican Ramsey 108p 35% > 4 Coillbhui Catchy 39p 9% | 4 Coillbhui Catchy 7/1 > 2 Winaway Sweetie 15/8 > 5 Mohican Ramsey 11/2 | ❌ | ✅ |
| 11:52 Yarmouth R4 | A7 462m | 6 Sansonnet 110p 36% > 2 Derrygrath Freya 99p 29% > 3 Cansherun 89p 24% | 3 Cansherun 13/2 > 4 Amber Bob 4/9 > 2 Derrygrath Freya 15/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | A1 483m | 4 Killduff Sasha 118p 30% > 6 Walks The Talk 110p 26% > 3 Canageo 100p 21% | 6 Walks The Talk 6/5 > 1 Fast And Fierce 7/1 > 3 Canageo 9/4 | ❌ | ✅ |
| 12:01 Sunderland R4 | HP 450m | 5 Hot Sully 106p 41% > 3 Lillys Red Hope 80p 25% > 4 Droopys Marie 54p 15% | 3 Lillys Red Hope 6/4 > 4 Droopys Marie 11/2 > 5 Hot Sully 10/3 | ❌ | ✅ |
| 12:04 Valley R8 | D4 260m | 5 Cill Dubh Cohal 126p 37% > 3 Roanna Smiley 108p 26% > 6 Taxi Joe 78p 14% | 6 Taxi Joe 11/2 > 3 Roanna Smiley 4/7 > 2 Kippagh Epic 11/4 | ❌ | ✅ |
| 12:09 Yarmouth R5 | A9 462m | 1 Oh So Lucy 123p 38% > 2 Harlequin Eugene 109p 29% > 5 Silver Thread 78p 16% | 2 Harlequin Eugene 2/1 > 1 Oh So Lucy 4/5 > 5 Silver Thread 6/1 | ❌ | ✅ |
| 12:12 Doncaster R7 | D2 275m | 3 Are You Sure 139p 45% > 4 Da President 90p 17% > 1 Tommys Dolly 81p 14% | 3 Are You Sure 8/1 > 1 Tommys Dolly 3/1 > 4 Da President 3/1 | ✅ | ✅ |
| 12:18 Sunderland R5 | D2 261m | 5 Tullymurry Peg 56p 100% > 1 Essex Jewel 0p 0% > 2 Drimeen Blue 0p 0% | 6 Cape Quest 5/2 > 4 Marinas Ivory 5/2 > 1 Essex Jewel 9/2 | ❌ | ❌ |
| 12:21 Valley R9 | A6 460m | 4 Roanna Jack 128p 37% > 2 Sunnybank Fox 120p 31% > 3 Pure Panfila 83p 15% | 2 Sunnybank Fox 2/1 > 5 Hawkfield Beebee 15/8 > 1 Pandy Daffy 25/1 | ❌ | ✅ |
| 12:26 Yarmouth R6 | A8 462m | 4 Murrow Tambora 113p 31% > 6 Lemon Missy 79p 16% > 2 Trip No Bother 78p 15% | 5 Micks Peace 2/1 > 4 Murrow Tambora 11/4 > 3 Harlequin Rose 5/1 | ❌ | ❌ |
| 12:29 Doncaster R8 | D1 275m | 1 Annual Mason 116p 29% > 2 Oi Oi John 111p 27% > 6 Good Fleet 99p 21% | 1 Annual Mason 9/4 > 4 Shots Fired 8/1 > 6 Good Fleet 6/4 | ✅ | ✅ |
| 12:34 Sunderland R6 | A5 450m | 1 Kildonogue Derek 42p 100% > 2 Balmoral Ella 0p 0% > 3 Ambers Hope 0p 0% | 5 Fredas Kahlo 15/8 > 1 Kildonogue Derek 10/3 > 3 Ambers Hope 17/2 | ❌ | ❌ |
| 12:38 Valley RValley Maiden Sprint | OR 260m | 1 Crokers Lisa 0p 0% > 2 Country Skipper 0p 0% > 4 Faradays Larry 0p 0% | 1 Crokers Lisa 5/2 > 5 Killimor Canya 11/2 > 6 Mucky Danno 10/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A8 462m | 1 Alberts Pat 108p 26% > 3 Oh Vienna 98p 21% > 2 Swift Airy 87p 17% | 5 Mac Darraghs Lad 2/1 > 4 Cheery Girl 13/2 > 3 Oh Vienna 11/8 | ❌ | ❌ |
| 12:46 Doncaster R9 | B3 450m | 1 Good Berry 110p 28% > 2 Donishall Vicki 106p 25% > 4 Redbrick Gerrard 92p 19% | 1 Good Berry 9/4 > 3 Ballinabola Moly 20/1 > 2 Donishall Vicki 6/5 | ✅ | ✅ |
| 12:51 Sunderland R7 | A6 450m | 1 Maes Star 0p 0% > 2 Zesty Lime 0p 0% > 3 You Dont Know 0p 0% | 6 Colrose Lady 5/1 > 4 Vegas Good Night 5/4 > 3 You Dont Know 9/1 | ❌ | ❌ |
| 12:54 Valley R11 | D5 260m | 6 Not To Worrie 117p 33% > 3 Roseberry Beanri 108p 27% > 2 Evening Blues 84p 17% | 2 Evening Blues 8/11 > 3 Roseberry Beanri 4/1 > 4 Playdate Jasper 16/1 | ❌ | ✅ |
| 12:59 Yarmouth R8 | A5 462m | 4 Good Pearl 112p 28% > 2 Derrygrath Laura 108p 26% > 6 Value Added 97p 21% | 3 Sailorshomexocet 9/4 > 2 Derrygrath Laura 7/1 > 6 Value Added 11/4 | ❌ | ❌ |
| 13:03 Doncaster R10 | B2 450m | 4 Real Gone Kid 113p 29% > 3 Run In Water 99p 22% > 2 Kanturk Bella 90p 18% | 2 Kanturk Bella 10/3 > 1 Ruffian Floss 7/4 > 6 Redbrick Nuke 11/2 | ❌ | ✅ |
| 13:08 Sunderland R8 | A3 450m | 5 Shanmoyle Mary 152p 90% > 4 Westforth Calvin 42p 10% > 1 Skeard Betty 0p 0% | 6 Westforth Avayla 7/2 > 3 Sophias Hope 7/2 > 5 Shanmoyle Mary 5/2 | ❌ | ❌ |
| 13:12 Valley R12 | D5 260m | 1 Report The Story 106p 27% > 4 Droopys Glaze 100p 24% > 2 Home Colleen 94p 21% | 1 Report The Story 5/2 > 4 Droopys Glaze 5/1 > 2 Home Colleen 15/8 | ✅ | ✅ |
| 13:17 Yarmouth R9 | A3 462m | 4 Murrow Nakatomi 122p 31% > 5 Bookseller 95p 18% > 6 Queen Gracie 93p 17% | 1 Slaneyside News 7/2 > 6 Queen Gracie 11/4 > 5 Bookseller 9/2 | ❌ | ❌ |
| 13:26 Sunderland R9 | D3 261m | 3 Blackwonderboss 151p 89% > 6 Sleepy Bale 46p 11% > 2 Lukes Stellar 0p 0% | 2 Lukes Stellar 4/7 > 5 Hollyhill Dave 9/2 > 3 Blackwonderboss 9/1 | ❌ | ✅ |
| 13:33 Yarmouth R10 | A6 462m | 4 Crypto Wallet 114p 37% > 3 Bingo Jean 101p 29% > 1 Zoo Da Man 91p 24% | 2 Ballyregan Donna 6/1 > 6 Pharos 3/1 > 4 Crypto Wallet 5/4 | ❌ | ❌ |
| 13:42 Sunderland R10 | A5 450m | 1 Gunner Blake 48p 100% > 2 Fardoe Majestic 0p 0% > 3 Dellser King 0p 0% | 6 Kilara Viva 10/11 > 2 Fardoe Majestic 10/3 > 3 Dellser King 5/1 | ❌ | ❌ |
| 13:51 Yarmouth R11 | A4 462m | 4 Thymelea Swift 112p 30% > 1 Gambets Reggie 103p 25% > 2 Somersham Faith 80p 16% | 1 Gambets Reggie 9/2 > 6 Murrow Magic 11/8 > 5 Highview Laura 9/1 | ❌ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 1 Moulton Debbie 0p 0% > 2 Kilara Accord 0p 0% > 3 Marlfield Rapido 0p 0% | 2 Kilara Accord 8/11 > 1 Moulton Debbie 11/2 > 3 Marlfield Rapido 6/1 | ❌ | ✅ |
| 14:07 Yarmouth R12 | A2 462m | 4 Brendas Bluebell 114p 26% > 6 Fleetwood Breeze 95p 18% > 5 Head And Tales 91p 17% | 4 Brendas Bluebell 13/8 > 2 Somersham Lexie 11/1 > 1 Farneys Mabel 16/1 | ✅ | ✅ |
| 14:14 Sunderland R12 | A2 450m | 1 Emers Noddy 0p 0% > 2 Bethlehems Star 0p 0% > 3 Leos Loki 0p 0% | 4 Havana Loved Up 4/5 > 3 Leos Loki 4/1 > 5 Moyvane Alice 17/2 | ❌ | ❌ |
| 14:23 Hove R1 | A1 500m | 3 Unlock The Ace 119p 28% > 6 Bu Han Tag 107p 22% > 4 Droopys Runaway 95p 17% | 4 Droopys Runaway 10/1 > 6 Bu Han Tag 6/1 > 5 Droopys Invasion 5/1 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 1 Larkintheevening 0p 0% > 2 Ballinulty Brick 0p 0% > 3 Chancer Jim 0p 0% | 3 Chancer Jim 100/30 > 6 Fridays Fort 9/2 > 1 Larkintheevening 5/2 | ❌ | ✅ |
| 14:29 Sheffield ROwlerton Stadium Winner Of One | IV 500m | 1 The Other Myra 0p 0% > 2 Musical Prince 0p 0% > 3 Aero Tempo 0p 0% | 5 Aayamza Hawk 15/8 > 2 Musical Prince 9/2 > 1 The Other Myra 6/4 | ❌ | ❌ |
| 14:36 Towcester R1 | A3 500m | 1 Faypoint Harlow 152p 60% > 2 Ballymac Minella 92p 18% > 3 Signet Morgan 74p 13% | 1 Faypoint Harlow 15/8 > 2 Ballymac Minella 13/8 > 3 Signet Morgan 4/1 | ✅ | ✅ |
| 14:41 Hove R2 | A10 500m | 5 Lets Go Gavin 104p 31% > 6 Sly Ash 95p 26% > 3 Punk Rock Puff 68p 15% | 4 Yougo First 15/8 > 6 Sly Ash 10/3 > 3 Punk Rock Puff 5/1 | ❌ | ❌ |
| 14:44 Lifford R2 | A7 480m | 1 Is Mise Connie 21p 52% > 6 Shes A Showgirl 17p 48% > 3 Garren Echo 0p 0% | 1 Is Mise Connie 6/4 > 3 Garren Echo 5/2 > 6 Shes A Showgirl 9/4 | ✅ | ✅ |
| 14:48 Sheffield RBGBF Britsh Bred Derby Semi Final 1 | OR1 500m | 1 Romeo Arran 0p 0% > 2 Singalong Cherry 0p 0% > 3 Sandwood Mia 0p 0% | 6 Romeo Dutch 4/1 > 4 Eagles Respect 5/1 > 5 Romeo Tomcat 11/10 | ❌ | ❌ |
| 14:54 Towcester R2 | B1 460m | 1 Ballymac Cedrick 118p 30% > 2 Arthur Portion 106p 24% > 4 Parkview Jack 103p 22% | 1 Ballymac Cedrick 11/10 > 3 Brentfordpenguin 6/1 > 2 Arthur Portion 3/1 | ✅ | ✅ |
| 15:01 Hove R3 | A6 500m | 3 Southafrikka 130p 42% > 5 Courty Ash 99p 23% > 2 Speedy Sadie 73p 14% | 4 Hypnodisc 15/8 > 2 Speedy Sadie 11/4 > 5 Courty Ash 15/2 | ❌ | ❌ |
| 15:03 Lifford R3 | A6 480m | 1 Rains Bridie 0p 0% > 2 Abbeyside Bono 0p 0% > 3 Threebagsofmeat 0p 0% | 2 Abbeyside Bono 9/2 > 4 Woodbrook Monty 100/30 > 1 Rains Bridie 9/4 | ❌ | ✅ |
| 11:01 Sheffield R1 | A7 500m | 6 Desconhecido 100p 25% > 1 Desconhecido 96p 23% > 5 Desconhecido 86p 19% | 3 Coleridge Waves 3/1 > 1 Slippy Shane 5/2 > 4 Cloondarone Luna 4/1 | ❌ | ❌ |
| 11:09 Newcastle R1 | A4 480m | 3 Santas Hurricane 110p 28% > 6 Alnwick River 106p 26% > 4 Alnwick Hawk 104p 25% | 6 Alnwick River 7/4F > 1 Whitehills Magic 9/2 > 5 Lightfoot Lass (Res) 9/2 | ❌ | ✅ |
| 11:13 Tralee R1 | A6 480m | 4 Desconhecido 118p 32% > 1 Desconhecido 101p 22% > 3 Desconhecido 84p 16% | 4 Maglass Ranger 6/5F > 5 Stayaway Jack 3/1 > 1 Gentle Winnie 10/1 | ✅ | ✅ |
| 11:18 Sheffield R2 | D4 280m | 1 Battstreet Rebel 130p 32% > 2 Chiltern Dreams 122p 27% > 5 Nathans Jet 112p 22% | 2 Chiltern Dreams 9/2 > 1 Battstreet Rebel 6/5F > 3 Thee Quiet Man 7/1 | ❌ | ✅ |
| 11:29 Tralee R2 | A7 480m | 6 Desconhecido 93p 22% > 4 Desconhecido 92p 21% > 1 Desconhecido 85p 19% | 5 Glenvale Zach 9/4 > 2 Feohanagh Fiona 5/2 > 6 Millridge Mick 4/1 | ❌ | ❌ |
| 11:34 Sheffield R3 | A2 500m | 1 Desconhecido 123p 31% > 6 Desconhecido 111p 24% > 2 Desconhecido 99p 19% | 3 Proud Trend 11/2 > 1 Thats Mikeys 2/1 > 2 Constant Coco 11/2 | ❌ | ❌ |
| 11:43 Newcastle R3 | A7 480m | 2 Alnwick Orbit 116p 34% > 6 Drombeg Nova 95p 23% > 3 A Bit Of Trudy 94p 22% | 5 Southwind Joy EvsF > 2 Alnwick Orbit 15/8 > 1 Whitehills Ted 10/1 | ❌ | ❌ |
| 11:45 Tralee R3 | A3 480m | 4 Tanvalley Black 135p 36% > 1 Rosstemple Orio 115p 24% > 6 Carmac Leo 85p 13% | 4 Tanvalley Black 5/2 > 3 Steeple Rd Rhys 4/1 > 6 Carmac Leo 7/2 | ✅ | ✅ |
| 11:52 Sheffield R4 | D3 280m | 6 Desconhecido 120p 32% > 2 Desconhecido 94p 19% > 5 Desconhecido 81p 15% | 5 Rathronan Ida 8/1 > 6 Queen Farrah 10/11F > 1 Freedom Layla 10/1 | ❌ | ✅ |
| 12:04 Tralee R4 | A2 480m | 3 Savage Girl 127p 32% > 4 Shronedraugh Jim 99p 18% > 5 Bowies Choice 97p 17% | 2 Killahan Colin 4/1 > 1 Loher Tiger 5/1 > 6 Millridge Lily 9/2 | ❌ | ❌ |
| 12:09 Sheffield R5 | A4 500m | 5 Desconhecido 120p 36% > 2 Desconhecido 104p 26% > 6 Desconhecido 79p 16% | 2 Another Syd 11/10F > 1 Legsintheair 4/1 > 5 Feora Cora 5/1 | ❌ | ✅ |
| 12:18 Newcastle R5 | A6 480m | 6 Desconhecido 117p 30% > 4 Desconhecido 100p 22% > 5 Desconhecido 95p 20% | 2 Billys Baker 9/1 > 5 Vote For Amber 4/1 > 1 Fabulous Sakura 9/4F | ❌ | ❌ |
| 12:21 Tralee R5 | A4 480m | 2 Desconhecido 112p 27% > 5 Desconhecido 103p 23% > 4 Desconhecido 91p 18% | 4 Glory Dan 11/4 > 5 Hanover Hellboy 11/4 > 1 Fagans Wildcat 7/1 | ❌ | ✅ |
| 12:26 Sheffield R6 | A6 500m | 3 Frantic Friday 112p 37% > 5 Timeless Truth 99p 28% > 4 Conlig Boy 88p 23% | 1 Easy Bucks 4/6F > 3 Frantic Friday 4/1 > 5 Timeless Truth 16/1 | ❌ | ❌ |
| 12:38 Tralee R6 | A5 480m | 5 Desconhecido 99p 23% > 6 Desconhecido 98p 22% > 1 Desconhecido 94p 21% | 5 Muingwee Jenny 5/2 > 2 Torn Apart 11/2 > 1 Carmac Prince 15/8F | ✅ | ✅ |
| 12:42 Sheffield R7 | A5 500m | 4 Desconhecido 128p 49% > 6 Desconhecido 102p 29% > 1 Desconhecido 65p 14% | 4 Pennys Oya 8/11F > 2 Chiltern Truffle 13/2 > 6 Swift Step 4/1 | ✅ | ✅ |
| 12:51 Newcastle R7 | A6 480m | 4 Desconhecido 107p 28% > 3 Desconhecido 94p 22% > 6 Desconhecido 78p 15% | 6 Swift Enjoy 5/1 > 4 Five Alley Luna 9/4 > 1 Swift Frills 6/5F | ❌ | ✅ |
| 12:54 Tralee R7 | A1 480m | 5 Desconhecido 113p 26% > 3 Desconhecido 112p 25% > 6 Desconhecido 90p 16% | 1 Gleneffy Mary 7/2 > 2 Steeple Rd Una 10/3 > 6 Millridge Sam 11/4 | ❌ | ❌ |
| 12:59 Sheffield R8 | D2 280m | 6 Muldona Diamond 130p 39% > 4 Drumdoit Bono 103p 23% > 2 Gwladys Queen 101p 22% | 3 Colliers Bucholz 2/1 > 6 Muldona Diamond 7/4F > 4 Drumdoit Bono 7/2 | ❌ | ❌ |
| 13:08 Newcastle R8 | A8 480m | 4 Desconhecido 101p 26% > 6 Desconhecido 99p 25% > 1 Desconhecido 93p 22% | 4 Alnwick Legend 13/8F > 3 Bushfire Jack 7/1 > 5 Solway Bluebell 5/2 | ✅ | ✅ |
| 13:12 Tralee R8 | A5 480m | 3 Outer Banks 131p 34% > 2 Loher Mabey 111p 23% > 4 Jasons Hope 100p 18% | 3 Outer Banks 5/2 > 4 Jasons Hope 4/1 > 2 Loher Mabey 5/2 | ✅ | ✅ |
| 13:17 Sheffield R9 | A6 500m | 1 Desconhecido 118p 32% > 5 Desconhecido 101p 23% > 3 Desconhecido 96p 20% | 5 Easy Mix 2/1F > 1 Text Roisin 5/2 > 2 Petite Pippa 9/2 | ❌ | ✅ |
| 13:26 Newcastle R9 | A5 480m | 6 Desconhecido 96p 23% > 5 Desconhecido 90p 20% > 3 Desconhecido 84p 18% | 1 Wraysbury Orchid 9/4 > 3 Canny Smiler 8/1 > 2 Jacktavern Jax 7/2 | ❌ | ❌ |
| 13:29 Tralee R9 | A4 480m | 6 Flashing Inferno 112p 27% > 1 Headleys Harry 96p 20% > 5 Steeple Rd Hope 87p 17% | 2 Oak Choice 9/2 > 5 Steeple Rd Hope 2/1 > 3 Labana Jet 9/2 | ❌ | ❌ |
| 13:33 Sheffield R10 | D3 280m | 4 Killeacle Heidi 139p 38% > 5 Vegas Maggie 114p 23% > 1 Speck Of Light 78p 11% | 4 Killeacle Heidi 5/2J > 3 Inca Willow 5/2J > 1 Speck Of Light 13/2 | ✅ | ✅ |
| 13:42 Newcastle R10 | A5 480m | 5 Desconhecido 129p 38% > 2 Desconhecido 80p 14% > 6 Desconhecido 77p 14% | 3 Freedom Kestrel 11/10F > 1 Private Express 11/1 > 2 Dawncourt Storm 10/3 | ❌ | ❌ |
| 13:47 Tralee R10 | A3 480m | 6 Woman In Love 119p 30% > 5 Hellroad My One 96p 19% > 2 Maglass Lady 88p 16% | 1 Quiet Consort 4/1 > 3 Toremore Fortune 11/2 > 2 Maglass Lady 4/1 | ❌ | ❌ |
| 13:49 Valley R1 | D6 260m | 1 Desconhecido 119p 35% > 3 Desconhecido 112p 31% > 5 Desconhecido 75p 15% | 3 Hawkfield Ellie 8/13F > 1 Indian Night 3/1 > 4 Coolree Blue 2/1 | ❌ | ✅ |
| 13:51 Sheffield R11 | A3 500m | 1 Catunda Sydney 123p 30% > 6 Easy Next One 104p 20% > 4 Avongate Flare 103p 20% | 5 A Fine Time 7/1 > 1 Catunda Sydney 11/8F > 4 Avongate Flare 11/4 | ❌ | ❌ |
| 13:59 Newcastle R11 | A9 480m | 1 Coppice Cochise 96p 23% > 3 Blackhouse Bolt 94p 23% > 2 Puckane Light 78p 17% | 1 Coppice Cochise 5/2 > 6 Swift Hairy 11/1 > 2 Puckane Light 7/2 | ✅ | ✅ |
| 14:03 Tralee R11 | A5 480m | 6 Stayaway Meryl 125p 33% > 5 Millridge Athena 109p 24% > 1 Courancove Moll 78p 13% | 3 Slanan Dream 4/1 > 1 Courancove Moll 9/2 > 2 Abbey Violet 10/1 | ❌ | ❌ |
| 14:07 Sheffield R12 | A3 500m | 1 Ballymac Lulamba 119p 32% > 5 Avongate Gloss 110p 27% > 2 Coleridge Jet 93p 19% | 1 Ballymac Lulamba 15/8F > 3 Tullymurry Sioux 9/4 > 2 Coleridge Jet 3/1 | ✅ | ✅ |
| 14:08 Valley R2 | D2 260m | 2 Random Vicky 129p 31% > 6 Tri Bella 106p 20% > 5 Swift Kimberely 105p 19% | 5 Swift Kimberely 8/15F > 4 Ballyhealy Zip 20/1 > 1 Crokers Sun 7/1 | ❌ | ✅ |
| 14:14 Newcastle R12 | A7 480m | 6 Crokers Mimi 122p 35% > 5 Five Alley Macy 91p 19% > 1 Howtimeflys 80p 15% | 6 Crokers Mimi 7/2 > 1 Howtimeflys 10/3 > 5 Five Alley Macy 9/4F | ✅ | ✅ |
| 14:23 Romford R1 | A5 400m | 3 Jan Jan 104p 26% > 4 Ballymac Agatha 90p 20% > 2 Dellser Clara 89p 19% | 1 Bloos Mr Maguire 11/1 > 3 Jan Jan 4/1 > 4 Ballymac Agatha 6/4F | ❌ | ❌ |
| 14:26 Valley R3 | A5 460m | 4 Hawkfield Elvis 125p 37% > 1 Da Pickpocket 108p 26% > 2 Ashway Granite 87p 17% | 4 Hawkfield Elvis 2/1 > 2 Ashway Granite 9/2 | ✅ | ✅ |
| 14:31 Monmore R1 | D2 264m | 4 Desconhecido 105p 29% > 2 Desconhecido 96p 24% > 3 Desconhecido 89p 21% | 1 Blu Bert 4/1 > 2 No Step Back 11/10F > 4 Mactwins 5/1 | ❌ | ❌ |
| 10:32 Harlow R1 | A7 415m | 6 Front Boo 108p 31% > 2 Gothic Lucretia 105p 29% > 1 Harriestown Kate 72p 15% | 1 Harriestown Kate 10/1 > 2 Gothic Lucretia 3/1 > 6 Front Boo 9/4F | ❌ | ✅ |
| 10:48 Harlow R2 | D5 238m | 3 Moaning Ross 124p 39% > 2 Brosna Star 96p 22% > 5 Dynamic Logan 83p 17% | 3 Moaning Ross 5/6F > 4 Oppo 6/1 > 5 Dynamic Logan 7/1 | ✅ | ✅ |
| 10:57 Kilkenny R1 | A7 480m | 4 Kiltegan Shiv 117p 31% > 1 Larkins Spice 102p 23% > 2 Scotrath Star 83p 16% | 3 Chiltern Emmie 4/1 > 6 One Lulu 4/1 > 2 Scotrath Star 13/2 | ❌ | ❌ |
| 11:03 Monmore R1 | A8 480m | 1 Seven Stars 99p 24% > 4 Aero Deploy 88p 20% > 5 Tiree 86p 19% | 1 Seven Stars 11/8F > 6 Kurious George 5/2 > 5 Tiree 5/1 | ✅ | ✅ |
| 11:04 Harlow R3 | A7 415m | 2 Burkos Destiny 99p 27% > 1 Cofam Girl 90p 23% > 4 Catunda Harrison 85p 20% | 1 Cofam Girl 3/1 > 4 Catunda Harrison 3/1 > 6 Ravestock Mason 11/4J | ❌ | ✅ |
| 11:09 Nottingham R1 | B2 480m | 4 Ballinabola Mona 147p 48% > 1 Braceys Boy 144p 45% > 6 Leelad 49p 7% | 5 Salacres Nando 6/5F > 1 Braceys Boy 2/1 > 3 Spagbol 8/1 | ❌ | ❌ |
| 11:13 Kilkenny R2 | A7 480m | 6 Florican Bucko 116p 32% > 4 Kevinsfort Gun 92p 20% > 1 Quattro Molly 80p 15% | 1 Quattro Molly 11/4 > 3 Scotrath Bleu 5/1 > 4 Kevinsfort Gun 3/1 | ❌ | ✅ |
| 11:14 Kinsley R1 | D4 268m | 2 Hazelgrove Sara 128p 33% > 5 Laylas Friend 126p 31% > 4 Ballymac Beau 78p 12% | 6 Russanda Macho 4/1 > 1 Tommys Clodagh 7/1 > 5 Laylas Friend 7/1 | ❌ | ❌ |
| 11:19 Monmore R2 | D4 264m | 3 Monument Valley 126p 31% > 2 Longacres Senna 105p 20% > 4 Elderberry Misty 101p 19% | 2 Longacres Senna 5/6F > 1 Alien Brat 4/1 > 3 Monument Valley 2/1 | ❌ | ✅ |
| 11:21 Harlow R4 | D5 238m | 5 Catunda Alex 112p 26% > 3 Fagans Flame 108p 24% > 6 Westfield Aida 89p 16% | 5 Catunda Alex 4/1 > 2 Oak Grove Freya 11/8F > 3 Fagans Flame 3/1 | ✅ | ✅ |
| 11:25 Nottingham R2 | A8 500m | 2 Westfield Sioux 102p 28% > 5 Basic Instinct 97p 25% > 3 Olwinn Ginge 88p 21% | 1 Drumshanbo Maizy 4/1 > 4 Moyvoughly Jelly 10/1 > 2 Westfield Sioux 7/2 | ❌ | ❌ |
| 11:29 Kilkenny R3 | A4 480m | 3 Kilkenny Sam 114p 28% > 2 One Beenie 99p 21% > 5 Abigails Max 96p 19% | 1 Cushie Storm 7/1 > 2 One Beenie 7/4 > 6 Max Treasure 7/2 | ❌ | ❌ |
| 11:30 Kinsley R2 | A5 462m | 1 Jennywins 122p 36% > 5 Romantic River 107p 26% > 3 Hazelgrove Dawn 86p 17% | 2 Highview Arrow 7/1 > 3 Hazelgrove Dawn 13/8J > 1 Jennywins 4/1 | ❌ | ❌ |
| 11:36 Monmore R3 | A10 480m | 2 Whisky Time 115p 39% > 4 Sugar Request 78p 19% > 1 Dashgrove Posh 75p 17% | 3 Dellser Milo 25/1 > 1 Dashgrove Posh 4/5F > 4 Sugar Request 10/3 | ❌ | ❌ |
| 11:38 Harlow R5 | A6 415m | 2 Moaning Simone 130p 42% > 3 Fortunate Rose 95p 21% > 4 Moaning Gamble 91p 19% | 2 Moaning Simone 5/4F > 1 Fenview Tammy 7/1 > 3 Fortunate Rose 10/3 | ✅ | ✅ |
| 11:41 Nottingham R3 | A1 500m | 2 Skyfall Mini 114p 28% > 5 Rathcoole Reds 109p 25% > 1 Flying Desire 100p 21% | 2 Skyfall Mini 15/8 > 5 Rathcoole Reds 7/4F > 1 Flying Desire 10/3 | ✅ | ✅ |
| 11:45 Kilkenny R4 | A5 480m | 4 Giddyup Joe 118p 30% > 6 Rays Choice 110p 25% > 2 Feed Me Cupcakes 86p 16% | 1 Ratchies Geoff 7/2 > 4 Giddyup Joe 9/2 > 6 Rays Choice 13/8F | ❌ | ❌ |
| 11:46 Kinsley R3 | D3 268m | 2 Grovenor Bigsox 135p 35% > 4 Deacon Hope 106p 20% > 3 King Crosby 105p 20% | 6 De Girl Annie 4/1 > 3 King Crosby 4/1 > 2 Grovenor Bigsox 9/4F | ❌ | ❌ |
| 11:52 Monmore R4 | A10 480m | 5 Chilledout Chick 129p 42% > 1 Ballymac Babe 111p 30% > 4 First Dates 77p 15% | 1 Ballymac Babe 5/4F > 6 Betrayl 14/1 > 4 First Dates 7/4 | ❌ | ✅ |
| 11:54 Harlow R6 | D5 238m | 6 Olwinn Jackson 114p 32% > 2 Soldeu 99p 24% > 5 Likely Lads 93p 21% | 3 Salems Sangria 5/4F > 6 Olwinn Jackson 7/2 > 2 Soldeu 7/2 | ❌ | ❌ |
| 11:58 Nottingham R4 | B5 480m | 2 Tetra Revenge 111p 33% > 6 Bredinthe Purple 110p 33% > 4 Ayup Chewie 79p 18% | 4 Ayup Chewie 11/8F > 1 Antigua Lumiere 2/1 > 2 Tetra Revenge 5/2 | ❌ | ✅ |
| 12:03 Kinsley R4 | A4 462m | 2 Hazelgrove Dusk 108p 30% > 6 Sporting Buchan 97p 24% > 5 Julies Treat 85p 19% | 1 Scuba Stevie 3/1 > 2 Hazelgrove Dusk 9/4F > 5 Julies Treat 6/1 | ❌ | ❌ |
| 12:04 Kilkenny R5 | A5 480m | 1 Hillroad Melia 130p 36% > 6 Scotchrath Diva 118p 28% > 4 Ballygur Nelly 75p 12% | 1 Hillroad Melia 2/1F > 3 Ballydan Grange 9/2 > 2 Chiltern Jasmine 4/1 | ✅ | ✅ |
| 12:09 Monmore R5 | A7 480m | 1 Aero Bluebell 124p 41% > 2 Cosmic Mia 94p 22% > 3 Flying Calvn 75p 15% | 2 Cosmic Mia EvsF > 1 Aero Bluebell 7/2 > 3 Flying Calvn 9/1 | ❌ | ✅ |
| 12:12 Harlow R7 | D4 238m | 2 Maxgrove Diamond 112p 30% > 4 Manic Monday 100p 23% > 5 Doggy Parton 99p 23% | 4 Manic Monday 2/1J > 1 Rathmeehan Honey 7/1 > 3 Moaning Taylor 5/1 | ❌ | ✅ |
| 12:14 Nottingham R5 | A3 500m | 5 Honeyhill Olivia 132p 41% > 3 Ravinella 92p 18% > 6 Roanna Ash 92p 18% | 5 Honeyhill Olivia 7/4F > 1 Fortanach Elsie 5/1 > 2 Deelish Dixie 9/4 | ✅ | ✅ |
| 12:20 Kinsley R5 | D5 268m | 1 A Lucky Tom 101p 26% > 4 Swift Charlotte 94p 23% > 3 Hazelgrove Petra 92p 22% | 4 Swift Charlotte 7/2 > 3 Hazelgrove Petra 2/1F > 2 Tommys Desire 4/1 | ❌ | ✅ |
| 12:21 Kilkenny R6 | A7 480m | 6 Ring Bridget 127p 37% > 3 Kits Choice 101p 22% > 5 Comer Margo 79p 14% | 6 Ring Bridget 7/4F > 3 Kits Choice 2/1 > 2 Abigails Alfie 6/1 | ✅ | ✅ |
| 12:26 Monmore R6 | D4 264m | 6 Spring Dancer 118p 31% > 4 Sheerans Boy 108p 26% > 5 Thirty Seconds 98p 21% | 4 Sheerans Boy 6/4J > 6 Spring Dancer 9/4 > 3 Elderberry Pepsi 20/1 | ❌ | ✅ |
| 12:29 Harlow R8 | A7 415m | 3 Ravestock Nancy 126p 43% > 4 Mallogs Reba 74p 15% > 6 Tis The Time 73p 15% | 3 Ravestock Nancy 5/1 > 1 Tally Ho Rogue 15/8 > 4 Mallogs Reba 7/4F | ✅ | ✅ |
| 12:31 Nottingham R6 | A7 500m | 4 Juicy Fruity 114p 34% > 1 Soap Box Gilly 106p 29% > 6 Salacres Madame 75p 16% | 5 Yoguartpotjohn 7/2 > 2 Dashing Dart 10/1 > 3 Burrows Knight 11/2 | ❌ | ❌ |
| 12:37 Kinsley R6 | A6 462m | 4 Unknown Daisy 119p 36% > 2 Zebedee Vienna 99p 24% > 5 Fridays Finn 79p 16% | 4 Unknown Daisy 7/2 > 2 Zebedee Vienna 15/8F > 3 Hazelgrove Raven 2/1 | ✅ | ✅ |
| 12:38 Kilkenny R7 | A6 480m | 4 Kilkenny Swift 112p 28% > 5 Feed Me Cadburys 92p 19% > 3 Kiltegan Lucy 87p 17% | 5 Feed Me Cadburys 9/4F > 4 Kilkenny Swift 7/1 > 2 Hillroad Bandit 11/4 | ❌ | ✅ |
| 12:42 Monmore R7 | A10 480m | 6 Yama Sweetie 105p 33% > 3 Bombay Lucky 93p 26% > 1 Deelish Jerry 70p 16% | 6 Yama Sweetie 8/13F > 3 Bombay Lucky 13/2 > 5 Yama Romeo 4/1 | ✅ | ✅ |
| 12:46 Harlow R9 | D5 238m | 2 Adamant Breeze 111p 31% > 1 Fenview Ladygrey 91p 21% > 4 Dashgrove Razzle 86p 18% | 4 Dashgrove Razzle 5/6F > 1 Fenview Ladygrey 5/1 > 5 Divine Rule 7/1 | ❌ | ✅ |
| 12:48 Nottingham R7 | A4 500m | 3 Springwood Frida 104p 24% > 1 Salacres Cath 104p 24% > 2 Elite Max 90p 18% | 2 Elite Max 7/2 > 1 Salacres Cath 9/4F > 5 Platinumsapphire 10/1 | ❌ | ✅ |
| 12:53 Kinsley R7 | D5 268m | 5 White Sun 114p 26% > 4 Mandeville Elsie 110p 24% > 3 Fairyhill Daisy 99p 19% | 4 Mandeville Elsie 7/4 > 5 White Sun 11/4 > 6 Russanda Sox 18/1 | ❌ | ✅ |
| 12:54 Kilkenny R8 | A7 480m | 4 Comer Zero 113p 28% > 5 Swift Zip 98p 21% > 3 A Lucky Rover 89p 18% | 3 A Lucky Rover 11/8F > 6 Scotrath Wiseone 11/2 > 4 Comer Zero 2/1 | ❌ | ✅ |
| 12:59 Monmore R8 | D4 264m | 5 Englewood 132p 41% > 6 Stackemup Polly 106p 25% > 4 Cazzers Margo 76p 14% | 5 Englewood 11/8F > 6 Stackemup Polly 2/1 > 4 Cazzers Margo 9/2 | ✅ | ✅ |
| 13:03 Harlow R10 | A7 415m | 3 Da Danna 101p 28% > 4 Coolruss Izzy 88p 22% > 1 Swift Waffle 82p 20% | 4 Coolruss Izzy 5/1 > 6 Smiling Ollie 9/4 > 1 Swift Waffle 6/1 | ❌ | ✅ |
| 13:06 Nottingham R8 | A2 500m | 1 Tromora Jenny 121p 30% > 4 Headford Tara 101p 20% > 6 Headford Angela 87p 15% | 1 Tromora Jenny 2/1J > 5 Mallogs Miley 7/1 > 2 Beaming Rogaire 2/1J | ✅ | ✅ |
| 13:11 Kinsley R8 | A5 462m | 6 Step The Beat 112p 31% > 4 Droopys Willya 104p 26% > 2 Crystal Jess 92p 21% | 2 Crystal Jess 2/1J > 6 Step The Beat 2/1J > 5 Drombeg Dolly 5/1 | ❌ | ✅ |
| 13:12 Kilkenny R9 | A7 480m | 4 Comer June 92p 21% > 6 Hillroad Coolio 87p 19% > 2 Giddyup Tess 84p 18% | 4 Comer June 9/2 > 5 Ring Bubzy 5/1 > 1 Charming Prince 7/4F | ✅ | ✅ |
| 13:16 Monmore R9 | A9 480m | 5 Darver Spark 117p 38% > 4 Coologue Molly 100p 27% > 1 Stonepark Chick 66p 14% | 1 Stonepark Chick 11/2 > 4 Coologue Molly 3/1J > 6 Final Fernandes 4/1 | ❌ | ✅ |
| 13:19 Harlow R11 | D3 238m | 4 Moaning Gabriel 111p 35% > 3 Very Busy 89p 23% > 1 Headford Cooper 88p 22% | 3 Very Busy 11/2 > 4 Moaning Gabriel EvsF > 1 Headford Cooper 4/1 | ❌ | ✅ |
| 13:21 Nottingham R9 | S1 680m | 1 Ballintubberstar 0p 0% > 2 Jet Stream Jane 0p 0% > 3 Sambar Dream 0p 0% | 1 Ballintubberstar 8/11F > 3 Sambar Dream 9/4 > 5 Bull Run Bird 8/1 | ✅ | ✅ |
| 13:26 Kinsley R9 | D4 268m | 6 Twoshookmen 122p 32% > 1 Markstreet Barry 89p 17% > 3 Real Queen 86p 16% | 1 Markstreet Barry 11/8F > 4 Grumpy Rupert 9/2 > 5 Crystal Buck 14/1 | ❌ | ✅ |
| 13:29 Kilkenny R10 | A7 480m | 6 Kits Smacker 136p 40% > 5 Kiltegansurprise 99p 19% > 2 Chiltern Stella 90p 16% | 6 Kits Smacker 13/8F > 1 Feed Me Malibu 13/2 > 4 Comer Jack 3/1 | ✅ | ✅ |
| 13:31 Monmore R10 | A6 480m | 2 Denton Girl 121p 32% > 5 Downmexicoway 99p 21% > 3 Aero Benny 85p 16% | 2 Denton Girl 9/4F > 6 Jacktavern Coco 9/2 > 3 Aero Benny 5/2 | ✅ | ✅ |
| 13:36 Nottingham R10 | D3 305m | 6 Shortwood Quinn 95p 39% > 4 Sonic Pixie 92p 37% > 2 Harlequin Kobe 51p 16% | 6 Shortwood Quinn 13/8F > 1 Matts Eunice 10/3 > 5 Vair Overlord 9/1 | ✅ | ✅ |
| 13:37 Harlow R12 | D5 238m | 4 Moaning Tini 112p 31% > 6 Tanvalley Robin 106p 27% > 1 Klassical Mia 80p 16% | 6 Tanvalley Robin 7/2 > 2 Moaning Mccoist 10/3 > 5 Battle Matty 7/1 | ❌ | ✅ |
| 13:41 Kinsley R10 | A7 462m | 6 Velvet Vicky 109p 32% > 5 Ferndale Becky 98p 25% > 4 Alno Rose 77p 17% | 1 Millroad Fifi 10/3 > 4 Alno Rose 8/1 > 3 Elite Lizzie 9/4J | ❌ | ❌ |
| 13:46 Monmore R11 | D4 264m | 1 Tromora Finn 115p 25% > 6 Yama Queen 107p 21% > 4 Caseys World 106p 21% | 3 Aero Fuengi 13/8F > 1 Tromora Finn 7/4 > 2 Kilara Jag 14/1 | ❌ | ❌ |
| 13:47 Kilkenny R11 | A6 480m | 1 Jackis Knight 101p 23% > 2 Kevinsfort Cutie 97p 22% > 5 Comer Storm 87p 18% | 4 Abigails Pal 100/30 > 5 Comer Storm 4/1 > 1 Jackis Knight 2/1F | ❌ | ❌ |
| 13:49 Valley R1 | A5 460m | 4 Chadwell Emra 129p 38% > 1 Tra Bhui 112p 27% > 5 Swift Backround 92p 18% | 5 Swift Backround EvsF > 3 Kearneys Image 14/1 > 1 Tra Bhui 11/4 | ❌ | ✅ |
| 13:52 Nottingham R11 | A5 500m | 3 Platinum Honey 116p 35% > 5 Keefill Beth 84p 18% > 2 Freeway Bell 81p 17% | 3 Platinum Honey 2/1J > 1 Inclement Dream 4/1 > 2 Freeway Bell 9/2 | ✅ | ✅ |
| 13:54 Harlow R13 | A7 415m | 4 Rathmeehan Judi 108p 26% > 3 Chelms Vickie 107p 25% > 6 Classic Lisa 86p 17% | 3 Chelms Vickie 13/8F > 1 Soggy Runner 4/1 > 2 Ravenswood Blake 9/4 | ❌ | ✅ |
| 13:58 Kinsley R11 | A7 462m | 4 Hazelgrove Vixen 112p 33% > 3 Hazelgrove Siren 95p 24% > 1 Carra Em 80p 18% | 1 Carra Em 5/2J > 3 Hazelgrove Siren 5/2J > 4 Hazelgrove Vixen 11/4 | ❌ | ✅ |
| 14:03 Kilkenny R12 | A6 480m | 5 Bogger Jumbo 106p 25% > 3 One Dothat 97p 21% > 6 Radical Dapper 84p 16% | 6 Radical Dapper 5/2 > 3 One Dothat 7/4F > 1 Comer Tom 11/4 | ❌ | ✅ |
| 14:04 Monmore R12 | D4 264m | 2 Whisky N Coke 140p 47% > 4 Halo Rigby 90p 17% > 6 Burnpark Amber 81p 14% | 3 Aero Verstappen 11/2 > 2 Whisky N Coke 13/8 > 4 Halo Rigby 5/4F | ❌ | ❌ |
| 14:08 Valley R2 | D6 260m | 3 Miss Ball 110p 37% > 5 Cashback Express 99p 30% > 2 Pearls Oscar 71p 17% | 4 Slid John 5/4F > 2 Pearls Oscar 6/1 > 5 Cashback Express 8/1 | ❌ | ❌ |
| 14:09 Nottingham R12 | A5 500m | 5 Clonlost Deedee 131p 42% > 1 Wolf Goggins 96p 21% > 3 Crack On Sam 80p 15% | 3 Crack On Sam 9/4 > 4 Blae No Play 16/1 > 6 Vigorous Val 11/2 | ❌ | ✅ |
| 14:11 Harlow R14 | D5 238m | 3 Comer Canal 127p 39% > 5 Catunda Cash 94p 21% > 4 Kilbarry Balyboy 84p 17% | 3 Comer Canal 2/1 > 1 Glenadda Lily 6/1 > 2 Rhombus Lass 8/1 | ✅ | ✅ |
| 14:14 Kinsley R12 | A7 462m | 1 Crystal Ranger 127p 42% > 2 Eagles Magic 87p 19% > 5 Mid Tipp Scar 81p 17% | 6 Coola Vega 9/2 > 1 Crystal Ranger 4/1 > 2 Eagles Magic 5/1 | ❌ | ❌ |
| 14:23 Hove R1 | A4 500m | 1 Cloud Blue 113p 27% > 4 Alright Irene 106p 23% > 5 Window Rattler 83p 15% | 6 Punkrock Inuendo 9/2 > 2 Franco Jim 4/1 > 5 Window Rattler 4/1 | ❌ | ❌ |
| 14:26 Valley R3 | D4 260m | 5 Vixons Nala 120p 34% > 2 Miss Eske 105p 25% > 1 Reel Beretta 84p 17% | 2 Miss Eske 11/2 > 5 Vixons Nala 9/4 > 1 Reel Beretta 11/8F | ❌ | ✅ |
| 14:29 Newcastle R1 | A6 480m | 3 Alnwick Nuke 93p 21% > 5 Interest Free 90p 19% > 2 Blackhousehariet 86p 18% | 2 Blackhousehariet 13/8F > 3 Alnwick Nuke 5/2 > 6 Alnwick Wildcat 11/1 | ❌ | ✅ |
| 14:33 Doncaster R1 | D2 275m | 2 Luminous Dream 145p 45% > 1 Another Phoenix 108p 21% > 5 Jazza Rooney 103p 19% | 1 Another Phoenix 7/2 > 6 Tommys Crown 8/1 > 2 Luminous Dream 5/6F | ❌ | ✅ |
| 14:36 Sunderland R1 | A6 450m | 6 Autumn Meadow 126p 43% > 2 Charlies Maddie 119p 38% > 3 Bawn Whisper 70p 14% | 3 Bawn Whisper 3/1 > 2 Charlies Maddie 13/8 > 4 Mustang Poppy 14/1 | ❌ | ✅ |
| 14:41 Hove R2 | A7 500m | 4 Mad To Run 110p 30% > 2 Radical Kylian 99p 24% > 3 Proud Rori 98p 23% | 2 Radical Kylian 11/4 > 6 Ashwood Shelby 13/8F > 1 Mob De Souza 10/1 | ❌ | ✅ |
| 14:44 Valley R4 | A5 460m | 6 Memories Clash 117p 34% > 3 Trionas Tangle 102p 26% > 2 Odds And Nods 86p 19% | 4 Burkos Buster 1/3F > 2 Odds And Nods 7/1 > 1 Sawpit Stanley 6/1 | ❌ | ❌ |
| 14:48 Newcastle R2 | A4 480m | 6 Crokers Luna 108p 25% > 3 Droopys Renee 95p 19% > 5 Dryland Velvet 91p 18% | 4 Shesatorment 9/4 > 5 Dryland Velvet 16/1 > 2 A Bit Of Maur 11/8F | ❌ | ❌ |
| 14:52 Doncaster R2 | D2 275m | 1 Untold Kuna 130p 42% > 3 Silver Spec 121p 36% > 6 Cockneys Gunner 71p 13% | 2 Stonepark James 2/1J > 3 Silver Spec 2/1J > 1 Untold Kuna 7/1 | ❌ | ❌ |
| 15:01 Hove R3 | A5 500m | 3 Seomra Pipp 109p 29% > 4 Au Revoir 104p 26% > 5 Swift Vest 101p 25% | 1 Spot On Tpol 14/1 > 3 Seomra Pipp 9/2 > 2 Milltown Goldie 4/6F | ❌ | ❌ |
| 15:03 Valley R5 | D4 260m | 6 Hawkfield Taken 135p 51% > 3 Tickets Holly 98p 24% > 4 Shelone Nifty 64p 12% | 6 Hawkfield Taken 11/8F > 3 Tickets Holly 6/1 > 2 Ranchers Crybaby 9/4 | ✅ | ✅ |
| 15:07 Newcastle R3 | A3 480m | 6 Moyvane Taylor 131p 35% > 4 Glengar Amelia 102p 20% > 3 Fooled Again 91p 16% | 6 Moyvane Taylor 6/1 > 5 Kuma Abdu 5/1 > 4 Glengar Amelia 6/4F | ✅ | ✅ |
| 15:11 Doncaster R3 | D2 275m | 6 Easy Stump 109p 26% > 4 Crystal Bale 108p 25% > 3 Jazza Lila 96p 20% | 6 Easy Stump 9/2 > 5 Sullane Danny 11/10F > 3 Jazza Lila 3/1 | ✅ | ✅ |
| 15:13 Sunderland R3 | A2 450m | 2 Strike It Ali 109p 27% > 1 Marwood Raven 100p 23% > 6 Kilwest Joss 98p 22% | 2 Strike It Ali 7/4 > 1 Marwood Raven 9/2 > 6 Kilwest Joss 11/8F | ✅ | ✅ |
| 15:19 Hove R4 | D4 285m | 2 Blackheartedpunk 123p 42% > 6 Ardera Sal 107p 31% > 1 Spot On Amethyst 69p 14% | 1 Spot On Amethyst 9/1 > 2 Blackheartedpunk 8/11F > 4 Rayna 5/2 | ❌ | ✅ |
| 15:22 Valley R6 | A3 460m | 2 Rory Bellows 125p 43% > 6 Vanessas Tiger 106p 29% > 4 Tenoutof Ten 71p 15% | 6 Vanessas Tiger 4/5F > 5 Gortatlea Mac 15/8 > 2 Rory Bellows 4/1 | ❌ | ✅ |
| 15:29 Doncaster R4 | A1 483m | 4 Ivy Hill Stella 124p 32% > 2 Cockneys Sal 115p 27% > 6 Transfer Girl 94p 18% | 4 Ivy Hill Stella 5/6F > 3 Ballymac Ivanna 9/2 > 6 Transfer Girl 7/1 | ✅ | ✅ |
| 15:32 Sunderland R4 | A4 450m | 5 Long Lasting 140p 56% > 2 People Watching 80p 17% > 6 Hollyhill Wolfe 77p 16% | 2 People Watching 11/4 > 6 Hollyhill Wolfe 5/2 > 5 Long Lasting 11/4 | ❌ | ✅ |
| 15:38 Hove R5 | A1 500m | 4 Lemon Cliff 131p 39% > 3 Ambiguous 90p 18% > 2 Alien Chieftan 89p 17% | 2 Alien Chieftan EvsF > 3 Ambiguous 9/2 > 6 Annadown Jacob 6/1 | ❌ | ✅ |
| 15:41 Valley R7 | D3 260m | 5 Hawkfield Jazz 128p 36% > 1 Wings Of War 115p 27% > 3 Baggios Bliss 87p 16% | 3 Baggios Bliss 8/13F > 4 Evies Choice 25/1 > 5 Hawkfield Jazz 9/4 | ❌ | ✅ |
| 15:44 Newcastle R5 | A9 480m | 3 Mister Dipper 120p 36% > 6 Texas Ranger 77p 15% > 1 Strictly Motsi 73p 14% | 5 Swift Alma 6/4F > 2 Onyergostar 10/3 > 6 Texas Ranger 11/2 | ❌ | ❌ |
| 15:49 Doncaster R5 | B2 450m | 2 Have You Heard 113p 35% > 3 Ferryforth Axel 108p 31% > 1 Hasty Sam 79p 18% | 3 Ferryforth Axel 4/1 > 4 Millhouse Ian 14/1 > 1 Hasty Sam 5/1 | ❌ | ✅ |
| 15:51 Sunderland R5 | D4 261m | 6 Canya Peggy 121p 34% > 5 Hollyhill Gaby 108p 26% > 2 Kellsboro Jess 95p 20% | 6 Canya Peggy 4/6F > 4 Da Auld Field 13/2 > 1 Master Of War 16/1 | ✅ | ✅ |
| 15:57 Hove R6 | D3 285m | 1 Ghost Mode 120p 50% > 5 Fruity Yip Yip 90p 28% > 2 Riambo Lily 79p 22% | 2 Riambo Lily 7/2 > 1 Ghost Mode 7/4F > 5 Fruity Yip Yip 4/1 | ❌ | ✅ |
| 15:59 Valley R8 | A4 460m | 6 Constitution 130p 36% > 1 Sawpit Seagull 96p 19% > 3 Rollaway Willow 84p 14% | 6 Constitution 7/4F > 5 Hawkfield Hugo 6/1 > 3 Rollaway Willow 9/4 | ✅ | ✅ |
| 16:07 Doncaster R6 | B5 450m | 5 Posh Scart 124p 37% > 6 Hawkfield King 100p 23% > 3 Cockneys Zara 90p 19% | 3 Cockneys Zara 5/2 > 6 Hawkfield King 11/8 > 1 Hawkfield Kopek 6/5F | ❌ | ✅ |
| 16:09 Sunderland R6 | D5 261m | 4 Pomba Pauline 129p 39% > 1 Fruity Dazzler 106p 25% > 2 Kilara Majeste 83p 16% | 4 Pomba Pauline 2/5F > 1 Fruity Dazzler 10/3 > 2 Kilara Majeste 11/2 | ✅ | ✅ |
| 16:16 Hove R7 | A1 500m | 2 Azura Star 120p 33% > 1 Imagine If 95p 20% > 4 Signet Force 91p 19% | 6 Montalto Ranger 11/2 > 4 Signet Force 3/1 > 1 Imagine If 9/4 | ❌ | ❌ |
| 16:18 Valley R9 | D3 260m | 5 Baggios Gizmo 113p 30% > 3 Tiny Dancer 102p 24% > 2 Lucky Luciano 102p 24% | 5 Baggios Gizmo 4/5F > 4 Loughiney Magic 3/1 > 1 Crokers Anton 10/1 | ✅ | ✅ |
| 16:22 Newcastle R7 | A7 480m | 6 Swift Leon 95p 22% > 2 Stormy Mbappe 88p 19% > 3 Crooks Fearghal 83p 17% | 6 Swift Leon 9/4 > 5 Grouchos Sinatra 7/4F > 1 Shorten The Tale 4/1 | ✅ | ✅ |
| 16:26 Doncaster R7 | D3 275m | 3 Theresas Diamond 97p 24% > 5 Easy Find 90p 20% > 4 Sparta Knight 87p 19% | 3 Theresas Diamond 5/6F > 2 Cockneys Elsa 9/2 > 4 Sparta Knight 7/1 | ✅ | ✅ |
| 16:28 Sunderland R7 | A2 450m | 1 Lady Miami 118p 32% > 3 Knockduff Boss 94p 20% > 2 Kippers Puma 92p 19% | 1 Lady Miami 13/8 > 2 Kippers Puma 8/1 > 3 Knockduff Boss 5/4F | ✅ | ✅ |
| 16:34 Hove R8 | A11 500m | 1 Fauna Rae 103p 31% > 3 Killeacle Nicky 87p 22% > 2 Chisem Mayura 85p 22% | 6 Gun Maker 9/4 > 1 Fauna Rae 2/1 > 4 Hazelhill Omen 20/1 | ❌ | ❌ |
| 16:44 Doncaster R8 | D2 275m | 6 Hollyhill Ciara 122p 34% > 1 Corcass Moll 98p 21% > 3 Hasty Sheila 83p 16% | 2 Knockrour Fly 15/8 > 4 Jazza Darcy 5/1 > 6 Hollyhill Ciara 5/4F | ❌ | ❌ |
| 16:47 Sunderland R8 | A6 450m | 3 Drish River 119p 32% > 5 Ruadhans Hope 95p 20% > 2 Donegal Cashout 82p 15% | 6 Gemmas Hope 9/1 > 3 Drish River 10/3 > 5 Ruadhans Hope 3/1 | ❌ | ❌ |
| 16:53 Hove R9 | A3 500m | 4 Jackpot Mpressiv 118p 33% > 1 Mertonaby Gigi 108p 27% > 6 Punkrock Mercury 81p 16% | 4 Jackpot Mpressiv 6/4F > 1 Mertonaby Gigi 9/4 > 6 Punkrock Mercury 5/1 | ✅ | ✅ |
| 16:59 Newcastle R9 | A6 480m | 4 Highview Evie 114p 30% > 5 Hurry Up Ivy 79p 15% > 1 Midtown Romeo 79p 15% | 1 Midtown Romeo 7/1 > 4 Highview Evie 10/3 > 6 Droopys Hanora 8/1 | ❌ | ✅ |
| 17:03 Doncaster R9 | D2 275m | 2 Canya Tick 132p 48% > 1 Maybe Sydney 102p 27% > 5 Natural Clover 82p 18% | 2 Canya Tick 11/10F > 3 Portora Gold 7/1 > 4 Away With Ya 5/1 | ✅ | ✅ |
| 17:06 Sunderland R9 | A3 450m | 4 Kilara Blush 117p 31% > 5 Boom Boom Kenny 116p 30% > 3 Hollyhill Milly 92p 19% | 5 Boom Boom Kenny 7/4F > 2 Linton Ralph 5/1 > 1 Mid Tipp Jacko 6/1 | ❌ | ✅ |
| 17:12 Hove R10 | A3 500m | 3 Raffs Den 132p 40% > 6 Kamikaze Cowgirl 109p 25% > 4 Yougo Finn 73p 13% | 3 Raffs Den 5/4F > 1 Isabellas Bullet 13/8 > 2 Waste House Cyan 10/1 | ✅ | ✅ |
| 17:18 Newcastle R10 | A4 480m | 6 Canny Smokey 116p 28% > 4 Hollywell Candy 106p 23% > 5 Don Pawblo 98p 20% | 6 Canny Smokey 10/3 > 2 Churro 4/1 > 5 Don Pawblo 9/4F | ✅ | ✅ |
| 17:21 Doncaster R10 | D2 275m | 1 Favourite Place 98p 22% > 6 Lily Sixtyeight 97p 22% > 4 Shackelton Ace 90p 19% | 4 Shackelton Ace 6/5F > 2 Nothing In Ya 11/2 > 3 Blackshore 4/1 | ❌ | ✅ |
| 17:24 Sunderland R10 | A4 450m | 2 Hands Off Enda 122p 36% > 1 Thorntree Askim 104p 25% > 4 Sober Ace 84p 17% | 1 Thorntree Askim 5/2C > 3 Liberty Jess 7/2 > 5 Curraghmorekid 5/2C | ❌ | ✅ |
| 17:31 Hove R11 | A4 500m | 3 Wee Miss Badger 117p 31% > 4 Marvellous Mabel 109p 26% > 6 Kerrs Apex 102p 23% | 3 Wee Miss Badger 4/6F > 2 Fabulous Opera 5/1 > 6 Kerrs Apex 3/1 | ✅ | ✅ |
| 17:34 Harlow R15 | D5 238m | 3 Burgess Doireann 110p 30% > 1 Derry Rebel 97p 23% > 2 Toker Havana 86p 19% | 2 Toker Havana 6/5F > 1 Derry Rebel 9/4 > 4 Yo Hunter 6/1 | ❌ | ✅ |
| 17:37 Newcastle R11 | A5 480m | 3 Highview Bella 103p 22% > 4 Alnwick Ava 102p 22% > 1 Howay The Lasses 90p 17% | 3 Highview Bella 11/10F > 5 Romeo Justice 8/1 > 6 Joannes Hope 17/2 | ✅ | ✅ |
| 17:39 Doncaster R11 | D4 275m | 5 Cockneys Cosma 126p 31% > 4 Cockneychampagne 121p 28% > 3 Tommys Handful 92p 16% | 4 Cockneychampagne 4/5F > 3 Tommys Handful 15/8 > 5 Cockneys Cosma 5/2 | ❌ | ✅ |
| 17:43 Sunderland R11 | A7 450m | 2 Harlequin Ada 106p 26% > 4 Neon Extreme 97p 22% > 6 Mikeyknowsbest 94p 20% | 1 Marinas Calgary 17/2 > 2 Harlequin Ada 2/1 > 4 Neon Extreme 13/8F | ❌ | ❌ |
| 17:49 Hove R12 | A2 500m | 2 Jackpot Blue 109p 24% > 5 Kamikaze Star 104p 21% > 1 Droopys Sense 100p 20% | 1 Droopys Sense 7/4 > 2 Jackpot Blue 3/1 > 4 Hello Maggie 13/8F | ❌ | ✅ |
| 17:51 Harlow R16 | D4 238m | 3 Brandywell King 132p 42% > 2 Savana Ohmy Jo 98p 21% > 5 Plaza Bruno 86p 16% | 5 Plaza Bruno 5/1 > 1 Fastlane Lilly 8/1 > 2 Savana Ohmy Jo 9/4 | ❌ | ✅ |
| 17:54 Doncaster R12 | D3 275m | 3 Duggies Donny 121p 32% > 4 Cockneys Shiloh 104p 23% > 2 Tasmanian Devil 102p 22% | 4 Cockneys Shiloh 5/4F > 5 Cockneyalfitness 8/1 > 3 Duggies Donny 9/4 | ❌ | ✅ |
| 17:56 Newcastle R12 | A8 480m | 2 Alnwick Tommy 108p 28% > 4 Howay Neymar 91p 20% > 5 Alnwick Kelly 80p 16% | 3 Johnny Chase 9/4 > 2 Alnwick Tommy 13/2 > 5 Alnwick Kelly 13/2 | ❌ | ❌ |
| 18:02 Sunderland R12 | A5 450m | 4 Whitburnwarriors 107p 36% > 3 Aulton Susie 91p 26% > 6 Homework Diary 87p 24% | 3 Aulton Susie 10/1 > 4 Whitburnwarriors 9/2 > 1 Noirs Rita 6/5F | ❌ | ✅ |
| 18:11 Harlow R17 | A7 415m | 5 Hollywood Jive 109p 48% > 1 Kilgarran Rub 83p 29% > 4 Knockdrinna Java 72p 23% | 6 Yo Rons Wrecker 7/1 > 3 Savana Beth 4/6F > 4 Knockdrinna Java 4/1 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A4 462m | 5 Headford Rose 114p 37% > 4 Essjay Lola 97p 26% > 3 Hi Ricki 83p 20% | 4 Essjay Lola 6/5F > 1 Cape Bridge 13/2 > 2 Bruis Vapour 5/2 | ❌ | ✅ |
| 18:21 Mullingar R1 | A4 480m | 4 Home Chase 112p 26% > 6 Phoenix Duke 99p 20% > 3 Trapper Rose 92p 17% | 6 Phoenix Duke 7/4F > 4 Home Chase 3/1 > 3 Trapper Rose 6/1 | ❌ | ✅ |
| 18:26 Romford R1 | A12 400m | 5 Gosport Girl 116p 35% > 1 Burgess Sharon 89p 20% > 2 Pantone Alley 81p 17% | 5 Gosport Girl 5/4F > 1 Burgess Sharon 3/1 > 6 Rising Chimes (Res) 5/1 | ✅ | ✅ |
| 11:03 Sheffield R1 | A5 500m | 3 Da Safety Net 138p 40% > 5 Assarula Bunty 92p 16% > 2 Trickysteddybear 89p 15% | 5 Assarula Bunty 9/4J > 3 Da Safety Net 9/4J > 6 Windgap Frost 13/2 | ❌ | ✅ |
| 11:09 Nottingham R1 | A3 500m | 6 Loxleys Wildcat 118p 32% > 5 Proper Sandy 117p 31% > 4 Newinn Rosie 93p 19% | 2 Maybe 4/1 > 4 Newinn Rosie 7/1 > 6 Loxleys Wildcat 6/1 | ❌ | ❌ |
| 11:13 Waterford R1 | A7 480m | 4 Whiteys Belle 100p 23% > 3 Risk It Duke 95p 20% > 2 Slaneyside Ethan 89p 18% | 1 Harneys Marie 100/30 > 3 Risk It Duke 4/1 > 5 Airmount Cash 9/4F | ❌ | ❌ |
| 11:14 Kinsley R1 | D5 268m | 6 Costly Chips 134p 45% > 1 Daniel Maxi 90p 19% > 2 Melrose Jack 78p 14% | 3 Move Over Manly 2/1 > 2 Melrose Jack 8/1 > 5 Hazelgrove Dory 7/4F | ❌ | ❌ |
| 11:25 Nottingham R2 | A7 500m | 4 Wolf Flare 118p 52% > 2 Nidderdale Aonb 88p 29% > 3 Harwell Blondie 67p 19% | 1 Ark Angel 5/2 > 4 Wolf Flare 9/4F > 2 Nidderdale Aonb 4/1 | ❌ | ❌ |
| 11:29 Waterford R2 | A4 480m | 5 Tobergal Daisy 119p 29% > 3 Drone Assist 105p 21% > 2 Blue Bucko 101p 20% | 2 Blue Bucko 3/1 > 5 Tobergal Daisy 4/1 > 3 Drone Assist 4/1 | ❌ | ✅ |
| 11:30 Kinsley R2 | A4 462m | 2 Slanestown Cindy 118p 34% > 1 Crossfield Reba 100p 24% > 5 Swift Chico 86p 18% | 2 Slanestown Cindy 5/2 > 1 Crossfield Reba 9/4F > 5 Swift Chico 5/2 | ✅ | ✅ |
| 11:36 Sheffield R3 | D2 280m | 4 Tee Emgee Foxy 130p 44% > 5 Apollo Youngblud 97p 23% > 2 Drumdoit Pixie 81p 17% | 2 Drumdoit Pixie 7/4J > 4 Tee Emgee Foxy 7/4J > 1 Russanda Fire 10/3 | ❌ | ✅ |
| 11:41 Nottingham R3 | A3 500m | 3 Point Break 116p 33% > 5 Kinielty Bex 92p 21% > 4 Salacres Showoff 86p 18% | 4 Salacres Showoff 5/2C > 1 Puckane Emma 5/2C > 5 Kinielty Bex 5/2C | ❌ | ✅ |
| 11:45 Waterford R3 | A6 480m | 3 Almighty Orla 106p 25% > 5 Whitewood Echo 87p 18% > 2 Fly Boyo 86p 17% | 2 Fly Boyo 5/2 > 4 Slanestown Davy 11/4 > 3 Almighty Orla 9/4F | ❌ | ✅ |
| 11:46 Kinsley R3 | D2 268m | 5 Nurney Sniper 152p 89% > 3 Norristown Hydro 49p 11% > 2 Monroe Marley 0p 0% | 3 Norristown Hydro 6/4F > 6 Kilgraney Jan 13/8 > 4 Holborn Betty 11/2 | ❌ | ✅ |
| 11:52 Sheffield R4 | D1 280m | 1 Panda Power 142p 45% > 5 Coonough Poppy 101p 20% > 3 Krak On Katie 83p 14% | 1 Panda Power 8/11F > 6 Drumdoit Onana 7/1 > 4 Swift Mel 5/2 | ✅ | ✅ |
| 11:58 Nottingham R4 | A3 500m | 5 Wolf Midnight 105p 26% > 3 Monbeg Bella 102p 24% > 4 Skyfall Orna 94p 21% | 2 Jager Bren 15/2 > 6 Broc Two Boyos 9/2 > 5 Wolf Midnight 17/2 | ❌ | ❌ |
| 12:04 Waterford R4 | A5 480m | 6 Fromparistomilan 119p 29% > 5 Beautys Blue 101p 20% > 2 Almighty Tara 100p 19% | 3 Tycoon Trio 3/1 > 1 Giddyup Belle 5/2F > 6 Fromparistomilan 11/4 | ❌ | ❌ |
| 12:09 Sheffield R5 | D3 280m | 1 Dashgrove Hilda 128p 38% > 6 Mid Tipp Sarah 92p 19% > 4 Feora Sara 90p 18% | 6 Mid Tipp Sarah 9/2 > 3 Droopys Nell 2/1 > 4 Feora Sara 16/1 | ❌ | ✅ |
| 12:20 Kinsley R5 | D2 268m | 6 Me Birthday 118p 28% > 3 Setthealarm 108p 23% > 2 Hidden John 100p 19% | 3 Setthealarm 6/5F > 6 Me Birthday 3/1 > 2 Hidden John 9/2 | ❌ | ✅ |
| 12:21 Waterford R5 | A4 480m | 1 Hamish 121p 32% > 2 Jumbos Epic 87p 16% > 6 Slaneyside Flo 86p 16% | 1 Hamish 5/2 > 5 Ballygur Diva 4/1 > 6 Slaneyside Flo 9/4F | ✅ | ✅ |
| 12:26 Sheffield R6 | A4 500m | 5 Blake Delight 131p 39% > 6 Golden Lion 111p 26% > 3 Anglesey Shadow 88p 16% | 5 Blake Delight 13/8F > 1 Sigh Of Relief 7/4 > 2 Grandad Bingo 18/1 | ✅ | ✅ |
| 12:31 Nottingham R6 | A6 500m | 1 Swift Olivia 148p 61% > 3 Furcombe Hall 82p 16% > 2 Emers Bluejay 74p 14% | 5 Hot Spot Lucy 11/8J > 3 Furcombe Hall 15/2 > 4 Alien Emma 7/1 | ❌ | ❌ |
| 12:37 Kinsley R6 | A6 462m | 1 Caulry Ella 95p 25% > 5 Da Maureens Star 94p 24% > 3 Tomahurra Winter 88p 21% | 1 Caulry Ella 2/1 > 5 Da Maureens Star 11/8F > 6 Grumpy Edith 9/2 | ✅ | ✅ |
| 12:38 Waterford R6 | A7 480m | 4 Risk Management 110p 28% > 3 Giddyup Bee 110p 27% > 5 Tobergal Bella 72p 13% | 1 Bisto Misty 13/2 > 3 Giddyup Bee 9/4F > 4 Risk Management 3/1 | ❌ | ❌ |
| 12:42 Sheffield R7 | A6 500m | 4 Harton Apple 125p 37% > 3 Killeacle Cher 110p 28% > 6 Canavour Con 84p 16% | 4 Harton Apple EvsF > 1 Honour Tracy 11/4 > 3 Killeacle Cher 11/4 | ✅ | ✅ |
| 12:48 Nottingham R7 | D4 305m | 2 Eagles Dare 132p 40% > 1 Sudoky Zoom 112p 27% > 3 Artic Blue 84p 15% | 1 Sudoky Zoom 10/3 > 2 Eagles Dare 5/2 > 4 Keefill Amelia 11/4 | ❌ | ✅ |
| 12:53 Kinsley R7 | A7 462m | 4 Norden Girl 121p 35% > 6 Grumpy Baby Dave 110p 28% > 1 Grumpy Dizzy 98p 22% | 2 Deelish Honey 13/8 > 1 Grumpy Dizzy 6/1 > 4 Norden Girl 7/2 | ❌ | ❌ |
| 12:54 Waterford R7 | A5 480m | 3 Crack On Sadie 106p 24% > 4 Corock Shadow 94p 19% > 5 Nyro Bolt 88p 17% | 3 Crack On Sadie 100/30 > 1 Ballygur Teddy 9/2 > 5 Nyro Bolt 15/8F | ✅ | ✅ |
| 12:59 Sheffield R8 | A4 500m | 3 Drumdoit Juniper 127p 32% > 5 Jaykay Seven 110p 23% > 1 Keplar Banshee 97p 17% | 1 Keplar Banshee 5/2 > 4 Assarula Judy 4/1 > 5 Jaykay Seven 5/1 | ❌ | ✅ |
| 13:06 Nottingham R8 | A4 500m | 5 Micks Missile 128p 35% > 4 Cloneen Honey 104p 22% > 2 Sky Blue Jeff 85p 15% | 5 Micks Missile 5/6F > 4 Cloneen Honey 11/4 > 2 Sky Blue Jeff 6/1 | ✅ | ✅ |
| 13:11 Kinsley R8 | D3 268m | 5 Deelish Lucy 114p 24% > 1 Queen Nina 113p 24% > 2 Fire Wind 113p 24% | 3 Golan Zara 7/2 > 2 Fire Wind 7/4F > 6 Swift Ecology 9/1 | ❌ | ❌ |
| 13:12 Waterford R8 | A3 480m | 1 Chapelstbruno 114p 25% > 2 Eyup Bumble 111p 24% > 3 Slaneyside Lane 107p 22% | 3 Slaneyside Lane 100/30 > 4 Slaneyside Ace 4/1 > 2 Eyup Bumble 5/2 | ❌ | ✅ |
| 13:16 Sheffield R9 | A3 500m | 3 Emers Lola 107p 39% > 4 Rowington Reign 84p 25% > 2 Dashgrove Rogue 83p 24% | 4 Rowington Reign 12/1 > 1 Honour Flyer 11/2 > 2 Dashgrove Rogue 11/2 | ❌ | ✅ |
| 13:26 Kinsley R9 | A3 462m | 1 Aurora Queen 108p 28% > 4 Southwind Twirl 102p 25% > 3 Ardsallagh Lady 87p 18% | 4 Southwind Twirl 10/3 > 1 Aurora Queen 11/8F > 3 Ardsallagh Lady 3/1 | ❌ | ✅ |
| 13:29 Waterford R9 | A4 480m | 1 Almighty Laura 117p 28% > 2 Classy Wild 107p 23% > 4 Slaneyside Fame 82p 14% | 1 Almighty Laura 2/1F > 2 Classy Wild 9/4 > 4 Slaneyside Fame 7/2 | ✅ | ✅ |
| 13:31 Sheffield R10 | A7 500m | 4 Whizz Kaz 113p 27% > 6 Supa Mizzy 113p 27% > 5 Stouke Lulu 107p 24% | 6 Supa Mizzy 10/3 > 1 Honour Newquay 2/1F > 4 Whizz Kaz 11/4 | ❌ | ✅ |
| 13:41 Kinsley R10 | D4 268m | 2 Eimhears Girl 124p 40% > 5 Shanahee Brian 98p 24% > 3 Legendary Queen 78p 16% | 5 Shanahee Brian 6/4F > 6 Russanda Carlos 25/1 > 2 Eimhears Girl 15/8 | ❌ | ✅ |
| 13:46 Sheffield R11 | A8 500m | 3 Lexis Dunganon 129p 49% > 1 Whisky Empress 94p 24% > 5 Slippy Daniel 76p 17% | 2 Critical Anja 6/4 > 5 Slippy Daniel 10/3 > 3 Lexis Dunganon 14/1 | ❌ | ❌ |
| 13:47 Waterford R10 | A7 480m | 3 Colorspin 100p 23% > 6 Mrs Hoffa 96p 21% > 5 Bisto Bucks 87p 18% | 4 Fly Jet 3/1 > 1 Clogga Blackbird 5/2 > 5 Bisto Bucks 3/1 | ❌ | ❌ |
| 13:49 Valley R1 | D3 260m | 5 Rollerball 120p 27% > 3 No Dont Panic 112p 23% > 4 Coding 102p 19% | 3 No Dont Panic 10/3 > 4 Coding 9/4 > 1 Crokers Venus 5/1 | ❌ | ✅ |
| 13:58 Kinsley R11 | A5 462m | 3 Hazelgrove Pixie 111p 31% > 1 Disco Kate 100p 25% > 2 Pretty Rosie 92p 21% | 6 Inky Glow 17/2 > 3 Hazelgrove Pixie 10/3 > 2 Pretty Rosie 6/4F | ❌ | ❌ |
| 14:03 Waterford R11 | A4 480m | 1 Chiltern Boom 131p 34% > 6 Crack On Ziggy 117p 26% > 2 Pearse Thecooper 93p 16% | 6 Crack On Ziggy 15/8 > 3 Nametab Osiris 15/2 > 2 Pearse Thecooper 11/4 | ❌ | ✅ |
| 14:04 Sheffield R12 | D5 280m | 3 Mymoneyson 116p 32% > 1 Sudoky Ourora 112p 29% > 4 Tribal Code 92p 20% | 3 Mymoneyson 4/1 > 1 Sudoky Ourora 2/1 > 4 Tribal Code 13/8F | ✅ | ✅ |
| 14:08 Valley R2 | D5 260m | 3 Roseberry Beanri 116p 40% > 2 Home Colleen 98p 27% > 1 Afan Louie 84p 21% | 3 Roseberry Beanri 5/4 > 1 Afan Louie 10/3 > 2 Home Colleen 11/10F | ✅ | ✅ |
| 14:09 Nottingham R12 | A5 500m | 3 Swift Lama 137p 52% > 6 Hitthebottleneil 102p 26% > 5 Greybie 63p 12% | 4 Lightfoot Vogue 5/4F > 1 New Cross Nights 13/2 > 3 Swift Lama 2/1 | ❌ | ❌ |
| 14:14 Kinsley R12 | A5 462m | 6 Killieford Kayla 118p 33% > 3 Deecee Kara 112p 30% > 4 Crossfield Nora 83p 16% | 3 Deecee Kara 7/4F > 6 Killieford Kayla 9/4 > 5 Ger Danny 11/2 | ❌ | ✅ |
| 14:23 Central Park R1 | D2 277m | 1 Aphantasia 113p 26% > 2 Canal River 102p 21% > 5 Glosha Sally 93p 17% | 2 Canal River 5/2 > 1 Aphantasia 9/4F > 3 Pearces Rose 11/2 | ❌ | ✅ |
| 14:26 Valley R3 | OR 460m | 1 Ashway Diva 100p 47% > 5 Nitro Nova 84p 34% > 3 Dornoch 56p 19% | 2 Untold Naira 11/10F > 3 Dornoch 2/1 > 1 Ashway Diva 7/2 | ❌ | ❌ |
| 14:29 Dunstall Park R1 | D4 270m | 5 Jimmys Gadgets 137p 53% > 2 Amiganwhitenose 103p 27% > 6 Saka Cracker 56p 11% | 5 Jimmys Gadgets 7/4F > 2 Amiganwhitenose 5/2 > 6 Saka Cracker 7/2 | ✅ | ✅ |
| 14:36 Towcester R1 | A6 500m | 2 Slippy Debra 106p 29% > 1 Parties Choice 96p 24% > 4 Miss Akindamagic 88p 20% | 4 Miss Akindamagic 11/10F > 2 Slippy Debra 9/2 > 6 Deerland Flyer 9/2 | ❌ | ✅ |
| 14:41 Central Park R2 | A3 491m | 3 Cronody Ulysses 119p 34% > 4 Shadow Warrior 96p 22% > 2 Hollyoak Taylor 84p 17% | 3 Cronody Ulysses 4/5F > 2 Hollyoak Taylor 13/8 > 6 Windsor Beauty 17/2 | ✅ | ✅ |
| 14:44 Valley R4 | A3 460m | 5 Hawkfield Irish 148p 46% > 4 Taylors Magic 94p 15% > 3 Ashway Dolly 88p 14% | 1 Ohtherejet 5/6F > 5 Hawkfield Irish 11/8 > 6 Devista 8/1 | ❌ | ❌ |
| 14:48 Dunstall Park R2 | A2 480m | 1 Mr Fraser 125p 37% > 6 Pennys Edge 94p 20% > 2 Hi Ash 86p 17% | 1 Mr Fraser 9/4J > 6 Pennys Edge 11/2 > 2 Hi Ash 10/3 | ✅ | ✅ |
| 14:54 Towcester R2 | B3 460m | 5 Tall Trees 120p 30% > 4 Adamant Roxy 101p 20% > 3 Halli Young 90p 16% | 5 Tall Trees 2/1 > 2 Claim The Stars 5/1 > 6 Dreamin Santi 11/2 | ✅ | ✅ |
| 15:01 Central Park R3 | D1 277m | 6 Intrinsic 132p 32% > 4 Coillbhui Nora 117p 24% > 3 King Wilson 92p 15% | 4 Coillbhui Nora 7/2 > 1 Honey Cash 16/1 > 5 Baggios Diva 9/1 | ❌ | ✅ |
| 15:03 Valley R5 | D4 260m | 4 Cill Dubh Minnie 119p 29% > 6 Affleck Nashwan 113p 25% > 1 Crokers Lisa 83p 14% | 3 Fagans Bam Bam 4/1 > 1 Crokers Lisa 11/10F > 2 Kippagh Epic 10/3 | ❌ | ❌ |
| 15:07 Dunstall Park R3 | A8 480m | 1 Moulton Maxine 111p 27% > 2 Kanturk Rural 102p 23% > 4 Bear To Dream 98p 21% | 2 Kanturk Rural 7/4F > 3 Swift Emery 3/1 > 4 Bear To Dream 5/2 | ❌ | ✅ |
| 15:13 Towcester R3 | D3 270m | 6 Coolavanny Steve 113p 34% > 1 Mustang Beyonce 97p 25% > 5 Hoxton Star 88p 21% | 6 Coolavanny Steve 3/1 > 5 Hoxton Star 6/5F > 3 Hesdaguvnor 15/8 | ✅ | ✅ |
| 15:19 Central Park R4 | A1 491m | 6 Simon John 123p 29% > 5 Mohican Lucy 106p 21% > 4 Outdoor Annie 95p 17% | 2 Swift Yesterday 9/4 > 6 Simon John 2/1F > 4 Outdoor Annie 4/1 | ❌ | ❌ |
| 15:22 Valley R6 | OR 460m | 5 Face The Storm 147p 58% > 3 Lady Divine 107p 26% > 4 Hawkfield Blitz 68p 12% | 5 Face The Storm 1/5F > 4 Hawkfield Blitz 25/1 | ✅ | ✅ |
| 15:26 Dunstall Park R4 | A7 480m | 5 Knock Voodoo 109p 28% > 1 Taffy Wrexham 99p 23% > 3 Crokers Music 81p 16% | 4 Swift Olympia 10/3 > 5 Knock Voodoo 5/2F > 1 Taffy Wrexham 4/1 | ❌ | ❌ |
| 15:32 Towcester R4 | B2 460m | 6 Jazzy Vibe 116p 27% > 2 Hisroyalhighness 102p 21% > 5 Ballymac Debdeb 96p 18% | 5 Ballymac Debdeb 4/1 > 4 Conroy 6/4F > 2 Hisroyalhighness 5/1 | ❌ | ✅ |
| 15:38 Central Park R5 | D3 277m | 2 Hollyoak Maggie 114p 24% > 6 Mellieha Maria 111p 23% > 5 Airlie Nambucca 103p 20% | 1 Hollyoak Mable 5/1 > 3 Knockane Janey 11/2 > 2 Hollyoak Maggie 7/4J | ❌ | ❌ |
| 15:41 Valley R7 | D4 260m | 4 Roanna Smiley 124p 33% > 5 Cill Dubh Cohal 100p 20% > 2 Home Grainne 88p 16% | 3 Tagalong Jess 11/2 > 4 Roanna Smiley EvsF > 1 Ballyroyal Rocky 7/2 | ❌ | ❌ |
| 15:44 Dunstall Park R5 | D4 270m | 6 Swift Elm 130p 39% > 4 Chinese Way 110p 26% > 3 Barntick Blackie 83p 15% | 1 Tantalising Jess 7/1 > 3 Barntick Blackie 5/4F > 6 Swift Elm 7/2 | ❌ | ❌ |
| 15:51 Towcester R5 | D4 270m | 4 Sonic Angel 104p 27% > 6 Cragbrien Hero 100p 25% > 3 Wannaruledaworld 91p 21% | 6 Cragbrien Hero 7/4 > 1 Adamant Dawn 4/1 > 4 Sonic Angel 11/10F | ❌ | ✅ |
| 15:57 Central Park R6 | A1 491m | 3 Good Rainbow 129p 35% > 5 Ballymac Pyramid 122p 31% > 6 Devonshire Ace 86p 15% | 5 Ballymac Pyramid 4/7F > 2 Sportsmans Jet 6/1 > 6 Devonshire Ace 7/1 | ❌ | ✅ |
| 15:59 Valley R8 | OR 645m | 4 Baggios Wildcat 114p 43% > 3 Grovenor Anna 95p 29% > 5 Ashway June 71p 18% | 5 Ashway June 8/15F > 3 Grovenor Anna 7/1 > 1 Baggios Raha 14/1 | ❌ | ✅ |
| 16:03 Dunstall Park R6 | A4 480m | 6 Roanna Carty 100p 21% > 4 Zip Away 96p 20% > 2 Rockstar Johnny 94p 19% | 6 Roanna Carty 5/2J > 4 Zip Away 4/1 > 3 Scarborough Lucy 11/2 | ✅ | ✅ |
| 16:09 Towcester R6 | B5 460m | 1 Rowington Rascal 120p 31% > 2 Blue Robin 106p 23% > 4 Joe Little 80p 14% | 1 Rowington Rascal 11/4 > 4 Joe Little 9/4 > 5 Denvers Boy 11/8F | ✅ | ✅ |
| 16:16 Central Park R7 | A5 491m | 2 Bregogue Rachel 117p 29% > 6 Coonough View 103p 22% > 5 Lemon Maxine 97p 19% | 3 Toads Flight EvsF > 5 Lemon Maxine 17/2 > 2 Bregogue Rachel 10/3 | ❌ | ❌ |
| 16:18 Valley R9 | A6 460m | 5 Hawkfield Beebee 140p 47% > 2 Pandy Daffy 104p 23% > 3 Texas Dolly 83p 15% | 5 Hawkfield Beebee 11/10F > 6 Faradays Larry 11/8 > 2 Pandy Daffy 7/1 | ✅ | ✅ |
| 16:22 Dunstall Park R7 | D3 270m | 2 Porthall Foyle 124p 33% > 6 Barnagrane Ed 93p 17% > 3 Swift Ida 81p 14% | 2 Porthall Foyle 9/4 > 3 Swift Ida 7/4F > 4 Tinnaban Taylor 15/8 | ✅ | ✅ |
| 16:28 Towcester R7 | A8 500m | 4 Barnagrane Kid 132p 50% > 3 Railwayclubbingo 108p 31% > 2 Aurelia Geegee 57p 11% | 4 Barnagrane Kid 8/13F > 6 Beaming Duke 3/1 > 3 Railwayclubbingo 10/3 | ✅ | ✅ |
| 16:34 Central Park R8 | A2 491m | 4 Insane Gee Two 119p 30% > 2 Foxwood Zach 115p 28% > 3 Autumn Fleadh 93p 18% | 4 Insane Gee Two 4/1 > 2 Foxwood Zach 5/2 > 1 Front Shani 9/4F | ✅ | ✅ |
| 16:37 Valley R10 | A6 460m | 6 Swift Kadesha 133p 43% > 5 Roanna Jack 106p 25% > 2 Spice Bag 81p 15% | 6 Swift Kadesha 4/9F > 2 Spice Bag 2/1 > 5 Roanna Jack 9/2 | ✅ | ✅ |
| 16:41 Dunstall Park R8 | D3 270m | 1 Maddies Lass 113p 26% > 6 Fairest View 96p 18% > 5 Lynnia Cymru 92p 17% | 5 Lynnia Cymru 2/1F > 6 Fairest View 7/2 > 1 Maddies Lass 5/2 | ❌ | ✅ |
| 16:47 Towcester R8 | B4 460m | 5 Bambis Miss 121p 32% > 3 Ballymac Ventry 101p 21% > 6 Jazzy Blues 77p 13% | 3 Ballymac Ventry 11/8F > 5 Bambis Miss 15/2 > 4 Marshall Sam 6/4 | ❌ | ✅ |
| 16:53 Central Park R9 | A4 491m | 6 Usain John 110p 34% > 1 Harlequin Flick 102p 29% > 5 Catunda Luca 90p 23% | 1 Harlequin Flick 5/2 > 6 Usain John 11/10F > 4 Barnfield Belle 9/2 | ❌ | ✅ |
| 16:56 Valley R11 | D3 260m | 1 Bale Out Lucy 117p 31% > 5 Hawkfield Tweeny 108p 26% > 2 Ballymac Kuro 103p 24% | 5 Hawkfield Tweeny 2/5F > 2 Ballymac Kuro 2/1 > 4 Coillbhui Catchy 25/1 | ❌ | ✅ |
| 16:59 Dunstall Park R9 | A6 480m | 3 Rockmount Raven 112p 32% > 1 Limekiln Pam 97p 23% > 2 Athenas Spirit 90p 20% | 3 Rockmount Raven 7/2 > 4 Cross Keys Bess 11/2 > 5 Quivers Gemini 5/2 | ✅ | ✅ |
| 17:06 Towcester R9 | D5 270m | 2 Wessex Lance 115p 31% > 3 Scooby Van Gogh 109p 28% > 5 Choices Jean 92p 20% | 2 Wessex Lance 10/3 > 3 Scooby Van Gogh 2/1F > 1 Lady Wiva Jewel 9/1 | ✅ | ✅ |
| 17:12 Central Park R10 | D1 277m | 1 Harlequin Upbeat 127p 31% > 5 Pearces Magic 109p 22% > 4 Genuine Sambuca 95p 16% | 3 Super Trick 9/4 > 4 Genuine Sambuca 7/4F > 2 Savana Pluto 13/2 | ❌ | ❌ |
| 17:14 Valley R12 | A5 460m | 2 Glory Goodtime 107p 25% > 6 Crokers Grayson 101p 22% > 5 Crokers Cian 100p 22% | 1 Baggios Dilemma 11/8J > 2 Glory Goodtime 15/8 > 3 Shes Dramatic 16/1 | ❌ | ❌ |
| 17:18 Dunstall Park R10 | A3 480m | 1 Pharis Pearl 116p 38% > 6 Eyrehill Samson 108p 32% > 3 Ivy Hill Archie 73p 16% | 4 Swift Faelhem EvsF > 6 Eyrehill Samson 3/1 > 1 Pharis Pearl 11/2 | ❌ | ❌ |
| 17:24 Towcester R10 | S3 712m | 5 Moredramakirstie 122p 40% > 4 Ballyea Hope 113p 34% > 6 So Its Flash 82p 18% | 6 So Its Flash 4/1 > 5 Moredramakirstie 2/1 > 3 Brownsdon Max 10/3 | ❌ | ✅ |
| 17:29 Valley R13 | D6 260m | 3 Hawkfield Nina 111p 32% > 5 Hawkfield Zippy 104p 28% > 2 Sheadogue Babs 71p 14% | 4 Flomur Smokie 8/1 > 5 Hawkfield Zippy 5/6F > 1 Captainannie 9/2 | ❌ | ❌ |
| 17:31 Central Park R11 | A2 491m | 6 Wantthatone 127p 32% > 1 Devonshire Lad 109p 22% > 3 Dapper Beth 88p 15% | 1 Devonshire Lad 10/11F > 3 Dapper Beth 9/2 > 2 Whosdogisthat 11/2 | ❌ | ✅ |
| 17:37 Dunstall Park R11 | D2 270m | 3 Lov De Nitelife 121p 29% > 5 Roseville Daisy 114p 25% > 4 Timahoe Rocky 90p 16% | 4 Timahoe Rocky 2/1J > 5 Roseville Daisy 13/2 > 3 Lov De Nitelife 9/2 | ❌ | ✅ |
| 17:43 Towcester R11 | D3 270m | 3 Greencroft Blaze 115p 28% > 2 Choices Range 99p 20% > 1 Cootehill 94p 18% | 1 Cootehill 6/4F > 3 Greencroft Blaze 4/1 > 2 Choices Range 4/1 | ❌ | ✅ |
| 17:49 Central Park R12 | A3 491m | 5 Savana Mai 129p 34% > 2 Hollyoakachilles 108p 22% > 1 Barnfield Lola 85p 14% | 6 Roaming Pilot 4/1 > 3 Sennas Spirit 11/4 > 4 Blossomfort Coco 6/1 | ❌ | ❌ |
| 17:56 Dunstall Park R12 | A5 480m | 2 Mercia Anglo 125p 34% > 1 Catunda Louis 99p 20% > 4 Lynnia Rose 92p 18% | 6 Be More Ruthless 5/4J > 2 Mercia Anglo 11/2 > 1 Catunda Louis 5/4J | ❌ | ❌ |
| 18:02 Towcester R12 | A3 500m | 3 Adamant Finn 142p 53% > 4 Ballymac Seomra 107p 26% > 5 Clona Bingo 62p 11% | 3 Adamant Finn EvsF > 1 Kingdom Sparkle 14/1 > 4 Ballymac Seomra 10/3 | ✅ | ✅ |
| 18:08 Hove R1 | A2 500m | 6 Stan And Deliver 130p 46% > 4 Swap Around 98p 24% > 1 Shes One Eighty 82p 18% | 2 Burrows Nova 9/4 > 1 Shes One Eighty 10/3 > 3 Bruce The Boss 12/1 | ❌ | ❌ |
| 18:14 Monmore R1 | A4 480m | 2 Joes Luck 114p 26% > 3 Rinn Soileir 107p 23% > 5 Macs Furtrappen 102p 20% | 5 Macs Furtrappen 11/8F > 3 Rinn Soileir 8/1 > 1 Without Wings 7/1 | ❌ | ✅ |
| 18:26 Hove R2 | A2 500m | 6 Clona Kody 120p 32% > 2 Letter Eileen 97p 20% > 3 Glideaway Joey 89p 17% | 6 Clona Kody 2/1J > 4 Easy Tizzy 2/1J > 3 Glideaway Joey 3/1 | ✅ | ✅ |
| 18:31 Monmore R2 | A3 480m | 6 Longacres Ariel 125p 35% > 2 Zenith Dazzler 104p 23% > 5 Newinn Rex 104p 23% | 5 Newinn Rex 4/6F > 6 Longacres Ariel 11/2 > 1 Emers Julie 7/2 | ❌ | ✅ |
| 18:37 Newcastle R1 | A4 480m | 4 Fabulous Shona 126p 32% > 2 So Its Lillie 118p 27% > 3 Bramble Angel 97p 17% | 3 Bramble Angel 5/4F > 1 Bramble Revel 10/1 > 4 Fabulous Shona 3/1 | ❌ | ✅ |
| 18:42 Hove R3 | A3 500m | 3 Droopys Prospect 99p 33% > 4 Taylorstown Jet 84p 24% > 6 Rickys Gunner 83p 24% | 3 Droopys Prospect 9/4 > 6 Rickys Gunner 11/8F > 4 Taylorstown Jet 7/2 | ✅ | ✅ |
| 18:48 Monmore R3 | A8 480m | 2 Aero Stays 96p 22% > 1 Beaming Cocoa 95p 21% > 4 Swift Flo 90p 19% | 2 Aero Stays 11/4 > 5 Bloos Bro Bugsy 16/1 > 4 Swift Flo 5/6F | ✅ | ✅ |
| 18:53 Newcastle R2 | OR2 480m | 6 Betgoodwin Tom 104p 23% > 4 Shelookslikefun 96p 19% > 3 Greenwell Kelly 85p 15% | 5 Greenwell Gomez 9/4 > 4 Shelookslikefun 2/1F > 1 Lunar Dash 7/1 | ❌ | ❌ |
| 18:56 Enniscorthy R1 | A1 480m | 3 Misterin Sam 133p 36% > 4 Saunders Blue 106p 21% > 2 Any Means 82p 13% | 4 Saunders Blue 2/1J > 2 Any Means 5/2 > 3 Misterin Sam 2/1J | ❌ | ✅ |
| 18:59 Hove R4 | D3 285m | 1 Burrow Lightyear 113p 29% > 2 Attractionone 100p 23% > 4 The Hill 92p 20% | 1 Burrow Lightyear 11/10F > 6 Portobello Quay 7/2 > 2 Attractionone 4/1 | ✅ | ✅ |
| 19:06 Monmore R4 | A5 480m | 3 Aero Skidoo 124p 41% > 6 Love The Name 78p 17% > 1 Sparta Kingdom 73p 15% | 2 Romantic Love 7/1 > 1 Sparta Kingdom 11/4 > 3 Aero Skidoo 6/4F | ❌ | ❌ |
| 19:11 Newcastle R3 | OR3 290m | 6 Fruity Minty 18p 42% > 5 Nicothebumblebee 0p 29% > 3 Fridays Jota 0p 29% | 1 Crooks Mackemboy 4/6F > 4 Pressure Tie 5/2 > 3 Fridays Jota 16/1 | ❌ | ❌ |
| 19:14 Enniscorthy R2 | A6 480m | 3 Fairly Sleek 117p 29% > 1 Neds Friend 112p 26% > 5 Poor But Happy 88p 16% | 5 Poor But Happy 7/1 > 1 Neds Friend 13/8F > 3 Fairly Sleek 2/1 | ❌ | ✅ |
| 19:16 Hove R5 | S1 695m | 1 Hopes Candy 0p 0% > 2 Sussex Villan 0p 0% > 3 Swift Jarvis 0p 0% | 2 Sussex Villan 5/6F > 3 Swift Jarvis 11/1 > 1 Hopes Candy 9/2 | ❌ | ✅ |
| 19:22 Monmore R5 | S3 630m | 2 Aero Irruption 152p 70% > 6 Droopys Vanity 96p 23% > 1 Mad To Cashout 40p 7% | 2 Aero Irruption 6/5F > 6 Droopys Vanity 6/4 > 1 Mad To Cashout 2/1 | ✅ | ✅ |
| 19:27 Newcastle R4 | OR2 480m | 6 Blacklisted 122p 32% > 1 Lady Gambet 109p 25% > 2 Longacres Dolly 108p 24% | 6 Blacklisted 2/1 > 2 Longacres Dolly 5/1 > 3 Lenny The Bull 5/1 | ✅ | ✅ |
| 19:31 Enniscorthy R3 | A6 480m | 6 Marions Bingo 103p 25% > 1 Aoife Thecooper 87p 18% > 2 Wheelagowershine 86p 17% | 2 Wheelagowershine 11/4 > 3 Hillbilly Bambi 5/1 > 6 Marions Bingo 5/4F | ❌ | ✅ |
| 19:33 Hove R6 | A5 500m | 3 Epic Holly 108p 29% > 6 Simba Boy 102p 26% > 1 Lose Control 88p 20% | 3 Epic Holly 7/2 > 2 Coolavanny Nancy 11/2 > 1 Lose Control 15/8 | ✅ | ✅ |
| 19:39 Monmore R6 | D2 264m | 3 Gatchells Addon 136p 58% > 6 Oblivion 105p 31% > 1 Whisky Jet 53p 11% | 3 Gatchells Addon 5/1 > 6 Oblivion 7/4 > 4 Bangon Mrs Clock (Res) 20/1 | ✅ | ✅ |
| 19:42 Shelbourne Park R1 | ON2 480m | 1 Sallagh Anna 0p 0% > 2 Ballyboss Lauren 0p 0% > 3 Highview Jess 0p 0% | 2 Ballyboss Lauren EvsF > 1 Sallagh Anna 2/1 > 3 Highview Jess 5/2 | ❌ | ✅ |
| 19:44 Newcastle R5 | OR3 290m | 4 Innfield Bucko 26p 63% > 1 Glavin Maz 0p 37% > 2 Links Jester 0p 0% | 6 Keplar Saxon 6/5F > 4 Innfield Bucko 7/2 > 2 Links Jester 4/1 | ❌ | ❌ |
| 19:49 Hove R7 | A1 500m | 2 Ower Cracker 121p 33% > 6 Ballymac Kinga 97p 20% > 4 Clonkeen Mixer 90p 18% | 1 Zenith Eze 3/1 > 2 Ower Cracker 9/2 > 4 Clonkeen Mixer 9/4J | ❌ | ❌ |
| 19:50 Galway R1 | S7 320m | 4 Elevator Rose 142p 87% > 3 Badgerfort Jody 45p 13% > 1 Be Misty 0p 0% | 4 Elevator Rose 2/1 > 3 Badgerfort Jody 5/2 > 5 Vermeer 4/5F | ✅ | ✅ |
| 19:51 Enniscorthy R4 | A5 480m | 3 Liams Thunder 127p 34% > 1 Related Two 109p 23% > 4 Whitewood Murf 102p 20% | 3 Liams Thunder 3/1 > 4 Whitewood Murf 2/1F > 1 Related Two 4/1 | ✅ | ✅ |
| 19:56 Monmore R7 | A2 480m | 1 Newinn Velvet 136p 40% > 6 Longacres Daddy 123p 30% > 4 Good Maverick 69p 10% | 1 Newinn Velvet EvsF > 4 Good Maverick 16/1 > 6 Longacres Daddy 5/1 | ✅ | ✅ |
| 20:00 Shelbourne Park R2 | A6 480m | 6 Financial Reward 126p 78% > 2 Droopys Bibi 62p 22% > 1 Brazillan Rose 0p 0% | 4 Highview Coco 4/1 > 6 Financial Reward 4/1 > 3 Harlequin King 4/1 | ❌ | ❌ |
| 20:01 Newcastle R6 | OR2 480m | 3 Toddys Time 142p 39% > 4 Thanks Magic 118p 24% > 6 Grouchos Sparkle 82p 12% | 5 Epic Titan 14/1 > 3 Toddys Time 8/13F > 1 Raha Shadow 25/1 | ❌ | ❌ |
| 20:07 Hove R8 | A7 500m | 5 Lupi Lopez 95p 22% > 1 Gigis Parachute 93p 21% > 6 Oioiperfectolads 91p 20% | 2 Aeschylus 6/4F > 3 Ifs And Buts 11/2 > 4 Greenys Prince 4/1 | ❌ | ❌ |
| 20:09 Enniscorthy R5 | A5 480m | 6 Whisper Kiki 122p 32% > 4 Monbeg Park 95p 19% > 3 Lord Nico 91p 17% | 1 Cant Be Silent 9/2 > 2 Malbay Dolly 3/1 > 4 Monbeg Park 9/4 | ❌ | ❌ |
| 20:10 Galway R2 | A7 480m | 6 Phantom Cerberus 114p 45% > 2 Rendezvous Estel 110p 42% > 5 Nephin Kover 50p 13% | 2 Rendezvous Estel 5/4J > 1 Astro Ace 9/4 > 3 Brickhill Isla 5/4J | ❌ | ✅ |
| 20:13 Monmore R8 | A9 480m | 1 Swift Cami 130p 46% > 5 Speedy Dog 92p 21% > 3 Newinn Pauline 73p 15% | 1 Swift Cami 10/11F > 6 Bits And Bobs 5/1 > 5 Speedy Dog 11/4 | ✅ | ✅ |
| 20:18 Shelbourne Park R3 | A5 480m | 2 Boston Music 100p 52% > 4 Beebolt Lux 96p 48% > 1 Comeon Me Lad 0p 0% | 1 Comeon Me Lad EvsF > 2 Boston Music 4/1 > 3 Aussie Again 4/1 | ❌ | ✅ |
| 20:19 Newcastle R7 | OR3 290m | 3 My Pedal Pusher 72p 58% > 6 Little Pretender 27p 23% > 4 Velvet George 16p 19% | 4 Velvet George 4/1 > 3 My Pedal Pusher 7/4F > 1 Sergeant Murphy 15/2 | ❌ | ✅ |
| 20:24 Hove R9 | A8 500m | 2 Violet Freya 110p 34% > 3 Ferryforth Bonny 87p 22% > 4 Burrows Bluebell 70p 16% | 5 Vic Rattlehead 3/1 > 1 Aston Martini 2/1 > 2 Violet Freya 11/2 | ❌ | ❌ |
| 20:26 Enniscorthy R6 | A4 480m | 5 Cians Bucko 123p 31% > 4 Cushie Dixon 108p 23% > 3 Highview Trive 88p 15% | 5 Cians Bucko 5/1 > 1 Fairly Light 4/1 > 6 Bogger Notorious 4/1 | ✅ | ✅ |
| 20:30 Galway R3 | S6 320m | 2 Sophias Choice 144p 44% > 4 Fortune Seven 87p 14% > 5 Cals Fireball 84p 14% | 4 Fortune Seven 7/2 > 5 Cals Fireball 5/2 > 3 Stylish Denis 5/1 | ❌ | ✅ |
| 20:31 Monmore R9 | A7 480m | 4 Ballyboy News 112p 31% > 2 Marinas Victoria 101p 25% > 6 Yama King 89p 19% | 3 Amka Raven 5/1 > 6 Yama King 7/2 > 2 Marinas Victoria 4/1 | ❌ | ❌ |
| 20:36 Newcastle R8 | OR1 480m | 5 Santas Amigo 155p 46% > 1 Droopys Bookem 109p 18% > 2 Born Scooby 80p 10% | 5 Santas Amigo 4/5F > 6 Fabulous Harmony 16/1 > 4 Toddys Vision 6/1 | ✅ | ✅ |
| 20:36 Shelbourne Park R4 | A4 480m | 1 Lolos Lady 129p 39% > 2 Shirley Sue 110p 27% > 3 Ropewalk Bob 83p 15% | 4 Sheer Grit 2/1 > 1 Lolos Lady 8/1 > 2 Shirley Sue 6/1 | ❌ | ❌ |
| 20:41 Hove R10 | D2 285m | 5 Curtin Raiser 125p 35% > 4 Gin For Lisa 108p 25% > 1 Dereks Pamela 98p 20% | 4 Gin For Lisa 3/1 > 1 Dereks Pamela 5/1 > 6 Miss Swift 13/2 | ❌ | ✅ |
| 20:43 Enniscorthy R7 | A4 480m | 6 Toker Bridge 115p 27% > 2 Search For Glory 113p 26% > 3 Monbeg Natalie 97p 19% | 4 Tetra Blossom 10/1 > 2 Search For Glory 6/4F > 6 Toker Bridge (Res) 9/4 | ❌ | ❌ |
| 20:47 Monmore R10 | D1 264m | 5 Wanfourtoeknee 111p 40% > 3 Magical Be Swift 110p 40% > 2 Tony The Gent 74p 19% | 6 Longacres Boycie 13/8 > 5 Wanfourtoeknee 4/1 > 2 Tony The Gent 4/1 | ❌ | ❌ |
| 20:50 Galway R4 | A5 480m | 3 Drombeg Lacey 148p 45% > 4 Brickhill Faye 110p 21% > 2 Hanover Sparrow 88p 14% | 3 Drombeg Lacey 29.58 > 6 Blakemount Solo ¾ 29.63 > 4 Brickhill Faye shd 29.64 | ✅ | ✅ |
| 20:54 Newcastle R9 | OR1 480m | 3 Naochra 135p 42% > 2 Betgoodwin Eddy 97p 20% > 4 Firstpastthepost 89p 17% | 1 Montana Secret 15/8 > 2 Betgoodwin Eddy 4/1 > 4 Firstpastthepost 6/4F | ❌ | ❌ |
| 20:54 Shelbourne Park R5 | ON2 480m | 5 Gealltanas Bill 139p 38% > 3 Vixen Encounter 107p 20% > 6 Badminton Grieg 100p 17% | 6 Badminton Grieg 5/4F > 5 Gealltanas Bill 6/4 > 1 Yaya Wan More 4/1 | ❌ | ✅ |
| 20:59 Hove R11 | A1 500m | 5 Boom Boom Bullet 111p 29% > 1 Sussex Cyclone 103p 25% > 3 Incorrigible 89p 19% | 1 Sussex Cyclone 10/11F > 2 Open Your Mind 7/2 > 3 Incorrigible 7/2 | ❌ | ✅ |
| 21:01 Enniscorthy R8 | A3 480m | 1 Toker Pablo 120p 28% > 2 Ravens Lady 111p 24% > 4 Tomahurra Scar 97p 18% | 1 Toker Pablo 6/4F > 5 Bells Princess 4/1 > 4 Tomahurra Scar 11/4 | ✅ | ✅ |
| 21:04 Monmore R11 | S2 630m | 5 Aero Ella 152p 48% > 6 Ballybough Mikey 123p 27% > 3 Longacres Diddy 92p 14% | 1 Dromano Echo 18/1 > 2 Longacres Cash 6/1 > 6 Ballybough Mikey 5/4F | ❌ | ❌ |
| 21:10 Galway R5 | A7 480m | 4 Annadown Chloe 110p 27% > 6 Derryadd Dixie 105p 25% > 1 Nephin Deel 89p 18% | 4 Annadown Chloe 29.71 > 2 Bosra Luke ½ 29.74 > 3 Run For Coors 1½ 29.85 | ✅ | ✅ |
| 21:11 Newcastle R10 | OR1 480m | 2 Grouchos Frank 124p 32% > 3 Slingshot Poppy 105p 22% > 6 Droopys Buck 87p 15% | 3 Slingshot Poppy 2/5F > 2 Grouchos Frank 5/1 > 5 Woltemade 9/2 | ❌ | ✅ |
| 21:12 Shelbourne Park R6 | A2 480m | 3 Highview Louise 136p 60% > 2 Aussie Tornado 98p 28% > 4 A New Leaf 54p 12% | 4 A New Leaf 4/1 > 5 A Little Feisty 5/1 > 3 Highview Louise 4/1 | ❌ | ✅ |
| 21:14 Enniscorthy R9 | A5 480m | 1 Tomahurra Gelert 118p 72% > 4 Could Be Ace 71p 28% > 2 Mafia Magic 0p 0% | 1 Tomahurra Gelert 29.04 > 3 Ballinabola Lyla 2 29.18 > 4 Could Be Ace 2½ 29.35 | ✅ | ✅ |
| 21:16 Hove R12 | A4 500m | 3 Rory The Arb 130p 40% > 4 Bonoandutoo 94p 20% > 1 Flojo 87p 17% | 1 Flojo 5/2 > 3 Rory The Arb 5/4F > 6 Rapido Willow 11/2 | ❌ | ✅ |
| 21:23 Monmore R12 | A6 480m | 4 Dunstein 101p 32% > 3 Soapbox Hope 96p 29% > 2 Crossfield Jess 76p 19% | 2 Crossfield Jess 11/4 > 3 Soapbox Hope 7/4 > 4 Dunstein 11/10F | ❌ | ✅ |
| 21:25 Enniscorthy R10 | A6 480m | 3 Lord Coby 126p 81% > 6 Glassyroe Storm 52p 19% > 1 Gimont Belle 0p 0% | 1 Gimont Belle 3/1 > 6 Glassyroe Storm 6/4F > 4 Inthegrove 3/1 | ❌ | ✅ |
| 21:28 Newcastle R11 | A2 480m | 1 Howay Big Dan 128p 36% > 6 Greenwell Hagler 108p 24% > 2 Crooks Sambuca 108p 24% | 6 Greenwell Hagler 5/4F > 1 Howay Big Dan 15/8 > 2 Crooks Sambuca 6/1 | ❌ | ✅ |
| 21:30 Galway R6 | S4 320m | 6 Crinkill Ranger 125p 35% > 5 Burkos Breeze 107p 25% > 2 Cooleys Reel 97p 20% | 2 Cooleys Reel 6/4J > 6 Crinkill Ranger 2/1 > 3 Island Monroe 5/2 | ❌ | ✅ |
| 21:30 Shelbourne Park R7 | A4 480m | 6 Kilmore Tomahawk 140p 40% > 2 Kilmore Guinness 111p 22% > 5 At Large 88p 14% | 5 At Large 3/1 > 6 Kilmore Tomahawk 5/2 > 2 Kilmore Guinness 4/6F | ❌ | ✅ |
| 21:46 Newcastle R12 | A3 480m | 6 Greenwell Bolt 121p 30% > 2 Bluebell Teddy 102p 20% > 5 Cash Mad 86p 15% | 1 Nanna Betty 5/1 > 3 Byebye Tonali 9/2 > 4 Greenwell Graf 15/8F | ❌ | ❌ |
| 21:48 Shelbourne Park R8 | A4 480m | 1 Cue The Blue 139p 42% > 4 Vale Raven 92p 16% > 6 Ropewalk Eclipse 89p 15% | 2 Tommys Gift 4/1 > 1 Cue The Blue 6/4F > 3 Beebolt Sky 5/1 | ❌ | ❌ |
| 21:50 Galway R7 | A6 480m | 3 Seekers Dream 122p 33% > 6 Portumna Frankie 97p 20% > 4 Bridgepark Flash 78p 14% | 3 Seekers Dream 29.55 > 6 Portumna Frankie 3 29.76 > 1 Bayview Spinner 1½ 29.86 | ✅ | ✅ |
| 22:06 Shelbourne Park R9 | A3 480m | 2 Lolos Littler 142p 49% > 4 Aussie Alert 81p 14% > 3 Jacktavern Milo 79p 14% | 3 Jacktavern Milo 4/1 > 2 Lolos Littler 4/1 > 6 Appointment Only 7/2 | ❌ | ✅ |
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
| 11:38 Harlow R5 | A7 415m | 5 Ballintine Ten 102p 28% > 3 Tiermana Sally 100p 26% > 1 Salems Disaronno 88p 21% | 6 Salems Margarita 4/1 > 1 Salems Disaronno EvsF > 3 Tiermana Sally 2/1 | ❌ | ❌ |
| 11:43 Central Park R3 | D2 277m | 1 Hollyhill Shari 114p 26% > 5 Cyclers Storm 104p 21% > 4 Ballinabola Lara 100p 19% | 5 Cyclers Storm 15/2 > 1 Hollyhill Shari 9/4J > 2 Barnfield Bonbon 7/2 | ❌ | ✅ |
| 11:45 Mullingar R3 | A5 480m | 1 Moyvoughly Shine 108p 25% > 4 Phoenix Angel 98p 20% > 5 Umblievable Like 87p 17% | 5 Umblievable Like 7/2 > 4 Phoenix Angel 13/8F > 6 Keanos Magic 7/1 | ❌ | ✅ |
| 11:52 Hove R4 | A1 500m | 2 Jacktavern Mojo 119p 29% > 6 Studley Dudley 112p 25% > 4 Droopys Runaway 106p 23% | 1 Dashing Millie 4/1 > 3 Unlock The Ace 9/2 > 2 Jacktavern Mojo 15/8 | ❌ | ❌ |
| 11:54 Harlow R6 | D3 238m | 3 Sloyans Ace 118p 33% > 6 Minnies Vika 97p 22% > 1 More Firepower 91p 19% | 6 Minnies Vika 5/1 > 2 Rains Bono 9/4 > 1 More Firepower 9/2 | ❌ | ✅ |
| 12:01 Central Park R4 | A1 491m | 5 Jumpstart Sarah 126p 31% > 4 Cold Blow Lane 104p 20% > 1 Devonshire Lady 100p 18% | 5 Jumpstart Sarah 9/2 > 6 Swift What 3/1 > 1 Devonshire Lady 11/4J | ✅ | ✅ |
| 12:04 Mullingar R4 | A4 480m | 6 Lahinch Toby 113p 27% > 4 Lightfoot Vine 96p 19% > 5 Tonight Only 91p 18% | 6 Lahinch Toby 7/4F > 4 Lightfoot Vine 3/1 > 2 Killeshil Oak 7/2 | ✅ | ✅ |
| 12:09 Hove R5 | A7 500m | 4 Mad Mouse 117p 36% > 6 Rifle Bullet 93p 23% > 1 Ballyhimikin Pat 75p 16% | 1 Ballyhimikin Pat 5/2 > 3 Chisem Mike 10/3 > 6 Rifle Bullet 4/1 | ❌ | ✅ |
| 12:12 Harlow R7 | A7 415m | 2 Day Tripper 115p 30% > 6 Ardnasool Hulk 95p 20% > 1 Be The Key 83p 16% | 2 Day Tripper 11/4 > 1 Be The Key 11/2 > 4 Maddox Rose 11/2 | ✅ | ✅ |
| 12:18 Central Park R5 | D5 277m | 3 Snodland Sniper 142p 49% > 1 Renaes Girl 84p 15% > 5 Marinas Bubble 76p 13% | 3 Snodland Sniper 2/9F > 5 Marinas Bubble 16/1 > 6 Closed Route 11/2 | ✅ | ✅ |
| 12:21 Mullingar R5 | A4 480m | 3 Lahinch Molly 130p 34% > 4 Lilly Hopper 114p 25% > 2 Saimer Skyline 87p 14% | 5 Cloneden Shadow 3/1 > 2 Saimer Skyline 6/1 > 3 Lahinch Molly 6/4F | ❌ | ❌ |
| 12:26 Hove R6 | A5 500m | 3 Third Generation 125p 37% > 6 Ballybob Curtis 109p 27% > 2 Millers Sapphire 88p 17% | 1 Never Let Go 9/4 > 2 Millers Sapphire 3/1 > 3 Third Generation 11/4 | ❌ | ❌ |
| 12:29 Harlow R8 | D5 238m | 6 Royston Rubble 123p 38% > 4 Crying Jonesy 101p 24% > 5 Spooky Candy 77p 15% | 4 Crying Jonesy EvsF > 3 Traptoline Elena 4/1 > 1 Campside Nelly 7/2 | ❌ | ✅ |
| 12:34 Central Park R6 | A5 491m | 3 Montana Faithful 117p 41% > 1 Abbodabbo Emma 89p 23% > 6 Beach Party 84p 21% | 3 Montana Faithful 4/5F > 6 Beach Party 9/2 > 1 Abbodabbo Emma 2/1 | ✅ | ✅ |
| 12:38 Mullingar R6 | A6 480m | 3 Clodcar Lilly 109p 30% > 5 Getup Me Moosh 100p 25% > 4 Ardbally Queen 99p 24% | 3 Clodcar Lilly 13/8F > 2 Kuma Harley 15/2 > 5 Getup Me Moosh 5/2 | ✅ | ✅ |
| 12:42 Hove R7 | D4 285m | 6 Kates Honey 134p 48% > 5 Signet Cooper 104p 26% > 1 Selker Bay Belle 84p 18% | 3 Dunquin Rambler 11/4 > 6 Kates Honey EvsF > 5 Signet Cooper 4/1 | ❌ | ❌ |
| 12:46 Harlow R9 | D5 238m | 6 Yahoo Anna 128p 39% > 5 Clasheen Runaway 116p 30% > 3 Bambina 69p 12% | 6 Yahoo Anna EvsF > 5 Clasheen Runaway 7/4 > 3 Bambina 9/2 | ✅ | ✅ |
| 12:51 Central Park R7 | D1 277m | 5 Earls Rosie 129p 32% > 4 Anglesey West 104p 19% > 2 Bumble Brie 99p 17% | 5 Earls Rosie 9/2 > 4 Anglesey West 9/2 > 2 Bumble Brie 6/5F | ✅ | ✅ |
| 12:54 Mullingar R7 | A2 480m | 1 Pretty Babe 130p 36% > 2 Scary Journey 97p 19% > 4 Hotshot Shadow 92p 17% | 1 Pretty Babe 11/8F > 2 Scary Journey 5/1 > 6 Trapper Suzie 7/2 | ✅ | ✅ |
| 12:59 Hove R8 | A1 500m | 3 Droopys Delux 120p 31% > 2 Yougo Freddie 115p 28% > 5 Westwood Ted 91p 17% | 1 Sheer Haze 5/2 > 2 Yougo Freddie 7/2 > 5 Westwood Ted 11/4 | ❌ | ❌ |
| 13:03 Harlow R10 | A6 415m | 6 For Noreen 121p 37% > 1 Old Fort Oak 97p 23% > 4 Cofam Spurs 85p 18% | 2 Nipper 7/2 > 6 For Noreen 7/4J > 4 Cofam Spurs 7/2 | ❌ | ❌ |
| 13:08 Central Park R8 | A3 491m | 1 Swift Paxton 125p 35% > 6 Roaming Polly 116p 29% > 5 Harlequin Missy 91p 17% | 1 Swift Paxton 6/5F > 6 Roaming Polly 9/4 > 2 Super Cooper 3/1 | ✅ | ✅ |
| 13:12 Mullingar R8 | A7 480m | 1 Apache Robin 119p 33% > 3 Hennos Scamp 98p 21% > 5 Theos Star 84p 16% | 4 Killeshil Birch 9/2 > 1 Apache Robin 7/4 > 3 Hennos Scamp 5/1 | ❌ | ❌ |
| 13:17 Hove R9 | A3 500m | 6 Public Warning 135p 43% > 5 Jacktavern Lab 103p 22% > 1 Romeo Havok 82p 15% | 1 Romeo Havok 4/1 > 2 Swift Zane 6/1 > 4 Killeacle Kobe 7/2 | ❌ | ✅ |
| 13:19 Harlow R11 | D4 238m | 4 Jamaica Smiles 132p 38% > 6 Rapido Aria 122p 31% > 5 Foxrock Cupatae 82p 14% | 1 Essex Rosie 5/2 > 6 Rapido Aria 11/4 > 5 Foxrock Cupatae 7/2 | ❌ | ❌ |
| 13:26 Central Park R9 | D4 277m | 3 Deelish Millie 126p 38% > 6 Barnora Alexa 94p 20% > 1 Light Blossom 89p 18% | 2 Hollyoak Poppet 9/2 > 3 Deelish Millie 15/8 > 1 Light Blossom 5/1 | ❌ | ❌ |
| 13:33 Hove R10 | A10 500m | 4 Punk Rock Puff 116p 44% > 2 Melbury Tyr 98p 31% > 1 Kerrs Titan 58p 14% | 2 Melbury Tyr 6/4 > 5 Crude Dude 5/1 > 4 Punk Rock Puff 5/4F | ❌ | ✅ |
| 13:37 Harlow R12 | D5 238m | 5 Mulrankin Hill 108p 28% > 3 Wastehouse Kris 103p 25% > 4 Lemon Beaufort 101p 24% | 1 Battle Ariya 5/1 > 2 Hes Always Right 8/1 > 3 Wastehouse Kris 8/1 | ❌ | ❌ |
| 13:42 Central Park R10 | A1 491m | 6 Droopys Samara 119p 28% > 1 Millbank Rocco 118p 27% > 4 Beach Time 114p 25% | 1 Millbank Rocco 9/4 > 3 Cronody Versa 9/2 > 4 Beach Time 13/2 | ❌ | ✅ |
| 13:51 Hove R11 | D1 285m | 6 Montalto Star 125p 35% > 5 Elite Liberty 101p 22% > 4 Barley Mo 84p 15% | 4 Barley Mo 9/2 > 1 Move Over Eva 10/11F > 2 Why So Blue 10/1 | ❌ | ✅ |
| 13:54 Harlow R13 | A7 415m | 3 Ballybrennan Tim 119p 36% > 1 Faces And Places 94p 22% > 6 Scroggy Moe 93p 21% | 3 Ballybrennan Tim 11/2 > 1 Faces And Places 10/3 > 6 Scroggy Moe 7/2 | ✅ | ✅ |
| 13:59 Central Park R11 | A2 491m | 1 Beach Bar 134p 42% > 6 Woodys Wonder 128p 37% > 3 Hollyoak Bailey 80p 14% | 5 Beach Body 10/1 > 2 Drumdoit Dorgu 5/2 > 1 Beach Bar 3/1 | ❌ | ❌ |
| 14:07 Hove R12 | S2 695m | 1 Burrows Dilemma 0p 0% > 2 Candolim Getaway 0p 0% > 4 Azura Skye 0p 0% | 1 Burrows Dilemma 5/1 > 2 Candolim Getaway 13/8 > 4 Azura Skye 8/1 | ✅ | ✅ |
| 14:11 Harlow R14 | D5 238m | 5 Edermine Magic 114p 33% > 3 Cree Lullaby 99p 24% > 2 Mud Dog 75p 15% | 3 Cree Lullaby 7/1 > 5 Edermine Magic 7/2 > 6 Cofam Tiger 15/8 | ❌ | ✅ |
| 14:14 Central Park R12 | A4 491m | 6 Aghaburren Pete 108p 24% > 3 Pearces Willow 107p 23% > 4 Russmur Dancer 97p 19% | 1 Beach Bum 2/1 > 6 Aghaburren Pete 6/5F > 4 Russmur Dancer 9/2 | ❌ | ❌ |
| 14:23 Towcester R1 | B4 460m | 6 Bossy Bullet 139p 45% > 5 Amka Bruce 97p 19% > 2 Topper Shea 86p 16% | 4 Mustang Mitoma 4/11F > 6 Bossy Bullet 4/1 > 5 Amka Bruce 10/1 | ❌ | ❌ |
| 14:26 Star Pelaw R1 | A4 435m | 3 Cornforth Mist 120p 35% > 4 Rios July 106p 26% > 5 Donishall Aaron 89p 19% | 3 Cornforth Mist 11/10F > 2 Brindle Diva 5/2 > 6 Grouchos Benn 20/1 | ✅ | ✅ |
| 14:29 Kinsley R1 | D4 268m | 1 Westfield Wispa 137p 46% > 2 Catunda Nova 123p 35% > 5 Backdrop 70p 12% | 6 Rackethall Angel 9/2 > 2 Catunda Nova 7/4F > 1 Westfield Wispa 9/4 | ❌ | ❌ |
| 14:36 Newcastle R1 | A4 480m | 6 Blackhouse Flock 121p 31% > 1 Tyne Tees Richie 91p 17% > 3 Lethal Jack 90p 17% | 6 Blackhouse Flock 10/3 > 1 Tyne Tees Richie 13/2 > 5 Lump On Col 9/1 | ✅ | ✅ |
| 14:41 Towcester R2 | D3 270m | 6 Frankton Poppy 126p 33% > 1 Snaffi Star 122p 31% > 2 Monroe Bess 100p 20% | 4 Makeit Razldazl 4/1 > 3 Amka Jax 11/2 > 6 Frankton Poppy 9/4F | ❌ | ❌ |
| 14:44 Star Pelaw R2 | D3 245m | 1 Hi Tyson 124p 36% > 5 Phantasma 106p 24% > 6 Luminous Busty 89p 18% | 4 Vale Spot 6/5 > 1 Hi Tyson 10/11F > 6 Luminous Busty 11/2 | ❌ | ❌ |
| 14:48 Kinsley R2 | A6 462m | 4 Ballintuber Eve 122p 39% > 3 Snazzy Roadwheel 85p 19% > 5 Individual Man 82p 18% | 1 Flyers Lemon 2/1F > 2 Ballymac Frisby 10/3 > 5 Individual Man 11/2 | ❌ | ❌ |
| 15:01 Towcester R3 | A7 500m | 2 Speedy Painter 115p 40% > 5 Mums Image 92p 25% > 3 Melbury Galaxy 83p 21% | 4 Frankton Dan 8/11F > 5 Mums Image 9/4 > 1 Aunty Flo 11/1 | ❌ | ❌ |
| 15:07 Kinsley R3 | D5 268m | 1 Hazelgrove Flash 126p 31% > 2 Makeit Baroness 123p 30% > 5 Swift Perry 89p 15% | 6 Queen Babs 5/1 > 1 Hazelgrove Flash 11/8F > 5 Swift Perry 13/2 | ❌ | ❌ |
| 15:13 Newcastle R3 | A2 480m | 4 Wipe The Slate 134p 48% > 5 Zenith Mikmacker 96p 22% > 1 Hardwick Teddy 80p 16% | 2 Blackhouse Lewi 5/2 > 6 Drive On Flint 11/2 > 1 Hardwick Teddy 15/2 | ❌ | ❌ |
| 15:19 Towcester R4 | A6 500m | 6 Arrigle Blue 114p 31% > 3 Longcroft Prince 102p 25% > 1 Trapstylebashful 99p 23% | 3 Longcroft Prince 5/6F > 4 Easy Links 4/1 > 6 Arrigle Blue 11/2 | ❌ | ✅ |
| 15:22 Star Pelaw R4 | A2 435m | 3 Cornforth Hero 152p 53% > 6 Trimmer Thunder 87p 15% > 2 Brassneck Usyk 78p 12% | 4 Donishall Ajay 15/8 > 3 Cornforth Hero EvsF > 2 Brassneck Usyk 12/1 | ❌ | ❌ |
| 15:26 Kinsley R4 | A3 462m | 1 Deecee Smile 120p 33% > 4 Grantstown Road 116p 31% > 5 Ramblin Frosty 79p 15% | 1 Deecee Smile 2/1 > 4 Grantstown Road 6/4F > 2 Crystal Ray 12/1 | ✅ | ✅ |
| 15:38 Towcester R5 | D5 270m | 5 Magical Pippa 138p 41% > 1 Lady Wivasparkle 102p 20% > 2 Ollys Jill 83p 14% | 5 Magical Pippa 4/9F > 2 Ollys Jill 9/1 > 1 Lady Wivasparkle 10/3 | ✅ | ✅ |
| 15:41 Star Pelaw R5 | A2 435m | 1 Freedom Pro Am 134p 40% > 3 Affane Fox 101p 21% > 5 Laylas Legend 98p 19% | 1 Freedom Pro Am 15/8 > 6 Toonrlee 10/1 > 4 Francisco Bay 7/1 | ✅ | ✅ |
| 15:44 Kinsley R5 | D2 268m | 5 Private Kevin 114p 24% > 6 Bellmore Ozzy 110p 23% > 3 Brumbys Best 100p 19% | 3 Brumbys Best 7/2 > 6 Bellmore Ozzy 5/2 > 5 Private Kevin 6/1 | ❌ | ✅ |
| 15:51 Newcastle R5 | A6 480m | 3 Geordie Gordon 113p 33% > 4 Texas Queen 94p 23% > 5 Blackhouse Peggy 81p 17% | 2 Chips Ahoy 3/1 > 4 Texas Queen 9/4C > 5 Blackhouse Peggy 9/4C | ❌ | ❌ |
| 15:57 Towcester R6 | B5 460m | 4 Darraghs Dream 137p 39% > 6 Pullinamixer 100p 19% > 2 Savana Limani 90p 15% | 1 Jackies Hero 5/1 > 6 Pullinamixer 7/2 > 4 Darraghs Dream 11/8F | ❌ | ❌ |
| 15:59 Star Pelaw R6 | D2 245m | 1 Millroad Rain 126p 53% > 5 Keefill Digger 89p 25% > 6 Get Thumper 81p 21% | 5 Keefill Digger 4/1 > 6 Get Thumper 15/8 > 1 Millroad Rain 4/1 | ❌ | ✅ |
| 16:03 Kinsley R6 | A6 462m | 1 Grumpy Adagio 117p 39% > 4 Mingdrum Focus 113p 36% > 5 Deecee Phoenix 71p 16% | 5 Deecee Phoenix 4/7F > 1 Grumpy Adagio 4/1 > 4 Mingdrum Focus 9/4 | ❌ | ✅ |
| 16:09 Newcastle R6 | A3 480m | 3 Highview Disco 120p 30% > 1 Tinnock Sheba 94p 18% > 5 Crooks Nottofar 86p 15% | 3 Highview Disco 15/8F > 1 Tinnock Sheba 13/2 > 2 Fabulous Show 7/2 | ✅ | ✅ |
| 16:16 Towcester R7 | D2 270m | 4 Amka Patch 129p 56% > 2 Newline Codi 88p 25% > 5 Trapstyle Dopey 75p 19% | 3 Calypso Blaze 6/5F > 4 Amka Patch 9/2 > 2 Newline Codi 2/1 | ❌ | ❌ |
| 16:18 Star Pelaw R7 | D1 245m | 5 Quivers View 125p 34% > 6 Bitzer Maloney 113p 27% > 3 Coolavannydelboy 86p 16% | 4 Inclement Dancer 7/1 > 1 Westforth Sammy 7/1 > 6 Bitzer Maloney 13/8 | ❌ | ❌ |
| 16:22 Kinsley R7 | A5 462m | 1 Zebedee Paphos 115p 33% > 6 Revilo Eagle 95p 22% > 4 Lightfoot Rosa 91p 21% | 1 Zebedee Paphos 11/10F > 3 Russian Doctor 3/1 > 5 Twisted Logic 4/1 | ✅ | ✅ |
| 16:28 Newcastle R7 | A5 480m | 2 Solway Luna 120p 43% > 1 Thetimetoshine 91p 24% > 4 Blackhousereggie 86p 22% | 3 Annies Wildcat 9/2 > 4 Blackhousereggie 9/2 > 1 Thetimetoshine 5/1 | ❌ | ❌ |
| 16:34 Towcester R8 | B3 460m | 6 Ballymac Andre 129p 33% > 5 Dairyland Jimmy 104p 20% > 3 Miss Money Mad 94p 17% | 1 Trapstyle Bluey 4/1 > 4 Ya Rite 9/2 > 2 Ballymac Nuna 2/1F | ❌ | ❌ |
| 16:37 Star Pelaw R8 | A3 435m | 6 Spy Master 121p 33% > 4 Mirandas Best 114p 29% > 2 Links Ginola 88p 17% | 4 Mirandas Best EvsF > 1 Inclement Shadow 3/1 > 6 Spy Master 9/4 | ❌ | ✅ |
| 16:41 Kinsley R8 | A4 462m | 4 Conlig Annie 133p 43% > 1 Grovenor Lynx 91p 19% > 3 Killieford Alpha 79p 15% | 4 Conlig Annie 9/4F > 2 Hollywell Spice 4/1 > 1 Grovenor Lynx 3/1 | ✅ | ✅ |
| 16:53 Towcester R9 | B1 460m | 1 Skilled Prince 114p 29% > 2 Highview Conor 93p 19% > 5 Mustang Fashion 92p 19% | 6 Cragbrien Fire 6/1 > 3 Parkview Jack 9/4 > 1 Skilled Prince 7/2 | ❌ | ❌ |
| 16:59 Kinsley R9 | D3 268m | 1 Coastal Fever 117p 28% > 4 Toems Diva 106p 23% > 5 Glenvale Dave 91p 17% | 4 Toems Diva 9/4J > 1 Coastal Fever 9/4J > 5 Glenvale Dave 9/2 | ❌ | ✅ |
| 17:06 Newcastle R9 | A3 480m | 4 Fabulous Leona 114p 29% > 1 Howay Ramsey 114p 29% > 3 Amigan Nina 100p 22% | 4 Fabulous Leona 9/2 > 2 Coonough Danny 10/3 > 6 Indelible Mark 11/2 | ✅ | ✅ |
| 17:12 Towcester R10 | D1 270m | 2 Mustang Razor 114p 29% > 6 Miami Mission 101p 22% > 4 Strawberry Moon 101p 22% | 3 Greencroft Jenga 13/2 > 4 Strawberry Moon 2/1 > 1 Trapstyle Happy 10/3 | ❌ | ❌ |
| 17:18 Kinsley R10 | A4 462m | 4 Norristown May 131p 42% > 3 Critical Katie 93p 20% > 1 Ballymac Dalton 83p 16% | 1 Ballymac Dalton 9/4 > 5 Ventry Oracle 10/1 > 4 Norristown May 5/4F | ❌ | ✅ |
| 17:24 Newcastle R10 | A8 480m | 5 Emmas Teddy 117p 35% > 6 Droopys Lakota 116p 34% > 3 Kittys Nibbles 70p 13% | 3 Kittys Nibbles 5/1 > 4 Solway Charm 5/2 > 5 Emmas Teddy EvsF | ❌ | ✅ |
| 17:31 Towcester R11 | A5 500m | 3 Savana Perama 110p 29% > 2 Ballymac Nats 106p 27% > 4 Sonic Blitzen 88p 19% | 4 Sonic Blitzen 3/1 > 3 Savana Perama 7/2 > 1 Moolah 14/1 | ❌ | ✅ |
| 17:37 Kinsley R11 | D3 268m | 2 Grumpy Florence 112p 29% > 6 Lynnway Again 108p 27% > 1 Disengage 85p 17% | 5 Hazelgrove Pearl 8/11F > 4 Romantic Ben 12/1 > 1 Disengage 9/2 | ❌ | ❌ |
| 17:43 Newcastle R11 | A3 480m | 6 Annadown Alice 133p 47% > 3 Droopys Getin 97p 23% > 4 Fabulous Kimiko 91p 20% | 5 Hillhead Duke 13/2 > 1 Dunelm Le Fee 4/1 > 3 Droopys Getin EvsF | ❌ | ❌ |
| 17:49 Towcester R12 | D5 270m | 4 Greencroft Style 111p 26% > 6 Dark Lady 103p 22% > 2 Jimmyintheboot 90p 17% | 2 Jimmyintheboot 11/10F > 6 Dark Lady 6/1 > 3 Unknown Alpha 4/1 | ❌ | ✅ |
| 17:56 Kinsley R12 | A5 462m | 5 Crystal Xena 116p 41% > 1 Glenbrookdiamond 89p 24% > 3 Lantern Bright 79p 20% | 5 Crystal Xena 2/1F > 3 Lantern Bright 4/1 > 1 Glenbrookdiamond 5/2 | ✅ | ✅ |
| 18:02 Newcastle R12 | A5 480m | 6 Drombeg Olive 125p 33% > 5 Solway Pearl 98p 20% > 3 Highview Edge 85p 15% | 5 Solway Pearl 3/1 > 3 Highview Edge 5/2F > 1 Whitehills Moses 13/2 | ❌ | ✅ |
| 18:08 Dunstall Park R1 | A3 480m | 4 Darbys Harlie 127p 39% > 1 Skin Fade 96p 21% > 3 Beaming Ayra 87p 18% | 1 Skin Fade 11/2 > 6 Seomra Ophelia 11/10F > 2 Deelish Chase 9/1 | ❌ | ✅ |
| 18:11 Harlow R15 | D4 238m | 3 Yo Bertie 133p 43% > 2 Rockmount Moe 96p 20% > 4 Jura Go Bucko 76p 14% | 3 Yo Bertie 11/10F > 2 Rockmount Moe 9/2 > 1 Townsend Tonya 7/1 | ✅ | ✅ |
| 18:18 Sheffield R1 | A3 500m | 3 Doubtful Diamond 125p 35% > 4 Rossa Zinnia 103p 22% > 5 Economicalreason 100p 21% | 5 Economicalreason 11/2 > 3 Doubtful Diamond 9/4F > 2 Harton Nipper 5/2 | ❌ | ✅ |
| 18:23 Sunderland R1 | A3 450m | 6 Shanmoyle Mary 115p 31% > 5 Timmys Diva 101p 23% > 1 Skeard Betty 97p 22% | 1 Skeard Betty 2/1J > 5 Timmys Diva 7/1 > 3 Bethlehems Star 3/1 | ❌ | ✅ |
| 18:28 Dunstall Park R2 | D1 270m | 6 Noels Wizard 132p 32% > 2 Miss Milo 118p 24% > 3 Elsies Champ 105p 19% | 2 Miss Milo 11/2 > 4 Millbank Burner 4/1 > 3 Elsies Champ 17/2 | ❌ | ✅ |
| 18:29 Harlow R16 | A7 415m | 3 Doreens Poppy 108p 31% > 5 Townsend Margo 98p 26% > 1 Yo Twilight 84p 19% | 1 Yo Twilight 5/1 > 3 Doreens Poppy 10/11F > 2 Savana Max 12/1 | ❌ | ✅ |
| 18:33 Romford R1 | A6 400m | 3 Twizzle 110p 29% > 5 Pitchestoriches 96p 22% > 6 Milltown Kim 75p 15% | 5 Pitchestoriches 11/4F > 2 Velvet Kaela 9/1 > 3 Twizzle 9/2 | ❌ | ✅ |
| 18:38 Sheffield R2 | D4 280m | 1 Wellfield Kismet 144p 69% > 5 Ballycowen Mara 80p 19% > 2 Giddyup Fly 54p 12% | 6 Onlyfoolsnhorses 7/4F > 2 Giddyup Fly 11/2 > 3 Easy Opalite 2/1 | ❌ | ❌ |
| 18:43 Sunderland R2 | A5 450m | 3 Ambers Hope 98p 22% > 1 Bawn Dawn 97p 21% > 5 Rossa Bella 94p 20% | 6 Colrose Lady 5/1 > 5 Rossa Bella 7/2 > 4 Strike It Hannah 6/1 | ❌ | ❌ |
| 18:46 Harlow R17 | D5 238m | 3 Savana Monica 126p 39% > 4 Britbull Mafia 86p 18% > 1 Jumbos Cairo 84p 17% | 1 Jumbos Cairo 4/1 > 3 Savana Monica 4/1 > 5 Hawthorn Grange 11/8F | ❌ | ✅ |
| 18:48 Dunstall Park R3 | D4 270m | 2 Longrange Comet 122p 35% > 4 Children Say 103p 24% > 1 Moyar Ivy 85p 17% | 2 Longrange Comet 11/4 > 1 Moyar Ivy 13/8J > 4 Children Say 13/8J | ✅ | ✅ |
| 18:53 Romford R2 | A4 400m | 2 Jays Bruno 123p 32% > 6 Blazeaway Blue 111p 25% > 1 Bubbly Fury 91p 17% | 5 Remember Ronnie 9/2 > 6 Blazeaway Blue 6/1 > 1 Bubbly Fury 3/1 | ❌ | ❌ |
| 18:58 Sheffield R3 | A6 500m | 4 Cavies Orla 113p 26% > 2 Catunda Trixie 105p 22% > 3 Beaming Lasair 99p 20% | 3 Beaming Lasair 8/13F > 2 Catunda Trixie 13/2 > 4 Cavies Orla 6/1 | ❌ | ✅ |
| 19:03 Sunderland R3 | A1 450m | 2 Strike It Odette 128p 40% > 5 Knockduff Auz 110p 28% > 6 Torpedo Gone 101p 23% | 6 Torpedo Gone 9/4 > 3 Shinjim Magic 13/2 > 2 Strike It Odette 10/11F | ❌ | ✅ |
| 19:04 Harlow R18 | A6 415m | 2 Islas Prince 133p 41% > 3 Spade Work 101p 22% > 1 Jura Yala Enki 97p 20% | 1 Jura Yala Enki 11/10F > 2 Islas Prince 7/2 > 6 Carrigoon Kali 9/4 | ❌ | ✅ |
| 19:08 Dunstall Park R4 | D2 270m | 3 Stanthemann 125p 33% > 1 Mohican Mia 120p 30% > 2 Goulane Vegas 98p 19% | 4 Ashtons Deako 6/4F > 1 Mohican Mia 9/2 > 2 Goulane Vegas 11/2 | ❌ | ❌ |
| 19:13 Romford R3 | OR 400m | 5 Kinstons Angel 152p 95% > 2 Slippy Bernard 5p 5% > 3 Hollywood Bullet 0p 0% | 3 Hollywood Bullet 3/1 > 2 Slippy Bernard 8/11F > 5 Kinstons Angel 2/1 | ❌ | ✅ |
| 19:24 Harlow R19 | D4 238m | 5 Green Giants 131p 46% > 1 Kender 102p 26% > 6 Drumdoit Mainoo 84p 18% | 6 Drumdoit Mainoo 13/8J > 3 Savana Catapilla 13/8J > 1 Kender 11/4 | ❌ | ✅ |
| 19:28 Dunstall Park R5 | D3 270m | 5 Amys Star 102p 21% > 3 Blazeaway Drip 95p 19% > 6 Shockwave Salina 94p 18% | 3 Blazeaway Drip 3/1 > 1 Jackos Dog 9/2 > 6 Shockwave Salina 13/2 | ❌ | ✅ |
| 19:30 Kilkenny R1 | A8 480m | 5 Lemon Saffie 145p 89% > 3 Eyup Andy 40p 11% > 1 Knocknadoguefly 0p 0% | 3 Eyup Andy 30.43 > 2 Bull Run Boy 1 30.50 > 4 Roscomroe Dusty 3 30.71 | ❌ | ✅ |
| 19:31 Clonmel R1 | A6 480m | 3 Cuteen Harry 133p 40% > 4 Raceway Holly 86p 16% > 2 Sparks Jinx 81p 14% | 1 Tullovin Bucko 7/2 > 4 Raceway Holly 7/2 > 2 Sparks Jinx 4/1 | ❌ | ❌ |
| 19:33 Romford R4 | OR 575m | 4 Lava Ace 131p 87% > 3 Lansdowne Vinny 35p 13% > 1 Jeopardy Diva 0p 0% | 4 Lava Ace 11/4 > 6 Rapido Rosin 11/10F > 3 Lansdowne Vinny 13/2 | ✅ | ✅ |
| 19:38 Sheffield R5 | D3 280m | 2 Oglala Ondo 152p 50% > 4 Catunda Missy 119p 26% > 1 Keady Corky 66p 9% | 5 Ardnasool North 7/1 > 2 Oglala Ondo EvsF > 4 Catunda Missy 11/4 | ❌ | ❌ |
| 19:39 Limerick R1 | A7 480m | 4 Money Spider 123p 46% > 1 Astro Belle 110p 35% > 2 Lingrawn Julie 53p 11% | 5 Bright Travis (Res) 30.02 > 6 Coss Malaga 2 30.16 > 1 Astro Belle 9 30.79 | ❌ | ❌ |
| 19:42 Harlow R20 | A7 415m | 5 Bouncy Jet 118p 39% > 4 Tullycanna Sadie 100p 27% > 6 Leathems Bingo 100p 27% | 3 Swift Legacy 7/2 > 1 Noreason Storm 8/11F > 6 Leathems Bingo 4/1 | ❌ | ❌ |
| 19:42 Shelbourne Park R1 | A1 480m | 4 Fercullen Ryan 118p 30% > 5 Rios Miracle 112p 26% > 6 Foulkscourt Cody 108p 24% | 5 Rios Miracle 4/1 > 3 Ballyhooly Bruno 3/1 > 1 Old Cairo 4/1 | ❌ | ✅ |
| 19:43 Sunderland R5 | A6 450m | 5 Endova Chance 117p 30% > 1 Balmoral Lucy 99p 21% > 2 Rios Mags 94p 19% | 5 Endova Chance 6/5F > 6 Bangersandsmash 11/1 > 1 Balmoral Lucy 7/4 | ✅ | ✅ |
| 19:45 Lifford R1 | ON2 480m | 1 Frankie Blue 0p 0% > 2 Halo Dolly 0p 0% > 3 Lotus Rosie 0p 0% | 1 Frankie Blue 29.27 > 6 Colarhouse Marcy 8 29.83 > 4 Elys Rose 3½ 30.07 | ✅ | ✅ |
| 19:46 Tralee R1 | A3 480m | 2 Saleen Brid 140p 38% > 6 Memphis Star 114p 23% > 1 Hadtobe Mal 86p 13% | 6 Memphis Star 9/4F > 1 Hadtobe Mal 11/4 > 2 Saleen Brid 11/4 | ❌ | ✅ |
| 19:48 Dunstall Park R6 | A1 480m | 3 Wicky Rodge 120p 33% > 5 Bower Linda 93p 19% > 4 Turnon Thekettle 87p 17% | 2 Senahel Scorpion 9/4 > 5 Bower Linda 17/2 > 3 Wicky Rodge 3/1 | ❌ | ❌ |
| 19:51 Clonmel R2 | A5 480m | 4 Samrose Express 117p 34% > 3 Breakaway Snooks 85p 17% > 5 Glenbervie Chubs 83p 17% | 5 Glenbervie Chubs 9/2 > 1 Chamberlain Ruby 9/4 > 4 Samrose Express 13/8F | ❌ | ✅ |
| 19:52 Waterford R2 | S1 297m | 2 Terrific Tayto 114p 53% > 5 Inniskeen Denis 80p 27% > 6 Leahs Signet 40p 12% | 4 Rockmount Arnaud (Res) 4/1 > 1 Rains Phia 4/1 > 2 Terrific Tayto 3/1 | ❌ | ❌ |
| 19:53 Romford R5 | OR 225m | 6 Razldazl Layla 0p 100% > 1 Deelish Flight 0p 0% > 2 Chiltern Queen 0p 0% | 2 Chiltern Queen 7/4F > 1 Deelish Flight 5/2 > 6 Razldazl Layla 15/8 | ❌ | ✅ |
| 19:56 Kilkenny R3 | A6 480m | 4 Vics Ed 140p 44% > 5 Woolies Express 119p 29% > 3 Wilderness Loki 69p 11% | 4 Vics Ed 29.25 > 2 Fox Hall 2½ 29.42 > 3 Wilderness Loki ¾ 29.48 | ✅ | ✅ |
| 19:57 Limerick R2 | A7 480m | 5 Tyrap Jeff 114p 54% > 1 Asiam Wild 72p 24% > 4 Tromora Harry 70p 22% | 4 Tromora Harry 29.97 > 2 Bettyville Pam 1½ 30.07 > 1 Asiam Wild 3 30.28 | ❌ | ✅ |
| 19:58 Galway R1 | A7 480m | 1 Heathlawn Cash 134p 66% > 3 Let Them Talk 67p 17% > 6 Megans Return 65p 17% | 2 Scheffler 3/1 > 5 Astro Missile 2/1 > 1 Heathlawn Cash EvsF | ❌ | ❌ |
| 19:58 Harlow R21 | D5 238m | 5 Jimbo Junior 130p 48% > 2 Savanalittlelegs 94p 23% > 6 Headford Oisin 83p 18% | 2 Savanalittlelegs 10/11F > 5 Jimbo Junior 2/1 > 1 Piercestown Post 9/2 | ❌ | ✅ |
| 19:58 Sheffield R6 | A7 500m | 4 Jolly Busy Lizzy 144p 46% > 2 Castlehill Gift 86p 14% > 3 Ridgedale Mazza 81p 13% | 2 Castlehill Gift 15/8F > 3 Ridgedale Mazza 4/1 > 5 Crystal Keke 4/1 | ❌ | ✅ |
| 20:00 Lifford R2 | A9 480m | 4 Lotus Fara 102p 73% > 6 Lotus Lexie 53p 27% > 1 Clear Water Dan 0p 0% | 2 Beetroot John 3/1 > 1 Clear Water Dan 4/1 > 3 Elles Besties 3/1 | ❌ | ❌ |
| 20:00 Newbridge R1 | ON2 480m | 1 Croghan Stella 0p 0% > 2 Annual Hugo 0p 0% > 3 Ridgemount James 0p 0% | 3 Ridgemount James 5/2 > 4 A Lucky Prince 5/2 > 2 Annual Hugo EvsF | ❌ | ✅ |
| 20:02 Shelbourne Park R2 | A1 480m | 1 Kobe The Star 147p 53% > 4 Itsnotanoption 111p 26% > 5 Overreacted 89p 17% | 3 Jacktavern Storm 4/1 > 1 Kobe The Star 7/4F > 5 Overreacted 3/1 | ❌ | ❌ |
| 20:03 Sunderland R6 | A7 450m | 1 Maes Star 104p 29% > 3 Baby Centurion 103p 28% > 6 Droopys Fetch 78p 17% | 4 Ballyquin Ash 6/1 > 2 Balmoral Lacy 11/8F > 6 Droopys Fetch 5/1 | ❌ | ❌ |
| 20:06 Tralee R2 | A1 480m | 6 Old Times 111p 24% > 5 Lissycasey Liam 109p 23% > 4 Millridge Mal 86p 15% | 4 Millridge Mal 11/4 > 2 Canyoutell 9/4F > 1 Garrison Storm 3/1 | ❌ | ✅ |
| 20:08 Dunstall Park R7 | A8 480m | 4 Swift Yanny 132p 44% > 1 Holeinmybucket 93p 20% > 6 Ballymac Arbac 90p 19% | 1 Holeinmybucket 10/11F > 4 Swift Yanny 6/5 > 6 Ballymac Arbac 17/2 | ❌ | ✅ |
| 20:08 Kilkenny R4 | A4 480m | 5 Galeno 107p 25% > 6 Lemon Alphonsus 89p 18% > 1 Supa Luna 86p 17% | 6 Lemon Alphonsus 5/1 > 3 Cashel Tom 6/1 > 5 Galeno 2/1 | ❌ | ✅ |
| 20:09 Clonmel R3 | A4 480m | 1 Tullovin Kokoro 111p 32% > 5 Emers Luna 100p 25% > 2 Slaneyside Alert 79p 17% | 2 Slaneyside Alert 4/1 > 5 Emers Luna 9/4F > 3 Wilderness Odin 7/2 | ❌ | ✅ |
| 20:10 Waterford R3 | A5 480m | 1 My Best Mate 125p 34% > 3 Caylas Hope 94p 18% > 2 Bang Bang Rosie 83p 15% | 2 Bang Bang Rosie 3/1 > 1 My Best Mate 4/6F > 3 Caylas Hope 3/1 | ❌ | ✅ |
| 20:13 Romford R6 | OR 400m | 1 Gettobedbill 121p 38% > 5 Xtra Length 106p 28% > 4 Jacktavern Luna 80p 16% | 1 Gettobedbill 8/15F > 2 Hands Of Stone 13/2 > 4 Jacktavern Luna 10/1 | ✅ | ✅ |
| 20:15 Lifford R3 | A8 480m | 3 Steves Sapphire 141p 67% > 5 Finnside Ruby 94p 26% > 2 Lotus Maggie 27p 7% | 5 Finnside Ruby 5/2 > 1 Mid Tipp Sassy 3/1 > 6 Halo Pat 6/4F | ❌ | ✅ |
| 20:15 Limerick R3 | ON3 480m | 6 Orchid Dawn 113p 25% > 3 Tromora Solo 113p 25% > 1 Grangeview Finn 97p 18% | 5 Corcass Ivy 29.40 > 6 Orchid Dawn 2½ 29.57 > 1 Grangeview Finn 2 29.71 | ❌ | ❌ |
| 20:15 Newbridge R2 | ON2 480m | 1 Clonearl Megan 0p 0% > 2 Clonkeen Bella 0p 0% > 3 Tick Tock Amy 0p 0% | 5 Annual Rossa 5/4F > 2 Clonkeen Bella 3/1 > 4 A Lucky Timer 3/1 | ❌ | ❌ |
| 20:16 Harlow R22 | A5 415m | 3 Swift Zaylee 112p 31% > 4 Miss Pepsi 101p 25% > 6 Rileys Daughter 94p 22% | 3 Swift Zaylee 11/4 > 6 Rileys Daughter 7/4F > 4 Miss Pepsi 7/2 | ✅ | ✅ |
| 20:18 Galway R2 | A4 480m | 6 Menlo Bishop 123p 32% > 1 Hanover Bluebird 113p 26% > 2 Sligo Sky 78p 13% | 1 Hanover Bluebird 13/2 > 5 Springwell Eddy 9/2 > 2 Sligo Sky 3/1 | ❌ | ✅ |
| 20:18 Sheffield R7 | A3 500m | 6 Brinkleys Louis 118p 28% > 1 Lets Get Smashed 118p 28% > 2 Bonnet Lily 110p 24% | 4 Hollyhill Ace EvsF > 3 Rapido Ana 10/3 > 1 Lets Get Smashed 5/2 | ❌ | ❌ |
| 20:20 Dundalk R1 | A4 480m | 6 Aunt Venus 118p 28% > 5 Gwan Ar Tina 108p 23% > 2 Lemon Biddy 86p 15% | 3 Domingo Bella 29.32 > 5 Gwan Ar Tina 1¾ 29.44 > 2 Lemon Biddy 1¾ 29.56 | ❌ | ❌ |
| 20:22 Kilkenny R5 | A4 480m | 6 Eyeofthekiln 121p 29% > 3 Foyle Hill 100p 19% > 1 Community Sport 98p 18% | 4 Lemon Gogo 7/2 > 6 Eyeofthekiln 4/1 > 3 Foyle Hill 4/6F | ❌ | ❌ |
| 20:22 Shelbourne Park R3 | A2 480m | 2 Droopys Jones 101p 24% > 4 Curraghmoredaisy 94p 21% > 1 Durty Mike 93p 20% | 1 Durty Mike 6/4F > 5 Borna Star 6/1 > 6 Oh My Island 5/2 | ❌ | ✅ |
| 20:22 Tralee R3 | A3 480m | 5 Headleys Ronnie 129p 32% > 6 Daleroad Poppy 107p 21% > 1 Sign On Hugo 102p 19% | 5 Headleys Ronnie 7/4 > 4 Bounard Joanie 4/1 > 2 Cahirard Kango 10/1 | ✅ | ✅ |
| 20:23 Sunderland R7 | D3 261m | 6 Hollyhill Dave 128p 38% > 5 Monadreen Jazz 95p 20% > 3 Ballyroe Blue 94p 20% | 4 Timahoe Shark 10/3 > 3 Ballyroe Blue 6/5F > 1 Toonarmy Pippin 5/1 | ❌ | ❌ |
| 20:25 Waterford R4 | A5 480m | 2 Yonder Tara 133p 37% > 6 Famous Gus 108p 23% > 5 Nyro Nitro 81p 13% | 5 Nyro Nitro 3/1 > 6 Famous Gus 6/1 > 2 Yonder Tara 5/2 | ❌ | ✅ |
| 20:26 Clonmel R4 | OR 480m | 3 Chasing Paul 119p 43% > 6 Mallogs Hardy 82p 20% > 4 Kerryroad Bobby 75p 18% | 6 Mallogs Hardy 9/2 > 3 Chasing Paul 11/4 > 5 Some Adventure 6/1 | ❌ | ✅ |
| 20:28 Dunstall Park R8 | A6 480m | 2 Moyar Hill 124p 34% > 1 Al Be Chloe 94p 19% > 3 Coillbhui Boxer 86p 16% | 5 Portis Nel 9/4 > 4 Hello Mate 2/1F > 2 Moyar Hill 7/2 | ❌ | ❌ |
| 20:30 Lifford R4 | S7 297m | 2 Sniper Jota 130p 56% > 1 My Favourite Bro 108p 36% > 4 Lotus River 32p 8% | 5 Fridays Ice 18.03 > 1 My Favourite Bro 1 18.10 > 2 Sniper Jota 5 18.45 | ❌ | ❌ |
| 20:30 Newbridge R3 | ON2 480m | 1 Salsa Lullaby 0p 0% > 2 Russellstown Lad 0p 0% > 3 Bobelulu 0p 0% | 5 Lowtown Fury 5/1 > 2 Russellstown Lad 2/1 > 4 Desert Castle 4/6F | ❌ | ❌ |
| 20:32 Galway R3 | A3 480m | 3 Run For Rum 113p 26% > 5 Grangeview Tango 110p 24% > 4 Five Alley Chief 89p 16% | 4 Five Alley Chief 100/30 > 5 Grangeview Tango 7/2 > 6 Zoomwood 7/4F | ❌ | ✅ |
| 20:33 Limerick R4 | A4 480m | 1 Ballygibba Champ 103p 24% > 2 Ruthless Ruth 99p 22% > 3 Adamswood Swift 90p 18% | 4 Kitmins Amber 29.07 > 2 Ruthless Ruth 12 29.91 > 5 Thunderin Chuck 3½ 30.15 | ❌ | ❌ |
| 20:33 Romford R7 | OR 400m | 1 Scooby Amethyst 86p 41% > 3 Skidroe Lady 56p 22% > 5 Distant Eve 39p 16% | 4 Zenith Impact 9/1 > 5 Distant Eve 18/1 > 1 Scooby Amethyst 2/7F | ❌ | ❌ |
| 20:34 Harlow R23 | D4 238m | 5 Outdoor Tunnes 128p 46% > 4 Early Pace 102p 27% > 1 Savana Kayce 72p 15% | 4 Early Pace 7/4 > 1 Savana Kayce 7/2 > 6 Yo Coco 11/8F | ❌ | ✅ |
| 20:35 Dundalk R2 | A3 480m | 4 Mandeville Pats 134p 36% > 5 Dominico 98p 18% > 2 Duggies Angel 92p 16% | 4 Mandeville Pats 28.99 > 1 Beretta Tanya shd 29.00 > 5 Dominico 2¾ 29.19 | ✅ | ✅ |
| 20:36 Kilkenny R6 | A3 480m | 2 Dance Terence 126p 76% > 1 Sarahs Destiny 69p 24% > 3 Monagore Bog 0p 0% | 4 Clounbrane Olive 2/1J > 1 Sarahs Destiny 3/1 > 5 Ossoryhill 2/1J | ❌ | ❌ |
| 20:38 Sheffield R8 | A5 500m | 5 Crystal Charlie 127p 46% > 2 Dip Yer Bread 103p 28% > 3 Slippy Noah 66p 13% | 1 Colliers Cashel 6/1 > 2 Dip Yer Bread 13/8 > 3 Slippy Noah 14/1 | ❌ | ❌ |
| 20:39 Tralee R4 | OR 480m | 2 Sets Inthe City 105p 50% > 3 Saleen Birdy 86p 34% > 4 In The Eyes 49p 16% | 2 Sets Inthe City 4/1 > 5 Lisnaboy Bonnie 10/3J > 3 Saleen Birdy 7/2 | ✅ | ✅ |
| 20:40 Waterford R5 | A4 480m | 5 Eyup Sam 116p 28% > 4 Marys Fault 101p 21% > 3 Terrific Ted 89p 16% | 5 Eyup Sam 4/6F > 1 Nans Sophie 3/1 > 6 Billy Buster 3/1 | ✅ | ✅ |
| 20:42 Shelbourne Park R4 | ON1 480m | 2 Droopys Gameplan 118p 25% > 1 Droopys Airway 109p 21% > 3 Manch Rocker 106p 20% | 4 Club Sandwiches 5/4F > 2 Droopys Gameplan 4/1 > 1 Droopys Airway 4/1 | ❌ | ❌ |
| 20:43 Clonmel R5 | A4 480m | 4 Keplar Schuman 124p 34% > 6 Slaneyside Fairy 87p 16% > 3 Emers Lolli 80p 14% | 6 Slaneyside Fairy 7/2 > 3 Emers Lolli 11/4F > 4 Keplar Schuman 3/1 | ❌ | ✅ |
| 20:43 Sunderland R8 | A2 450m | 2 Fruity Pebbles 108p 23% > 1 Strike It Minton 104p 21% > 3 Leos Loki 98p 19% | 1 Strike It Minton 7/4F > 4 Sunnyside Penny 7/2 > 6 Westforth Avayla 11/2 | ❌ | ✅ |
| 20:45 Lifford R5 | A7 480m | 5 Boston Burglar 111p 69% > 3 Do It Sera 71p 31% > 1 Stouke Rose 0p 0% | 2 Braveheart Di 1/2F > 1 Stouke Rose 2/1 > 4 Mineola Macho 6/1 | ❌ | ❌ |
| 20:45 Newbridge R4 | S3 297m | 5 Mr Predictable 90p 24% > 3 Zooming Zoe 84p 22% > 4 Restin You Eyes 81p 20% | 2 Blacktrench Boy 3/1 > 6 Icecool Chanel 4/1 > 5 Mr Predictable 3/1 | ❌ | ❌ |
| 20:48 Dunstall Park R9 | A1 480m | 4 Noels Supreme 116p 30% > 1 Dark Dreamer 115p 29% > 2 Ballymac Edlyn 95p 20% | 4 Noels Supreme 9/4 > 1 Dark Dreamer 5/6F > 2 Ballymac Edlyn 7/2 | ✅ | ✅ |
| 20:48 Galway R4 | A3 480m | 4 Hanover Grace 98p 21% > 6 Hollywell Raven 97p 20% > 3 Up The Jimmys 95p 20% | 4 Hanover Grace 11/2 > 3 Up The Jimmys 9/4J > 6 Hollywell Raven 4/1 | ✅ | ✅ |
| 20:48 Kilkenny R7 | A2 480m | 4 Deadly Ace 118p 27% > 6 Kilgraney Bob 105p 21% > 3 Spudz Are Rotten 100p 19% | 3 Spudz Are Rotten 2/1J > 4 Deadly Ace 2/1J > 1 Walkabout Johnny 4/1 | ❌ | ✅ |
| 20:50 Dundalk R3 | A7 480m | 1 Yurumery 0p 0% > 2 Abbeyville Alley 0p 0% > 3 Proud Lucy 0p 0% | 1 Yurumery 29.64 > 6 Airspeed 6½ 30.09 > 5 Lastchancesaloon hd 30.10 | ✅ | ✅ |
| 20:51 Limerick R5 | ON2 480m | 6 Starson Sally 154p 44% > 4 Starson Maximus 122p 23% > 5 Bathway Chief 95p 13% | 5 Bathway Chief 29.34 > 2 Bright Force 3½ 29.58 > 4 Starson Maximus 2½ 29.76 | ❌ | ✅ |
| 20:52 Harlow R24 | A7 415m | 2 Yo Ranger 139p 66% > 6 Mulrankin Raven 93p 26% > 1 Sister Peg 32p 8% | 4 Ballybrennan Pat 3/1 > 3 Tyford Pet 8/1 > 2 Yo Ranger 7/4 | ❌ | ❌ |
| 20:53 Romford R8 | OR 750m | 4 Scarty Mel 64p 39% > 5 Razldazl Paloma 55p 32% > 2 Voyage Mel 16p 15% | 1 Phoebes Buddy 30/100F > 4 Scarty Mel 6/1 > 5 Razldazl Paloma 10/1 | ❌ | ❌ |
| 20:55 Waterford R6 | A5 480m | 3 Rockmount Global 137p 65% > 5 Greenhall Wigwam 82p 21% > 6 Ballinabola Nyla 61p 14% | 2 Bogger Digger 4/6F > 4 Money Due 3/1 > 3 Rockmount Global 3/1 | ❌ | ❌ |
| 20:57 Tralee R5 | OR 297m | 2 Sign On Toney 116p 59% > 6 Shes Wonderfull 66p 22% > 4 Moybella Bigboy 58p 18% | 2 Sign On Toney 7/2 > 5 Ballymac Perris 11/8F > 1 Nabhfeardalohega 100/30 | ✅ | ✅ |
| 20:58 Sheffield R9 | A5 500m | 4 Finnery Wendy 117p 27% > 6 Cotswold Prince 109p 23% > 2 Ast Milgi Du 109p 23% | 6 Cotswold Prince 7/2 > 5 Honour Bellie 13/2 > 3 Jolly Arlo 10/3 | ❌ | ✅ |
| 21:00 Lifford R6 | A6 480m | 1 Infinitys Got It 105p 39% > 2 Fantastic News 76p 21% > 3 El Nido 74p 21% | 6 Mineola Mover 29.50 > 1 Infinitys Got It 1½ 29.60 > 5 Drumquin Wildcat 2½ 29.78 | ❌ | ❌ |
| 21:00 Newbridge R5 | A3 480m | 4 Jet Fighter 134p 36% > 6 Truly Julie 99p 18% > 3 Admiral Kidd 94p 16% | 3 Admiral Kidd EvsF > 4 Jet Fighter 5/2 > 2 Black Daimler 2/1 | ❌ | ✅ |
| 21:01 Clonmel R6 | A5 480m | 5 Pops Lottie 114p 28% > 1 North Nifty 111p 26% > 3 Cloheena Skye 93p 18% | 1 North Nifty 13/8F > 4 Slaneyside Beth 4/1 > 5 Pops Lottie 100/30 | ❌ | ✅ |
| 21:02 Kilkenny R8 | A3 480m | 2 Boozed Akela 126p 33% > 1 Inisherin 98p 19% > 3 Kells Ruby 88p 15% | 3 Kells Ruby 7/4F > 5 Sunny Erne 5/1 > 4 Ambitious Shadow 5/1 | ❌ | ✅ |
| 21:02 Shelbourne Park R5 | OR 526m | 6 Drumdoit Audrey 0p 17% > 5 Timmytuffnuckles 0p 17% > 2 Burgess Banker 0p 17% | 5 Timmytuffnuckles 4/1 > 6 Drumdoit Audrey EvsF > 2 Burgess Banker 6/1 | ❌ | ✅ |
| 21:03 Sunderland R9 | A3 450m | 3 Sophias Hope 114p 35% > 1 Zesty Raspberry 97p 25% > 5 Zari Cora 91p 22% | 3 Sophias Hope 6/5F > 6 Allowdale Poppy 13/2 > 1 Zesty Raspberry 10/3 | ✅ | ✅ |
| 21:05 Dundalk R4 | S4 366m | 2 Keikes Blossom 129p 41% > 6 Cashout Decision 108p 26% > 5 Rios Desire 84p 16% | 3 Woe Ellie 21.77 > 2 Keikes Blossom 1¾ 21.89 > 4 Rosies Cashout hd 21.90 | ❌ | ❌ |
| 21:06 Galway R5 | A3 480m | 4 Crafty Superhero 147p 45% > 6 Balure Diamond 94p 16% > 3 Pierview Rocko 88p 14% | 4 Crafty Superhero 1/5F > 5 Kazankina 20/1 > 3 Pierview Rocko 5/1 | ✅ | ✅ |
| 21:08 Dunstall Park R10 | A4 480m | 2 Mercia Raven 106p 27% > 6 Whitewood Frank 87p 19% > 4 Mohican Ruby 86p 19% | 4 Mohican Ruby 9/2 > 6 Whitewood Frank 2/1F > 5 Bower Bliss 11/2 | ❌ | ✅ |
| 21:08 Limerick R6 | S5 320m | 5 Aussie Legend 130p 53% > 2 Cherrygrove Mona 115p 39% > 6 Rosshill Dane 30p 7% | 5 Aussie Legend 19.21 > 1 Ruffian Emma hd 19.22 > 2 Cherrygrove Mona 2 19.36 | ✅ | ✅ |
| 21:08 Waterford R7 | A5 480m | 6 Bog Cush Billy 117p 29% > 4 Mitches Machine 108p 24% > 5 Gis A Break 77p 13% | 4 Mitches Machine 4/5F > 6 Bog Cush Billy 3/1 > 5 Gis A Break 3/1 | ❌ | ✅ |
| 21:09 Harlow R25 | D5 238m | 2 Headford Duchess 114p 39% > 1 Britbull Poppy 91p 25% > 5 Meenagh Memphis 82p 21% | 1 Britbull Poppy 8/1 > 3 Cut The Ash 6/4 > 2 Headford Duchess 10/3 | ❌ | ✅ |
| 21:13 Romford R9 | OR 575m | 2 Mad For Cash 106p 35% > 4 Droopys Rhona 102p 33% > 3 Finchogue Fury 78p 20% | 2 Mad For Cash 1/4F > 6 Capel Fortuna 33/1 > 4 Droopys Rhona 5/2 | ✅ | ✅ |
| 21:15 Lifford R7 | S6 297m | 3 Kilbobbin Gerd 61p 40% > 5 Fridays Simba 42p 27% > 1 Ardevan Mary 22p 18% | 2 Bogger Chloe EvsF > 1 Ardevan Mary 2/1 > 4 Rains Joseph 6/1 | ❌ | ❌ |
| 21:15 Newbridge R6 | S3 297m | 1 Sassy Sammy 138p 46% > 5 Destination Dan 91p 18% > 4 Blacktrench Oll 78p 14% | 6 Mulreilly 4/6F > 3 Junior Choice 4/1 > 2 Herecomeshavoc 5/1 | ❌ | ❌ |
| 21:15 Tralee R6 | OR 480m | 4 Lissatouk Sydney 79p 25% > 6 Ardfert Sam 72p 22% > 1 Ballyverry Paris 68p 20% | 4 Lissatouk Sydney 15/2 > 6 Ardfert Sam 11/4F > 2 Ballymac Lix 4/1 | ✅ | ✅ |
| 21:16 Kilkenny R9 | A3 480m | 6 Ambitious Sussie 110p 25% > 2 Ambitious Bear 95p 18% > 4 Rockpit Blackbob 93p 18% | 3 Comer Shannon 6/1 > 2 Ambitious Bear 5/2 > 1 Lemon Paris 7/2 | ❌ | ❌ |
| 21:18 Clonmel R7 | OR 480m | 3 Lacken Mandy 124p 39% > 4 Dakota Gift 89p 20% > 5 Lennies Jamesmac 78p 16% | 3 Lacken Mandy 5/2 > 5 Lennies Jamesmac 15/8F > 6 Freeway Luna 6/1 | ✅ | ✅ |
| 21:20 Dundalk R5 | A5 480m | 6 Highview Tips 127p 32% > 4 Crypto Currency 103p 20% > 5 Tolans Flash 100p 19% | 3 Two Old Street 29.20 > 4 Crypto Currency 2¼ 29.36 > 2 Brewers Blue ¾ 29.41 | ❌ | ❌ |
| 21:22 Shelbourne Park R6 | OR 526m | 1 Doctor Dolittle 95p 41% > 4 Zippy Major 69p 24% > 6 Ballyhooly Cliff 35p 12% | 6 Ballyhooly Cliff EvsF > 2 Bockos Sapphire 5/1 > 4 Zippy Major 8/1 | ❌ | ✅ |
| 21:24 Galway R6 | A5 480m | 1 Hollywell Eagle 123p 34% > 6 On The Latt 110p 26% > 4 Westwood Jenson 96p 20% | 1 Hollywell Eagle 11/8F > 3 Inception 11/4 > 2 Ozark Sassy 13/2 | ✅ | ✅ |
| 21:25 Limerick R7 | A4 480m | 1 Ballygibbon Smok 125p 31% > 4 Feed Me Quavers 100p 19% > 2 Highview Speck 100p 19% | 2 Highview Speck 29.31 > 3 Knockanoura Jet 2 29.45 > 1 Ballygibbon Smok 1 29.52 | ❌ | ✅ |
| 21:25 Waterford R8 | A1 526m | 6 Allstar Duffer 52p 33% > 4 Son Of Anarchy 20p 17% > 2 Stage Freddie 19p 17% | 3 Harlequin Diann 2/1 > 1 Gaston EvsF > 5 Cushie Lee 3/1 | ❌ | ❌ |
| 21:28 Dunstall Park R11 | A5 480m | 2 Swift Wag 129p 44% > 4 Sister Grace 116p 34% > 1 Ashtons Ollie 68p 13% | 4 Sister Grace 13/8 > 2 Swift Wag 6/4F > 3 Wingates Angel 9/2 | ❌ | ✅ |
| 21:30 Kilkenny R10 | OR 480m | 4 Droopys Mezza 88p 22% > 6 Mission Control 87p 22% > 3 Foyle Milo 86p 22% | 3 Foyle Milo 7/2 > 2 Da Bould Johnjoe 7/2 > 6 Mission Control 6/4J | ❌ | ✅ |
| 21:30 Lifford R8 | S5 297m | 1 Drimeen Allia 113p 54% > 3 Knaphill 62p 20% > 6 Baltray Hope 59p 19% | 2 Maggies Meo 5/2 > 4 Snipernoreenbawn 3/1 > 5 Raising Mackey EvsF | ❌ | ❌ |
| 21:30 Newbridge R7 | A3 480m | 5 Cross Bono 138p 39% > 4 Mylerstown Lil 102p 19% > 6 Arrow Roxy 90p 15% | 5 Cross Bono 4/6F > 6 Home Cathal (Res) 5/1 > 4 Mylerstown Lil 3/1 | ✅ | ✅ |
| 21:31 Clonmel R8 | A1 480m | 5 Glenbervie Jess 120p 29% > 6 Cloheena Kenny 90p 16% > 2 Blackrose Silver 86p 15% | 3 Glencroft Avatar 7/2 > 2 Blackrose Silver 9/4F > 4 Kevinsfort Aldo 7/2 | ❌ | ❌ |
| 21:33 Romford R10 | IV 400m | 1 Alien Tiger 0p 0% > 2 Always Wrighty 0p 0% > 3 Highway Bobby 0p 0% | 1 Alien Tiger 11/10F > 6 Grouchos Simon 4/1 > 5 Swift Jasper 40/1 | ✅ | ✅ |
| 21:34 Tralee R7 | OR 480m | 2 Cosmic Dancer 82p 21% > 6 Magical Marty 79p 20% > 5 Montore Magic 70p 17% | 1 Solo And Go 6/5F > 6 Magical Marty 11/4 > 2 Cosmic Dancer 7/1 | ❌ | ❌ |
| 21:35 Dundalk R6 | A6 480m | 1 Deckies Tornado 112p 38% > 2 Courtlough Lass 95p 27% > 4 Some Lashing 93p 26% | 3 Neverhadadream 29.35 > 4 Some Lashing 2½ 29.52 > 5 Bagatelle ½ 29.56 | ❌ | ❌ |
| 21:38 Sheffield R11 | D2 280m | 1 A Kiss For Luck 116p 47% > 3 Dairyland Amelia 90p 28% > 4 Colliers Brynner 86p 26% | 1 A Kiss For Luck 4/1 > 5 Gallant Taylor 5/6F > 6 Kathy 9/2 | ✅ | ✅ |
| 21:40 Galway R7 | A4 480m | 1 No Nuggets 120p 28% > 3 Glengar Sofia 108p 22% > 6 Hanover Storm 104p 20% | 4 Rock Country 11/2 > 5 Lady Belford 100/30 > 1 No Nuggets 2/1F | ❌ | ❌ |
| 21:42 Limerick R8 | A3 480m | 3 Adamswood Duke 112p 27% > 1 Bright Pickle 107p 24% > 5 Racy Roxy 85p 15% | 2 Ballysloe Tash 29.22 > 3 Adamswood Duke ¾ 29.27 > 5 Racy Roxy 2 29.41 | ❌ | ❌ |
| 21:42 Shelbourne Park R7 | OR 480m | 1 Oakwood Trent 91p 24% > 6 Badminton Folly 87p 22% > 4 Ashwood Ozzy 79p 19% | 5 Barntick Bucko 5/1 > 1 Rallying Billy (Res) 4/1 > 2 Goldmine Diamond 6/4F | ❌ | ❌ |
| 21:43 Sunderland R11 | A5 450m | 1 Moonveen Hijack 105p 23% > 2 Balmoral Ella 104p 23% > 5 Fagans Diva 102p 22% | 4 Dellser King 5/1 > 5 Fagans Diva 7/2 > 1 Moonveen Hijack 13/2 | ❌ | ❌ |
| 10:32 Doncaster R1 | B3 450m | 6 Dark Eddie 125p 37% > 2 Water Diviner 94p 20% > 1 Droopys Trendy 92p 19% | 2 Water Diviner 7/1 > 1 Droopys Trendy 3/1 > 3 Ballinabola Moly 10/3 | ❌ | ✅ |
| 10:48 Doncaster R2 | D2 275m | 1 Romantic Geezer 123p 34% > 6 Makeit Whisper 94p 19% > 2 Grouchos Joe 91p 18% | 1 Romantic Geezer 5/2 > 2 Grouchos Joe 11/2 > 3 Sparks Charm 7/1 | ✅ | ✅ |
| 11:01 Monmore R1 | D4 264m | 4 Tromora Diamond 138p 52% > 1 Anglesey Lola 83p 17% > 6 Slipalong Lotto 82p 17% | 1 Anglesey Lola 7/2 > 2 Flyhigh Cerberus 18/1 > 3 Aero Hamilton 11/10F | ❌ | ✅ |
| 11:04 Doncaster R3 | D3 275m | 3 Thirty Bear 113p 31% > 4 Miss Mini Lulu 107p 28% > 2 Grouchos Eubank 95p 22% | 4 Miss Mini Lulu 6/1 > 3 Thirty Bear 15/8 > 5 Keefill Chilli 5/6F | ❌ | ✅ |
| 11:09 Romford R1 | A7 400m | 4 Yahoo Aoife 106p 36% > 6 Young Bert 87p 25% > 5 Haverhill Ellie 83p 23% | 4 Yahoo Aoife 3/1 > 5 Haverhill Ellie 9/4F > 6 Young Bert 7/2 | ✅ | ✅ |
| 11:18 Monmore R2 | A10 480m | 4 Photo Package 85p 22% > 2 Stormy Bonito 83p 22% > 5 Winterfield Star 79p 20% | 4 Photo Package 2/1 > 6 Longacres Spider 6/1 > 1 Pas Daly 11/4 | ✅ | ✅ |
| 11:21 Doncaster R4 | D1 275m | 2 Skidrow Luna 136p 41% > 1 Annual Mason 112p 25% > 6 China Des 80p 13% | 4 Kanturk Signet 7/4 > 1 Annual Mason EvsF > 2 Skidrow Luna 4/1 | ❌ | ❌ |
| 11:27 Romford R2 | A12 400m | 2 Brandywell Queen 109p 31% > 5 Surely Mad 91p 21% > 6 Swift Kelvin 85p 19% | 6 Swift Kelvin 13/8 > 2 Brandywell Queen 11/10F > 5 Surely Mad 6/1 | ❌ | ✅ |
| 11:34 Monmore R3 | D2 264m | 2 Tullymurry India 105p 25% > 3 Clonearl Swift 101p 23% > 6 Longacres Bertie 96p 21% | 4 Aero Glengar 7/2 > 1 Staffordstownash 4/1 > 3 Clonearl Swift 9/2 | ❌ | ❌ |
| 11:38 Doncaster R5 | D3 275m | 4 Even Stevens 124p 51% > 6 Skirk Mia 108p 37% > 3 Get Away Sadie 55p 13% | 6 Skirk Mia 7/1 > 4 Even Stevens 4/1 > 2 Crystal Freya 6/5J | ❌ | ✅ |
| 11:43 Romford R3 | A11 400m | 4 Hollywood Hustle 104p 29% > 1 Romantic Jade 94p 23% > 2 Underground Debs 79p 17% | 6 Dontkidakidder 11/2 > 5 Mollycoddle 22/1 > 1 Romantic Jade 11/8 | ❌ | ❌ |
| 11:52 Monmore R4 | A8 480m | 4 Blue Jazz 127p 52% > 6 Longacres Fee 77p 19% > 5 Green Road 69p 16% | 6 Longacres Fee 7/4F > 4 Blue Jazz 4/1 > 5 Green Road 9/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | B3 450m | 1 Pulleen Princess 129p 39% > 6 Footfield Nala 87p 17% > 3 Times Are Bad 84p 16% | 6 Footfield Nala 4/1 > 4 Redbrick Gerrard 11/10F > 3 Times Are Bad 15/8 | ❌ | ✅ |
| 12:01 Romford R4 | A7 400m | 6 Holding Suzie 109p 28% > 2 London Lights 91p 20% > 4 Grouchos Panther 83p 17% | 2 London Lights 9/4 > 5 Distant Diana 9/2 > 4 Grouchos Panther 2/1F | ❌ | ✅ |
| 12:09 Monmore R5 | D2 264m | 2 Jayavakno 114p 29% > 3 Paradise Gomez 114p 29% > 6 Kittys Shop 93p 19% | 2 Jayavakno 5/2 > 1 Casino Brody 4/1 > 3 Paradise Gomez 13/8F | ✅ | ✅ |
| 12:12 Doncaster R7 | B2 450m | 2 Limerick Boy 110p 32% > 6 Keefill Bandit 108p 30% > 4 Real Gone Kid 93p 23% | 6 Keefill Bandit 3/1 > 5 Good Fleet 7/4 > 4 Real Gone Kid 8/1 | ❌ | ✅ |
| 12:18 Romford R5 | A4 400m | 3 Pavilion Hoggie 126p 32% > 1 Aminutetooten 103p 20% > 4 Bubbly Queenie 94p 17% | 1 Aminutetooten 6/4F > 6 Droopys Granny 4/1 > 2 My Agne 4/1 | ❌ | ✅ |
| 12:26 Monmore R6 | D3 264m | 5 Hollywell Sky 134p 41% > 6 Longacres Noah 102p 22% > 3 Marsh Mello 84p 15% | 5 Hollywell Sky 11/4 > 6 Longacres Noah 11/4 > 1 Mahomes Magic 13/8F | ✅ | ✅ |
| 12:29 Doncaster R8 | D4 275m | 6 Millhouse Charm 131p 41% > 4 Hawkfield Impact 98p 21% > 2 Crystal Pixie 94p 19% | 6 Millhouse Charm 11/8F > 2 Crystal Pixie 15/8 > 4 Hawkfield Impact 15/8 | ✅ | ✅ |
| 12:34 Romford R6 | S4 575m | 3 Snoopys Star 127p 42% > 4 Aint Bothered 103p 26% > 6 Sunshine Lass 103p 26% | 4 Aint Bothered EvsF > 6 Sunshine Lass 7/1 > 3 Snoopys Star 3/1 | ❌ | ✅ |
| 12:42 Monmore R7 | A7 480m | 3 Newinn Carole 143p 52% > 2 Jenyfromtheblock 87p 17% > 5 Prove Em Wrong 77p 14% | 3 Newinn Carole 5/6F > 2 Jenyfromtheblock 4/1 > 4 Suave Scarlet 11/2 | ✅ | ✅ |
| 12:46 Doncaster R9 | B2 450m | 1 Ruffian Floss 117p 32% > 2 Tommys Flavour 97p 22% > 3 Farney Sums 83p 16% | 3 Farney Sums 9/4 > 6 Canya Queue 7/2 > 1 Ruffian Floss 7/4F | ❌ | ✅ |
| 12:51 Romford R7 | A6 400m | 5 Carlow Road 109p 31% > 2 Roxana 98p 25% > 3 Stormtrooper 76p 16% | 1 Bonfire Bullet 7/2 > 2 Roxana 9/4J > 5 Carlow Road 3/1 | ❌ | ❌ |
| 12:59 Monmore R8 | D4 264m | 6 Alone All Alone 120p 29% > 5 Jayjays Ace 113p 25% > 4 Easy Bubbles 92p 16% | 1 Freedom Spirit 9/2 > 2 Shadow Dash 11/2 > 4 Easy Bubbles 13/8F | ❌ | ❌ |
| 13:03 Doncaster R10 | B4 450m | 3 Zari Sam 112p 29% > 5 Rebel Paris 102p 24% > 4 Easy Guy 96p 22% | 6 Malbay Thor 3/1 > 3 Zari Sam 10/3 > 2 Comer Penny 5/1 | ❌ | ❌ |
| 13:08 Romford R8 | A9 400m | 4 Union Reever 120p 36% > 5 Kingdom Tilly 111p 30% > 6 False Time 72p 14% | 1 Sparkling Katie 7/2 > 4 Union Reever 13/8F > 3 Bubbly Cinders 9/1 | ❌ | ❌ |
| 13:10 Youghal R1 | ON3 480m | 1 Rising Pickles 0p 0% > 2 Cavies Luna 0p 0% > 3 Sweet Honeylucey 0p 0% | 6 Rising Iris 30.23 > 1 Rising Pickles 1½ 30.33 > 3 Sweet Honeylucey 3½ 30.58 | ❌ | ❌ |
| 13:17 Monmore R9 | D3 264m | 2 Beating Statues 120p 29% > 3 Velvet Fernando 104p 21% > 6 Suave Echo 90p 16% | 3 Velvet Fernando 2/1F > 4 Lukey Bee 9/4 > 2 Beating Statues 11/2 | ❌ | ✅ |
| 13:19 Doncaster R11 | B1 450m | 5 Swift Kev 128p 42% > 2 Stoney Bono 111p 30% > 4 Easy Legend 72p 14% | 1 Sandwood Gabby 1/5F > 4 Easy Legend 8/1 > 5 Swift Kev 8/1 | ❌ | ❌ |
| 13:22 Youghal R2 | A3 480m | 2 Witches Adam 114p 33% > 1 Burgess Dream 100p 25% > 4 Slaneyside Bride 88p 20% | 1 Burgess Dream 29.21 > 4 Slaneyside Bride 2 29.35 > 2 Witches Adam 3 29.56 | ❌ | ✅ |
| 13:26 Romford R9 | A4 400m | 2 Undergroundphebs 104p 26% > 5 Up The Fulham 91p 20% > 4 Silvertown Blues 90p 20% | 1 Stouke Henry 15/8F > 4 Silvertown Blues 4/1 > 2 Undergroundphebs 9/4 | ❌ | ❌ |
| 13:33 Monmore R10 | A9 480m | 6 Aero Bassett 99p 34% > 3 Tickets Bang 85p 26% > 4 Holding Fergie 73p 20% | 2 Lady Luck 11/8J > 6 Aero Bassett 3/1 > 4 Holding Fergie (Res) 11/8J | ❌ | ❌ |
| 13:34 Youghal R3 | A5 480m | 2 Moyne Maestro 112p 33% > 6 Shlowdown Ranger 106p 29% > 3 Thorny Wire 92p 22% | 4 Hollyhill Joejoe 30.01 > 3 Thorny Wire nk 30.03 > 2 Moyne Maestro 2 30.17 | ❌ | ❌ |
| 13:42 Romford R10 | A8 400m | 6 Seomra Miska 95p 22% > 1 Velvet Murillo 90p 20% > 5 Old Fort Monaco 89p 20% | 2 Roxys Starlight 9/4F > 1 Velvet Murillo 11/4 > 6 Seomra Miska 11/2 | ❌ | ❌ |
| 13:49 Youghal R4 | A7 480m | 6 Witches Venus 105p 26% > 3 Affane Fanta 94p 21% > 2 Cavies Spike 85p 18% | 2 Cavies Spike 3/1 > 6 Witches Venus 15/8F > 3 Affane Fanta 7/2 | ❌ | ✅ |
| 13:51 Monmore R11 | A9 480m | 4 Swift Jam 99p 28% > 1 Fourpenny Jack 94p 25% > 6 Butterbean 88p 23% | 5 Tell Me Nova 13/2 > 6 Butterbean 4/5F > 1 Fourpenny Jack 5/1 | ❌ | ❌ |
| 13:59 Romford R11 | A8 400m | 6 Ashbury Woody 97p 23% > 3 Showgirl Lola 94p 22% > 1 Jogon Flo Joe 84p 18% | 1 Jogon Flo Joe 5/2F > 3 Showgirl Lola 4/1 > 6 Ashbury Woody 11/4 | ❌ | ✅ |
| 14:07 Monmore R12 | A6 480m | 3 Vampire Vic 100p 27% > 6 Boxing Friends 92p 23% > 1 Green Mans Girl 83p 19% | 6 Boxing Friends 7/4J > 3 Vampire Vic 7/4J > 1 Green Mans Girl 5/1 | ❌ | ✅ |
| 14:08 Youghal R5 | A3 480m | 3 Seaview Ally 124p 32% > 1 Skylight Jacko 101p 20% > 2 Rallying Molly 83p 14% | 3 Seaview Ally 5/2 > 6 Lavish Lady 7/2 > 4 Witches Hum 14/1 | ✅ | ✅ |
| 14:14 Romford R12 | A3 400m | 5 Yahoo Poppy 124p 35% > 3 Essex Crazy 100p 22% > 2 Crystal Cash 97p 21% | 5 Yahoo Poppy 6/4 > 3 Essex Crazy 5/4F > 1 Easy Vegas 5/1 | ✅ | ✅ |
| 14:18 Towcester R1 | B5 460m | 1 Swift Undergo 115p 33% > 4 Lamorna Rudie 108p 28% > 2 Doohoma Sam 77p 15% | 1 Swift Undergo 8/11F > 2 Doohoma Sam 4/1 > 3 Club Lily 9/4 | ✅ | ✅ |
| 14:26 Youghal R6 | A5 480m | 3 Come On Yvonne 118p 31% > 1 Mumhan Jet 84p 16% > 4 Baunfaun Banana 84p 16% | 6 Slaneyside Alex 3/1 > 4 Baunfaun Banana 11/4F > 5 Dellser Sunshine 3/1 | ❌ | ❌ |
| 14:28 Newcastle R1 | A4 480m | 2 Highmeadow Mover 117p 27% > 4 False Step 113p 25% > 5 Greenwell Genuis 100p 19% | 1 Clona Levi 8/1 > 2 Highmeadow Mover 11/8F > 4 False Step 5/1 | ❌ | ❌ |
| 14:38 Towcester R2 | A2 500m | 6 Knockard Joe 122p 41% > 2 Dunbolg Sharon 101p 27% > 1 Faypoint Harlow 77p 17% | 2 Dunbolg Sharon 4/5F > 5 Jacktavern Susie 5/2 > 6 Knockard Joe 11/2 | ❌ | ✅ |
| 14:44 Youghal R7 | S2 297m | 2 Cunnigar Bubbles 120p 28% > 5 Yazia 107p 22% > 4 Marys Wisdom 90p 16% | 2 Cunnigar Bubbles 5/2 > 4 Marys Wisdom 9/4J > 5 Yazia 7/2 | ✅ | ✅ |
| 14:48 Newcastle R2 | A2 480m | 1 Good Teddy 115p 25% > 5 Swift King 108p 22% > 6 Droopys Blondie 102p 20% | 4 Opera Boy 14/1 > 1 Good Teddy 6/4F > 2 Drombeg Angel 10/3 | ❌ | ❌ |
| 14:58 Towcester R3 | A3 500m | 2 Ballymac Minella 125p 43% > 5 Flitwick Trigger 99p 25% > 3 Miss Newbury 88p 21% | 2 Ballymac Minella EvsF > 5 Flitwick Trigger 7/2 > 1 Wee Mac Kate 9/2 | ✅ | ✅ |
| 15:03 Youghal R8 | A7 480m | 3 Beanos Tiara 108p 27% > 6 Carefree Raven 94p 20% > 1 Whitty Mac 92p 20% | 6 Carefree Raven 5/2 > 3 Beanos Tiara 2/1F > 1 Whitty Mac 5/1 | ❌ | ✅ |
| 15:08 Newcastle R3 | A6 480m | 5 A Bit Of Ebony 107p 26% > 1 Vixons Eggshell 100p 22% > 3 Mcdara Julie 88p 18% | 1 Vixons Eggshell 7/4F > 3 Mcdara Julie 11/2 > 4 Lady Of Bebba 9/4 | ❌ | ✅ |
| 15:18 Towcester R4 | D3 270m | 3 Lion King 136p 42% > 2 Vicky Stanicky 98p 20% > 4 Graigues Downey 91p 17% | 2 Vicky Stanicky 4/1 > 5 Tyne View 9/2 > 3 Lion King 5/2J | ❌ | ✅ |
| 15:22 Youghal R9 | A4 480m | 3 Hollyhill Sienna 126p 33% > 2 Hillcrest Bandit 97p 18% > 5 Witches North 88p 16% | 3 Hollyhill Sienna 9/4F > 4 Slaneyside Anna 3/1 > 2 Hillcrest Bandit 4/1 | ✅ | ✅ |
| 15:38 Towcester R5 | B1 460m | 3 Toomevara Sheera 138p 42% > 5 Catunda Faye 110p 24% > 2 Brentfordpenguin 100p 19% | 2 Brentfordpenguin 7/4 > 5 Catunda Faye 9/2 > 1 Ballymac Dashel 15/2 | ❌ | ✅ |
| 15:41 Youghal R10 | A6 480m | 3 In A Moment 111p 27% > 5 Carefree Hoffa 104p 23% > 4 Dower Hurricane 95p 19% | 4 Dower Hurricane 5/2F > 3 In A Moment 3/1 > 2 In Jeopardy 11/4 | ❌ | ✅ |
| 15:48 Newcastle R5 | A5 480m | 6 Swift Becca 108p 25% > 4 Blackhouse Jean 102p 22% > 1 Hollyhope Lilly 85p 16% | 3 Cals Thunder 4/1 > 2 Wanted Bocko 3/1 > 4 Blackhouse Jean 6/1 | ❌ | ❌ |
| 15:58 Towcester R6 | S2 712m | 6 Ashway Marshy 143p 52% > 2 Ballycowen Lil 106p 25% > 4 Glencoe Queen 85p 16% | 2 Ballycowen Lil 3/1 > 3 Distant Dahlia 4/1 > 6 Ashway Marshy 7/2 | ❌ | ✅ |
| 15:59 Youghal R11 | A7 480m | 4 Caireal Gold 121p 31% > 6 Joyces Melody 112p 26% > 2 Lucky Steen 77p 13% | 3 Hollyhill Verona 4/1 > 2 Lucky Steen 5/1 > 4 Caireal Gold 15/8F | ❌ | ❌ |
| 16:18 Towcester R7 | D5 270m | 1 Grayroy Duke 120p 29% > 4 Sweet Blackbird 108p 23% > 2 Klassical Hoffa 103p 21% | 2 Klassical Hoffa EvsF > 6 Tolpuddleduchess 25/1 > 3 Gentleman Thief 2/1 | ❌ | ✅ |
| 16:18 Youghal R12 | A4 480m | 6 Witches Addis 112p 26% > 5 Serens Sonic 98p 20% > 3 Glenfinn Paddy 91p 17% | 5 Serens Sonic 2/1F > 6 Witches Addis 5/2 > 4 Ashville Gem 100/30 | ❌ | ✅ |
| 16:28 Newcastle R7 | A2 480m | 5 A Bit Of Betty 125p 29% > 1 Bonnie Sues Luck 120p 26% > 6 Wraysbury Shadow 104p 19% | 5 A Bit Of Betty 11/4 > 2 Greenwell Crazy 5/2F > 6 Wraysbury Shadow 10/3 | ✅ | ✅ |
| 16:37 Youghal R13 | A6 480m | 2 Witches Giza 123p 32% > 1 Slaheny Steeple 114p 27% > 3 Caireal Fire 81p 14% | 4 Canvas Gold 5/1 > 1 Slaheny Steeple 6/5F > 3 Caireal Fire 5/2 | ❌ | ❌ |
| 16:38 Towcester R8 | A8 500m | 3 Runlike Skippy 128p 41% > 4 Homebound Blanko 109p 28% > 6 Blue Sensation 81p 16% | 1 Sapphire Wolf 9/2 > 3 Runlike Skippy 2/1J > 4 Homebound Blanko 4/1 | ❌ | ❌ |
| 16:48 Newcastle R8 | A7 480m | 6 Strictly Vito 119p 31% > 1 Alnwick Abby 103p 23% > 5 Erebor 90p 17% | 2 Bullyz Boy 3/1 > 6 Strictly Vito 13/8F > 1 Alnwick Abby 9/2 | ❌ | ❌ |
| 16:58 Towcester R9 | B3 460m | 5 Loher Mag 118p 32% > 2 Romeo Big Shot 108p 26% > 3 Barbara 83p 16% | 6 Flitwick Del Boy 17/2 > 1 Salthill Joker 13/8F > 2 Romeo Big Shot 8/1 | ❌ | ❌ |
| 17:08 Newcastle R9 | A1 480m | 5 Elena The Best 152p 89% > 3 Slingshot Louie 48p 11% > 2 Zenith Tanju 0p 0% | 2 Zenith Tanju 4/5F > 5 Elena The Best 12/1 > 6 Zenith Duke 3/1 | ❌ | ✅ |
| 17:18 Towcester R10 | A5 500m | 1 Railwayclub Bob 98p 24% > 5 Adamant Hawk 98p 23% > 2 Dunbolg Grove 91p 21% | 5 Adamant Hawk 4/1 > 1 Railwayclub Bob 11/4 > 3 Unlikely Sadie 4/1 | ❌ | ✅ |
| 17:24 Newcastle R10 | A8 480m | 1 Brickkiln Matty 99p 27% > 5 Alnwick Louise 94p 25% > 2 In The Bunker 93p 24% | 3 Trusted Ally 11/8F > 5 Alnwick Louise 10/3 > 1 Brickkiln Matty 9/1 | ❌ | ❌ |
| 17:30 Central Park R1 | A2 491m | 2 Mydras Supreme 133p 32% > 1 Capel Icon 121p 25% > 6 Windsor Times 110p 20% | 2 Mydras Supreme 5/2 > 1 Capel Icon 6/5F > 3 Hot Jackie 6/1 | ✅ | ✅ |
| 17:36 Towcester R11 | A1 500m | 1 Roanna Sharp 117p 27% > 2 Cul Na Braithre 114p 25% > 6 Jazzy Soul 88p 15% | 1 Roanna Sharp 11/4F > 2 Cul Na Braithre 3/1 > 3 Dunbolg Formula 3/1 | ✅ | ✅ |
| 17:43 Newcastle R11 | A7 480m | 1 Woe Colette 105p 26% > 6 Lexis Bullet 92p 20% > 4 Blackhouse Bobby 92p 20% | 6 Lexis Bullet 13/2 > 4 Blackhouse Bobby 3/1 > 3 Wraysbury Pearl 11/10F | ❌ | ✅ |
| 17:47 Star Pelaw R1 | A2 435m | 5 Tromora Grace 129p 31% > 1 Popper Jon 114p 23% > 4 Mcdara Bella 108p 20% | 6 Mitches Marra 9/2 > 3 Tromora Sweetie 5/2 > 1 Popper Jon 13/8F | ❌ | ❌ |
| 17:50 Central Park R2 | D3 277m | 1 Princess Pipsie 113p 30% > 3 Scilly Willow 102p 24% > 2 Winnet The Pooh 88p 18% | 4 Insane Jonny 6/5F > 6 Harlequin Messi 11/2 > 2 Winnet The Pooh 15/2 | ❌ | ❌ |
| 17:55 Towcester R12 | D4 270m | 1 Miss Monaco 135p 37% > 4 Hitthelids Romeo 97p 18% > 6 St Edmunds Steve 96p 17% | 3 Septimus 4/1 > 1 Miss Monaco 5/2F > 6 St Edmunds Steve 4/1 | ❌ | ❌ |
| 18:01 Newcastle R12 | A5 480m | 4 Trinity Coco 97p 20% > 1 Fine By Me 97p 20% > 2 Trevorfoot 95p 19% | 1 Fine By Me 4/1 > 4 Trinity Coco 7/4F > 6 Strictly Alijaz 5/2 | ❌ | ✅ |
| 18:04 Star Pelaw R2 | OR 245m | 5 Westfield Sorrel 126p 63% > 2 Westfield Basil 85p 28% > 4 Lincoln Sonnet 29p 9% | 5 Westfield Sorrel EvsF > 2 Westfield Basil 7/2 > 4 Lincoln Sonnet 14/1 | ✅ | ✅ |
| 18:06 Hove R1 | A4 500m | 6 Millers Gem 106p 27% > 1 Clairekeith Jago 104p 26% > 4 Fastlane Reg 100p 24% | 1 Clairekeith Jago 5/4F > 2 Miss Internet 7/2 > 3 As Happy As Bryn 5/1 | ❌ | ✅ |
| 18:10 Central Park R3 | A3 491m | 3 Noire Bella 111p 29% > 2 Carrick Ole 92p 20% > 5 Notorious Sue 89p 19% | 2 Carrick Ole 10/11F > 3 Noire Bella 4/1 > 5 Notorious Sue 5/1 | ❌ | ✅ |
| 18:11 Doncaster R12 | OR 275m | 5 Vair Misinformed 36p 60% > 4 Caseys Oisin 16p 40% > 1 Hollyhill Sandy 0p 0% | 2 Lightfoot Elle 11/8F > 1 Hollyhill Sandy 9/2 > 3 Shots Fired 7/2 | ❌ | ❌ |
| 18:14 Monmore R13 | D4 264m | 3 Winterfield Dot 119p 37% > 1 Hawkfield Bionic 114p 33% > 6 Mucky Danno 96p 23% | 4 Fawntastic 17/2 > 3 Winterfield Dot 5/1 > 1 Hawkfield Bionic 5/4F | ❌ | ❌ |
| 18:20 Nottingham R1 | A3 500m | 4 Crafty Merino 118p 29% > 3 Darley Fatty 103p 21% > 1 Blackfriars Buzz 98p 19% | 5 After That 17/2 > 1 Blackfriars Buzz 14/1 > 6 Hillend Maise 5/1 | ❌ | ❌ |
| 18:21 Star Pelaw R3 | OR 245m | 1 Violets Girl 0p 0% > 2 Glengar Onyx 0p 0% > 3 Burgess Siun 0p 0% | 5 Jaydee Baby 9/4 > 6 Favourite Rogue 10/11F > 2 Glengar Onyx 5/1 | ❌ | ❌ |
| 18:26 Hove R2 | A11 500m | 3 Fwesh Julie Rose 99p 25% > 6 Reefer Madness 91p 22% > 2 Riambo Rocket 80p 18% | 6 Reefer Madness 5/6F > 3 Fwesh Julie Rose 6/1 > 1 Annie Eva Afta 15/2 | ❌ | ✅ |
| 18:29 Doncaster R13 | OR 275m | 6 Roanna Nena 115p 40% > 1 Grovenor Sophie 77p 19% > 3 No Dreamers 68p 16% | 3 No Dreamers 4/1 > 5 Mossend Brute 5/2 > 6 Roanna Nena EvsF | ❌ | ✅ |
| 18:30 Central Park R4 | OR 277m | 6 Swithins Woolie 118p 34% > 2 Nightingale Crew 100p 23% > 3 Crossbar 83p 17% | 6 Swithins Woolie 6/4 > 1 Deelish Lady 5/1 > 2 Nightingale Crew 11/8F | ✅ | ✅ |
| 18:34 Monmore R14 | OR 264m | 1 Chickys Sally 0p 0% > 2 Battery Jack 0p 0% > 4 Allowdale Risoto 0p 0% | 4 Allowdale Risoto 11/10F > 1 Chickys Sally 10/3 > 5 Cashin Alvin 10/3 | ❌ | ✅ |
| 18:38 Nottingham R2 | B4 480m | 1 Tally Ho Molly 145p 69% > 2 Dower Holly 76p 18% > 5 Mind The Dresser 62p 13% | 4 Vair Twinkletoes 6/4F > 1 Tally Ho Molly 4/1 > 6 Worra Babe 10/1 | ❌ | ❌ |
| 18:39 Star Pelaw R4 | A5 435m | 2 Am The Gaffer 122p 39% > 4 Catunda Leo 116p 35% > 3 Easy Kentucky 83p 18% | 3 Easy Kentucky 9/2 > 2 Am The Gaffer 6/5F > 1 Hells Babe 8/1 | ❌ | ✅ |
| 18:42 Romford R13 | A10 400m | 2 Noreason Jess 95p 23% > 3 Abel Mabel 92p 22% > 6 Fastlane Frankie 89p 21% | 2 Noreason Jess 4/1 > 3 Abel Mabel 9/2 > 6 Fastlane Frankie 9/2 | ✅ | ✅ |
| 18:46 Doncaster R14 | OR 483m | 6 Stitch Smurph 84p 41% > 5 Grumpy Jacko 72p 31% > 2 Corcass Ranger 50p 20% | 5 Grumpy Jacko 5/1 > 4 Sandwood Annie 11/2 > 6 Stitch Smurph 11/8F | ❌ | ✅ |
| 18:46 Hove R3 | A11 500m | 5 Gert Lush 95p 27% > 2 Spot On Cheeks 90p 25% > 3 Butterbridge Fiz 86p 23% | 5 Gert Lush 13/2 > 3 Butterbridge Fiz 6/5F > 1 Speed Time 5/1 | ✅ | ✅ |
| 18:50 Central Park R5 | OR 491m | 5 Droopys Weaver 141p 44% > 3 Insane Cuddles 112p 25% > 4 Butterbridge Seb 93p 17% | 3 Insane Cuddles 7/1 > 1 Stradbally Tj 9/4 > 5 Droopys Weaver 13/8F | ❌ | ✅ |
| 18:54 Monmore R15 | OR 480m | 2 Sams Magic 101p 34% > 4 Venetian Jojo 83p 24% > 6 Velvet Harper 57p 14% | 5 Magical Faye 14/1 > 1 Strike It Skye 2/5F > 2 Sams Magic 3/1 | ❌ | ❌ |
| 18:56 Star Pelaw R5 |  435m | 3 The Other Cruz 67p 46% > 2 Cockney Summer 28p 21% > 6 Savanabetgoodwin 24p 19% | 6 Savanabetgoodwin 4/11F > 1 Razldazl Barkley 9/4 > 3 The Other Cruz 7/1 | ❌ | ✅ |
| 18:58 Nottingham R3 | A6 500m | 6 Bub Huddy 126p 35% > 5 Bradley Banana 103p 23% > 2 Swift Cortez 68p 11% | 3 Platinum Lark 15/8F > 6 Bub Huddy 6/1 > 2 Swift Cortez 11/4 | ❌ | ❌ |
| 19:00 Thurles R1 | A5 480m | 6 Falcon Park 129p 36% > 1 Whizzing Meg 104p 22% > 5 My Mother Said 80p 14% | 3 Dafairatshinrone 29.62 > 2 Code Emily 2½ 29.79 > 1 Whizzing Meg hd 29.80 | ❌ | ❌ |
| 19:02 Romford R14 | A7 400m | 4 Dans Peach 123p 36% > 1 Tip Top Niamh 116p 31% > 6 Da Capsule 78p 15% | 6 Da Capsule 7/2 > 4 Dans Peach 15/8 > 5 Barkingmad Ozzie 14/1 | ❌ | ✅ |
| 19:04 Doncaster R15 | OR 450m | 2 Millhill May 135p 46% > 1 Tromora Cross 111p 29% > 6 Cockneys Zachery 54p 9% | 1 Tromora Cross 6/5F > 3 Redbrick Asp 5/1 > 6 Cockneys Zachery 5/1 | ❌ | ✅ |
| 19:06 Hove R4 | D1 285m | 5 Seefin Dot 125p 32% > 2 Millbank Buster 121p 30% > 4 Avarua Herbie 96p 18% | 2 Millbank Buster 9/4 > 4 Avarua Herbie 9/2 > 5 Seefin Dot 7/2 | ❌ | ✅ |
| 19:08 Yarmouth R1 | D2 277m | 6 Romantic Jack 134p 35% > 4 Nothing Less 98p 17% > 1 Two Slip Jigs 84p 13% | 5 Drombeg Lyra 9/2 > 3 Stormy Neymar 11/8F > 1 Two Slip Jigs 6/1 | ❌ | ❌ |
| 19:10 Central Park R6 | OR 277m | 6 Front Risk 136p 89% > 3 Stophers Spirit 30p 11% > 1 King Deano 0p 0% | 6 Front Risk 6/5 > 5 Proud Warrior 9/1 > 2 False Arrest 11/10F | ✅ | ✅ |
| 19:14 Monmore R16 | OR 480m | 5 Datona Vamoose 105p 47% > 2 Aero Tempo 89p 34% > 6 Vixons Fin 60p 19% | 6 Vixons Fin 2/5F > 2 Aero Tempo 7/2 > 3 Pappa Gallo 28/1 | ❌ | ✅ |
| 19:14 Star Pelaw R6 | OR 245m | 6 Foulkscourt Bono 124p 63% > 3 Kilshenane Diva 72p 22% > 1 Fruity Flyer 50p 14% | 6 Foulkscourt Bono 4/5F > 4 Singalong Hazel 7/2 > 1 Fruity Flyer 16/1 | ✅ | ✅ |
| 19:15 Thurles R2 | A1 521m | 4 Coolroo Jet 65p 31% > 6 Code Dakota 48p 22% > 3 Gortkelly Love 22p 13% | 4 Coolroo Jet 31.27 > 2 Oriental Moon ½ 31.30 > 5 Group Silverstar 1 31.37 | ✅ | ✅ |
| 19:18 Nottingham R4 | A2 500m | 4 Worra Cuddle 128p 31% > 2 Mongys Tiger 126p 30% > 3 Saleen Swan 87p 14% | 2 Mongys Tiger 7/2 > 5 Hollyhill Bullet 13/2 > 1 Ballymac Otti 6/1 | ❌ | ✅ |
| 19:22 Romford R15 | A3 400m | 1 Pin Point 108p 27% > 6 Kilara Zach 107p 27% > 3 Good Striker 90p 19% | 4 Lil Bo Beep 4/1 > 6 Kilara Zach 4/1 > 1 Pin Point 4/1 | ❌ | ❌ |
| 19:24 Doncaster R16 | OR 450m | 5 Terrys Belle 110p 34% > 6 Grovenor Ozzy 93p 24% > 3 Coonough Scobie 80p 19% | 6 Grovenor Ozzy 11/10F > 4 Butterbride Fiz 11/4 > 5 Terrys Belle 9/2 | ❌ | ✅ |
| 19:25 Sheffield R1 | A2 500m | 4 Honour Vacation 128p 36% > 2 Slippy Keith 109p 24% > 5 Honour Secret 84p 15% | 2 Slippy Keith 6/4F > 4 Honour Vacation 9/4 > 3 Small Fun 5/1 | ❌ | ✅ |
| 19:25 Yarmouth R2 | A4 462m | 4 Essjay Whisper 128p 33% > 5 Mystical Otis 113p 25% > 3 Rapido Camilla 77p 12% | 5 Mystical Otis 3/1 > 4 Essjay Whisper 9/4F > 6 Ballycowen Harry 7/1 | ❌ | ✅ |
| 19:26 Hove R5 | OR 500m | 3 Blanca Bullet 152p 64% > 1 Ballydoyle Eile 81p 16% > 5 Burrows Fizz 81p 15% | 5 Burrows Fizz 10/3 > 1 Ballydoyle Eile 11/4 > 2 Clairkeith Candy 9/1 | ❌ | ✅ |
| 19:30 Central Park R7 | OR 491m | 1 Coppice Dakota 123p 51% > 3 Shes A Gooner 83p 23% > 2 Gothic Abbess 59p 14% | 2 Gothic Abbess 4/1 > 5 Punk Rock Rose 8/1 > 3 Shes A Gooner 15/8F | ❌ | ✅ |
| 19:30 Thurles R3 | A5 480m | 3 Cabra Kim 112p 28% > 1 Tourniquet 92p 19% > 6 Encanto 91p 18% | 6 Encanto 29.33 > 5 Code Bella ½ 29.36 > 1 Tourniquet 5 29.71 | ❌ | ✅ |
| 19:31 Star Pelaw R7 | D2 245m | 6 Mitches Cocker 133p 36% > 5 Statsman 101p 19% > 4 Lucy Jay 82p 13% | 6 Mitches Cocker 2/1F > 4 Lucy Jay 14/1 > 3 Meenagh Milan 9/4 | ✅ | ✅ |
| 19:34 Monmore R17 | OR 630m | 1 Beatties Shelby 102p 71% > 6 Ballymac Axel 30p 17% > 5 Gruszka 16p 13% | 1 Beatties Shelby 5/6F > 6 Ballymac Axel 11/10 > 3 Rallying Cash 14/1 | ✅ | ✅ |
| 19:35 Waterford R1 | ON2 480m | 1 Bogger Phoebe 0p 0% > 2 Crunchy Roll 0p 0% > 3 Bowes Hill Syd 0p 0% | 4 Hollywell Swift 5/2 > 5 Toker Claire 2/1 > 2 Crunchy Roll 3/1 | ❌ | ❌ |
| 19:38 Nottingham R5 | A1 500m | 4 Hardy Bucko 135p 36% > 5 Wynwuff 101p 18% > 2 Judes Law 89p 14% | 2 Judes Law 7/2 > 1 Bandit Outlaw 8/1 > 3 Mossrich Mossy 9/2 | ❌ | ✅ |
| 19:39 Limerick R1 | A4 526m | 3 Knockbawn Lizzie 16p 18% > 1 Bling Bling Mint 15p 18% > 2 Bright Malachi 12p 17% | 1 Bling Bling Mint 31.91 > 3 Knockbawn Lizzie 2 32.05 > 5 Fast Fit Holly 3 32.26 | ❌ | ✅ |
| 19:40 Sheffield R2 | D4 280m | 3 Dromrich Penny 132p 42% > 1 Ronpauls Lass 98p 21% > 2 Drumdoit Sarabi 91p 18% | 1 Ronpauls Lass EvsF > 5 Hardy Devil 6/1 > 2 Drumdoit Sarabi 4/1 | ❌ | ✅ |
| 19:41 Yarmouth R3 | D3 277m | 2 Blackrose Blue 124p 33% > 6 Cape Exile 113p 26% > 5 Radical Bear 103p 21% | 2 Blackrose Blue 15/8 > 6 Cape Exile 11/10F > 5 Radical Bear 4/1 | ✅ | ✅ |
| 19:42 Doncaster R17 | OR 450m | 5 Keefill Bingo 64p 47% > 6 Caseys Jarod 35p 26% > 3 Kuma Safran 0p 13% | 5 Keefill Bingo 6/4 > 3 Kuma Safran 7/2 > 2 Droopys Role 5/6F | ✅ | ✅ |
| 19:42 Romford R16 | A5 400m | 1 Underground Ruby 102p 26% > 2 Kingsroad Rocket 99p 25% > 3 My Sweet Boy 92p 22% | 3 My Sweet Boy 7/1 > 4 Bumble Gus 11/2 > 1 Underground Ruby 11/10F | ❌ | ✅ |
| 19:45 Lifford R1 | S4 297m | 3 Eager Marty 128p 39% > 1 Feret Jet 113p 29% > 5 Dungannon Harry 94p 20% | 5 Dungannon Harry 17.61 > 6 Lacken Eagle 2½ 17.78 > 3 Eager Marty 2¾ 17.98 | ❌ | ✅ |
| 19:45 Thurles R4 | A4 480m | 6 Oh There Joy 112p 29% > 1 Cloneen Oscar 112p 29% > 2 Try Again Ruby 96p 21% | 4 Gealltanas Alex 29.14 > 1 Cloneen Oscar ½ 29.17 > 5 Florida Major 3 29.38 | ❌ | ❌ |
| 19:46 Hove R6 | A1 500m | 1 Droopys Invent 150p 87% > 4 No Jockey Needed 56p 13% > 2 Carrigoon Milo 0p 0% | 1 Droopys Invent 13/8F > 3 Dereks Legend 11/1 > 2 Carrigoon Milo 3/1 | ✅ | ✅ |
| 19:46 Tralee R1 | A9 480m | 3 Oh No Bonnie 44p 100% > 1 Ardrahan Hi Way 0p 0% > 2 Confident Tara 0p 0% | 4 West Milford 4/6F > 1 Ardrahan Hi Way EVS > 5 Tan Hill Taylor 2/1 | ❌ | ❌ |
| 19:50 Central Park R8 | OR 664m | 3 Droopys Topnotch 102p 73% > 2 Quivers Cassie 30p 17% > 1 Bluebells Looker 0p 10% | 1 Bluebells Looker 2/9F > 3 Droopys Topnotch 9/2 > 5 Poppadom Tom 16/1 | ❌ | ✅ |
| 19:50 Dundalk R1 | S2 366m | 4 Hallies Ozark 123p 45% > 5 Noahs Cashout 83p 20% > 3 Marks Mystery 79p 19% | 2 Gizmo Rocky 21.60 > 5 Noahs Cashout 1½ 21.70 > 6 Darraghs Cashout 1¾ 21.83 | ❌ | ❌ |
| 19:50 Mullingar R1 | A4 480m | 6 Horseleap Lilly 116p 29% > 1 Granree Janey 105p 23% > 4 Thin Izzy 99p 20% | 6 Horseleap Lilly 5/4 > 5 Clonkeen Rob 4/1 > 2 Ratava EvsF | ✅ | ✅ |
| 19:50 Waterford R2 | A3 503m | 1 Fagans Bianco 26p 24% > 3 Rains Benny Boy 16p 20% > 2 Banagher Angie 16p 19% | 1 Fagans Bianco EvsF > 4 Gymstar Jimball 2/1 > 5 Almighty Pete 5/2 | ✅ | ✅ |
| 19:51 Star Pelaw R8 | OR 590m | 5 Wanganui Wanda 103p 56% > 3 Triple Upgrade 63p 25% > 1 Fruity Helper 24p 12% | 3 Triple Upgrade 4/6F > 6 Droopys Verdict 9/2 > 1 Fruity Helper 8/1 | ❌ | ✅ |
| 19:53 Cork R1 | ON3 480m | 3 Lemon Lors 119p 28% > 1 Rosstemple Ted 108p 22% > 6 Pink Pony Pup 98p 18% | 3 Lemon Lors 4/5F > 2 Ferryforth Flora 10/1 > 1 Rosstemple Ted 3/1 | ✅ | ✅ |
| 19:54 Monmore R18 | OR 480m | 6 Whisky Hunter 135p 51% > 1 Son Of Athena 73p 15% > 2 Aero Hope 62p 12% | 4 Cashin Nell 9/2 > 3 Velvet Isabelle 10/1 > 1 Son Of Athena 6/5F | ❌ | ❌ |
| 19:55 Sheffield R3 | A1 500m | 3 Superb Morning 150p 58% > 2 Good Molly 88p 17% > 1 Swift Mega 84p 16% | 1 Swift Mega 11/4 > 4 Coleridge Rudi 11/2 > 5 Blue Danube 6/1 | ❌ | ✅ |
| 19:57 Limerick R2 | A3 480m | 5 Roscomroe Ruban 117p 31% > 2 Asiam Awesome 107p 26% > 3 Tyrap Duke 98p 21% | 3 Tyrap Duke 28.85 > 4 Rockmount Kismet 3 29.06 > 5 Roscomroe Ruban 1½ 29.16 | ❌ | ✅ |
| 19:58 Doncaster R18 | OR 483m | 3 Droopys Trigger 129p 48% > 2 Snazzy Bolger 99p 27% > 4 Headford Asher 66p 14% | 3 Droopys Trigger 5/1 > 5 Magical Supreme 2/1 > 2 Snazzy Bolger 6/4F | ✅ | ✅ |
| 19:58 Nottingham R6 | A2 500m | 4 Jet Gunner 131p 35% > 2 Platinumsunshine 97p 18% > 3 Pennylane Ya Ya 90p 15% | 2 Platinumsunshine 2/1F > 3 Pennylane Ya Ya 7/2 > 6 Maree Solano 11/2 | ❌ | ✅ |
| 19:59 Yarmouth R4 | A3 462m | 5 Hunsdon Major 143p 45% > 4 Laugh Alot 117p 26% > 2 Ashwood Tuono 71p 11% | 4 Laugh Alot 6/5F > 3 Moneypoint Band 3/1 > 2 Ashwood Tuono 9/2 | ❌ | ✅ |
| 20:00 Lifford R2 | A3 480m | 2 Train Magic 108p 30% > 6 Youanmeboth 94p 23% > 3 Neon Storm 82p 18% | 3 Neon Storm 28.83 > 6 Youanmeboth 6¾ 29.30 > 4 False Deal 2½ 29.48 | ❌ | ✅ |
| 20:00 Thurles R5 | A4 480m | 3 Carneys Firmino 114p 29% > 4 Giddyup Cash 106p 25% > 5 Rathfalla Swift 97p 21% | 5 Rathfalla Swift 28.83 > 4 Giddyup Cash 5 29.18 > 1 Ballymackie hd 29.19 | ❌ | ✅ |
| 20:01 Tralee R2 | S6 297m | 5 Ballyverry Fly 135p 50% > 4 Toremore Iris 95p 23% > 1 Supersonic Pete 86p 19% | 2 Imported 2/1 > 1 Supersonic Pete 4/1 > 6 Oak Cabra 4/1 | ❌ | ❌ |
| 20:02 Romford R17 | A11 400m | 4 Underground Bell 106p 29% > 5 Run Away Terry 94p 23% > 6 Yahoo Elsie 76p 16% | 3 Pouldarrig Beaut 10/3 > 5 Run Away Terry 9/2 > 4 Underground Bell 11/8F | ❌ | ❌ |
| 20:03 Shelbourne Park R1 | A1 480m | 1 Bricken Sober 107p 36% > 2 Dippy 101p 32% > 4 Omey Fog 67p 16% | 2 Dippy 4/1 > 1 Bricken Sober 7/4F > 5 Ballintine Wild 4/1 | ❌ | ✅ |
| 20:05 Dundalk R2 | S5 366m | 6 Country Hunter 104p 31% > 3 Bruces Cure 103p 30% > 5 Blueview Ruby 98p 27% | 1 Swift Zachery 22.05 > 2 Quare Battle 1¾ 22.17 > 4 Wichita Star ¾ 22.22 | ❌ | ❌ |
| 20:05 Mullingar R2 | ON2 480m | 1 Micklem Nando 0p 0% > 2 Hanstown Dion 0p 0% > 3 Flutter Fairy 0p 0% | 3 Flutter Fairy 1/2F > 6 Gorgina 6/4 > 2 Hanstown Dion 2/1 | ❌ | ✅ |
| 20:06 Hove R7 | OR 500m | 4 Burrows Charm 122p 47% > 1 Avarua Zlatan 103p 33% > 3 Tea For Me 52p 12% | 1 Avarua Zlatan 4/6F > 5 Blarney Roy 5/1 > 3 Tea For Me 4/1 | ❌ | ✅ |
| 20:08 Cork R2 | ON3 480m | 5 Sportsmans Dice 145p 39% > 3 Clongeel Galaxy 123p 25% > 4 Mylasthurrah 100p 16% | 3 Clongeel Galaxy 6/4J > 1 Citizen Singer 3/1 > 2 Ferryforth Grace 3/1 | ❌ | ✅ |
| 20:08 Waterford R3 | ON2 480m | 3 Pappys Peregrine 149p 44% > 4 Bogger Chappie 100p 16% > 6 Here Comes Ace 94p 14% | 4 Bogger Chappie 2/1 > 1 Geneva Puma 5/1 > 3 Pappys Peregrine 2/5F | ❌ | ✅ |
| 20:09 Star Pelaw R9 | IV 435m | 2 Here Comes Bob 6p 100% > 1 Rapido Benny 0p 0% > 3 Loxleys Ace 0p 0% | 1 Rapido Benny 13/8F > 6 Clonlost Dexter 9/4 > 3 Loxleys Ace 11/2 | ❌ | ✅ |
| 20:10 Central Park R9 | OR3 491m | 3 Ballymac Blanco 139p 37% > 2 Alright Bullet 115p 23% > 6 Watcha Gotcookin 101p 17% | 3 Ballymac Blanco 11/8F > 6 Watcha Gotcookin 7/4 > 2 Alright Bullet 9/4 | ✅ | ✅ |
| 20:10 Sheffield R4 | IT 500m | 1 Devs Hannah 0p 0% > 2 Coleridge Hunter 0p 0% > 3 Fabulous Rey 0p 0% | 3 Fabulous Rey 7/4 > 1 Devs Hannah 3/1 > 5 Fabulous Tamiko 6/1 | ❌ | ✅ |
| 20:14 Monmore R19 | OR 480m | 1 Anglesey Milo 141p 42% > 2 Moanteen Hatton 90p 15% > 3 Vixons Hitman 84p 14% | 4 Annual Bucko 4/1 > 1 Anglesey Milo 6/4F > 3 Vixons Hitman 7/1 | ❌ | ❌ |
| 20:15 Lifford R3 | S3 297m | 6 Do It Bluff 108p 28% > 3 Drveen Pump 96p 21% > 5 That Man 87p 18% | 4 Mallogs Wallen 17.72 > 3 Drveen Pump 1 17.79 > 5 That Man 2 17.93 | ❌ | ❌ |
| 20:15 Limerick R3 | A3 503m | 6 Malbay Mel 75p 35% > 5 Mojoe Express 49p 21% > 1 Highview Elegant 17p 11% | 6 Malbay Mel 6/4F > 1 Highview Elegant 5/1 > 3 Snuggie Dash 5/1 | ✅ | ✅ |
| 20:15 Thurles R6 | A6 480m | 3 Cabra Kostas 131p 39% > 2 Giddyup Dash 100p 21% > 4 Millsy 83p 15% | 6 Lonesome Day 29.57 > 3 Cabra Kostas 3 29.78 > 2 Giddyup Dash 2 29.92 | ❌ | ❌ |
| 20:16 Doncaster R19 | OR 483m | 1 Move Over Ellie 93p 36% > 3 Headford Megan 85p 31% > 5 Wachovia Clown 62p 20% | 3 Headford Megan 8/13F > 1 Move Over Ellie 2/1 > 5 Wachovia Clown 6/1 | ❌ | ✅ |
| 20:16 Tralee R3 | A8 480m | 6 Confident Cutie 137p 87% > 1 Lilys Snowdrop 41p 13% > 2 Fast Hurler 0p 0% | 4 Earls Galaxy EvsF > 5 Ardrahan Savvy 6/4 > 6 Confident Cutie 2/1 | ❌ | ❌ |
| 20:17 Yarmouth R5 | A2 462m | 5 Emers Honeybee 126p 43% > 3 Infortherun 107p 29% > 2 Decoy Harper 71p 14% | 3 Infortherun 11/4 > 4 Alfies Lad 6/1 > 1 Droopys Mamie 5/1 | ❌ | ✅ |
| 20:18 Nottingham R7 | A6 500m | 5 Silverwing 100p 22% > 6 Plaza Kathleen 97p 21% > 4 Loco Les 91p 19% | 2 Slipalong Mai EvsF > 3 Swift Sale 11/2 > 6 Plaza Kathleen 11/2 | ❌ | ❌ |
| 20:18 Shelbourne Park R2 | OR 320m | 5 Ridgemount Sky 135p 57% > 1 Stonepark Browne 96p 26% > 4 Carrick Bruno 46p 10% | 2 Bomber Nina 4/1 > 5 Ridgemount Sky 100/30 > 4 Carrick Bruno 5/1 | ❌ | ❌ |
| 20:20 Dundalk R3 | ON2 366m | 3 Fair Machine 104p 27% > 5 Newinn Pickles 103p 27% > 1 Meenagh Maybe 88p 20% | 3 Fair Machine 21.48 > 1 Meenagh Maybe 1½ 21.58 > 5 Newinn Pickles 2½ 21.76 | ✅ | ✅ |
| 20:20 Mullingar R3 | ON2 480m | 4 Some Bassett 121p 26% > 2 Bold 113p 22% > 1 Knockmant Luna 112p 22% | 3 Gallant Oscar 4/1 > 6 Wee Ava 4/5F > 2 Bold 5/2 | ❌ | ❌ |
| 20:22 Romford R18 | S4 575m | 2 Derrygrath Lisa 137p 51% > 4 Swabys Romily 96p 23% > 1 Hollywood Lilly 81p 17% | 1 Hollywood Lilly 9/4 > 3 Ten Pound 11/1 > 2 Derrygrath Lisa 1/2F | ❌ | ✅ |
| 20:24 Cork R3 | S2 302m | 1 Ballymoon Rose 154p 59% > 4 Bluejohnnyblue 105p 22% > 2 Brandy Snout 71p 11% | 1 Ballymoon Rose 5/4F > 4 Bluejohnnyblue 5/2 > 5 Kerryroad Tulip 4/1 | ✅ | ✅ |
| 20:25 Sheffield R5 | IT 500m | 1 Good Hermes 0p 0% > 2 Catunda Tyson 0p 0% > 4 Fabulous Ellen 0p 0% | 4 Fabulous Ellen 5/2 > 2 Catunda Tyson 9/4 > 5 Fabulous Islay 10/3 | ❌ | ✅ |
| 20:25 Waterford R4 | A7 480m | 3 Nametab Horus 139p 87% > 1 Southwood Sally 42p 13% > 2 Theres A Bigun 0p 0% | 3 Crash Bang Kobe (Res) 5/4F > 2 Theres A Bigun 2/1 > 1 El Prado (Res) 5/1 | ✅ | ✅ |
| 20:26 Hove R8 | D2 285m | 6 Guzzler 140p 82% > 1 Makeyamindup 63p 18% > 2 Perfect Sense 0p 0% | 1 Makeyamindup 5/4 > 6 Guzzler 8/11F > 5 Kamikaze Daisy 16/1 | ❌ | ✅ |
| 20:26 Star Pelaw R10 | A4 435m | 2 Dower Skippy 126p 44% > 5 Untold Flare 106p 30% > 3 Donishall Op 73p 15% | 5 Untold Flare 15/8 > 3 Donishall Op 11/4 > 4 Shesasassylassy 11/8F | ❌ | ✅ |
| 20:30 Central Park R10 | OR 491m | 3 Donishall Sam 87p 31% > 4 Cluain Denis 85p 29% > 6 Bubbly Hogan 72p 23% | 2 Headford Dane 8/13F > 6 Bubbly Hogan 7/4 > 5 Danas Star 25/1 | ❌ | ❌ |
| 20:30 Lifford R4 | ON2 297m | 2 Fridays Coco 145p 35% > 5 Artic Queen 127p 25% > 6 Bambino Fever 109p 17% | 4 Hangover Boy 17.80 > 3 Sudden Flight 1½ 17.90 > 2 Fridays Coco 3¼ 18.13 | ❌ | ❌ |
| 20:30 Thurles R7 | A3 480m | 3 Cabra Keiser 128p 33% > 6 Mumbai Pickle 108p 22% > 4 Enchanted Diva 86p 15% | 6 Mumbai Pickle 29.25 > 5 Gunters Charlie 1 29.32 > 2 Rosmult Shorty ½ 29.35 | ❌ | ✅ |
| 20:31 Thurles R8 | A2 521m | 2 Gortkelly Ely 22p 18% > 3 Gortkelly Shem 21p 18% > 1 Too Easy 21p 18% | 4 Ballysloe Max 31.16 > 6 Stephens Bliss 4 31.44 > 1 Too Easy 1 31.51 | ❌ | ❌ |
| 20:31 Tralee R4 | A3 480m | 3 Steeple Rd Enoch 104p 40% > 6 Mystic Electric 96p 34% > 1 Ballinabola Tom 81p 26% | 2 Baltovin Eddie EvsJ > 4 Unlikely Ollie EvsJ > 3 Steeple Rd Enoch 5/2 | ❌ | ❌ |
| 20:32 Shelbourne Park R3 | OR 480m | 1 Slippery Felix 95p 40% > 5 Dear Sir 67p 23% > 4 Bushpark Lennie 59p 20% | 3 Hackney Dancer 9/4J > 6 Fourbellsup 7/2 > 1 Slippery Felix 9/4J | ❌ | ❌ |
| 20:33 Limerick R4 | A3 480m | 2 Right Lively 107p 26% > 4 Tally Ho Storm 106p 25% > 6 Knoppogue Carrie 97p 21% | 6 Knoppogue Carrie 5/1 > 5 Snuggie Rhino 9/2 > 4 Tally Ho Storm 6/1 | ❌ | ✅ |
| 20:34 Monmore R20 | OR 480m | 2 Cashin Lee 131p 38% > 6 Vixons Toaster 107p 23% > 5 Headford Cian 86p 15% | 5 Headford Cian 6/4F > 1 Carrick Scholsey 9/2 > 2 Cashin Lee 2/1 | ❌ | ✅ |
| 20:35 Dundalk R4 | S3 366m | 1 Tree Top Eoghan 132p 47% > 4 Watermellon Wine 90p 20% > 6 Times Like These 86p 19% | 1 Tree Top Eoghan 21.58 > 2 Gallant Rocket hd 21.59 > 4 Watermellon Wine shd 21.60 | ✅ | ✅ |
| 20:35 Mullingar R4 | A7 480m | 3 Jurys Out 122p 76% > 4 Monaco Playboy 63p 24% > 1 Gallant Whisper 0p 0% | 1 Gallant Whisper 1/2F > 6 Caulry Beauty 4/1 > 2 Brandon Carra 2/1 | ❌ | ✅ |
| 20:37 Yarmouth R6 | A5 462m | 4 Droopys Nitebird 109p 30% > 1 Harlequin Brinn 96p 23% > 3 Derrygrath Laura 95p 23% | 5 American Aray 7/2 > 3 Derrygrath Laura 9/2 > 1 Harlequin Brinn 9/4F | ❌ | ❌ |
| 20:38 Cork R4 | A4 480m | 4 Rosstemple Ada 103p 31% > 2 Rallying Wild 102p 31% > 1 My Girl Snip 88p 23% | 1 My Girl Snip 3/1 > 4 Rosstemple Ada 3/1 > 5 Clasheen Direct 3/1 | ❌ | ✅ |
| 20:38 Nottingham R8 | A7 500m | 4 Overtaker 121p 49% > 5 Swift Kendall 114p 43% > 3 Burrows Conquer 32p 8% | 3 Burrows Conquer 4/1 > 5 Swift Kendall 11/4 > 4 Overtaker 7/4F | ❌ | ✅ |
| 20:40 Sheffield R6 | HP 500m | 5 Coleridgekingdom 64p 39% > 3 Glenhead Grace 63p 38% > 2 Priceless Juliet 37p 23% | 1 Terrys Maverick 3/1 > 2 Priceless Juliet 9/4F > 3 Glenhead Grace 5/2 | ❌ | ❌ |
| 20:40 Waterford R5 | A1 480m | 3 Comical Dubh 111p 24% > 4 Rastafari Rafa 106p 21% > 2 Daring Oreo 95p 17% | 4 Rastafari Rafa 7/2 > 6 Mystical Ranger 4/1 > 5 Rains Trev 10/1 | ❌ | ✅ |
| 20:42 Romford R19 | A4 400m | 3 Phoenix Izzy 112p 26% > 1 Crossfield Jazz 100p 21% > 2 Paradise Clover 97p 20% | 4 Hollywood Samba 10/3 > 6 Four Votes 6/1 > 1 Crossfield Jazz 7/1 | ❌ | ❌ |
| 20:43 Star Pelaw R11 | OR 435m | 3 Dairyland Champ 136p 73% > 1 Droopys Tutu 58p 16% > 6 Lagile October 42p 11% | 5 Bloos Miss Macy 7/2 > 6 Lagile October 6/4F > 1 Droopys Tutu 25/1 | ❌ | ❌ |
| 20:45 Lifford R5 | A2 480m | 2 Dilly Mac Best 119p 28% > 4 On The Wire 116p 26% > 5 Hawkfield Fury 84p 14% | 4 On The Wire 28.75 > 1 Double Drop 3½ 28.99 > 6 Lotus Regie 5¼ 29.36 | ❌ | ✅ |
| 20:46 Hove R9 | A9 500m | 6 Harley Quinn 112p 34% > 5 Drive On Annie 107p 31% > 4 Yougo First 75p 16% | 1 Crohane Pearl 10/1 > 3 Spot On Bodge It 15/8 > 4 Yougo First 13/8F | ❌ | ❌ |
| 20:46 Tralee R5 | A7 480m | 2 Toremore Jet 40p 100% > 1 Samba Major 0p 0% > 3 Muingwee Garry 0p 0% | 4 Inside Draw 4/5F > 5 Oak May 3/1 > 6 Slippy Dave 2/1 | ❌ | ❌ |
| 20:48 Shelbourne Park R4 | OR 480m | 3 Highview Slot 84p 21% > 6 Ballymac Gwennie 81p 20% > 2 Berry On Faya 78p 19% | 1 Droopys Crispy 11/8F > 3 Highview Slot 8/1 > 4 Droopys Honor 11/2 | ❌ | ❌ |
| 20:50 Central Park R11 | OR 491m | 2 Bowes Hill Bocko 126p 49% > 6 Tullig Wildcat 91p 24% > 1 Mount Juliet 80p 19% | 6 Tullig Wildcat 4/5F > 1 Mount Juliet 9/4 > 2 Bowes Hill Bocko 9/2 | ❌ | ✅ |
| 20:50 Dundalk R5 | A3 480m | 6 Biddy Lane Lad 126p 32% > 3 Drumlough Flyer 113p 24% > 4 Ravenswood Boss 95p 17% | 6 Biddy Lane Lad 28.84 > 5 Portrush Donal 1 28.91 > 3 Drumlough Flyer ½ 28.94 | ✅ | ✅ |
| 20:50 Mullingar R5 | S6 366m | 4 Mias Pixie 146p 43% > 6 Father Murphy 120p 26% > 5 Cranley Barney 94p 15% | 4 Mias Pixie 2/5F > 6 Father Murphy 7/4 > 5 Cranley Barney 4/1 | ✅ | ✅ |
| 20:51 Limerick R5 | A2 480m | 4 Doubtful Miami 126p 32% > 6 Tally Ho Mac 112p 24% > 3 Private Lola 86p 14% | 3 Private Lola 2/1J > 6 Tally Ho Mac 2/1J > 1 Rallying Solo 5/1 | ❌ | ✅ |
| 20:54 Monmore R21 | OR3 684m | 4 Vhagar 19p 17% > 5 Saqqara 18p 17% > 6 Newinn Cloud 17p 17% | 4 Vhagar 2/9F > 3 Newinn Jolie 10/1 > 6 Newinn Cloud 22/1 | ✅ | ✅ |
| 20:55 Cork R5 | OR 302m | 1 Hi Mac 36p 67% > 5 Petulance 0p 33% > 2 Priceless Ron 0p 0% | 2 Priceless Ron 3/1 > 3 Sleek Ernie 6/1 > 1 Hi Mac 3/1 | ❌ | ✅ |
| 20:55 Sheffield R7 | A3 500m | 3 Execute 117p 31% > 5 Blanch Bull 115p 29% > 4 Mr Handsome 84p 16% | 3 Execute 6/4F > 6 Pass The Buck 3/1 > 5 Blanch Bull 7/2 | ✅ | ✅ |
| 20:55 Waterford R6 | OR 668m | 2 Burnchurch Elle 106p 29% > 4 On Stage Shirley 95p 23% > 3 Purmac Bethanna 94p 23% | 2 Burnchurch Elle 1/2F > 5 Says The One 5/1 > 6 Elsies Melody 6/1 | ✅ | ✅ |
| 20:56 Yarmouth R7 | OR 462m | 1 King Stewart 26p 100% > 2 Whitewood Gigi 0p 0% > 3 Notworthitbob 0p 0% | 1 King Stewart 10/11F > 3 Notworthitbob 12/1 > 4 Decoy Devil 9/2 | ✅ | ✅ |
| 20:58 Nottingham R9 | A4 500m | 4 Worra Diamond 106p 25% > 6 Man In Black 89p 18% > 2 Saleen Barry 89p 18% | 4 Worra Diamond 6/4 > 2 Saleen Barry 11/8F > 1 Princes Legacy 9/2 | ✅ | ✅ |
| 21:00 Lifford R6 | S2 297m | 2 Saimer Mist 120p 30% > 5 Fridays Alice 116p 28% > 4 Darraghs Dreamer 104p 22% | 4 Darraghs Dreamer 17.91 > 5 Fridays Alice 6½ 18.36 > 1 Ardagh Madrid 12 19.20 | ❌ | ✅ |
| 21:00 Thurles R9 | A4 521m | 3 Princess Molly 49p 30% > 1 Supersonic Tess 14p 15% > 4 Bandit Maggie 10p 14% | 4 Bandit Maggie 31.72 > 3 Princess Molly ½ 31.75 > 1 Supersonic Tess 1 31.82 | ❌ | ✅ |
| 21:01 Star Pelaw R12 | OR 435m | 1 Badger Trippet 120p 50% > 5 Rubber Ducky 80p 22% > 3 Dairyland Davy 57p 14% | 3 Dairyland Davy 2/1 > 5 Rubber Ducky 5/1 > 1 Badger Trippet 13/8F | ❌ | ✅ |
| 21:01 Tralee R6 | ON2 480m | 3 Hype Reaction 124p 28% > 4 Millridge Ciri 118p 25% > 5 Ardrahan Tilly 116p 24% | 3 Hype Reaction 4/5F > 4 Millridge Ciri 5/1 > 5 Ardrahan Tilly 5/2 | ✅ | ✅ |
| 21:02 Romford R20 | A2 400m | 2 Jeopardy Jedi 116p 33% > 4 Highway Bullet 105p 26% > 5 Ardera Actor 91p 20% | 2 Jeopardy Jedi 4/1 > 1 Urry Up Topaz 15/8F > 3 Tip Top Celt 3/1 | ✅ | ✅ |
| 21:05 Dundalk R6 | S2 366m | 2 Peckhams Finest 140p 37% > 3 Hearsay 117p 23% > 6 China Bluey 108p 19% | 4 Kilcarn Scobie 21.47 > 2 Peckhams Finest 3¾ 21.73 > 5 Cullmac Roney ½ 21.77 | ❌ | ❌ |
| 21:06 Hove R10 | OR 695m | 1 Heregoesloubielu 131p 87% > 2 Westwind Ace 35p 13% > 3 Cushie Maisie 0p 0% | 3 Cushie Maisie 7/1 > 1 Heregoesloubielu 4/11F > 4 Legacy 80/1 | ❌ | ✅ |
| 21:06 Shelbourne Park R5 | OR 480m | 1 Fahrenheit Jess 139p 45% > 3 Connemara Lady 94p 18% > 4 Town Kitten 84p 15% | 1 Fahrenheit Jess 1/5F > 2 Tubber Ace 15/2 > 3 Connemara Lady 13/2 | ✅ | ✅ |
| 21:08 Limerick R6 | A2 503m | 2 Coolemount Shine 95p 40% > 6 Snuggie Tasha 63p 21% > 5 Rallyingairfield 48p 15% | 2 Coolemount Shine 4/1 > 6 Snuggie Tasha 2/1J > 3 Montore Kit 2/1J | ✅ | ✅ |
| 21:10 Central Park R12 | OR 664m | 1 Princess Matilda 136p 51% > 2 Good Destiny 113p 32% > 6 Bubbly Evie 53p 10% | 6 Bubbly Evie 1/2F > 1 Princess Matilda 9/4 > 4 Newinn Aero 16/1 | ❌ | ✅ |
| 21:10 Sheffield R8 | A5 500m | 5 Teasys Pet 116p 32% > 3 Bonnies Luna 98p 23% > 1 Miller Ned 98p 22% | 3 Bonnies Luna 11/4 > 4 Drombeg Kia 5/1 > 2 Millroad Dynamo 5/2 | ❌ | ✅ |
| 21:10 Waterford R7 | A3 480m | 3 Rosegarland Mist 124p 28% > 4 Barnahask Bruce 119p 26% > 5 Slaneyside Alan 113p 23% | 3 Rosegarland Mist 4/6F > 5 Slaneyside Alan 4/1 > 4 Barnahask Bruce 4/1 | ✅ | ✅ |
| 21:12 Cork R6 | A3 526m | 1 Crossfield Ewen 71p 29% > 4 Rosstemple Abby 60p 24% > 6 Shesthebusiness 46p 18% | 3 Hucklebuck Hero 5/2 > 1 Crossfield Ewen 7/4 > 2 Rovers Rapid 6/4F | ❌ | ❌ |
| 21:14 Monmore R22 | OR 480m | 1 Early Tiger 112p 26% > 5 Ballymac Odin 101p 21% > 3 Speedy Teddy Mac 92p 17% | 1 Early Tiger 2/1 > 2 Adelinesfirstdog 5/4F > 6 Dubliners Flyer 17/2 | ✅ | ✅ |
| 21:14 Yarmouth R8 | OR 462m | 4 Cartoonist 79p 41% > 5 King Mendes 51p 24% > 1 Droopys Trade 20p 13% | 5 King Mendes 7/4 > 3 Zari Aki 13/2 > 4 Cartoonist 7/2 | ❌ | ✅ |
| 21:15 Lifford R7 | S4 297m | 6 Rebel Star 150p 43% > 5 Prince Of Cool 130p 28% > 3 Rossmore Dazz 75p 10% | 6 Rebel Star 17.49 > 5 Prince Of Cool 3¾ 17.75 > 4 Rubys Lad hd 17.76 | ✅ | ✅ |
| 21:15 Thurles R10 | A2 480m | 1 Cabra Katara 123p 30% > 4 Holiday Molly 114p 25% > 5 Whizzing Johnny 89p 15% | 5 Whizzing Johnny 28.76 > 4 Holiday Molly 2 28.90 > 2 Whizzing Daisy 2½ 29.07 | ❌ | ✅ |
| 21:16 Tralee R7 | S4 297m | 2 Coill Bhui Daisy 116p 37% > 6 Labana Ciss 112p 34% > 1 Lallys Bridge 78p 18% | 4 Starson Echo 5/4 > 3 Maglass Wild 3/1 > 5 Melodys Josie EvsF | ❌ | ❌ |
| 21:18 Nottingham R10 | B3 480m | 4 Vair Sweet Gem 126p 41% > 5 Centenarys Leo 103p 26% > 2 Ruths Lass 103p 26% | 3 Charcoal 6/4F > 2 Ruths Lass 11/4 > 1 Westfield Forno 9/2 | ❌ | ❌ |
| 21:18 Star Pelaw R13 | A6 435m | 5 Fenay Lane 140p 87% > 3 Kilbarry Limit 47p 13% > 1 Ballyquin Ginny 0p 0% | 1 Ballyquin Ginny 8/1 > 5 Fenay Lane 1/5F > 3 Kilbarry Limit 8/1 | ❌ | ✅ |
| 21:20 Dundalk R7 | A2 480m | 3 Kilcarn Chloe 113p 25% > 1 New Caledonia 102p 20% > 5 Drumnafern Balor 100p 19% | 3 Kilcarn Chloe 28.73 > 2 O Lad 1½ 28.83 > 1 New Caledonia 2¼ 28.99 | ✅ | ✅ |
| 21:20 Mullingar R7 | A6 549m | 3 Gallant Comet 136p 37% > 1 Fahy Shop 111p 23% > 2 Slippy Crystal 101p 18% | 3 Gallant Comet 1/3F > 4 Stopandsearch 3/1 > 2 Slippy Crystal 2/1 | ✅ | ✅ |
| 21:22 Romford R21 | A6 400m | 1 Easy Flossy 111p 31% > 2 Bee Inmy Bonnet 106p 28% > 5 Droopys Chef 85p 18% | 5 Droopys Chef 9/4 > 3 Gothic Apache 9/1 > 4 Hams Twin Turbo 7/1 | ❌ | ✅ |
| 10:11 Valley R1 | A5 460m | 3 Ashway Molly 126p 31% > 5 Gizmo Cashout 118p 27% > 1 Affleck Henbit 106p 23% | 3 Ashway Molly 5/4 > 2 Hawkfield Elvis 6/1 > 1 Affleck Henbit 5/1 | ✅ | ✅ |
| 10:26 Valley R2 | D4 260m | 5 Vixons Nala 131p 42% > 1 Report The Story 100p 27% > 2 Evening Blues 86p 22% | 5 Vixons Nala 2/1 > 3 Different Pace 20/1 > 1 Report The Story 10/3 | ✅ | ✅ |
| 10:32 Doncaster R1 | B1 450m | 2 Abigails Marina 118p 28% > 3 Ballymac Ivanna 104p 23% > 4 Daleroad Dasher 97p 21% | 3 Ballymac Ivanna 3/1 > 4 Daleroad Dasher 4/1 > 5 Miller Spirit 3/1 | ❌ | ✅ |
| 10:41 Valley R3 | D4 260m | 2 Tickets Holly 118p 29% > 6 Hawkfield Hoffa 105p 24% > 3 Rogue Lightning 97p 21% | 5 Gavins Cake 5/4F > 1 Winaway Sweetie 14/1 > 3 Rogue Lightning 9/2 | ❌ | ❌ |
| 10:48 Doncaster R2 | A1 483m | 3 Cockneys Sal 132p 28% > 4 Canageo 111p 21% > 5 Killduff Sasha 99p 17% | 6 Gotacrushonyou 5/4F > 1 Fast And Fierce 7/2 > 4 Canageo 2/1 | ❌ | ❌ |
| 10:57 Valley R4 | A4 460m | 2 Heres Tommy 136p 37% > 3 Mossend Bute 91p 20% > 5 Crokers Pat 90p 19% | 4 Gwyn Luka 8/13F > 2 Heres Tommy 3/1 > 6 Ashway Joe 14/1 | ❌ | ❌ |
| 11:01 Yarmouth R1 | A5 462m | 2 My Kneecap 103p 25% > 4 Bright Layla 88p 21% > 3 Billy And Bob 87p 20% | 6 Value Added 11/4 > 4 Bright Layla 2/1 > 3 Billy And Bob 9/2 | ❌ | ❌ |
| 11:04 Doncaster R3 | A2 483m | 6 Transfer Girl 132p 39% > 5 Cockneys Tyson 106p 27% > 3 Cockney Donaghey 75p 17% | 6 Transfer Girl 4/5F > 3 Cockney Donaghey 9/4 > 1 Aghaburren Milly 7/2 | ✅ | ✅ |
| 11:09 Sunderland R1 | A9 450m | 2 Balmoral Hollie 108p 29% > 1 Zesty Blueberry 88p 22% > 3 Notorious Nell 78p 19% | 3 Notorious Nell 7/4J > 2 Balmoral Hollie 3/1 > 5 Kelseys Velma 4/1 | ❌ | ✅ |
| 11:13 Valley R5 | D3 260m | 4 Comer Sue 115p 28% > 3 Evies Choice 108p 25% > 2 Shunters Peace 83p 17% | 3 Evies Choice 9/4 > 4 Comer Sue 2/1F > 2 Shunters Peace 3/1 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A7 462m | 1 Galinism 100p 21% > 5 Sansonnet 94p 20% > 6 Nova Boots 91p 19% | 6 Nova Boots 15/2 > 1 Galinism 4/1 > 2 Loftusroad Hoops 14/1 | ❌ | ✅ |
| 11:21 Doncaster R4 | B4 450m | 1 Redbrick Rose 136p 36% > 4 Away With Ya 113p 26% > 3 Listen Rosie 84p 17% | 3 Listen Rosie 2/1 > 1 Redbrick Rose 9/4 > 5 Easy Amber 5/1 | ❌ | ✅ |
| 11:27 Sunderland R2 | A3 450m | 3 Burkos Wicked 118p 29% > 5 Kanturk Got It 115p 28% > 4 Watermill Mya 72p 15% | 3 Burkos Wicked 11/8F > 2 Pookies Luxor 3/1 > 1 Tassie Trump 6/1 | ✅ | ✅ |
| 11:29 Valley R6 | OR 260m | 4 Gizmo Mysterious 91p 25% > 3 First Sight 84p 22% > 5 Swift Kimberely 79p 21% | 4 Gizmo Mysterious 11/10F > 5 Swift Kimberely 7/4 > 3 First Sight 11/2 | ✅ | ✅ |
| 11:34 Yarmouth R3 | A7 462m | 1 Derrygrath Freya 96p 21% > 6 Lady Wright 86p 18% > 3 Rosie Be Quick 85p 18% | 4 Lady Szarbo 10/11F > 6 Lady Wright 11/2 > 2 Murrow Khatani 7/2 | ❌ | ❌ |
| 11:38 Doncaster R5 | B2 450m | 1 Redbrick Iceman 112p 26% > 6 Grouchos Queen 108p 24% > 4 Ruffian Kimber 103p 23% | 6 Grouchos Queen 13/8J > 3 Ferryforth Axel 8/1 > 1 Redbrick Iceman 13/8J | ❌ | ✅ |
| 11:43 Sunderland R3 | D1 261m | 2 Swift Oriel 118p 28% > 1 Diamond Noelle 100p 21% > 6 Play On Words 96p 20% | 6 Play On Words 3/1 > 4 Tullymurry Shine 9/2 > 1 Diamond Noelle 5/2 | ❌ | ✅ |
| 11:45 Valley R7 | A5 460m | 4 Trump World 116p 28% > 2 Odds And Nods 113p 27% > 3 A Touch Of Class 85p 18% | 2 Odds And Nods 3/1 > 4 Trump World 13/8F > 3 A Touch Of Class 9/2 | ❌ | ✅ |
| 11:52 Yarmouth R4 | A5 462m | 1 Cockneys Mufasa 111p 27% > 5 Cryptography 100p 23% > 2 Ballyregan Donna 90p 20% | 5 Cryptography 5/4F > 4 Good Pearl 7/2 > 2 Ballyregan Donna 11/4 | ❌ | ✅ |
| 11:54 Doncaster R6 | B2 450m | 3 Run In Water 102p 23% > 6 Ketchup On Me 95p 21% > 4 Delightful Molly 94p 20% | 6 Ketchup On Me 5/1 > 2 Have You Heard 11/4 > 4 Delightful Molly 4/1 | ❌ | ✅ |
| 12:01 Sunderland R4 | D3 261m | 2 Drimeen Blue 133p 34% > 1 Manor Wife 110p 24% > 3 Aremanwhy 87p 17% | 2 Drimeen Blue 7/2 > 5 Swift Valve 11/2 > 4 Kilara Sabrina 3/1 | ✅ | ✅ |
| 12:04 Valley R8 | OR 260m | 3 Seven Brent 128p 56% > 5 Thirty Seconds 84p 30% > 4 Crokers Lola 28p 14% | 6 Knockmant Zee 10/3 > 2 Hawkfield Magic 12/1 > 3 Seven Brent 6/4F | ❌ | ❌ |
| 12:09 Yarmouth R5 | A2 462m | 4 Roro Coco 142p 38% > 3 Somersham Lexie 87p 17% > 2 Farneys Mabel 77p 15% | 4 Roro Coco 11/10F > 3 Somersham Lexie 13/2 > 6 Head And Tales 2/1 | ✅ | ✅ |
| 12:12 Doncaster R7 | D3 275m | 4 Duggies Donny 123p 36% > 3 Black River 111p 30% > 6 Mcdara Bob 76p 18% | 3 Black River 4/7F > 4 Duggies Donny 3/1 > 6 Mcdara Bob 11/4 | ❌ | ✅ |
| 12:18 Sunderland R5 | A8 450m | 2 Untold Floki 102p 23% > 5 Debbies Hope 100p 22% > 6 Cyclers Deran 78p 16% | 4 Vegas Mo Chara 11/4 > 2 Untold Floki 5/2J > 1 Devon Dash 5/2J | ❌ | ❌ |
| 12:21 Valley R9 | OR 460m | 5 Roanna Justin 111p 45% > 3 Determined Orla 64p 23% > 2 Clongeel Bono 52p 19% | 2 Clongeel Bono 5/2 > 5 Roanna Justin 11/8F > 6 Gwyn Fearless 2/1 | ❌ | ✅ |
| 12:26 Yarmouth R6 | A3 462m | 2 After Work 120p 25% > 1 Ballinabola Iris 106p 21% > 3 Murrow Nakatomi 96p 18% | 3 Murrow Nakatomi 7/2 > 4 Made Of Stone 7/4F > 1 Ballinabola Iris 9/4 | ❌ | ✅ |
| 12:29 Doncaster R8 | D2 275m | 4 Private Soul 117p 27% > 3 Nothing In Ya 111p 25% > 2 Are You Sure 96p 20% | 2 Are You Sure 14/1 > 4 Private Soul 10/11F > 1 Vixons Cocktail 11/4 | ❌ | ✅ |
| 12:34 Sunderland R6 | A5 450m | 6 False Witness 112p 24% > 2 Kildonogue Derek 100p 20% > 1 Finnery Julie 98p 20% | 2 Kildonogue Derek 2/1F > 3 Boozed Trouble 9/4 > 1 Finnery Julie 6/1 | ❌ | ✅ |
| 12:38 Valley R10 | OR 460m | 3 Sawpit Signature 135p 53% > 1 Droopys Nijinsky 96p 30% > 4 Gortatlea Mac 57p 17% | 3 Sawpit Signature 1/4F > 4 Gortatlea Mac 12/1 > 1 Droopys Nijinsky 3/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A9 462m | 5 Harlequin Xena 125p 28% > 2 Swift Airy 112p 24% > 1 Oh So Lucy 100p 20% | 3 Nanna Jean 11/2 > 5 Harlequin Xena 5/6F > 1 Oh So Lucy 7/4 | ❌ | ❌ |
| 12:46 Doncaster R9 | D1 275m | 5 Shackelton Ace 116p 27% > 3 Hollyhill Tiny 115p 27% > 6 Easy Stump 98p 21% | 5 Shackelton Ace 10/11F > 3 Hollyhill Tiny 15/8 > 6 Easy Stump 7/1 | ✅ | ✅ |
| 12:51 Sunderland R7 | A2 450m | 5 Shelikethemother 113p 27% > 3 Kerabellec Delph 95p 21% > 6 Balrobuck Ash 95p 20% | 2 Jessabelle Lizzy 2/1 > 6 Balrobuck Ash 10/1 > 1 Emers Noddy 15/8F | ❌ | ❌ |
| 12:54 Valley R11 | OR 260m | 4 Ballyhealy Zip 119p 53% > 5 Wet Morning 72p 27% > 1 Lucky Luciano 49p 20% | 1 Lucky Luciano 6/1 > 2 Monument Valley 8/1 > 6 Hawkfield Taken 10/1 | ❌ | ✅ |
| 12:59 Yarmouth R8 | A8 462m | 5 Harlequin Essex 109p 28% > 4 Cheery Girl 105p 26% > 1 Trip No Bother 86p 20% | 1 Trip No Bother 8/1 > 3 Harlequin Rose 10/3 > 4 Cheery Girl 9/2 | ❌ | ✅ |
| 13:03 Doncaster R10 | D3 275m | 2 Donishall Emily 118p 27% > 4 Send For You 109p 24% > 5 Galloway Gracie 106p 23% | 6 Easy Who 7/2 > 2 Donishall Emily 10/11F > 5 Galloway Gracie 3/1 | ❌ | ❌ |
| 13:08 Sunderland R8 | A6 450m | 3 Vegas Good Night 136p 35% > 2 Ferndale Bucko 113p 25% > 1 Wishful Nancy 95p 19% | 3 Vegas Good Night 7/4F > 1 Wishful Nancy 11/4 > 5 Hollyhill Beauty 7/2 | ✅ | ✅ |
| 13:12 Valley R12 | OR 260m | 5 Ashway Blastoff 98p 34% > 3 Allowdale Bingo 81p 27% > 2 Crokers Sun 78p 25% | 3 Allowdale Bingo 5/6F > 5 Ashway Blastoff Evs > 6 Darbyshill Bono 14/1 | ❌ | ✅ |
| 13:17 Yarmouth R9 | A8 462m | 4 Murrow Tambora 114p 30% > 3 Oh Vienna 96p 23% > 6 Lemon Missy 86p 20% | 3 Oh Vienna 10/3 > 6 Lemon Missy 4/5F > 2 Alberts Pat 11/2 | ❌ | ✅ |
| 13:19 Doncaster R11 | D2 275m | 3 Hawthorn Speed 108p 25% > 1 Manx Saskia 104p 24% > 4 Cockneys Shiloh 101p 22% | 4 Cockneys Shiloh 5/4F > 1 Manx Saskia 3/1 > 3 Hawthorn Speed 5/2 | ❌ | ✅ |
| 13:26 Sunderland R9 | A4 450m | 6 Fredas Kahlo 124p 27% > 2 Tip Top Flash 106p 21% > 3 Up From Eskragh 93p 18% | 1 Nellys Magoo 4/1 > 3 Up From Eskragh 9/1 > 6 Fredas Kahlo 6/5F | ❌ | ❌ |
| 13:33 Yarmouth R10 | A4 462m | 5 Highview Laura 92p 22% > 6 Shado Mars 90p 21% > 2 Somersham Faith 88p 21% | 3 Sailorshomexocet 13/8F > 6 Shado Mars 4/1 > 5 Highview Laura 11/2 | ❌ | ❌ |
| 13:51 Yarmouth R11 | A6 462m | 5 Dromana Junior 134p 32% > 4 Ardera Dame 83p 15% > 2 Ramblin Wild 82p 15% | 5 Dromana Junior 7/1 > 3 Cansherun 5/1 > 4 Ardera Dame 7/2 | ✅ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 2 Glideaway Ellie 105p 22% > 6 Kilara Viva 94p 19% > 3 My Solitude 85p 17% | 2 Glideaway Ellie 8/1 > 3 My Solitude 2/1J > 6 Kilara Viva 11/4 | ✅ | ✅ |
| 14:07 Yarmouth R12 | A3 462m | 1 Somersham Wolf 134p 31% > 4 Morning Delight 82p 15% > 3 Murrow Catatumbo 82p 15% | 4 Morning Delight 9/4 > 3 Murrow Catatumbo 15/2 > 6 Digby Girl 7/1 | ❌ | ✅ |
| 14:14 Sunderland R12 | D2 261m | 1 Essex Jewel 123p 30% > 4 Marinas Ivory 96p 20% > 2 Lukes Stellar 95p 20% | 1 Essex Jewel 3/1 > 6 Swift Verified 9/4 > 4 Marinas Ivory 7/4F | ✅ | ✅ |
| 14:23 Hove R1 | A4 500m | 1 Amazing Force 126p 28% > 6 Droopys Bafta 97p 19% > 2 Clairkeith Penny 80p 15% | 6 Droopys Bafta 6/1 > 4 Kilkenny Kyteler 11/2 > 5 Dinner Billycat 7/2 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 6 Puckane Novel 135p 32% > 4 Rains Bridie 120p 26% > 5 Past Tense 79p 14% | 5 Past Tense 4/1 > 4 Rains Bridie 6/4F > 1 Cloonaghmore 11/2 | ❌ | ✅ |
| 14:29 Sheffield R1 | IV 500m | 3 Glenvale Sean 98p 36% > 4 Robbiethepostie 77p 27% > 2 Letter Magic 40p 16% | 3 Glenvale Sean 7/2 > 6 Toddys Panther 9/2 > 1 Ballymac Mitch 1/2F | ✅ | ✅ |
| 14:36 Towcester R1 | OR 460m | 2 Sub Station 122p 40% > 1 Podcasting 89p 25% > 4 Passau 87p 24% | 5 Rahyvira Cross 8/1 > 1 Podcasting 8/11F > 4 Passau 4/1 | ❌ | ❌ |
| 14:41 Hove R2 | A2 500m | 5 Bu Han Tag 131p 38% > 1 Straight Shot 103p 26% > 3 Brideside Belle 102p 25% | 2 Here We Are 9/4J > 1 Straight Shot 9/4J > 3 Brideside Belle 5/2 | ❌ | ❌ |
| 14:44 Lifford R2 | A7 480m | 6 Fridays Verve 100p 22% > 1 Prancing Gemini 94p 20% > 4 Hawkfield Google 80p 16% | 1 Prancing Gemini 9/2 > 5 Ballycowen Izzy 7/2 > 6 Fridays Verve 15/8F | ❌ | ✅ |
| 14:48 Sheffield R2 | IV 500m | 2 Thats Mikeys 136p 82% > 4 Carrabbas 30p 18% > 1 Clan Na Gael 0p 0% | 3 Romeo Arran 6/4F > 5 Zenith Sunrise 13/2 > 6 Letter Dubh 28/1 | ❌ | ❌ |
| 14:54 Towcester R2 | OR 500m | 4 Four Assassins 128p 65% > 1 Badmintonpanther 54p 23% > 2 Homestead Ceile 13p 13% | 1 Badmintonpanther 11/8F > 4 Four Assassins 2/1 > 3 Wentworth Derek 13/8 | ❌ | ✅ |
| 15:01 Hove R3 | A10 500m | 4 Chisem Dodger 114p 32% > 6 Airlie Coogee 102p 27% > 5 Sly Ash 70p 17% | 5 Sly Ash 5/1 > 1 We Are Leeds 9/4 > 6 Airlie Coogee 5/2 | ❌ | ✅ |
| 15:07 Sheffield R3 | IV 500m | 4 Thurlesbeg Lexy 136p 87% > 6 Aero Noduff 5p 13% > 1 Ballymac Kind 0p 0% | 4 Thurlesbeg Lexy 4/6F > 1 Ballymac Kind 6/4 > 6 Aero Noduff 5/1 | ✅ | ✅ |
| 15:13 Towcester R3 | A5 500m | 2 Jungles Ace 114p 29% > 3 Ottawa Girl 94p 21% > 1 Boherash Jani 79p 17% | 3 Ottawa Girl 9/4 > 2 Jungles Ace EvsF > 5 Kranky Paddy 10/3 | ❌ | ✅ |
| 15:19 Hove R4 | D4 285m | 2 Okie Cokie 132p 34% > 6 Suppress Success 92p 20% > 1 Punkrock Hotshot 90p 19% | 2 Okie Cokie 7/4F > 1 Punkrock Hotshot 11/4 > 6 Suppress Success 9/1 | ✅ | ✅ |
| 15:22 Lifford R3 | A5 480m | 2 Ravenswood Kelly 130p 30% > 3 Monroe Max 109p 22% > 5 Leannes Time 89p 16% | 2 Ravenswood Kelly 5/2 > 4 Is Mise Connie 5/1 > 3 Monroe Max (Res) 5/2 | ✅ | ✅ |
| 15:26 Sheffield R4 | IV 280m | 3 Trewmunt Slippy 121p 54% > 1 Kanturk Ace 75p 28% > 4 Rozys Wild 44p 18% | 3 Trewmunt Slippy EvsJ > 1 Kanturk Ace EvsJ > 4 Rozys Wild 17/2 | ✅ | ✅ |
| 15:32 Towcester R4 | OR 500m | 1 Rushmoor Hazel 147p 48% > 3 Alright Precious 100p 25% > 4 Chaise Lorraine 74p 17% | 3 Alright Precious 11/8 > 4 Chaise Lorraine 6/1 > 1 Rushmoor Hazel 11/10F | ❌ | ✅ |
| 15:38 Hove R5 | A3 500m | 3 Gingers Paddy 120p 29% > 5 Seomra Hachi 108p 25% > 2 Silverhill Woody 91p 19% | 1 Droopys String 3/1 > 4 Animal Kingdom 7/2 > 6 Jacktavern Boom 9/4F | ❌ | ❌ |
| 15:41 Lifford R4 | A4 480m | 2 Kandoo Kid 102p 21% > 1 Porthall Hannah 101p 20% > 3 Run On Bean 97p 19% | 6 Mineola Man From 5/2 > 1 Porthall Hannah 3/1 > 4 Gentle Regina 13/2 | ❌ | ❌ |
| 15:44 Sheffield R5 | IV 500m | 2 Musical Prince 106p 66% > 1 Novak Dogovic 60p 34% > 3 Betgoodwin Bob 0p 0% | 3 Betgoodwin Bob 8/13F > 6 Droopys Bluberry 10/3 > 1 Novak Dogovic 7/1 | ❌ | ✅ |
| 15:51 Towcester R5 | D4 270m | 3 Vinegarhill Bell 115p 34% > 6 Antigua Burn 98p 27% > 4 Pavilion Luveen 79p 21% | 2 Dunbolg Luna 3/1 > 4 Pavilion Luveen 7/1 > 1 Rallying Jack 4/1 | ❌ | ❌ |
| 15:57 Hove R6 | A5 500m | 2 Mertonaby Toby 108p 26% > 5 We Try Again 102p 24% > 1 Yougo Jessie 91p 21% | 2 Mertonaby Toby 11/4 > 5 We Try Again 11/2 > 3 Work Her Head 5/6F | ✅ | ✅ |
| 15:59 Lifford R5 | A3 480m | 2 Do It Sal 116p 24% > 6 Pharis Peak 108p 22% > 5 Harrys Pip 98p 19% | 6 Pharis Peak 2/1 > 5 Harrys Pip 5/1 > 4 Heavenly Lass 5/1 | ❌ | ✅ |
| 16:03 Sheffield R6 | OR3 500m | 4 Fortanach Jen 142p 33% > 3 Shirehill Mona 102p 19% > 5 Attack Attack 94p 17% | 3 Shirehill Mona 17/2 > 4 Fortanach Jen 1/4F > 6 Fortanach Jim 10/1 | ❌ | ✅ |
| 16:09 Towcester R6 | OR 500m | 2 Jacktavern Zeus 114p 29% > 3 Romantic Bingo 98p 23% > 4 Romeo Tomcat 84p 19% | 4 Romeo Tomcat EvsF > 2 Jacktavern Zeus 5/2 > 3 Romantic Bingo 4/1 | ❌ | ✅ |
| 16:16 Hove R7 | A6 500m | 3 Southafrikka 115p 24% > 2 Irrelevent 109p 22% > 4 Bling Bling Mhi 108p 22% | 2 Irrelevent 11/4J > 5 Courty Ash 5/1 > 4 Bling Bling Mhi 3/1 | ❌ | ✅ |
| 16:18 Lifford R6 | A4 480m | 5 Autumn Darcy 129p 31% > 2 Hollywell Toffee 109p 24% > 1 Aghaburren Emily 102p 21% | 3 Porthall Boatman 3/1 > 2 Hollywell Toffee 13/8F > 1 Aghaburren Emily 5/2 | ❌ | ❌ |
| 16:22 Sheffield R7 | OR1 500m | 1 Romeo Empire 139p 31% > 2 King Nilsson 105p 19% > 6 Romeo Dutch 91p 15% | 2 King Nilsson 11/4 > 4 King Aaron 10/3 > 5 Made To Measure 18/1 | ❌ | ✅ |
| 16:28 Towcester R7 | B4 460m | 3 The Pickpocket 147p 39% > 6 Hitthelids Paulo 110p 23% > 1 Hitthelids Mateo 98p 19% | 3 The Pickpocket 5/4F > 2 Club Micky 5/1 > 1 Hitthelids Mateo 3/1 | ✅ | ✅ |
| 16:34 Hove R8 | D3 285m | 4 Hypershock 123p 35% > 3 Pocket Darcey 113p 31% > 6 Flyers Geezer 82p 20% | 3 Pocket Darcey 9/4 > 4 Hypershock 6/5F > 6 Flyers Geezer 8/1 | ❌ | ✅ |
| 16:37 Lifford R7 | A3 480m | 1 Coonagh Halfway 115p 23% > 4 Baddabong 113p 22% > 6 Gamble Frank 97p 18% | 4 Baddabong 3/1 > 1 Coonagh Halfway 9/4F > 6 Gamble Frank 5/2 | ❌ | ✅ |
| 16:41 Sheffield R8 | IV 500m | 6 Fabulous Rosario 80p 37% > 3 Sandwood Mia 74p 33% > 2 Aero Boris 66p 30% | 4 Romeo Hanyu 11/8 > 6 Fabulous Rosario 7/1 > 3 Sandwood Mia EvsF | ❌ | ❌ |
| 16:47 Towcester R8 | OR 500m | 2 Tre Cool 108p 26% > 1 Jazzy Design 96p 22% > 3 Zappa 80p 18% | 1 Jazzy Design 11/4 > 2 Tre Cool 2/1 > 4 Shado Pluto 9/2 | ❌ | ✅ |
| 16:53 Hove R9 | A3 500m | 4 Millionairess 121p 30% > 6 Droopys Harem 102p 23% > 5 Burrows Sonic 85p 18% | 3 Close To You 11/4C > 4 Millionairess 11/4C > 6 Droopys Harem 11/4C | ❌ | ❌ |
| 16:56 Lifford R8 | A4 480m | 2 De Bonds Bend 116p 25% > 6 Swift Calm 95p 19% > 3 Kuma Yalla 89p 17% | 2 De Bonds Bend 9/4J > 1 Cullmac Treasa 9/4J > 3 Kuma Yalla 3/1 | ✅ | ✅ |
| 16:59 Sheffield R9 | IV 660m | 2 Betgoodwin Tutts 134p 59% > 1 Droopys Punch 82p 29% > 6 Droopys Cardi 24p 12% | 4 Malcolm Bosh 9/2 > 2 Betgoodwin Tutts EvsF > 1 Droopys Punch 6/4 | ❌ | ❌ |
| 17:06 Towcester R9 | A7 500m | 1 Trumpers Derek 130p 42% > 5 Fierceness 93p 25% > 6 Fifis Lad 82p 21% | 1 Trumpers Derek 4/6F > 3 Gurtnacrehy Noah 3/1 > 5 Fierceness 11/4 | ✅ | ✅ |
| 17:12 Hove R10 | A8 500m | 6 Chisem Izzie 101p 26% > 3 Boogie Bullet 95p 24% > 4 Leslies King 76p 18% | 4 Leslies King 11/4F > 1 Chisem Naynay 3/1 > 5 Ashwood Shelby 3/1 | ❌ | ✅ |
| 17:14 Lifford R9 | A5 480m | 4 Highview Lucas 123p 39% > 6 Lotus Sparkler 90p 25% > 1 Dodos Mate 71p 19% | 1 Dodos Mate 7/4 > 6 Lotus Sparkler 7/4 > 4 Highview Lucas 6/5F | ❌ | ✅ |
| 17:18 Sheffield R10 | OR3 500m | 3 Grouchos Gregor 49p 37% > 2 Southwind Storm 22p 25% > 4 Droopys Gabby 0p 19% | 3 Grouchos Gregor 4/9F > 2 Southwind Storm 5/2 > 1 Slick Sabre 14/1 | ✅ | ✅ |
| 17:24 Towcester R10 | D3 270m | 4 Drews Fantasy 124p 37% > 2 Ballybeg Bocko 103p 27% > 3 Jimmy The Master 80p 20% | 3 Jimmy The Master 11/8F > 4 Drews Fantasy 11/4 > 1 Maglass Rambler 10/3 | ❌ | ✅ |
| 17:29 Lifford R10 | A6 480m | 2 Sniper Ava 115p 25% > 6 Swift Knox 91p 18% > 3 Sally Mai 91p 18% | 1 Drumnafern Eriu 7/2 > 3 Sally Mai 7/4F > 2 Sniper Ava 4/1 | ❌ | ❌ |
| 17:31 Hove R11 | A4 500m | 3 Alanas Eske 130p 29% > 4 Hypnodisc 102p 19% > 2 Ballydarley Jack 97p 18% | 3 Alanas Eske 17/2 > 4 Hypnodisc 7/4 > 2 Ballydarley Jack 13/8F | ✅ | ✅ |
| 17:37 Sheffield R11 | OR3 500m | 6 Romeo Cobra 56p 48% > 4 The Other Chief 22p 30% > 2 Radical Poet 0p 22% | 4 The Other Chief 7/4 > 1 Fortanach John 11/10F > 6 Romeo Cobra 13/2 | ❌ | ✅ |
| 17:43 Towcester R11 | S2 712m | 6 Givemethemoney 154p 61% > 1 Betweenthesticks 94p 26% > 3 Remember Betty 47p 13% | 6 Givemethemoney 6/5F > 1 Betweenthesticks 9/4 > 3 Remember Betty 13/8 | ✅ | ✅ |
| 17:46 Lifford R11 | A7 480m | 5 Tippenyaki 124p 28% > 6 Lotus Frank 110p 23% > 3 Tinks Lad 91p 18% | 1 Mrs Jean 9/2 > 5 Tippenyaki 15/8F > 6 Lotus Frank 100/30 | ❌ | ❌ |
| 17:49 Hove R12 | A6 500m | 3 Speedy Sadie 100p 22% > 6 Mustang Maverick 93p 20% > 1 Chisem John 88p 18% | 2 Inzane Sasha 17/2 > 6 Mustang Maverick 15/8 > 1 Chisem John 4/1 | ❌ | ❌ |
| 17:56 Sheffield R12 | IV 500m | 5 Fabulous Regard 86p 57% > 6 Aero Storm 30p 26% > 2 Witton Gucci 0p 17% | 4 Romeo Liberty 15/8 > 2 Witton Gucci 7/2 > 1 Romeo Sicario 4/5F | ❌ | ❌ |
| 18:02 Towcester R12 | B2 460m | 4 Baran Tombstone 120p 34% > 2 Limerick Quaid 116p 32% > 1 Hansford Hero 72p 17% | 3 The Rising Sun 7/2 > 2 Limerick Quaid 13/8J > 4 Baran Tombstone 6/1 | ❌ | ❌ |
| 18:08 Kinsley R1 | D5 268m | 1 Chamberlain Jet 114p 25% > 3 Hazelgrove Petra 100p 20% > 5 Diamond Cool 83p 16% | 5 Diamond Cool 13/8F > 1 Chamberlain Jet 4/1 > 2 Tommys Desire 11/4 | ❌ | ✅ |
| 18:11 Clonmel R1 | A6 480m | 6 Princess Kady 121p 26% > 1 Popular Miley 100p 19% > 5 Gerpatsgolightly 81p 15% | 5 Gerpatsgolightly 7/2 > 3 Please Glas 7/2 > 6 Princess Kady 9/4J | ❌ | ✅ |
| 18:26 Kinsley R2 | A8 462m | 2 Shady Della 118p 28% > 1 Mohican Yoshi 109p 24% > 5 Clay Twister 72p 14% | 3 Swift Charlotte 10/3 > 2 Shady Della 5/2 > 6 Swift Vienna 6/1 | ❌ | ❌ |
| 18:29 Clonmel R2 | A3 480m | 5 Dakota Ace 124p 27% > 3 Soft Mint 100p 19% > 4 Cuteen Light 98p 18% | 6 Pats Favourite 8/1 > 2 Minor Paolo 11/4 > 5 Dakota Ace 5/2J | ❌ | ❌ |
| 18:42 Kinsley R3 | A7 462m | 5 Swift Paulina 120p 28% > 6 Bells Meadow 94p 19% > 1 Blueview Sugger 87p 17% | 4 Mid Tipp Scar 5/2 > 5 Swift Paulina 13/8F > 6 Bells Meadow 11/2 | ❌ | ❌ |
| 18:46 Clonmel R3 | A4 480m | 2 Gerpats Jackpot 129p 27% > 4 Chamberlain Lily 124p 25% > 5 Raceway Marly 96p 17% | 6 Sparks Pepsi 5/1 > 5 Raceway Marly 15/2 > 1 Stephens Ghost 100/30 | ❌ | ❌ |
| 19:04 Clonmel R4 | A1 480m | 2 Kerryroad Pa 106p 20% > 1 Marlfield Tommy 97p 18% > 3 Freeway April 97p 18% | 2 Kerryroad Pa 9/4 > 3 Freeway April 3/1 > 1 Marlfield Tommy 2/1F | ✅ | ✅ |
| 19:16 Kinsley R5 | D3 268m | 1 Hollywell Gypsy 134p 33% > 6 Monbeg Shark 117p 26% > 5 De Girl Annie 96p 19% | 5 De Girl Annie 5/1 > 1 Hollywell Gypsy 13/8F > 2 Pro Cooper 7/2 | ❌ | ✅ |
| 19:24 Clonmel R5 | A2 480m | 4 Rathdown Lucy 115p 23% > 6 Cloheena Tommy 92p 17% > 2 Cuteen View 92p 17% | 5 Minor Queen 28.87 > 1 Over The Glen 4½ 29.18 > 2 Cuteen View 3½ 29.43 | ❌ | ❌ |
| 19:33 Kinsley R6 | A8 462m | 4 Alno Rose 127p 42% > 6 Backscratcher 80p 22% > 3 Sporting Chicpea 68p 18% | 1 Hazelgrove Sara 7/2 > 4 Alno Rose 11/8F > 3 Sporting Chicpea 11/4 | ❌ | ❌ |
| 19:42 Clonmel R6 | A4 480m | 4 Sparks Lucky 126p 31% > 5 Aces Young 110p 25% > 6 Lady Lough 102p 22% | 1 Slaneyside Bosco 4/1 > 2 Emers Chrissy 3/1C > 4 Sparks Lucky 11/2 | ❌ | ❌ |
| 19:49 Kinsley R7 | D4 268m | 6 Crystal Buck 132p 42% > 5 Laylas Friend 93p 24% > 2 Caddells Pride 80p 20% | 1 Chosen Lady 11/2 > 5 Laylas Friend 5/1 > 3 Catunda Mila 3/1 | ❌ | ❌ |
| 19:58 Clonmel R7 | A1 480m | 2 Miss Jelly Beans 118p 24% > 6 Vivaro Ceyian 106p 20% > 4 Minor Pest 94p 17% | 4 Minor Pest 4/1 > 1 Foxrock Donna 11/4 > 5 Clondoty Joe 7/2 | ❌ | ✅ |
| 20:07 Kinsley R8 | A7 462m | 2 Grouchos Gift 119p 39% > 1 Millroad Fifi 94p 27% > 5 Deecee Alpha 74p 20% | 6 Crystal Aurora 10/1 > 1 Millroad Fifi 2/1F > 4 Killieford Rapid 14/1 | ❌ | ❌ |
| 20:16 Clonmel R8 | A2 480m | 6 Foxrock Sandy 129p 26% > 1 Kerryroad Jessie 114p 21% > 5 Highview Magical 114p 21% | 1 Kerryroad Jessie 5/2 > 5 Highview Magical 3/1 > 2 Marlfield Stach 9/2 | ❌ | ✅ |
| 20:24 Kinsley R9 | D3 268m | 6 Swift Paddle 124p 31% > 4 Deacon Hope 98p 21% > 5 Accumulate 97p 21% | 1 Markstreet Barry 11/4 > 2 Highview Arrow 10/3 > 4 Deacon Hope 3/1 | ❌ | ❌ |
| 20:34 Clonmel R9 | A2 480m | 2 Kerryroad Fancy 139p 31% > 6 Minor Bale 110p 21% > 5 Maughera Biddy 91p 16% | 4 Ivy Ace 100/30 > 6 Minor Bale 7/2 > 3 Chamberlain Fred 6/1 | ❌ | ❌ |
| 20:41 Kinsley R10 | A6 462m | 3 Zebedee Vienna 113p 29% > 4 Hazelgrove Raven 97p 23% > 5 Fridays Finn 70p 16% | 2 Carra Em 5/1 > 4 Hazelgrove Raven 13/8F > 5 Fridays Finn 11/2 | ❌ | ❌ |
| 20:52 Clonmel R10 | A3 480m | 6 Marlfield Kiki 118p 24% > 2 Maughera Honey 110p 22% > 3 Chamberlain Sean 102p 20% | 4 Samrose Crash 100/30 > 1 Mylane Peppy 8/1 > 6 Marlfield Kiki 6/4F | ❌ | ❌ |
| 20:59 Kinsley R11 | D5 268m | 4 White Sun 131p 29% > 6 Gazes Boby 118p 24% > 2 Dromana Milo 90p 16% | 4 White Sun 10/11F > 6 Gazes Boby 4/1 > 3 Listen Nelly 10/3 | ✅ | ✅ |
| 21:16 Kinsley R12 | A7 462m | 4 Hazelgrove Vixen 119p 27% > 5 Hazelgrove Siren 119p 26% > 6 Darbys Bud 85p 16% | 5 Hazelgrove Siren 15/8F > 2 Eagles Magic 15/2 > 6 Darbys Bud 9/2 | ❌ | ✅ |
| 10:32 Harlow R1 | D5 238m | 5 Brindle Bomber 144p 39% > 2 Saltees Luna 102p 21% > 4 Alfies Jet 89p 18% | 4 Alfies Jet 9/4 > 3 Fenview Hazel 11/4 > 6 Minnies Oaleg 2/1F | ❌ | ✅ |
| 10:48 Harlow R2 | D5 238m | 1 Fenview Ladygrey 99p 21% > 5 Bolt Chiefwisdom 96p 19% > 4 Minnies Volga 86p 17% | 5 Bolt Chiefwisdom 16/1 > 2 Oakgrove Dandy 9/2 > 3 Catunda Cash 7/2 | ❌ | ✅ |
| 11:00 Youghal R1 | A7 480m | 2 Glenfinn Wild 44p 100% > 1 Hollyhill Phia 0p 0% > 3 Lagile Bolger 0p 0% | 5 Canvas Mojo 30.43 > 1 Hollyhill Phia 4 30.71 > 6 Canvas Mist 1 30.78 | ❌ | ❌ |
| 11:01 Dunstall Park R1 | A7 480m | 4 Tori Black 116p 37% > 5 Rapido Beat 84p 23% > 3 Brosna Pine 84p 23% | 4 Tori Black 11/4 > 5 Rapido Beat 13/8F > 3 Brosna Pine 4/1 | ✅ | ✅ |
| 11:04 Harlow R3 | A7 415m | 2 Moaning Digger 96p 24% > 1 Cofam Girl 94p 23% > 4 Catunda Harrison 86p 21% | 3 Chelms Vickie 7/1 > 4 Catunda Harrison 4/1 > 1 Cofam Girl 4/1 | ❌ | ❌ |
| 11:09 Romford R1 | A8 400m | 5 Keefill Darwin 117p 28% > 4 Gaytime Aldo 93p 20% > 2 Dots Petra 76p 16% | 6 Orange Ryan 2/1J > 4 Gaytime Aldo 7/2 > 3 Whizzy Nocashout 9/1 | ❌ | ❌ |
| 11:13 Youghal R2 | A7 480m | 1 Band Of Velvet 142p 35% > 3 Lyras Promise 108p 21% > 4 Slaneyside Croi 76p 13% | 4 Slaneyside Croi 7/2 > 2 Charlies Oliver 3/1 > 1 Band Of Velvet 4/6F | ❌ | ✅ |
| 11:18 Dunstall Park R2 | D3 270m | 6 Shuffle The Deck 109p 25% > 5 Ballygur Holly 104p 23% > 2 Blazeaway Jorge 92p 20% | 6 Shuffle The Deck 10/3 > 5 Ballygur Holly 9/2 > 3 Klassical Rog 9/4J | ✅ | ✅ |
| 11:21 Harlow R4 | D4 238m | 4 Pro Flo 111p 23% > 3 Moaning Louise 102p 20% > 5 Swift Opel 89p 17% | 5 Swift Opel 5/6F > 3 Moaning Louise 10/3 > 4 Pro Flo 5/1 | ❌ | ✅ |
| 11:27 Romford R2 | A12 400m | 3 Bedrock Pearl 94p 22% > 4 Young Song 92p 21% > 1 Pantone Alley 79p 18% | 6 Rising Chimes 11/4 > 1 Pantone Alley 7/2 > 4 Young Song 11/8F | ❌ | ❌ |
| 11:29 Youghal R3 | A3 480m | 4 Hangover Girl 112p 23% > 6 Slaneyside Jen 109p 21% > 5 Its Paddys Wish 107p 21% | 4 Hangover Girl 4/1 > 1 Hold The Door 4/1 > 6 Slaneyside Jen 13/8F | ✅ | ✅ |
| 11:34 Dunstall Park R3 | A6 480m | 4 Springfield Ella 117p 30% > 3 Camp Robin 93p 21% > 2 Keplar Danzig 84p 18% | 3 Camp Robin 9/2 > 5 Mystical King 17/2 > 1 Mohican Cookie 10/3 | ❌ | ✅ |
| 11:38 Harlow R5 | A6 415m | 4 Moaning Gamble 109p 28% > 2 Ballinulty Jess 97p 23% > 3 Paradise Liberty 85p 20% | 2 Ballinulty Jess 15/8J > 4 Moaning Gamble 2/1 > 6 Ballinabola Vol 15/8J | ❌ | ✅ |
| 11:43 Romford R3 | A1 400m | 2 Undergroundnicky 124p 35% > 5 Stormy Pat 111p 29% > 1 Lavan Jet 88p 21% | 5 Stormy Pat 9/4 > 3 Bacon Surprise 15/2 > 6 Corbally Hill 11/8F | ❌ | ✅ |
| 11:45 Youghal R4 | A5 480m | 3 Ballydorgan Val 122p 26% > 2 Jovial Lucy 107p 21% > 6 Corrin Danny 92p 17% | 2 Jovial Lucy 5/1 > 5 Dower Maddie 100/30 > 6 Corrin Danny 6/1 | ❌ | ✅ |
| 11:52 Dunstall Park R4 | D4 270m | 5 Moulton Gracie 120p 35% > 1 Buda Tom 102p 27% > 4 Tonagha Conway 95p 24% | 5 Moulton Gracie 4/1 > 3 Swift Zena 6/1 > 6 Anchor Banken 11/2 | ✅ | ✅ |
| 11:54 Harlow R6 | D5 238m | 1 Salems Gladiator 104p 31% > 6 Likely Lads 96p 27% > 4 Rathbally Bolger 87p 24% | 1 Salems Gladiator 15/8 > 2 Gothic Lucretia 2/1 > 4 Rathbally Bolger 12/1 | ✅ | ✅ |
| 12:01 Romford R4 | A2 400m | 5 Not Now Alan 93p 18% > 2 Milton Ariel 93p 18% > 1 Lightfoot Jamie 91p 17% | 1 Lightfoot Jamie 13/2 > 4 Zenith Legend 7/1 > 6 Romantic Romeo 10/3 | ❌ | ✅ |
| 12:04 Youghal R5 | A1 480m | 1 Slaneyside Rian 121p 26% > 4 Slaneyside Winx 98p 18% > 2 Hollyhill Luca 90p 17% | 1 Slaneyside Rian 3/1F > 6 Wagga Carr On 8/1 > 4 Slaneyside Winx 4/1 | ✅ | ✅ |
| 12:09 Dunstall Park R5 | A7 480m | 2 Coolbeg Jocksir 104p 22% > 5 Regent Sky 95p 19% > 3 Shanmoyle Ann 94p 19% | 2 Coolbeg Jocksir 6/4F > 1 Flyhigh Sophie 3/1 > 3 Shanmoyle Ann 7/2 | ✅ | ✅ |
| 12:12 Harlow R7 | A7 415m | 1 Tally Ho Rogue 106p 24% > 2 Marys Glen 86p 18% > 4 Mallogs Reba 80p 16% | 1 Tally Ho Rogue 2/1J > 2 Marys Glen 5/1 > 4 Mallogs Reba 2/1J | ✅ | ✅ |
| 12:18 Romford R5 | A5 400m | 2 Didier Dogba 129p 34% > 1 Siennasbabyangel 107p 25% > 4 Deelish Lenny 78p 16% | 4 Deelish Lenny 11/8F > 3 Getaway Jay Jay 4/1 > 2 Didier Dogba 5/2 | ❌ | ✅ |
| 12:21 Youghal R6 | A4 480m | 3 Ballydorgan Ruby 134p 31% > 6 Renata 107p 21% > 1 Slaneyside Luna 80p 14% | 6 Renata 4/1 > 2 Garryvoe Bullet 7/2 > 5 Shlowdown King 3/1 | ❌ | ✅ |
| 12:26 Dunstall Park R6 | D3 270m | 3 Breakaway Grace 118p 28% > 5 Cross Keys Vixon 105p 24% > 6 Society Paddy 93p 20% | 3 Breakaway Grace 11/4F > 5 Cross Keys Vixon 5/1 > 1 Babbaloola 10/3 | ✅ | ✅ |
| 12:29 Harlow R8 | D3 238m | 6 Moaning Mojito 152p 48% > 2 Headford Cooper 107p 25% > 3 Moaning Saliba 79p 17% | 2 Headford Cooper 4/1 > 3 Moaning Saliba 9/4 > 6 Moaning Mojito 7/2 | ❌ | ✅ |
| 12:34 Romford R6 | A9 400m | 3 Snoozing Bow 120p 33% > 1 Aero Sasha 99p 24% > 6 Andys Dream 68p 16% | 3 Snoozing Bow 4/5F > 1 Aero Sasha 7/4 > 2 Eddies Star 17/2 | ✅ | ✅ |
| 12:38 Youghal R7 | A6 480m | 3 Jovial Jason 126p 30% > 6 Dukes Ronnie 91p 18% > 2 Black Deise 78p 15% | 3 Jovial Jason 3/1 > 1 Canvas Holly 9/4J > 4 Gucci Paddy 5/1 | ✅ | ✅ |
| 12:42 Dunstall Park R7 | A5 480m | 2 Moulton Melanie 109p 32% > 3 Camp Seanie 108p 31% > 6 Bundoran 77p 20% | 4 Woolleys Wonder 11/4 > 2 Moulton Melanie 6/1 > 1 Porthall Finn 6/5F | ❌ | ❌ |
| 12:46 Harlow R9 | A5 415m | 6 Running Slim 129p 40% > 2 Moaning Simone 103p 28% > 1 Hollywell Orchid 88p 22% | 4 Barrington Chap 5/1 > 6 Running Slim 13/8F > 1 Hollywell Orchid 5/2 | ❌ | ❌ |
| 12:51 Romford R7 | A11 400m | 3 Toneitdown 96p 22% > 5 Crafty San Siro 80p 18% > 4 Sparkling Millie 78p 17% | 2 Fastlane Pam 7/1 > 3 Toneitdown EvsF > 6 Catunda Nemo 10/1 | ❌ | ❌ |
| 12:54 Youghal R8 | A4 480m | 1 Bartlemy Patsy 108p 23% > 6 Mary Jo 94p 19% > 4 Farout Duke 87p 17% | 1 Bartlemy Patsy 11/2 > 6 Mary Jo 5/2 > 4 Farout Duke 2/1F | ✅ | ✅ |
| 12:59 Dunstall Park R8 | D4 270m | 2 Deecee Dusty 113p 28% > 4 Hollyhill Ger 94p 21% > 6 Brosna Dave 92p 20% | 4 Hollyhill Ger 4/1 > 6 Brosna Dave 9/4 > 1 Flyhigh Sienna 14/1 | ❌ | ✅ |
| 13:03 Harlow R10 | D5 238m | 6 Raytown Diogo 116p 25% > 2 Highview Guid 92p 18% > 4 Jumbos Toffee 87p 17% | 6 Raytown Diogo 7/4F > 1 Muinteoir Jane 5/2 > 4 Jumbos Toffee 8/1 | ✅ | ✅ |
| 13:08 Romford R8 | A5 400m | 2 Bacon Hotpot 116p 28% > 3 Kinielty Rosie 114p 28% > 4 Ballymac Agatha 86p 19% | 3 Kinielty Rosie 2/1F > 2 Bacon Hotpot 3/1 > 4 Ballymac Agatha 9/4 | ❌ | ✅ |
| 13:12 Youghal R9 | A5 480m | 1 Joyces Mustang 125p 28% > 5 Knockglass Sonic 103p 21% > 6 Lady Bing 81p 15% | 6 Lady Bing 100/30 > 5 Knockglass Sonic 9/2 > 2 Lyreen Tommo 5/1 | ❌ | ✅ |
| 13:17 Dunstall Park R9 | A4 480m | 2 Pharis Roxy 110p 26% > 5 Roseville Rex 108p 25% > 4 Last Dance Hoffa 101p 22% | 5 Roseville Rex EvsF > 3 Eagles Ebz 6/1 > 4 Last Dance Hoffa 9/2 | ❌ | ✅ |
| 13:19 Harlow R11 | A7 415m | 5 Classic Turbo 92p 22% > 1 Fenview Tammy 92p 22% > 4 Spring Thing 85p 20% | 6 Valley Rockstar 6/4F > 5 Classic Turbo 8/1 > 2 Moaning Martini 9/2 | ❌ | ❌ |
| 13:26 Romford R9 | A11 400m | 1 Tip Top Katie 102p 27% > 2 Luminous Flyer 92p 23% > 5 Gosport Girl 88p 22% | 6 Bernies Wishes 15/8F > 2 Luminous Flyer 10/3 > 5 Gosport Girl 17/2 | ❌ | ❌ |
| 13:29 Youghal R10 | A3 480m | 6 Corrin Dorothy 118p 29% > 1 Slaneyside Ella 94p 21% > 5 Salvator 94p 20% | 3 Ballydorgan Echo 9/2 > 2 Slaneyside Noir 11/4 > 1 Slaneyside Ella 5/2 | ❌ | ❌ |
| 13:33 Dunstall Park R10 | A8 480m | 4 Barnagrane Dream 109p 28% > 1 Flyhigh Birdseye 99p 24% > 3 Blazeaway Tee 96p 23% | 5 Kellsboro Cilla 9/4 > 3 Blazeaway Tee 11/2 > 1 Flyhigh Birdseye 7/4F | ❌ | ❌ |
| 13:37 Harlow R12 | D4 238m | 1 Lye In Wait 99p 20% > 6 Tanvalley Robin 94p 19% > 2 Black Len 88p 18% | 5 Doggy Parton 3/1 > 6 Tanvalley Robin 9/2 > 2 Black Len 10/3 | ❌ | ❌ |
| 13:42 Romford R10 | A3 400m | 6 Headford Srange 116p 25% > 5 Constantly 104p 21% > 2 Jeopardy Andy 81p 15% | 2 Jeopardy Andy 9/2 > 3 Finbarrs Laugh 5/1 > 4 Westwood Gem 14/1 | ❌ | ✅ |
| 13:47 Youghal R11 | S7 297m | 4 Bitter Bryan 140p 35% > 6 Sirius Beau 88p 17% > 2 Brisbane Boys 88p 17% | 4 Bitter Bryan 1/5F > 6 Sirius Beau 13/2 > 1 Whitty Rambo 10/1 | ✅ | ✅ |
| 13:51 Dunstall Park R11 | A3 480m | 3 Bombay Tilda 114p 28% > 4 Southwind Ned 93p 20% > 2 Sporting Mate 88p 19% | 1 Final Opal 9/2 > 6 Midget Lee 3/1 > 2 Sporting Mate 7/4F | ❌ | ❌ |
| 13:54 Harlow R13 | A7 415m | 3 Ballybrennan Joe 103p 22% > 6 Salems Mickey 103p 22% > 5 My Boy Tennessee 89p 18% | 4 Da Danna 11/4 > 3 Ballybrennan Joe 11/4 > 1 Antalya 3/1 | ❌ | ❌ |
| 13:59 Romford R11 | A9 400m | 6 Blue Shine 89p 20% > 5 Tromora Lake 88p 20% > 2 Bensourboy 84p 19% | 6 Blue Shine 10/3 > 2 Bensourboy 7/2 > 5 Tromora Lake 8/1 | ✅ | ✅ |
| 14:07 Dunstall Park R12 | A5 480m | 2 Taffy Sarrug 113p 25% > 6 Porthall Island 105p 22% > 5 Cross Keys Gift 87p 17% | 6 Porthall Island 15/8 > 5 Cross Keys Gift 11/2 > 2 Taffy Sarrug 13/2 | ❌ | ✅ |
| 14:11 Harlow R14 | D5 238m | 6 Edermine Bucks 118p 26% > 4 Besties Boy 108p 22% > 5 Ferndale Ha Ha 84p 16% | 1 Edgeofseventeen 5/1 > 3 Essjay Ceearejay 10/3 > 4 Besties Boy 7/1 | ❌ | ❌ |
| 14:14 Romford R12 | S2 575m | 6 Lavan Minstrelle 122p 29% > 2 Miami Yeats 111p 24% > 5 Tommys Amber 102p 22% | 1 Zenith Ottoman 10/3 > 4 Drombeg Dusty 9/2 > 5 Tommys Amber 10/1 | ❌ | ❌ |
| 14:23 Monmore R1 | A8 480m | 6 El Barno Blitz 111p 26% > 5 Winterfield Rosa 80p 17% > 4 Yama Turkey 80p 17% | 2 Lodge Lucy 13/2 > 6 El Barno Blitz 3/1 > 5 Winterfield Rosa 15/2 | ❌ | ❌ |
| 14:26 Doncaster R1 | B3 450m | 1 Cricket Bank 122p 31% > 3 Redbrick Beyonce 98p 22% > 2 Donishall Vicki 90p 19% | 4 Mustang Marykate 4/1 > 2 Donishall Vicki 13/8F > 1 Cricket Bank 5/2 | ❌ | ❌ |
| 14:29 Sunderland R1 | A3 450m | 4 Real Action 117p 28% > 2 Zari Socks 108p 25% > 6 Roanna Chance 90p 19% | 2 Zari Socks 3/1 > 5 Rosie Get Up 11/8F > 1 Ashwood Chanel 9/1 | ❌ | ✅ |
| 14:36 Central Park R1 | D2 277m | 6 Speedy Bas 136p 30% > 4 Hollyoak Stormzy 101p 19% > 2 Mustang Melody 83p 14% | 6 Speedy Bas 7/4F > 1 Bawnfune Belle 5/1 > 2 Mustang Melody 11/4 | ✅ | ✅ |
| 14:41 Monmore R2 | D4 264m | 5 Flyhigh Bel Air 113p 27% > 6 Whisky Insta 109p 26% > 2 Whisky N Coke 89p 19% | 4 Dellser Milo 11/1 > 2 Whisky N Coke 6/5F > 6 Whisky Insta 6/1 | ❌ | ❌ |
| 14:44 Doncaster R2 | D2 275m | 5 Natural Clover 119p 23% > 6 Hollyhill Mojo 115p 22% > 1 Easy Kite 113p 21% | 1 Easy Kite 5/2 > 2 Qwerty 9/4 > 3 Hasty Sheila 3/1 | ❌ | ✅ |
| 14:48 Sunderland R2 | A7 450m | 5 Bathams Panther 109p 24% > 3 Linton Lucy 99p 21% > 1 Crokers Derek 89p 18% | 5 Bathams Panther 9/4F > 6 Untold Kaspa 10/3 > 4 Chiltern Lily 5/2 | ✅ | ✅ |
| 14:54 Central Park R2 | A4 491m | 2 Glenrock Cash 102p 24% > 3 Hollyoak Siobhan 97p 22% > 6 Insane Investa 88p 19% | 6 Insane Investa 11/4 > 2 Glenrock Cash 5/4F > 4 Savana Georgia 20/1 | ❌ | ✅ |
| 15:01 Monmore R3 | A7 480m | 5 Peace O Mind 116p 27% > 4 Swift Zappy 101p 21% > 3 Yankee Tipp 80p 16% | 5 Peace O Mind 7/4F > 1 Heaven Reversed 7/2 > 6 Bealtaine 6/1 | ✅ | ✅ |
| 15:03 Doncaster R3 | D4 275m | 6 Up North 128p 34% > 1 Razldazl Ella 98p 22% > 4 Tommys Ruth 88p 19% | 3 Club Dream 14/1 > 4 Tommys Ruth 5/2 > 2 Knockmant Rex 6/1 | ❌ | ❌ |
| 15:07 Sunderland R3 | A5 450m | 5 Sarahs Hope 118p 29% > 6 Eviesteel Hope 96p 21% > 3 Ballyquin Izzy 95p 21% | 3 Ballyquin Izzy 9/4 > 1 Black Rikke 6/1 > 6 Eviesteel Hope 7/2 | ❌ | ✅ |
| 15:13 Central Park R3 | D1 277m | 4 Emjay Flyer 111p 21% > 2 Swift Vacation 106p 20% > 1 Seefin Daisy 101p 19% | 2 Swift Vacation 3/1 > 4 Emjay Flyer 10/1 > 6 King Iggy 5/2 | ❌ | ✅ |
| 15:19 Monmore R4 | D3 264m | 4 Aero Walsh 140p 36% > 3 Tally Ho Hill 109p 23% > 6 Bridge Of Dreams 83p 16% | 5 Swift Iceland 7/2 > 6 Bridge Of Dreams 15/8F > 4 Aero Walsh 3/1 | ❌ | ❌ |
| 15:22 Doncaster R4 | D2 275m | 1 Tommys Dolly 114p 26% > 3 Hollyhill Blake 109p 24% > 4 Avongate Queen 104p 23% | 3 Hollyhill Blake 11/8F > 5 Donishall Diva 11/4 > 2 Grouchos Davy 9/2 | ❌ | ✅ |
| 15:26 Sunderland R4 | D4 261m | 6 Comeonyouares 120p 29% > 5 Rising Delight 97p 21% > 1 Swing Ashly 95p 21% | 2 Charge It 15/8 > 1 Swing Ashly 7/2 > 4 Flyaway Thunder 11/8F | ❌ | ❌ |
| 15:32 Central Park R4 | A1 491m | 2 Beach Bonzo 114p 23% > 3 Mole Or Toad 99p 18% > 1 Ballydoyle Boo 97p 18% | 2 Beach Bonzo 11/4 > 3 Mole Or Toad 9/2 > 4 Ivy Hill Ariel 3/1 | ✅ | ✅ |
| 15:38 Monmore R5 | A7 480m | 6 Angleseyparadise 105p 27% > 2 Sporting Inca 99p 25% > 3 Remorseful Day 70p 16% | 4 Hello Katie 5/1 > 3 Remorseful Day 6/4F > 1 Moorstown Brae 5/2 | ❌ | ❌ |
| 15:41 Doncaster R5 | D4 275m | 6 Jazza Belle 118p 34% > 4 Savana Trike 107p 29% > 5 Cockneys Cosma 105p 28% | 4 Savana Trike 5/1 > 3 Redbrick Winnie 5/6F > 1 Dunnanelly Exit 6/1 | ❌ | ✅ |
| 15:44 Sunderland R5 | A7 450m | 4 Mallogs Gracie 112p 25% > 5 Millroad Max 111p 25% > 1 Ballinulty Sue 76p 15% | 4 Mallogs Gracie 9/4 > 3 Dromulton Dream 8/1 > 2 Kilara Marine 5/1 | ✅ | ✅ |
| 15:51 Central Park R5 | D3 277m | 1 Innfield Speed 116p 24% > 2 Hollyoak Echo 100p 19% > 6 Lilywhite Sparks 98p 19% | 5 Earls Jury 4/5F > 1 Innfield Speed 9/2 > 6 Lilywhite Sparks 4/1 | ❌ | ❌ |
| 15:57 Monmore R6 | D4 264m | 6 Like Lightning 126p 26% > 3 Vixons Vanilla 124p 25% > 4 Magical Be Happy 87p 15% | 6 Like Lightning 7/2 > 3 Vixons Vanilla 11/4 > 2 Newinn Sally 11/2 | ✅ | ✅ |
| 15:59 Doncaster R6 | D2 275m | 4 Donishall Free 109p 30% > 5 Caher Rosie 108p 29% > 6 Snowfall 97p 25% | 3 Doubtful Tommy 7/1 > 1 Duggies Dance 7/1 > 4 Donishall Free EvsF | ❌ | ❌ |
| 16:03 Sunderland R6 | A3 450m | 1 Kilara Accord 108p 26% > 2 Linton Ralph 95p 21% > 3 Millies Wood 94p 21% | 4 Hollyhill Milly 3/1 > 1 Kilara Accord 2/1 > 3 Millies Wood 15/8F | ❌ | ❌ |
| 16:09 Central Park R6 | A3 491m | 3 Imokilly Cassie 108p 21% > 2 Robinsons Clan 107p 21% > 1 Swervetheissue 98p 18% | 3 Imokilly Cassie 15/8 > 2 Robinsons Clan 6/4F > 1 Swervetheissue 11/2 | ✅ | ✅ |
| 16:16 Monmore R7 | D3 264m | 5 Tullymurry Floss 118p 28% > 4 Without Delay 109p 25% > 6 Titanium Annie 103p 23% | 6 Titanium Annie 10/3 > 1 Winterfield Nina 14/1 > 2 Glavin Wild 9/2 | ❌ | ✅ |
| 16:18 Doncaster R7 | D4 275m | 4 Maeda 125p 32% > 2 Mahomes 102p 23% > 1 Midian Lass 78p 17% | 5 Baran Brady 5/2 > 4 Maeda 11/8F > 1 Midian Lass 7/1 | ❌ | ❌ |
| 16:22 Sunderland R7 | A8 450m | 6 Freeway Sky 98p 21% > 1 Swift Neutral 92p 20% > 2 Usain Mary 91p 19% | 2 Usain Mary 5/1 > 6 Freeway Sky 13/2 > 3 Linton Diva 7/2 | ❌ | ✅ |
| 16:28 Central Park R7 | D3 277m | 5 Broadway Mist 127p 27% > 1 Eire Marko 118p 24% > 6 Beach Spot 92p 16% | 1 Eire Marko 4/1 > 2 Insane Marshall 4/1 > 4 Stophers Pumpkin 7/2 | ❌ | ✅ |
| 16:34 Monmore R8 | A6 480m | 4 Priceless Buzz 131p 30% > 3 Magical Sean 108p 22% > 2 Dapper Danica 74p 14% | 1 Son Of Odin 4/1 > 3 Magical Sean 11/8F > 5 Dogforallpockets 10/3 | ❌ | ❌ |
| 16:37 Doncaster R8 | B2 450m | 6 Keady Cashout 118p 28% > 1 Magical Boss 109p 25% > 2 Kanturk Bella 81p 16% | 6 Keady Cashout 4/1 > 5 Oakfield Lass 5/1 > 1 Magical Boss 7/4 | ✅ | ✅ |
| 16:41 Sunderland R8 | A6 450m | 4 Balmoral Ada 123p 27% > 6 Linton Reginald 107p 22% > 5 Watermill Aurora 103p 20% | 2 Pickoftheparish 10/3 > 6 Linton Reginald 5/2 > 1 Whyaye King Kai 10/3 | ❌ | ❌ |
| 16:47 Central Park R8 | A5 491m | 3 Ferryforth Bluey 115p 32% > 1 Hollyoak Ronald 114p 32% > 6 Melodys Admiral 79p 20% | 4 The Other Coco 9/4 > 5 Queen Athena 7/2 > 1 Hollyoak Ronald 7/4F | ❌ | ❌ |
| 16:53 Monmore R9 | A5 480m | 5 Droopys Melon 122p 27% > 3 Croaghill Macy 101p 20% > 4 Aero Immoral 78p 14% | 6 Definitely Gone 9/1 > 3 Croaghill Macy 9/4F > 4 Aero Immoral 4/1 | ❌ | ❌ |
| 16:56 Doncaster R9 | B2 450m | 6 Redbrick Daisy 134p 34% > 4 Busy Cailin 113p 25% > 5 Redbrick Beckham 93p 19% | 2 Ballinderry Luna 7/2 > 5 Redbrick Beckham 11/4 > 6 Redbrick Daisy 4/7F | ❌ | ❌ |
| 16:59 Sunderland R9 | D3 261m | 3 Blackwonderboss 127p 32% > 5 Mid Tipp Fran 107p 24% > 6 Slanestown Bear 86p 18% | 5 Mid Tipp Fran 11/2 > 4 Sooty View 11/4 > 3 Blackwonderboss 10/3 | ❌ | ✅ |
| 17:06 Central Park R9 | D4 277m | 4 Eire Jeff 110p 22% > 6 Hollyoak Dally 109p 22% > 2 Woodys Womble 105p 21% | 5 Difficult Choice 2/1J > 4 Eire Jeff 7/2 > 3 Midian Connie 5/1 | ❌ | ❌ |
| 17:12 Monmore R10 | D2 264m | 4 Bogger Rapid 145p 34% > 6 Aero Whisper 98p 17% > 1 Slippy Syd 92p 16% | 3 Spots Of Money 2/1F > 6 Aero Whisper 5/2 > 5 Winterfield Bear 22/1 | ❌ | ❌ |
| 17:14 Doncaster R10 | B3 450m | 6 Redbrick Nuke 116p 26% > 1 Good Berry 113p 25% > 3 Knockdrum Crypto 99p 21% | 2 Gethoffame 8/1 > 3 Knockdrum Crypto 2/1 > 1 Good Berry 7/2 | ❌ | ❌ |
| 17:18 Sunderland R10 | A9 450m | 4 Barnfield Muffin 101p 23% > 6 Watermill Wendy 99p 22% > 3 Autumn Athlete 88p 19% | 5 Halo Stephen 5/1 > 1 Matts Thunder 11/4 > 2 Balmoral Michael 15/2 | ❌ | ❌ |
| 17:24 Central Park R10 | A2 491m | 5 Speedy Uso 119p 24% > 3 Rylane Lady 116p 23% > 1 Rallying Lucy 92p 17% | 5 Speedy Uso 15/8F > 6 Hollyoak Talia 11/4 > 1 Rallying Lucy 11/2 | ✅ | ✅ |
| 17:29 Doncaster R11 | B5 450m | 6 Swift Homer 110p 33% > 2 Flosses Mcqueen 91p 25% > 5 Hawkfield King 85p 23% | 6 Swift Homer 15/8 > 2 Flosses Mcqueen 9/2 > 4 Burnpark Margo 8/1 | ✅ | ✅ |
| 17:31 Monmore R11 | A5 480m | 4 Cashin Trigger 106p 25% > 1 Dromtrasna Lass 100p 23% > 2 Wilma Rudolph 85p 19% | 3 Droopys Fusion 11/8F > 5 Newinn Magico 11/4 > 1 Dromtrasna Lass 5/1 | ❌ | ❌ |
| 17:37 Sunderland R11 | A9 450m | 3 Easy Caoimhe 98p 26% > 2 Pomba Christine 92p 24% > 1 Westforth Swift 84p 21% | 2 Pomba Christine 1/2F > 1 Westforth Swift 11/2 > 3 Easy Caoimhe 9/2 | ❌ | ✅ |
| 17:43 Central Park R11 | A1 491m | 1 Burgess Sailor 109p 21% > 5 Earls Jester 103p 19% > 3 Snowdon Mel 100p 18% | 4 Swift Ellis 13/8F > 3 Snowdon Mel 11/4 > 2 Catch My Girl 10/3 | ❌ | ❌ |
| 17:46 Doncaster R12 | A1 483m | 3 Ivy Hill Stella 114p 26% > 6 Walks The Talk 108p 23% > 1 Azeman 101p 21% | 2 Droopys Halley 8/1 > 3 Ivy Hill Stella 5/4 > 1 Azeman 7/1 | ❌ | ❌ |
| 17:49 Monmore R12 | A5 480m | 4 Yama Witch 118p 29% > 1 Zenith Quincy 105p 24% > 6 Ivy Hill Viper 96p 21% | 4 Yama Witch 11/2 > 2 Ballinaglerablue 10/3 > 1 Zenith Quincy 5/2 | ✅ | ✅ |
| 17:56 Sunderland R12 | A8 450m | 5 Happenedwas 116p 32% > 4 Westforth Lynett 77p 18% > 6 Shalefield Azure 74p 18% | 5 Happenedwas 4/1 > 4 Westforth Lynett 10/3 > 6 Shalefield Azure 9/2 | ✅ | ✅ |
| 17:59 Doncaster R13 | D3 275m | 3 Grouchos Holly 120p 29% > 1 Tasmanian Devil 119p 28% > 4 Easy Find 79p 16% | 4 Easy Find 11/2 > 6 Keefill Iris 7/2 > 1 Tasmanian Devil 13/8 | ❌ | ✅ |
| 18:02 Central Park R12 | A3 491m | 6 Chloes Lexie 128p 72% > 3 Deelish Annie 62p 28% > 1 Lostrigg Jaycee 0p 0% | 2 De Lollipop 6/4F > 5 Peroni Sarah 9/1 > 1 Lostrigg Jaycee 2/1 | ❌ | ❌ |
| 18:08 Towcester R1 | D2 270m | 2 Swift Flourish 132p 33% > 4 Trapstyle Spud 110p 24% > 3 Johnie Oh 80p 16% | 2 Swift Flourish 15/8 > 4 Trapstyle Spud 13/8F > 1 Dromtrasna Swift 6/1 | ✅ | ✅ |
| 18:11 Harlow R15 | A7 415m | 3 Aughermon Pat 120p 31% > 6 Hi Tonto 112p 28% > 1 Yo Jonny 80p 18% | 4 Buzzinger 1/2F > 1 Yo Jonny 11/2 > 2 Plenty Of Trend 20/1 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A1 462m | 3 Charlie Loves Me 139p 31% > 4 Whyaye Lass 98p 17% > 1 Outdoor Cracker 87p 15% | 4 Whyaye Lass 9/4 > 5 Clonroosk Dan 7/2 > 2 Lottie Blue 17/2 | ❌ | ✅ |
| 18:26 Towcester R2 | D4 270m | 3 Makeit Dimple 115p 25% > 5 Hiya Carneiro 92p 18% > 1 Orcas Icon 90p 18% | 6 Essex Abbie 6/1 > 1 Orcas Icon 11/4 > 3 Makeit Dimple 5/2F | ❌ | ❌ |
| 18:29 Harlow R16 | D5 238m | 6 Skidrow Maria 118p 30% > 2 Yo Savana 97p 22% > 3 My Bella Rose 92p 20% | 6 Skidrow Maria 5/6F > 3 My Bella Rose 9/4 > 1 Kilgarran Rub 8/1 | ✅ | ✅ |
| 18:31 Yarmouth R2 | A3 462m | 4 Bankrobber 100p 20% > 5 Essjay Lola 94p 18% > 1 Naphill 84p 16% | 1 Naphill 16/1 > 3 Wake Up Boo 10/3 > 2 Harlequin Gambit 10/3 | ❌ | ✅ |
| 18:37 Nottingham R1 | A4 500m | 1 Hinault Mcrow 138p 31% > 6 Honeyhill Lottie 106p 20% > 3 Point Break 81p 14% | 3 Point Break 7/1 > 1 Hinault Mcrow 11/4 > 6 Honeyhill Lottie 3/1 | ❌ | ✅ |
| 18:42 Towcester R3 | B4 460m | 3 Swift Rally 113p 33% > 4 Vinies Pet 99p 27% > 1 Ballyquinsheldon 91p 24% | 4 Vinies Pet 6/4F > 2 El Prez Elsie 6/1 > 6 Deerland Flyer 2/1 | ❌ | ✅ |
| 18:46 Harlow R17 | A7 415m | 6 Yo Rons Wrecker 110p 29% > 4 Rathmeehan Judi 101p 25% > 1 Harriestown Kate 80p 19% | 4 Rathmeehan Judi 6/4F > 1 Harriestown Kate 4/1 > 6 Yo Rons Wrecker 5/2 | ❌ | ✅ |
| 18:48 Yarmouth R3 | D4 277m | 5 Savana Mist 133p 40% > 3 Savana Magique 104p 27% > 6 Savana Tango 77p 18% | 5 Savana Mist 2/1 > 3 Savana Magique 9/2 > 4 Ebbs Delight 13/8F | ✅ | ✅ |
| 18:53 Nottingham R2 | A2 500m | 6 Honeyhill Olivia 114p 23% > 3 Kuma Sapphire 109p 21% > 5 Honeygar Bessy 108p 21% | 3 Kuma Sapphire 4/5F > 2 Rosie Jackell 11/1 > 5 Honeygar Bessy 9/2 | ❌ | ✅ |
| 18:59 Towcester R4 | D5 270m | 3 Glenvale Jake 123p 28% > 2 Junior Flores 100p 20% > 4 Makeit Joy 99p 20% | 3 Glenvale Jake 3/1 > 6 Vivlinles 9/2 > 4 Makeit Joy 13/8F | ✅ | ✅ |
| 19:04 Harlow R18 | D4 238m | 4 Brandywell King 110p 27% > 2 Savana Ohmy Jo 92p 21% > 6 Plaza Bruno 91p 20% | 4 Brandywell King 8/1 > 6 Plaza Bruno 4/5F > 1 Rathmeehan Honey 4/1 | ✅ | ✅ |
| 19:06 Yarmouth R4 | A2 462m | 2 Table Talk 116p 26% > 5 Fastnet Freeze 112p 25% > 4 Deelish Jack 107p 23% | 5 Fastnet Freeze 11/4 > 2 Table Talk 15/2 > 3 Backing It Up EvsF | ❌ | ✅ |
| 19:11 Nottingham R3 | A3 500m | 2 Corleones Lady 124p 30% > 4 Churchill Queen 123p 30% > 3 Skeard Noah 79p 16% | 1 Milos Delivery 11/2 > 4 Churchill Queen 13/8F > 3 Skeard Noah 10/3 | ❌ | ❌ |
| 19:16 Towcester R5 | B5 460m | 4 Mustang Miamar 120p 30% > 5 Hitthelids Bono 111p 26% > 3 Hitthelids Kiley 103p 23% | 4 Mustang Miamar 11/10F > 3 Hitthelids Kiley 15/8 > 6 Beaming Duke 8/1 | ✅ | ✅ |
| 19:22 Yarmouth R5 | A5 462m | 3 Blue Robbie 108p 23% > 4 Saleen Dubh 104p 22% > 2 Bruis Vapour 95p 19% | 4 Saleen Dubh 6/1 > 3 Blue Robbie 11/4 > 1 Cherry Pie 13/2 | ❌ | ✅ |
| 19:24 Harlow R19 | A7 415m | 2 Glenadda Lily 104p 26% > 5 Kilbride Duchess 102p 26% > 3 Forest Mark 86p 20% | 5 Kilbride Duchess 4/6F > 2 Glenadda Lily 3/1 > 3 Forest Mark 7/1 | ❌ | ✅ |
| 19:27 Nottingham R4 | D2 305m | 4 Viva Elvette 122p 29% > 3 Timesarechanging 119p 28% > 2 Tetra Revenge 90p 18% | 3 Timesarechanging 15/8F > 5 Churchill King 16/1 > 4 Viva Elvette 9/4 | ❌ | ✅ |
| 19:33 Towcester R6 | B4 460m | 5 Bambis Miss 137p 44% > 4 Ballycleary Sass 103p 27% > 1 Pauls Opinion 61p 15% | 4 Ballycleary Sass 5/2 > 5 Bambis Miss 11/10F > 1 Pauls Opinion 9/4 | ❌ | ✅ |
| 19:39 Yarmouth R6 | A7 462m | 2 Brownsdon Lexi 92p 23% > 6 Browns Bruce 86p 21% > 3 Make Sail 82p 20% | 3 Make Sail 9/1 > 1 Followdelite 13/2 > 5 Swift Livia 11/4 | ❌ | ✅ |
| 19:42 Harlow R20 | D5 238m | 1 Luscious Linda 112p 24% > 2 Howsyerday Dolly 98p 20% > 5 Savana Polly 87p 17% | 4 Savana Marylou 8/1 > 3 Toker Havana 5/6F > 1 Luscious Linda 15/8 | ❌ | ❌ |
| 19:44 Nottingham R5 | OR 305m | 5 Nunos Nugget 152p 43% > 3 Salacres Seren 96p 19% > 1 Newinn Souly 85p 17% | 5 Nunos Nugget 5/2 > 1 Newinn Souly 4/9F > 3 Salacres Seren 7/1 | ✅ | ✅ |
| 19:49 Towcester R7 | A7 500m | 6 Moredramakirstie 127p 39% > 5 Toems Model 120p 35% > 3 Rockstar Reggie 64p 16% | 3 Rockstar Reggie 13/8 > 5 Toems Model 6/4F > 6 Moredramakirstie 4/1 | ❌ | ✅ |
| 19:56 Yarmouth R7 | A2 462m | 3 Venom Storm 120p 29% > 1 Westway Buzz 96p 21% > 4 Easy Liberty 89p 19% | 1 Westway Buzz 7/2 > 4 Easy Liberty 6/5F > 3 Venom Storm 6/4 | ❌ | ✅ |
| 19:58 Harlow R21 | A7 415m | 1 Jumbos Mia 112p 28% > 5 Tis The Time 103p 25% > 3 Ballybreen Zeta 93p 21% | 3 Ballybreen Zeta 10/11F > 5 Tis The Time 4/1 > 1 Jumbos Mia 2/1 | ❌ | ✅ |
| 20:01 Nottingham R6 | OR3 500m | 5 Skeard Daisy May 132p 31% > 2 Bogger Bob 130p 30% > 3 Mitches Yorkie 101p 20% | 3 Mitches Yorkie 11/4 > 1 Carmac Cash 5/2 > 2 Bogger Bob 9/4F | ❌ | ✅ |
| 20:07 Towcester R8 | D5 270m | 2 Makeit Lauren 98p 23% > 1 Da Fox 93p 22% > 5 Choices Jean 86p 20% | 4 Hiya Salah 3/1 > 5 Choices Jean 4/1 > 3 Burrow Hyundi 10/3 | ❌ | ❌ |
| 20:13 Yarmouth R8 | A4 462m | 2 Tigermilk 119p 29% > 1 Cape Bridge 96p 21% > 4 Essjay Violetta 82p 17% | 4 Essjay Violetta 7/2 > 3 Savana Robbie 9/2 > 1 Cape Bridge 9/2 | ❌ | ✅ |
| 20:16 Harlow R22 | D4 238m | 1 Keeppullin Smurf 118p 29% > 6 Alohas Comet 110p 26% > 4 Macrompian Maid 87p 18% | 6 Alohas Comet 11/8F > 4 Macrompian Maid 5/1 > 1 Keeppullin Smurf 6/4 | ❌ | ✅ |
| 20:24 Towcester R9 | B5 460m | 2 Barnagrane Kid 116p 36% > 3 Choices Mile 98p 27% > 1 Great Time 76p 20% | 2 Barnagrane Kid 11/8F > 1 Great Time 10/3 > 3 Choices Mile 13/8 | ✅ | ✅ |
| 20:31 Yarmouth R9 | A6 462m | 5 Swift Engine 107p 22% > 2 Glory Diamond 105p 22% > 1 Razldazl Minty 95p 19% | 3 Savana Clowns 11/4 > 2 Glory Diamond 5/2F > 1 Razldazl Minty 5/1 | ❌ | ❌ |
| 20:34 Harlow R23 | D5 238m | 1 Derry Rebel 112p 28% > 3 Burgess Doireann 105p 25% > 5 Shortwood Ally 84p 19% | 4 Yo Hunter 5/4F > 3 Burgess Doireann 13/8 > 1 Derry Rebel 2/1 | ❌ | ❌ |
| 20:36 Nottingham R8 | OR 305m | 2 Blackstone Ten 52p 47% > 4 Common Moon 23p 31% > 6 Magical Eloise 0p 22% | 6 Magical Eloise 5/4F > 1 Salacres Machine 15/2 > 3 Yankee Leader 3/1 | ❌ | ✅ |
| 20:41 Towcester R10 | D3 270m | 3 Devon Sunset 130p 30% > 6 Coolmeen Jack 88p 16% > 5 Amka Bandit 86p 16% | 6 Coolmeen Jack 11/8F > 3 Devon Sunset 10/3 > 1 Clongour Duo 9/2 | ❌ | ✅ |
| 20:47 Yarmouth R10 | A9 462m | 1 Harlequin Eugene 97p 22% > 3 Good Queen 90p 20% > 2 Homesick Blues 88p 19% | 4 Dark Rum Chaser 9/4 > 6 Hunsdon Beauty 6/5F > 2 Homesick Blues 18/1 | ❌ | ❌ |
| 20:52 Harlow R24 | A7 415m | 3 Badminton Beach 97p 29% > 2 Townsend Abby 95p 28% > 6 Keepers Notgrove 90p 26% | 4 Hollywood Jive 6/4F > 3 Badminton Beach 7/2 > 1 Small But Speedy 16/1 | ❌ | ❌ |
| 20:54 Nottingham R9 | OR1 305m | 3 The Other Tank 130p 26% > 2 Avarua Lake 123p 24% > 5 Scooby Diamond 95p 16% | 3 The Other Tank 11/10F > 2 Avarua Lake 13/8 > 1 Vialli 11/2 | ✅ | ✅ |
| 20:59 Towcester R11 | A7 500m | 6 Camp Charlie 114p 30% > 4 Ballyclearyflash 92p 22% > 2 Cappa Gracie 91p 21% | 2 Cappa Gracie 9/4 > 6 Camp Charlie 6/4F > 3 Mustang Mania 20/1 | ❌ | ✅ |
| 21:04 Yarmouth R11 | D3 277m | 6 Rumour Has It 110p 26% > 4 Blackrose Susan 100p 22% > 5 Oscar 99p 22% | 5 Oscar 11/8F > 6 Rumour Has It 13/8 > 1 Lady Mist 10/1 | ❌ | ✅ |
| 21:09 Harlow R25 | D5 238m | 1 Nolas Bigfoot 114p 27% > 3 Savana Heaven 107p 25% > 4 Tyford Spot 102p 23% | 4 Tyford Spot 11/4 > 3 Savana Heaven 4/9F > 6 Bentley 20/1 | ❌ | ✅ |
| 21:11 Nottingham R10 | OR3 500m | 5 Bluejig Polly 123p 26% > 1 Busta Cherry 110p 22% > 6 Yellow Steeple 97p 18% | 2 Lynnia Queen 28/1 > 5 Bluejig Polly 11/4 > 6 Yellow Steeple 11/4 | ❌ | ❌ |
| 21:16 Towcester R12 | D4 270m | 4 Brinkleys Lila 138p 36% > 5 Rockstar Zoey 114p 25% > 2 Dreamin Madge 93p 19% | 4 Brinkleys Lila 13/8F > 2 Dreamin Madge 7/2 > 1 Freyas Tiger 5/1 | ✅ | ✅ |
| 21:23 Yarmouth R12 | A3 462m | 5 Bookseller 113p 23% > 1 In My Life 106p 21% > 6 Saleen Ace 91p 17% | 5 Bookseller 9/4F > 2 Fen Nannas Pride 5/1 > 1 In My Life 4/1 | ✅ | ✅ |
| 21:26 Harlow R26 | D5 238m | 2 Savana Empress 127p 33% > 4 Jumbos Meadow 110p 26% > 6 Bisto Rio 81p 17% | 6 Bisto Rio 13/8 > 1 Aim Two Please 11/8F > 3 Hollywood Athena 7/1 | ❌ | ✅ |
| 21:28 Nottingham R11 | OR 480m | 6 Salacres Nando 104p 22% > 2 Clonkeen Terry 101p 21% > 4 Glenvale Tommy 90p 18% | 1 Ballyboss Abi 6/5F > 4 Glenvale Tommy 11/4 > 3 Outdoor Leaf 13/2 | ❌ | ❌ |
| 21:46 Nottingham R12 | OR 500m | 2 Newinn Jolly 149p 41% > 6 Advantage Rule 96p 19% > 1 Wakawaka Eh Eh 89p 18% | 2 Newinn Jolly 1/4F > 5 Lisnakill Donnie (Res) 14/1 > 1 Wakawaka Eh Eh 9/2 | ✅ | ✅ |
| 10:02 Doncaster R1 | D3 275m | 5 Caher Rosie 116p 27% > 3 Black River 112p 25% > 4 Send For You 93p 19% | 2 Grouchos Davy 13/8J > 5 Caher Rosie 11/4 > 3 Black River 13/8J | ❌ | ❌ |
| 10:17 Doncaster R2 | D2 275m | 4 Private Soul 139p 36% > 3 Doubtful Tommy 98p 20% > 6 Hollyhill Mojo 93p 19% | 4 Private Soul 5/6F > 1 Vixons Cocktail 7/4 > 6 Hollyhill Mojo 8/1 | ✅ | ✅ |
| 10:30 Hove R1 | A4 500m | 4 Avarua Flojo 119p 25% > 6 Kerrs Apex 108p 22% > 3 Ballydarley Jack 88p 16% | 6 Kerrs Apex 5/2F > 2 Franco Jim 3/1 > 5 Dinner Billycat 5/1 | ❌ | ✅ |
| 10:32 Doncaster R3 | D3 275m | 6 Mcdara Bob 131p 40% > 5 Easy Find 101p 26% > 3 Ballinabola Moly 75p 18% | 4 Soonaddsup 6/5F > 3 Ballinabola Moly 5/4 > 6 Mcdara Bob 11/4 | ❌ | ❌ |
| 10:48 Doncaster R4 | B3 450m | 3 Knockdrum Crypto 109p 25% > 6 Dark Eddie 105p 24% > 2 Gethoffame 102p 23% | 3 Knockdrum Crypto 5/4F > 4 Millhouse Ian 7/1 > 6 Dark Eddie 11/8 | ✅ | ✅ |
| 10:49 Hove R2 | D1 285m | 6 Seefin Dot 122p 29% > 4 Avarua Herbie 114p 25% > 5 Oziblue 92p 19% | 5 Oziblue 4/1 > 6 Seefin Dot 2/1F > 1 Burrows Titan 7/1 | ❌ | ✅ |
| 11:00 Yarmouth R1 |  462m | 6 Masha 112p 26% > 3 Amber Bob 84p 17% > 1 Galinism 82p 17% | 3 Amber Bob 11/10F > 6 Masha 9/4 > 4 Make Sail 20/1 | ❌ | ✅ |
| 11:03 Monmore R1 | D2 264m | 3 Clonearl Swift 104p 24% > 4 Soap Box Heads 95p 21% > 5 Longacres Bertie 89p 19% | 4 Soap Box Heads 14/1 > 3 Clonearl Swift 9/2 > 6 Dorada Bionic 9/2 | ❌ | ✅ |
| 11:04 Doncaster R5 | B2 450m | 2 Abigails Marina 111p 30% > 5 Oakfield Lass 103p 27% > 3 Rebel Eclipse 94p 24% | 3 Rebel Eclipse 6/5F > 5 Oakfield Lass 9/4 > 1 Droopys Handyout 7/2 | ❌ | ✅ |
| 11:08 Hove R3 | A4 500m | 2 Fabulous Opera 110p 23% > 6 Razldazl Royco 105p 22% > 3 Coppice Denver 84p 16% | 4 Azura Skye 5/1 > 2 Fabulous Opera 5/2J > 1 Never Let Go 4/1 | ❌ | ❌ |
| 11:09 Romford R1 | A6 400m | 3 Bet Shes No Fool 117p 27% > 2 Velvet Kaela 101p 21% > 1 Zazzeras Iris 90p 18% | 1 Zazzeras Iris 6/4F > 3 Bet Shes No Fool 7/2 > 6 Da Capsule 4/1 | ❌ | ✅ |
| 11:10 Sheffield R1 | D3 280m | 4 Killeacle Heidi 142p 38% > 1 Angelwood 96p 20% > 6 Onlyfoolsnhorses 77p 15% | 6 Onlyfoolsnhorses 7/2 > 4 Killeacle Heidi 11/4 > 1 Angelwood 3/1 | ❌ | ✅ |
| 11:14 Nottingham R1 | A3 500m | 1 Fortanach Elsie 109p 22% > 2 Salacres Select 105p 21% > 5 Proper Sandy 94p 18% | 2 Salacres Select 3/1 > 4 Crafty Merino 7/4F > 1 Fortanach Elsie 15/2 | ❌ | ✅ |
| 11:17 Yarmouth R2 |  462m | 4 Coolside King 138p 31% > 6 Coolruss Ronnie 108p 20% > 3 Backing It Up 78p 13% | 2 Marwell 4/1 > 1 Westway Buzz 10/1 > 6 Coolruss Ronnie 7/2 | ❌ | ❌ |
| 11:19 Monmore R2 | A2 480m | 4 Hitit Agendavy 152p 81% > 1 Goldstar Michael 50p 19% > 2 Zenith Sultan 0p 0% | 1 Goldstar Michael 13/2 > 2 Good Maverick (Res) 2/1F > 5 Son Of Balder 5/1 | ❌ | ✅ |
| 11:21 Doncaster R6 | B2 450m | 6 Redbrick Daisy 140p 36% > 5 Redbrick Beckham 113p 24% > 4 Real Gone Kid 88p 17% | 2 Tommys Flavour 8/1 > 5 Redbrick Beckham 5/4 > 6 Redbrick Daisy 5/6F | ❌ | ❌ |
| 11:25 Romford R2 | A5 400m | 1 Tasty Turkish 102p 25% > 4 Thread Of Hope 102p 25% > 3 Lesleys Memory 83p 19% | 5 Yahoo Orla 15/2 > 1 Tasty Turkish 11/2 > 3 Lesleys Memory 7/2 | ❌ | ❌ |
| 11:27 Hove R4 | A1 500m | 5 Clonkeen Jim 123p 26% > 4 Unlock The Ace 103p 19% > 6 Mertonaby Simon 97p 18% | 2 Sheer Haze 9/4F > 4 Unlock The Ace 7/2 > 3 Droopys Delux 4/1 | ❌ | ❌ |
| 11:30 Nottingham R2 | D4 305m | 2 Eagles Dare 112p 41% > 1 Sudoky Zoom 97p 33% > 3 Swift Zebu 81p 26% | 2 Eagles Dare 13/8F > 1 Sudoky Zoom 5/2 > 3 Swift Zebu 9/4 | ✅ | ✅ |
| 11:32 Sheffield R2 | A3 500m | 5 Swift Quaid 141p 45% > 1 Gurtnacrehy Rhys 94p 23% > 2 Coleridge Jet 73p 17% | 5 Swift Quaid 7/4F > 2 Coleridge Jet 5/2 > 3 Romeo Zone 3/1 | ✅ | ✅ |
| 11:34 Yarmouth R3 |  462m | 3 Blue Robbie 115p 29% > 1 Crossfield Bella 103p 24% > 2 Don Garyoni 76p 17% | 1 Crossfield Bella 13/8F > 2 Don Garyoni 11/4 > 3 Blue Robbie 2/1 | ❌ | ✅ |
| 11:36 Monmore R3 | D3 264m | 1 Noruffsorscruffs 111p 26% > 4 Aero Fuengi 107p 24% > 6 Clonroosk Tom 106p 24% | 4 Aero Fuengi 9/4 > 6 Clonroosk Tom 2/1F > 1 Noruffsorscruffs 10/3 | ❌ | ✅ |
| 11:38 Doncaster R7 | D1 275m | 2 Skidrow Luna 127p 37% > 4 Shots Fired 106p 27% > 1 Hollyhill Sandy 83p 20% | 1 Hollyhill Sandy 7/2 > 4 Shots Fired 7/2 > 2 Skidrow Luna 11/4 | ❌ | ✅ |
| 11:41 Romford R3 | A12 400m | 6 Houdini Lass 99p 24% > 4 Dunbolg Gale 96p 22% > 5 Surely Mad 82p 18% | 6 Houdini Lass 6/4F > 4 Dunbolg Gale 7/2 > 1 Pharis Cashout 5/1 | ✅ | ✅ |
| 11:46 Hove R5 | A2 500m | 5 Hello Maggie 130p 28% > 6 Pour Decisions 108p 20% > 4 Jackpot Mpressiv 91p 16% | 5 Hello Maggie 6/4F > 6 Pour Decisions 7/2 > 1 Seomra Gobi 4/1 | ✅ | ✅ |
| 11:46 Nottingham R3 | A4 500m | 3 Unlikely Tom 133p 31% > 1 Tally Ho Molly 91p 17% > 2 Saleen Barry 88p 16% | 5 Worra Babe 4/1 > 4 Hollys Magic 11/2 > 2 Saleen Barry 11/8F | ❌ | ❌ |
| 11:51 Yarmouth R4 |  462m | 1 Lottie Blue 127p 26% > 2 Infortherun 122p 24% > 6 Murrow Pinatubo 103p 18% | 3 Illumination 15/8F > 6 Murrow Pinatubo 11/2 > 2 Infortherun 100/30 | ❌ | ❌ |
| 11:52 Monmore R4 | A6 480m | 6 Droopys Vanity 127p 34% > 3 Amka Raven 95p 21% > 5 Tullymurry Skies 92p 21% | 4 Cashed Irita 14/1 > 6 Droopys Vanity 2/1F > 5 Tullymurry Skies 4/1 | ❌ | ❌ |
| 11:54 Doncaster R8 | A1 483m | 4 Canageo 121p 28% > 1 Azeman 109p 23% > 3 Killduff Sasha 101p 21% | 3 Killduff Sasha 3/1 > 1 Azeman 7/1 > 4 Canageo 15/8 | ❌ | ✅ |
| 11:54 Sheffield R3 | A1 500m | 1 Drumdoit Fern 138p 42% > 6 Sparta Pro 104p 26% > 3 Slippy Keith 76p 17% | 6 Sparta Pro 3/1 > 4 Robbiethepostie 5/1 > 3 Slippy Keith 2/1 | ❌ | ✅ |
| 11:58 Romford R4 | A1 400m | 1 Inclement Shelby 137p 41% > 6 Another Solution 108p 27% > 4 Xtra Length 80p 18% | 1 Inclement Shelby 2/1 > 6 Another Solution 9/2 > 2 Bacon Burrger 11/2 | ✅ | ✅ |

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
- 15:48 Newcastle: previsto 6 Lexis Bullet (59p, perfil Limpo) · venceu 5 Strictly Vito · ""
- 15:53 Youghal: previsto 3 Marys Wisdom (61p, perfil Limpo) · venceu 4 Inniskeen Denis · ""
- 16:08 Newcastle: previsto 5 Charlies Top Gun (63p, perfil Limpo) · venceu 3 Slingshot Louie · ""
- 16:48 Newcastle: previsto 4 Wraysbury Angel (68p, perfil Limpo) · venceu 5 Greenwell Hagler · ""
- 17:30 Central Park: previsto 5 Windsor Times (62p, perfil Limpo) · venceu 2 Bowes Hill Bocko · ""
- 17:47 Star Pelaw: previsto 5 Tromora Grace (58p, perfil Limpo) · venceu 6 Lagile October · ""
- 17:50 Central Park: previsto 3 Ferndale Free (67p, perfil Limpo) · venceu 1 De Lollipop · ""
- 17:55 Towcester: previsto 1 Fabulous Trick (59p, perfil Irregular) · venceu 3 Dunbolg Sharon · ""
- 18:10 Central Park: previsto 6 Oioi Dannielle (61p, perfil Limpo) · venceu 3 Miss Puddy · ""
- 18:11 Doncaster: previsto 1 Bellmore Whiskey (59p, perfil Trombador) · venceu 2 Snazzy Bolger · ""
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
- 19:42 Shelbourne Park: previsto 5 Devalera (62p, perfil Limpo) · venceu 1 No Other Way · ""
- 19:45 Thurles: previsto 4 Kevinsfort Rusty (65p, perfil Limpo) · venceu 6 Gunters Charlie · ""
- 19:50 Dundalk: previsto 5 China Bluey (61p, perfil Limpo) · venceu 3 Bonnie Bill · ""
- 19:50 Mullingar: previsto 5 Arty Mary (62p, perfil Limpo) · venceu 1 Wicked Zoey · ""
- 19:54 Monmore: previsto 2 Aero Cor Blimey (35p, perfil Irregular) · venceu 1 Novak Dogovic · ""
- 19:59 Yarmouth: previsto 4 Bright Layla (66p, perfil Limpo) · venceu 3 Curraleigh Rose · ""
- 20:02 Romford: previsto 1 Paradise Clover (63p, perfil Trombador) · venceu 4 Jacquesinthebox · ""
- 20:04 Sheffield: previsto 1 Catunda Esme (55p, perfil Irregular) · venceu 6 Colrose Flyer · ""
- 20:10 Galway: previsto 4 Starson Belle (66p, perfil Limpo) · venceu 5 Summerfield Gem · ""
- 20:15 Thurles: previsto 2 Carneys Firmino (65p, perfil Limpo) · venceu 6 Grimbot Laya · ""
- 20:18 Dunstall Park: previsto 1 Transfusion (61p, perfil Limpo) · venceu 5 Noels Wizard · ""
- 20:22 Romford: previsto 1 Lego (64p, perfil Irregular) · venceu 5 Coloured Magic · ""
- 20:22 Waterford: previsto 5 Hooky Handicap (60p, perfil Limpo) · venceu 4 Comanche Hero · ""
- 20:35 Dundalk: previsto 4 Beretta Tanya (65p, perfil Trombador) · venceu 2 Tempered Soul · ""
- 20:36 Shelbourne Park: previsto 1 King Urban (68p, perfil Irregular) · venceu 5 Orderly Queue · ""
- 20:38 Sheffield: previsto 3 Cloondarone Ken (55p, perfil Irregular) · venceu 4 Teasys Pet · ""
- 20:42 Romford: previsto 3 Jan Jan (58p, perfil Trombador) · venceu 6 Four Votes · ""
- 20:45 Cork: previsto 1 Corrough Sam (57p, perfil Limpo) · venceu 4 Cronody Nova · ""
- 20:46 Hove: previsto 3 Scooby The Lady (68p, perfil Limpo) · venceu 6 Smokestack Saxon · ""
- 20:50 Central Park: previsto 4 Barnfield Story (57p, perfil Limpo) · venceu 2 Shes A Gooner · ""
- 20:54 Monmore: previsto 5 Bluejig Outlaw (54p, perfil Limpo) · venceu 1 Velvet Joe · ""
- 20:54 Shelbourne Park: previsto 3 Company Sargent (59p, perfil Limpo) · venceu 1 Ceekay Susie · ""
- 20:58 Dunstall Park: previsto 4 Undo (66p, perfil Trombador) · venceu 5 Bower Lioness · ""
- 21:02 Romford: previsto 6 Blue Shine (69p, perfil Limpo) · venceu 3 Minnies Sofia · ""
- 21:10 Galway: previsto 6 Menlo Bishop (61p, perfil Limpo) · venceu 1 Yup Isaid · ""
- 21:16 Waterford: previsto 1 Kooga Koko (57p, perfil Irregular) · venceu 4 Triangle Musashi · ""
- 21:25 Mullingar: previsto 4 Coolnahay (56p, perfil Irregular) · venceu 5 Home Oonagh · ""
- 21:30 Central Park: previsto 1 Westwood Bill (52p, perfil Trombador) · venceu 2 Distant Rover · ""
- 21:30 Galway: previsto 6 Crafty Freddo (55p, perfil Irregular) · venceu 4 Nashville · ""
- 21:30 Thurles: previsto 3 Lisdaleen Mona (62p, perfil Limpo) · venceu 2 Ebonys Music · ""
- 21:31 Star Pelaw: previsto 3 Loughside Roisin (58p, perfil Limpo) · venceu 2 Brindle Diva · ""
- 21:31 Tralee: previsto 2 Coolaheen Lady (48p, perfil Irregular) · venceu 1 Hype Reaction · ""
- 21:34 Waterford: previsto 2 Lucky Mover (64p, perfil Irregular) · venceu 6 Darocketman · ""
- 21:35 Dundalk: previsto 4 Clona Comet (65p, perfil Irregular) · venceu 1 De Bull · ""
- 21:37 Cork: previsto 6 Bundle Of Fivers (59p, perfil Trombador) · venceu 5 Faypoint Mickey · ""
- 21:46 Tralee: previsto 3 Killahan Charlie (65p, perfil Limpo) · venceu 5 Coolemore Gabby · ""
- 21:48 Yarmouth: previsto 3 Lansycomerlin (57p, perfil Trombador) · venceu 6 American Aray · ""
- 21:50 Dundalk: previsto 3 Frisky Ruby (60p, perfil Limpo) · venceu 6 Drumnafern Balor · ""
- 21:50 Limerick: previsto 4 Coolemount Shine (66p, perfil Trombador) · venceu 2 Kevinsfort Hardy · ""
- 21:54 Dunstall Park: previsto 3 Elemjay Lass (61p, perfil Trombador) · venceu 2 Unknown Harry · ""
- 22:02 Romford: previsto 4 Hollywood Bullet (59p, perfil Trombador) · venceu 5 Highway Bullet · ""
- 22:06 Limerick: previsto 2 Tyrap Bubbles (63p, perfil Limpo) · venceu 4 Private Lola · ""
- 22:10 Cork: previsto 2 Timmys Bucks (46p, perfil Limpo) · venceu 4 Faypoint Nemo · ""
- 22:16 Tralee: previsto 1 Myahs Rocket (70p, perfil Limpo) · venceu 2 Sundew Shane · ""
- 22:20 Romford: previsto 6 Droopys Peru (69p, perfil Trombador) · venceu 5 Tommys Amber · ""
- 10:57 Valley: previsto 5 Droopys Fearless (69p, perfil Limpo) · venceu 2 Baggios Wildcat · ""
- 11:21 Doncaster: previsto 3 Cockneys Zeus (60p, perfil Limpo) · venceu 6 Killieford Zoe · ""
- 11:27 Sunderland: previsto 5 Watermill Aurora (63p, perfil Trombador) · venceu 6 Kilara Viva · ""
- 11:34 Yarmouth: previsto 3 Swift Airy (62p, perfil Irregular) · venceu 5 Digby Girl · ""
- 11:45 Valley: previsto 4 First Sight (72p, perfil Limpo) · venceu 2 Cathals Rock · ""
- 11:52 Yarmouth: previsto 4 Tigermilk (60p, perfil Limpo) · venceu 6 Ballycowen Alfie · ""
- 11:54 Doncaster: previsto 3 Grouchos Holly (60p, perfil Limpo) · venceu 1 Manx Saskia · ""
- 12:04 Valley: previsto 5 Crokers Cian (62p, perfil Irregular) · venceu 2 Odds And Nods · ""
- 12:18 Sunderland: previsto 5 Croaghill Mandy (58p, perfil Limpo) · venceu 2 Kildonogue Derek · ""
- 12:46 Doncaster: previsto 4 Delightful Molly (61p, perfil Irregular) · venceu 5 Droopys Podium · ""
- 12:59 Yarmouth: previsto 1 Somersham Wolf (60p, perfil Limpo) · venceu 3 Infortherun · ""
- 13:08 Sunderland: previsto 5 Fagans Diva (54p, perfil Trombador) · venceu 4 Farnahoe Pearl · ""
- 13:19 Doncaster: previsto 4 Flosses Fendi (57p, perfil Limpo) · venceu 2 Times Are Bad · ""
- 13:26 Sunderland: previsto 4 Whitburnwarriors (61p, perfil Irregular) · venceu 2 Kilara Accord · ""
- 13:47 Valley: previsto 3 Glynnscross Buzz (61p, perfil Trombador) · venceu 2 Cefn Osian · ""
- 14:23 Hove: previsto 2 Letter Eileen (55p, perfil Limpo) · venceu 3 Slick Scout · ""
- 14:26 Lifford: previsto 3 Rathore Star (70p, perfil Limpo) · venceu 1 Chancer Jim · ""
- 14:29 Sheffield: previsto 2 Trickys Matilda (65p, perfil Limpo) · venceu 6 Aayamza Hawk · ""
- 14:36 Towcester: previsto 5 Jazzy Soul (60p, perfil Limpo) · venceu 2 Droopys Erlybird · ""
- 14:44 Lifford: previsto 4 Droopys Azalea (59p, perfil Limpo) · venceu 3 Nonie · ""
- 14:48 Sheffield: previsto 6 Terrys Belle (60p, perfil Limpo) · venceu 1 Grouchos Frank · ""
- 14:54 Towcester: previsto 6 No Jockey Needed (64p, perfil Trombador) · venceu 4 Annual Bucko · ""
- 15:01 Hove: previsto 5 Lupi Lopez (60p, perfil Limpo) · venceu 4 Alright Grace · ""
- 15:19 Hove: previsto 5 Ardera Sal (61p, perfil Limpo) · venceu 6 Flyers Geezer · ""
- 15:26 Sheffield: previsto 4 Droopys Role (68p, perfil Irregular) · venceu 5 Howay Matteo · ""
- 15:38 Hove: previsto 6 Public Warning (61p, perfil Limpo) · venceu 1 Kerrs Soon · ""
- 15:41 Lifford: previsto 4 Kerryroad Laura (56p, perfil Limpo) · venceu 5 False Rumour · ""
- 15:44 Sheffield: previsto 4 Brickhill Patsy (68p, perfil Irregular) · venceu 1 Kanturk Ace · ""
- 16:28 Towcester: previsto 4 Glencoe Queen (62p, perfil Limpo) · venceu 3 Fabulous Miley · ""
- 16:30 Limerick: previsto 2 Astro Belle (59p, perfil Limpo) · venceu 1 Tally Ho Belle · ""
- 16:45 Limerick: previsto 4 Missouri Live (62p, perfil Trombador) · venceu 5 Roscomroe Regie · ""
- 16:53 Hove: previsto 3 Riambo Lily (55p, perfil Trombador) · venceu 2 Mob Momentum · ""
- 16:59 Sheffield: previsto 3 Jazzy Design (60p, perfil Limpo) · venceu 2 King Nilsson · ""
- 17:30 Limerick: previsto 1 Hidden Romeo (0p, perfil None) · venceu 2 Bling Bling Mint · ""
- 17:31 Hove: previsto 3 Seomra Pipp (62p, perfil Limpo) · venceu 1 First Chosen · ""
- 17:49 Hove: previsto 1 Chisem Bubbles (54p, perfil Trombador) · venceu 3 Finnery Nike · ""
- 18:02 Towcester: previsto 3 Unlikely Sadie (60p, perfil Limpo) · venceu 2 Easy Texas · ""
- 18:08 Kinsley: previsto 6 Hazelgrove Pearl (66p, perfil Irregular) · venceu 4 Gizmo Panther · ""
- 18:26 Kinsley: previsto 6 Backscratcher (54p, perfil Limpo) · venceu 3 Hazelgrove Vixen · ""
- 18:29 Clonmel: previsto 3 Chamberlain Suzy (58p, perfil Limpo) · venceu 4 Wilderness Tiger · ""
- 18:30 Limerick: previsto 1 Susies Crackers (58p, perfil Limpo) · venceu 3 Vigorous Jazzy · ""
- 18:46 Clonmel: previsto 6 Pops Lottie (57p, perfil Limpo) · venceu 3 Mylane Peppy · ""
- 20:16 Clonmel: previsto 6 Highview Magical (70p, perfil Limpo) · venceu 2 Rathdown Lucy · ""
- 21:26 Clonmel: previsto 3 Breakaway Snooks (63p, perfil Limpo) · venceu 1 Stephens Ghost · ""
- 10:32 Harlow: previsto 2 Soldeu (58p, perfil Trombador) · venceu 4 Tullymurry Croft · ""
- 10:48 Harlow: previsto 4 Flyers Lily (67p, perfil Irregular) · venceu 6 Ferndale Kit · ""
- 11:00 Youghal: previsto 1 Hollyhill Dizzy (50p, perfil Irregular) · venceu 3 Charlie Sid · ""
- 11:01 Dunstall Park: previsto 4 Timahoe Rocky (66p, perfil Trombador) · venceu 6 Elsies Aoife · ""
- 11:04 Harlow: previsto 4 Cofam Princess (63p, perfil Irregular) · venceu 1 Glynnscross Blue · ""
- 11:21 Harlow: previsto 6 Edermine Bucks (59p, perfil Limpo) · venceu 3 Ballybrennan Tim · ""
- 11:27 Romford: previsto 1 Young Sienna (59p, perfil Trombador) · venceu 5 Lollipop Lucy · ""
- 11:38 Harlow: previsto 4 Browns Barbie (59p, perfil Trombador) · venceu 2 Highview Guid · ""
- 11:43 Romford: previsto 2 Chapel Gardens (57p, perfil Trombador) · venceu 6 Orange Ryan · ""
- 11:45 Youghal: previsto 6 Shlowdown Ranger (66p, perfil Limpo) · venceu 5 Farout Duke · ""
- 11:52 Dunstall Park: previsto 1 Babbaloola (58p, perfil Limpo) · venceu 5 Society Paddy · ""
- 12:18 Romford: previsto 5 Cowboy Terry (65p, perfil Trombador) · venceu 4 Four Under Par · ""
- 12:29 Harlow: previsto 2 Knotmor Oscar (74p, perfil Limpo) · venceu 3 Velvet Carla · ""
- 12:42 Dunstall Park: previsto 3 Kilwest Ruby (63p, perfil Trombador) · venceu 1 Ivys Holly · ""
- 12:46 Harlow: previsto 3 Gothic Lucretia (57p, perfil Trombador) · venceu 2 Long Ago Fado · ""
- 13:17 Dunstall Park: previsto 5 Swift Wife (56p, perfil Limpo) · venceu 2 Lizies Legacy · ""
- 13:54 Harlow: previsto 4 Everleys Emerald (61p, perfil Irregular) · venceu 3 Paradise Liberty · ""
- 14:54 Central Park: previsto 4 Lets Go Johnny (62p, perfil Limpo) · venceu 5 Mohican Lucy · ""
- 15:22 Doncaster: previsto 4 Droopys Advance (60p, perfil Irregular) · venceu 2 Hawkfield Kopek · ""
- 15:32 Central Park: previsto 6 Insane Investa (62p, perfil Limpo) · venceu 3 Midian Pearl · ""
- 15:41 Doncaster: previsto 5 Keady Cashout (65p, perfil Limpo) · venceu 4 Canageo · ""
- 16:03 Sunderland: previsto 5 Neon Rebel (62p, perfil Trombador) · venceu 6 Kittys The Boss · ""
- 16:22 Sunderland: previsto 5 Tullymurry Peg (69p, perfil Limpo) · venceu 6 Cape Quest · ""
- 16:34 Monmore: previsto 1 Newinn Rocky (55p, perfil Irregular) · venceu 5 Phoenix Diva · ""
- 16:37 Doncaster: previsto 1 Midian Lass (60p, perfil Limpo) · venceu 2 Mahomes · ""
- 16:47 Central Park: previsto 5 Batter Away (62p, perfil Limpo) · venceu 4 Mole Or Toad · ""
- 16:53 Monmore: previsto 1 Tromora Finn (67p, perfil Irregular) · venceu 5 Bang On Hollie · ""
- 16:59 Sunderland: previsto 3 Ballyroe Blue (62p, perfil Irregular) · venceu 2 Helicopter Lotty · ""
- 17:14 Doncaster: previsto 4 Ruffian Kimber (56p, perfil Limpo) · venceu 1 Magical Boss · ""
- 17:37 Sunderland: previsto 5 Blackeyed Keyes (61p, perfil Limpo) · venceu 3 Westforth Calvin · ""
- 17:56 Sunderland: previsto 5 Swift Valve (63p, perfil Limpo) · venceu 4 Linton Lucy · ""
- 18:11 Harlow: previsto 5 Tis The Time (57p, perfil Trombador) · venceu 6 Leathems Bingo · ""
- 18:14 Yarmouth: previsto 4 Hunsdon Jimmy (59p, perfil Irregular) · venceu 6 Droopys Timeline · ""
- 18:26 Towcester: previsto 2 El Prez Elsie (65p, perfil Irregular) · venceu 1 Ballyquinsheldon · ""
- 18:31 Yarmouth: previsto 6 Murrow Pinatubo (63p, perfil Limpo) · venceu 5 Clonroosk Dan · ""
- 18:46 Harlow: previsto 5 Kilbride Duchess (56p, perfil Trombador) · venceu 6 Hi Tonto · ""
- 18:53 Nottingham: previsto 6 Roanna Ash (58p, perfil Limpo) · venceu 4 Broomfleet Flyer · ""
- 19:04 Harlow: previsto 3 Romeo Reign (69p, perfil Limpo) · venceu 4 Links Aphrodite · ""
- 19:06 Yarmouth: previsto 5 Foxrock Sive (53p, perfil Limpo) · venceu 2 Whisper Dolly · ""
- 19:16 Towcester: previsto 2 Syonara (56p, perfil Limpo) · venceu 3 Melbury Meteor · ""
- 19:27 Nottingham: previsto 3 Biblical (76p, perfil Irregular) · venceu 5 Lisnakill Donnie · ""
- 19:49 Towcester: previsto 3 Footfield Mouse (57p, perfil Limpo) · venceu 4 Eire Katie · ""
- 20:41 Towcester: previsto 6 Run Kirstie Run (64p, perfil Limpo) · venceu 5 Loher Mag · ""
- 20:52 Harlow: previsto 4 My Bella Rose (64p, perfil Trombador) · venceu 5 Skidrow Maria · ""
- 20:54 Nottingham: previsto 3 Gallant Star (58p, perfil Irregular) · venceu 2 Avarua Lake · ""
- 20:59 Towcester: previsto 3 Da Foggy Dew (55p, perfil Irregular) · venceu 5 Trapstyle Wee · ""
- 21:16 Towcester: previsto 5 Coolmeen Jack (58p, perfil Limpo) · venceu 6 Romeo Arrow · ""
- 21:23 Yarmouth: previsto 2 Harlequin Rose (69p, perfil Trombador) · venceu 3 Yummy Yummy · ""
- 21:28 Nottingham: previsto 3 Magical Jason (57p, perfil Irregular) · venceu 4 Headford Cian · ""
- 11:09 Newcastle: previsto 6 Canny Smokey (112p, perfil Limpo) · venceu 4 Text Noah · "early pace, led first"
- 11:18 Sheffield: previsto 4 Lightfoot Angel (128p, perfil Irregular) · venceu 2 Keady Dinger · "led from first"
- 12:01 Newcastle: previsto 5 El Mirador (80p, perfil Irregular) · venceu 2 Springwell Ruby · "led third"
- 12:18 Newcastle: previsto 5 Romeo Justice (114p, perfil Limpo) · venceu 4 Maria The Miller · "quick away, middle, always led"
- 12:34 Newcastle: previsto 5 Droopys Coach (46p, perfil Limpo) · venceu 4 Jacktavern Jax · "led near line"
- 12:42 Sheffield: previsto 1 Miller Ned (106p, perfil Limpo) · venceu 4 Drumdoit Lyra · "early pace, led from first"
- 13:17 Sheffield: previsto 6 Mid Tipp Sarah (93p, perfil Limpo) · venceu 1 Easy Euros · "early pace, led from first"
- 14:08 Valley: previsto 5 Crokers Maple (99p, perfil Limpo) · venceu 1 Tickets Holly · "quick away, always led, rails"
- 14:14 Newcastle: previsto 3 Blackhouse Bolt (124p, perfil Irregular) · venceu 5 Solway Bluebell · "middle to wide, led run-up"
- 14:23 Romford: previsto 5 Aint Bothered (142p, perfil Irregular) · venceu 3 Finbarrs Laugh · "quick away, middle to rails, always led"
- 14:41 Romford: previsto 3 Ashwood Links (112p, perfil Irregular) · venceu 6 Droopys Cassia · "quick away, wide, always led"
- 14:49 Monmore: previsto 2 Return Fire (123p, perfil Irregular) · venceu 5 Aurora Sky · "wide, led fourth"
- 15:38 Romford: previsto 2 Bee Inmy Bonnet (116p, perfil Trombador) · venceu 5 Yahoo Orla · "early pace, middle to wide, led fourth"
- 16:34 Romford: previsto 1 Pawed And Bowled (117p, perfil Irregular) · venceu 6 Razldazl Layla · ""
- 16:42 Monmore: previsto 3 Eternal Spirit (140p, perfil Irregular) · venceu 4 Aero Mockery · ""
- 16:53 Romford: previsto 4 Woodcliff Tahiti (93p, perfil Trombador) · venceu 5 Razldazl Tully · ""
- 17:49 Romford: previsto 5 Unmistakeable (135p, perfil Irregular) · venceu 6 Kilbride Office · ""
- 18:11 Star Pelaw: previsto 6 Cream Biscuit (129p, perfil Limpo) · venceu 3 Blackstone Senna · ""
- 18:29 Star Pelaw: previsto 3 Releaseyawiggle (96p, perfil Limpo) · venceu 2 Philipstown Tomo · ""
- 18:53 Sunderland: previsto 4 Pookies Ushuaia (124p, perfil Limpo) · venceu 3 Deelish Rocky · ""
- 19:06 Central Park: previsto 6 Simon John (110p, perfil Limpo) · venceu 5 Speedy Gojo Fast · ""
- 19:44 Sunderland: previsto 3 Up From Eskragh (104p, perfil Trombador) · venceu 1 Happywood · ""
- 19:49 Towcester: previsto 2 Trapstyle Bluey (144p, perfil Irregular) · venceu 3 Slick Suir · ""
- 21:04 Central Park: previsto 3 Yassoo Gee One (113p, perfil Irregular) · venceu 5 Bonville Secret · ""
- 21:11 Sunderland: previsto 3 Burkos Wicked (112p, perfil Limpo) · venceu 2 Reneas Boy · ""
- 21:16 Towcester: previsto 3 Droopys Mikayla (111p, perfil Limpo) · venceu 2 Gurtnacrehy Noah · ""
- 21:23 Central Park: previsto 2 Millbank Rocco (132p, perfil Irregular) · venceu 6 Devonshire Ace · ""
- 10:32 Harlow: previsto 2 Fenview Luca (128p, perfil Irregular) · venceu 6 Front Boo · "always led, wide"
- 11:04 Harlow: previsto 5 Blundel Croia (103p, perfil Trombador) · venceu 1 Blue Gemstone · "crowded first, led near line"
- 11:09 Nottingham: previsto 1 Churchill Boy (128p, perfil Limpo) · venceu 3 Saleen Swan · "early pace, always led, rails to middle"
- 11:36 Monmore: previsto 1 Beating Statues (127p, perfil Irregular) · venceu 4 Dapper Addy · "quick away, middle, always led"
- 11:46 Kinsley: previsto 5 Fridays Finn (118p, perfil Limpo) · venceu 4 Hazelgrove Raven · "slow away and finished well"
- 11:52 Monmore: previsto 5 Flyhigh Spinner (137p, perfil Irregular) · venceu 6 Butterbean · "quick away, wide, drew clear"
- 11:54 Harlow: previsto 1 Mykindaguy (109p, perfil Irregular) · venceu 3 Pearseys Dasher · "forced to check fourth, led run-in"
- 12:12 Harlow: previsto 5 Moaning Gabriel (117p, perfil Trombador) · venceu 3 Very Busy · "always led, middle to rails"
- 12:14 Nottingham: previsto 3 Swift Lama (109p, perfil Irregular) · venceu 4 Hollys Magic · "early pace, soon led, middle"
- 12:37 Kinsley: previsto 6 Revilo Eagle (103p, perfil Limpo) · venceu 1 Jennywins · "slow away and finished well"
- 12:48 Nottingham: previsto 4 Skyfall Orna (103p, perfil Trombador) · venceu 3 Salacres Sahara · "early pace, led first, middle to rails"
- 12:54 Kilkenny: previsto 5 Chiltern Emmie (113p, perfil Limpo) · venceu 4 Quattro Molly · "challenged third, led near line"
- 12:59 Monmore: previsto 6 El Barno Blitz (110p, perfil Irregular) · venceu 1 Cazzers Bassey · "quick away, rails, ran on"
- 13:12 Kilkenny: previsto 3 Kiltegan Lucy (114p, perfil Trombador) · venceu 1 Comer Sky · "always led, clear run"
- 13:21 Nottingham: previsto 4 Wolf Flare (125p, perfil Irregular) · venceu 6 Bub Huddy · "early pace, always led, wide"
- 13:36 Nottingham: previsto 6 Bredinthe Purple (103p, perfil Irregular) · venceu 1 Ruths Lass · "early pace, led first, rails to middle"
- 13:47 Kilkenny: previsto 5 Scotrath Bleu (113p, perfil Irregular) · venceu 2 Chiltern Jasmine · "always led, drew clear"
- 13:52 Nottingham: previsto 5 Roanna Grout (123p, perfil Limpo) · venceu 3 Hollywell Flint · "early pace, always led, middle to rails"
- 13:58 Kinsley: previsto 3 Catunda Mila (117p, perfil Irregular) · venceu 4 Ballintuber Eve · "quick away, always led"
- 14:08 Valley: previsto 2 Indian Night (96p, perfil Trombador) · venceu 5 Breffni Tina · "quick away, always led, middle"
- 14:09 Nottingham: previsto 3 Darley Fatty (107p, perfil Limpo) · venceu 6 Honeyhill Olivia · "disputed lead from third"
- 14:36 Sunderland: previsto 1 Zesty Raspberry (113p, perfil Limpo) · venceu 3 Knockduff Boss · "middle, always led"
- 14:41 Hove: previsto 2 Why So Blue (103p, perfil Irregular) · venceu 5 Breakout Bullet · "wide, led first"
- 15:07 Newcastle: previsto 1 Private Express (103p, perfil Limpo) · venceu 2 Blackhouse Cat · "led run-in"
- 15:26 Newcastle: previsto 6 Fabulous Myoki (6p, perfil Limpo) · venceu 3 Slippy Poppy · "wide, led fifth"
- 15:38 Hove: previsto 3 Au Revoir (93p, perfil Trombador) · venceu 4 Pomba Alan · "middle, led run-in"
- 15:57 Hove: previsto 4 Gin For Lisa (140p, perfil Irregular) · venceu 5 Barley Mo · "early pace, middle, led run-up"
- 15:59 Valley: previsto 5 Memories Clash (117p, perfil Limpo) · venceu 1 Sawpit Seagull · "slow away, hit rails first, led run-in, rails"
- 16:03 Newcastle: previsto 4 Rowington Ruby (106p, perfil Limpo) · venceu 2 Sivako · "bumped first, led fourth"
- 16:09 Sunderland: previsto 6 Eviesteel Hope (119p, perfil Trombador) · venceu 4 Rosie Get Up · "led run-in"
- 16:16 Hove: previsto 4 My Tiny Trainer (116p, perfil Irregular) · venceu 6 Seomra Benji · "early pace, middle to wide, led three quarters, drew clear"
- 16:41 Newcastle: previsto 6 Ballyhimikin Meg (10p, perfil Limpo) · venceu 3 Fern Blitz · "led near line"
- 16:59 Newcastle: previsto 5 Crooks Nottofar (125p, perfil Limpo) · venceu 1 Evening Call · "rails, led fourth"
- 17:06 Sunderland: previsto 4 Rising Delight (112p, perfil Limpo) · venceu 6 Slanestown Bear · "wide, led first"
- 17:18 Newcastle: previsto 2 Trevorfoot (96p, perfil Irregular) · venceu 6 Katies Captain · "slow away, wide, led half"
- 17:24 Sunderland: previsto 4 Bathams Panther (121p, perfil Limpo) · venceu 1 Ballinulty Sue · "rails, crowded and led third"
- 18:26 Romford: previsto 2 Inclement Motion (119p, perfil Irregular) · venceu 6 False Tears · "early pace, wide, challenged from third to led three quarters"
- 18:29 Harlow: previsto 2 Aero Callie (88p, perfil Trombador) · venceu 3 Amorim · "early pace, crowded and led first, middle"
- 18:31 Yarmouth: previsto 2 Blackrose Blue (103p, perfil Limpo) · venceu 5 Romantic Jack · "middle to wide, always led"
- 18:37 Dunstall Park: previsto 5 Rapido Beat (116p, perfil Limpo) · venceu 4 Batmans Gift · "slow away, middle to wide, crowded first, finished well"
- 18:39 Mullingar: previsto 3 Lahinch Toby (120p, perfil Limpo) · venceu 2 Klombo · "led run-up, clear run"
- 18:42 Romford: previsto 3 Card Or Cash (112p, perfil Irregular) · venceu 1 Inclement Shelby · "quick away, rails, bumped first, always led"
- 18:46 Harlow: previsto 1 Old Fort Lakota (130p, perfil Irregular) · venceu 2 Blitz Hurricane · "middle and crowded run-up, led run-in"
- 19:27 Dunstall Park: previsto 1 Heathmill Nidge (70p, perfil Irregular) · venceu 6 Magical Sparkle · "early pace, wide, always led"
- 19:31 Mullingar: previsto 4 Kuma Daenerys (122p, perfil Limpo) · venceu 6 Bogcross Pronto · "fast away, led run-in"
- 19:49 Romford: previsto 6 Keefill Darwin (138p, perfil Irregular) · venceu 5 Da Young Lad · "early pace, middle to wide, led first"
- 19:56 Yarmouth: previsto 6 Saleen Ace (110p, perfil Limpo) · venceu 4 Miss Massie · "middle, led run-up, drew clear"
- 20:01 Dunstall Park: previsto 3 Goldcash Warrior (106p, perfil Irregular) · venceu 1 Kick On Archie · "early pace, rails, crowded third, always led, stayed best"
- 20:34 Harlow: previsto 6 Annadown Debbie (104p, perfil Irregular) · venceu 5 Mickey Tee · "led run-up, middle to wide"
- 20:36 Dunstall Park: previsto 4 Whisky Man (127p, perfil Limpo) · venceu 5 Droopys Pioneer · "early pace, middle, bumped and led first"
- 20:41 Romford: previsto 2 Strideaway Jamie (125p, perfil Irregular) · venceu 1 Alana The Second · "early pace, rails, led first"
- 20:54 Dunstall Park: previsto 2 Sparta Bell (129p, perfil Irregular) · venceu 5 Shockwave Salina · "early pace, wide, led first"
- 20:59 Romford: previsto 5 Underground Adz (111p, perfil Irregular) · venceu 6 Stormy Pat · "quick away, wide, always led"
- 21:11 Dunstall Park: previsto 3 Camp Robin (108p, perfil Limpo) · venceu 2 Unknown Harry · "rails, crowded first and three-quarters, finished well"
- 11:14 Kinsley: previsto 1 Grovenor Jessie (109p, perfil Irregular) · venceu 2 Setthealarm · "quick away, always led"
- 11:25 Nottingham: previsto 4 Skyfall Kitzie (138p, perfil Irregular) · venceu 3 Hardy Bucko · "early pace, always led, middle to rails"
- 11:29 Waterford: previsto 2 Knockduff Wild (117p, perfil Limpo) · venceu 3 Slaneyside Fame · "led first, clear run"
- 11:36 Sheffield: previsto 1 Catunda Trixie (120p, perfil Limpo) · venceu 3 Ast Milgi Du · "quick away, always led"
- 11:41 Nottingham: previsto 5 Fortanach Elsie (86p, perfil Irregular) · venceu 2 Ferryforth Mary · "led run-in, rails to middle"
- 11:58 Nottingham: previsto 3 Firebird Queenie (106p, perfil Limpo) · venceu 6 Vale Bluebell · "led run-in, rails"
- 12:20 Kinsley: previsto 4 Take Top Spot (138p, perfil Limpo) · venceu 1 Ballymac Alyssa · "led from second"
- 12:31 Nottingham: previsto 2 Swift Herman (102p, perfil Irregular) · venceu 3 Harwell Blondie · "early pace, led to third, disputed, led from fourth"
- 12:37 Kinsley: previsto 6 Killieford Kayla (118p, perfil Limpo) · venceu 1 Scuba Stevie · "early pace, led near line"
- 12:38 Waterford: previsto 1 Eyup Bumble (138p, perfil Limpo) · venceu 3 Slaneyside Ace · "led first, finished well"
- 12:42 Sheffield: previsto 5 Dusty Path (73p, perfil Limpo) · venceu 3 Gangster Wildcat · "led three quarters"
- 12:48 Nottingham: previsto 6 Honeyhill Lottie (127p, perfil Limpo) · venceu 3 Longacres Smoke · "led near line, middle to rails"
- 13:06 Nottingham: previsto 4 Klassical Davy (146p, perfil Irregular) · venceu 3 Charcoal · "led first, middle to rails"
- 13:11 Kinsley: previsto 3 Zebedee Vienna (116p, perfil Limpo) · venceu 4 Unknown Daisy · "slow away and finished well"
- 13:52 Nottingham: previsto 2 Legion Cash Out (130p, perfil Trombador) · venceu 3 Newinn Rosie · "led run-in, middle to rails"
- 13:58 Kinsley: previsto 1 Hollywell Gypsy (148p, perfil Irregular) · venceu 4 Grovenor Apache · "very quick away, always led"
- 14:09 Nottingham: previsto 5 Blackfriars Gold (104p, perfil Irregular) · venceu 4 Keefill Beth · "disputed lead from fourth, middle"
- 15:22 Limerick: previsto 4 Ballyregan Enid (120p, perfil Limpo) · venceu 1 Racy Roxy · "led first, always led"
- 15:26 Dunstall Park: previsto 6 Dutch Caboom (125p, perfil Irregular) · venceu 1 Southfield Ace · "rails to middle, crowded and led first"
- 15:38 Central Park: previsto 1 Bawnfune Belle (117p, perfil Limpo) · venceu 5 Blazeaway Kiss · "middle to wide, led near line"
- 16:03 Dunstall Park: previsto 5 Saka Cracker (116p, perfil Irregular) · venceu 3 Brosna Wood · "slow away, middle, forced to check second, led run-in"
- 16:16 Central Park: previsto 1 Canal River (123p, perfil Irregular) · venceu 5 Nineteen Bold · "middle to wide, quick away, always led, held on"
- 16:22 Dunstall Park: previsto 1 Outa The Clouds (115p, perfil Irregular) · venceu 4 Aldean Spice · "middle, forced to check and crowded first, led three quarters"
- 16:34 Central Park: previsto 5 Roaming Pilot (111p, perfil Irregular) · venceu 6 Savana Mai · "wide, quick away, always led, missed trouble first"
- 16:37 Limerick: previsto 1 Gortkelly Hazard (110p, perfil Limpo) · venceu 4 Carrigmore Milo · "always led, finished well"
- 16:53 Central Park: previsto 3 Super Trick (116p, perfil Limpo) · venceu 2 Stophers Witch · "middle to rails, early pace, led half"
- 16:56 Limerick: previsto 2 Lingrawn Focus (104p, perfil Limpo) · venceu 4 Millmount Socks · "strong finish, led near line"
- 17:06 Towcester: previsto 5 Ballycleary Java (124p, perfil Irregular) · venceu 3 Ballycleary Diva · "middle to rails, early pace, soon led"
- 17:12 Central Park: previsto 4 Russmur Dancer (118p, perfil Irregular) · venceu 1 Weevil Knievel · "rails, early pace, slightly bumped and led first, held on"
- 17:14 Limerick: previsto 1 Shanakyle Valley (117p, perfil Trombador) · venceu 6 Riverdale Ash · "challenged three quarters, led near line"
- 17:31 Central Park: previsto 3 Coolside Spyman (128p, perfil Limpo) · venceu 2 Always Hoffa · "rails to middle, quick away, always led"
- 17:37 Dunstall Park: previsto 5 We Dont Know (124p, perfil Limpo) · venceu 1 Pharis Pearl · "rails, soon led, finished well"
- 17:43 Towcester: previsto 5 Coppice Thomas (119p, perfil Limpo) · venceu 3 Mums Jill · "middle, led half"
- 17:46 Limerick: previsto 6 Ready To Shine (114p, perfil Limpo) · venceu 1 Snuggie Dash · "crowded first, led near line"
- 18:02 Towcester: previsto 4 Coolmeen Chloe (140p, perfil Irregular) · venceu 3 Greencroft Bruno · "middle, early pace, led run-in"
- 18:29 Valley: previsto 5 Hawkfield Echo (113p, perfil Limpo) · venceu 3 Mylerstown Sage · "quick away, middle"
- 18:53 Newcastle: previsto 2 Friendcalledfire (92p, perfil Irregular) · venceu 6 Grouchos Sparkle · "soon led, left clear first"
- 18:59 Hove: previsto 3 Mylane Curly (112p, perfil Trombador) · venceu 6 Suppress Success · "early pace, wide, led first"
- 19:16 Hove: previsto 2 Saw Blaze (130p, perfil Trombador) · venceu 4 Millionairess · "early pace, middle, crowded first, led near line"
- 19:27 Newcastle: previsto 3 Howay Miley (111p, perfil Trombador) · venceu 5 Thanks Magic · "soon led"
- 19:31 Enniscorthy: previsto 6 Chloes Minute (128p, perfil Limpo) · venceu 2 Whitewood Murf · "clear run, finished well"
- 19:39 Monmore: previsto 1 Bounceback Bucks (105p, perfil Irregular) · venceu 2 Aero Skidoo · "early pace, rails, led half, ran on"
- 19:42 Shelbourne Park: previsto 4 Deckies Tornado (100p, perfil Trombador) · venceu 2 Boystown · "led run-in, stayed well"
- 19:49 Hove: previsto 4 Blarney Roy (134p, perfil Irregular) · venceu 1 Yougo Freddie · "early pace, rails, led second"
- 20:02 Shelbourne Park: previsto 5 Drumcrow Magico (135p, perfil Irregular) · venceu 1 Gealltanas Bill · "quick away, held on"
- 20:16 Valley: previsto 1 Mongys Sydney (0p, perfil Sem dados) · venceu 4 Ashway Joe · "led second, wide"
- 20:19 Newcastle: previsto 5 Darcys Dude (141p, perfil Limpo) · venceu 3 Grouchos Chief · "quick away, always led"
- 20:41 Hove: previsto 2 Tea For Me (124p, perfil Limpo) · venceu 3 Slick Scout · "early pace, middle, led third"
- 20:47 Monmore: previsto 4 Derrymoyle Blue (150p, perfil Irregular) · venceu 1 Dromano Echo · "early pace, rails, led third, held on"
- 20:59 Hove: previsto 4 Yougo Finn (116p, perfil Trombador) · venceu 3 Cloheena Del Boy · "early pace, middle, led quarter"
- 21:02 Shelbourne Park: previsto 6 Highview Focus (100p, perfil Limpo) · venceu 3 Cue The Blue · "challenged run up, led first"
- 21:04 Monmore: previsto 6 Lukey Bee (122p, perfil Trombador) · venceu 1 Crossfield Jess · "rails, crowded first, led second"
- 21:12 Enniscorthy: previsto 1 Stripe Aoife (0p, perfil Sem dados) · venceu 3 Donishall Ace · "quick away, held on"
- 21:16 Hove: previsto 3 Droopys Prospect (117p, perfil Limpo) · venceu 6 Stan And Deliver · "early pace, wide, baulked and led first"
- 21:22 Shelbourne Park: previsto 5 Darraghs Cashout (149p, perfil Limpo) · venceu 6 Kilmore Tomahawk · "bumped first, led third"
- 21:42 Shelbourne Park: previsto 4 Wishful Peggy (116p, perfil Trombador) · venceu 5 At Large · "early pace, led first"
- 10:32 Harlow: previsto 3 Hatmore Stockey (104p, perfil Trombador) · venceu 5 Catunda Cash · "always led, middle"
- 10:48 Harlow: previsto 5 Yahoo Anna (108p, perfil Limpo) · venceu 6 Savourtheflavour · "early pace, led first, very wide second"
- 11:01 Hove: previsto 5 Adalida (114p, perfil Limpo) · venceu 4 Stefans Bomb · "early pace, middle, led quarter"
- 11:27 Central Park: previsto 3 Sterling Lady (126p, perfil Trombador) · venceu 4 Shadow Warrior · "middle, early pace, led fourth"
- 11:34 Hove: previsto 6 Razldazl Royco (109p, perfil Irregular) · venceu 3 Close To You · "middle to rails, crowded and checked wide first, ran on"
- 11:38 Harlow: previsto 2 Highview Guid (103p, perfil Irregular) · venceu 3 Cofam Spurs · "led second, middle"
- 11:43 Central Park: previsto 6 King Iggy (131p, perfil Limpo) · venceu 4 Swift United · "middle, early pace, led second"
- 11:45 Mullingar: previsto 5 Revilo Grace (108p, perfil Limpo) · venceu 4 Control Tower · "challenged half, led fourth"
- 11:52 Hove: previsto 2 Irrelevent (121p, perfil Limpo) · venceu 5 Dinner Billycat · "wide, led fourth"
- 12:01 Central Park: previsto 5 Windsor Times (110p, perfil Limpo) · venceu 2 Sportsmans Jet · "middle to rails, led three quarters"
- 12:12 Harlow: previsto 6 Ballintine Ten (101p, perfil Limpo) · venceu 1 Cofam Girl · ""
- 12:26 Hove: previsto 4 Punk Rock Picard (103p, perfil Irregular) · venceu 5 Crude Dude · "slow away, wide first to second, crowded fourth, led near line"
- 12:38 Mullingar: previsto 5 Getup Me Moosh (102p, perfil Limpo) · venceu 2 Killeshil Hazel · "led fourth, held on"
- 12:59 Hove: previsto 2 Bengals Champ (121p, perfil Irregular) · venceu 6 Short Blue · "wide, led second"
- 13:03 Harlow: previsto 3 Velvet Carla (123p, perfil Limpo) · venceu 2 Moaning Mccoist · "early pace, led second, rails to middle"
- 13:08 Central Park: previsto 2 Devonshire Lady (144p, perfil Irregular) · venceu 4 Cold Blow Lane · "middle, led run-in"
- 13:12 Mullingar: previsto 1 Generationcash (117p, perfil Trombador) · venceu 3 Lightfoot Vine · "challenged half, led near line"
- 13:17 Hove: previsto 5 Reefer Madness (105p, perfil Trombador) · venceu 6 Airlie Coogee · "crowded fourth, led run-in"
- 13:33 Hove: previsto 3 Punk Rock Rose (128p, perfil Irregular) · venceu 1 Sheer Haze · "middle and crowded first, led second to third, disputed lead from third"
- 13:51 Hove: previsto 1 Punkrock Hotshot (101p, perfil Irregular) · venceu 5 Herbanator · "slow away, wide, ran on"
- 13:59 Central Park: previsto 3 Outdoor Annie (116p, perfil Trombador) · venceu 4 Snowdon Champ · "middle, slightly crowded second, led fourth"
- 14:11 Harlow: previsto 4 Moaning Ross (102p, perfil Irregular) · venceu 5 Catunda Theo · "always led, middle to wide"
- 14:36 Newcastle: previsto 3 Droopys Renee (98p, perfil Limpo) · venceu 4 Byebye Tonali · "quick away, middle, always led"
- 15:03 Star Pelaw: previsto 1 Freedom Ozark (141p, perfil Irregular) · venceu 2 Badger Trippet · "rails, led from run in"
- 15:07 Kinsley: previsto 5 Jella (115p, perfil Irregular) · venceu 6 Me Birthday · "early pace, led run-in"
- 15:22 Star Pelaw: previsto 1 Bisto Jayden (111p, perfil Irregular) · venceu 4 Skilmafilly · "middle to rails, led fourth, (handtimed)"
- 15:26 Kinsley: previsto 4 Norristown May (147p, perfil Irregular) · venceu 3 Knotmor Ace · "led from first"
- 15:51 Newcastle: previsto 2 Vixons Eggshell (121p, perfil Irregular) · venceu 4 Blackhouse Tom · "led run-in"
- 15:57 Towcester: previsto 5 Beaming Duke (100p, perfil Limpo) · venceu 6 Trapstyle Sleepy · "wide, early pace, led half, won well"
- 16:03 Kinsley: previsto 2 Grovenor Albie (137p, perfil Irregular) · venceu 6 Da Man Joey · "early pace, led from first"
- 16:41 Kinsley: previsto 1 Pretty Rosie (107p, perfil Limpo) · venceu 5 Step The Beat · "slow away, led near line"
- 16:59 Kinsley: previsto 1 Golan Zoe (110p, perfil Limpo) · venceu 2 Dairyland Jose · "slow away, led from fourth"
- 17:12 Towcester: previsto 2 Cootehill (109p, perfil Irregular) · venceu 6 Slaheny Storm · "wide, early pace, always led"
- 17:24 Newcastle: previsto 3 Under The Skin (106p, perfil Limpo) · venceu 6 Girl Of Exile · "wide, always led"
- 17:37 Kinsley: previsto 1 Carra Em (108p, perfil Limpo) · venceu 3 Hazelgrove Vixen · "quick away, always led"
- 17:43 Newcastle: previsto 5 Dryland Velvet (122p, perfil Limpo) · venceu 4 Fabulous Shona · "led third"
- 17:51 Harlow: previsto 5 Breakaway Bell (125p, perfil Limpo) · venceu 1 Jumbos Mia · "led second, rails"
- 17:56 Kinsley: previsto 6 Swift Lambada (123p, perfil Irregular) · venceu 5 Laylas Friend · "early pace, led from half"
- 10:32 Doncaster: previsto 4 Busy Cailin (120p, perfil Trombador) · venceu 3 Daleroad Dasher · "middle, quick away, always led"
- 10:48 Doncaster: previsto 1 Redbrick Rose (113p, perfil Limpo) · venceu 3 Thirty Bear · "middle, bumped first, led from second, finished well"
- 11:04 Doncaster: previsto 5 Gizmo Puma (106p, perfil Limpo) · venceu 6 Hollyhill Mojo · "wide, quick away, led from half, strong finish"
- 11:13 Thurles: previsto 4 Billys Rocky (124p, perfil Irregular) · venceu 5 Bull Run Red · "baulked first, led half"
- 11:54 Doncaster: previsto 4 Flosses Fendi (100p, perfil Limpo) · venceu 3 Times Are Bad · "middle to rails, early pace, always led"
- 12:04 Thurles: previsto 3 Lisdaleen Mona (126p, perfil Limpo) · venceu 2 Ebonys Music · "fast away, held on"
- 13:26 Romford: previsto 1 Pin Point (133p, perfil Limpo) · venceu 3 Hollywood Bullet · "early pace, middle to rails, led first"
- 13:36 Youghal: previsto 3 Glavin Shar (42p, perfil Irregular) · venceu 5 Slaneyside Bride · "very quick away, drew clear"
- 13:49 Youghal: previsto 5 Seaview Ally (118p, perfil Limpo) · venceu 3 Rallying Molly · "rails fourth, finished well"
- 14:18 Towcester: previsto 6 Ashway Marshy (128p, perfil Irregular) · venceu 3 Fabulous Donna · "middle to rails, early pace, soon led"
- 14:28 Newcastle: previsto 2 Onyago Kathy (110p, perfil Limpo) · venceu 5 Solway Pearl · "led run-up"
- 14:44 Youghal: previsto 4 Sirius Gal (109p, perfil Limpo) · venceu 1 Dellser Sunshine · "led third, finished well"
- 14:58 Towcester: previsto 2 Dunbolg Sharon (112p, perfil Limpo) · venceu 5 Benjamin Barclay · "middle to wide, early pace, bumped and led first"
- 15:03 Youghal: previsto 2 Joyces Mustang (132p, perfil Limpo) · venceu 5 Knockglass Sonic · "led run-in, finished well"
- 15:08 Newcastle: previsto 1 Slingshot Nessy (127p, perfil Irregular) · venceu 5 Elena The Best · "led three quarters"
- 15:28 Newcastle: previsto 1 Westons Skeleton (109p, perfil Trombador) · venceu 5 Trinity Coco · "led third, held on"
- 15:41 Youghal: previsto 2 Newtown Minnie (108p, perfil Limpo) · venceu 4 Cavies Champ · "always led, drew clear"
- 15:58 Towcester: previsto 2 Roanna Sharp (151p, perfil Irregular) · venceu 3 Jazzy Mia · "middle to rails, early pace, soon led to half, came again run-in"
- 15:59 Youghal: previsto 3 Affane Fanta (108p, perfil Limpo) · venceu 2 Caireal Katie · "quick away, always led"
- 16:28 Newcastle: previsto 1 Fine By Me (135p, perfil Limpo) · venceu 6 Swift Becca · "wide, led run-in"
- 16:38 Towcester: previsto 4 Freeway Dotty (111p, perfil Limpo) · venceu 6 Givemethemoney · "wide, quick away, always led, won well"
- 17:08 Newcastle: previsto 3 Blackhouse Sadie (109p, perfil Trombador) · venceu 2 Highmeadow Cola · "quick away, middle, always led"
- 17:24 Newcastle: previsto 5 Mount Ruby Ace (112p, perfil Irregular) · venceu 4 Butterbridge Top · "quick away, always led"
- 17:43 Newcastle: previsto 3 Hollywell Ernie (109p, perfil Limpo) · venceu 4 Fabulous Kimiko · "led near line"
- 18:04 Star Pelaw: previsto 4 Tromora Grace (116p, perfil Limpo) · venceu 3 Jaydee Baby · "quick away, middle, led to first and from second"
- 18:06 Hove: previsto 5 Fastlane Reg (128p, perfil Limpo) · venceu 6 Kamikaze Cowgirl · "middle to wide, led run-in"
- 18:10 Central Park: previsto 3 Reaveys Relish (107p, perfil Irregular) · venceu 5 Pretty Epic · "middle to wide, ran on, led run-in"
- 18:11 Doncaster: previsto 2 Hollyhill Kyle (0p, perfil Sem dados) · venceu 5 Roanna Nena · "wide, challenged to led first"
- 18:14 Monmore: previsto 5 Dapper Grace (135p, perfil Trombador) · venceu 3 Venetian Jojo · "very quick away, rails, always led"
- 18:20 Nottingham: previsto 1 Cooliodolly (109p, perfil Irregular) · venceu 2 Swift Doireann · "led run-in, rails to middle"
- 18:30 Central Park: previsto 5 Crossfield Breda (123p, perfil Irregular) · venceu 6 Eire Force Two · "wide, quick away, always led, held on"
- 18:34 Monmore: previsto 1 Slippy Bernard (93p, perfil Limpo) · venceu 6 Vixons Toaster · "early pace, wide, missed trouble, led first"
- 18:38 Nottingham: previsto 3 Stellasbydesign (116p, perfil Irregular) · venceu 6 Silverwing · "led run-in, middle to wide"
- 18:42 Romford: previsto 6 Remember Ronnie (122p, perfil Limpo) · venceu 3 Good Striker · "early pace, middle to rails, bumped and led first"
- 18:43 Valley: previsto 4 Hawkfield Nina (125p, perfil Limpo) · venceu 1 Miss Ball · "led run-in, rails"
- 18:46 Hove: previsto 5 Epic Poppy (108p, perfil Irregular) · venceu 1 Strike It Skye · "early pace, rails, led first, drew clear"
- 18:50 Central Park: previsto 4 Autumn Fleadh (119p, perfil Irregular) · venceu 2 Butterbridge Guv · "middle to rails, early pace, soon led, held on"
- 18:58 Nottingham: previsto 2 Karaoke Kokey (108p, perfil Irregular) · venceu 5 Yankee Leader · "early pace, led first, middle"
- 19:02 Valley: previsto 4 Trionas Tangle (143p, perfil Limpo) · venceu 2 Ashway Danny · "quick away, always led, middle"
- 19:04 Doncaster: previsto 6 Magical Harper (93p, perfil Irregular) · venceu 2 Sandwood Gabby · "rails, led first"
- 19:10 Central Park: previsto 1 Rocket Tic (0p, perfil Sem dados) · venceu 5 Myles Faster · "wide, led near line"
- 19:14 Monmore: previsto 1 Zenith Jet (52p, perfil Irregular) · venceu 3 Newinn Jolie · "early pace, middle, led near line"
- 19:14 Star Pelaw: previsto 4 Dower Skippy (6p, perfil Irregular) · venceu 3 Untold Flare · "wide, led run-up"
- 19:18 Nottingham: previsto 1 Fabulous Anika (0p, perfil Sem dados) · venceu 3 Bene N Hot · "led near line, middle to rails"
- 19:22 Romford: previsto 4 Hammerette (41p, perfil Irregular) · venceu 1 Swift Peach · "early pace, rails, led first"
- 19:24 Doncaster: previsto 4 Amazing Power (22p, perfil Irregular) · venceu 2 Tromora Cross · "rails to middle, early pace, always led"
- 19:26 Hove: previsto 1 Droopys Sense (0p, perfil Sem dados) · venceu 2 Blanca Bullet · "early pace, rails, soon led"
- 19:30 Central Park: previsto 1 Droopys Topnotch (0p, perfil Sem dados) · venceu 4 Good Destiny · "middle, led second"
- 19:39 Limerick: previsto 1 Grouchos Iowa (21p, perfil Irregular) · venceu 6 Hollyhill Wispa · "quick away, led first"
- 19:42 Doncaster: previsto 6 Grouchos Champ (135p, perfil Limpo) · venceu 2 Keefill Mo · "rails, crowded first, challenged and led third"
- 19:42 Shelbourne Park: previsto 6 Smooth Sam (24p, perfil Irregular) · venceu 1 Bricken Sober · "forced to check fourth, led near line"
- 19:46 Hove: previsto 4 Cloheena Boyce (83p, perfil Irregular) · venceu 6 Seefin Dot · "wide, baulked and led half"
- 19:48 Valley: previsto 2 Shunters Peace (119p, perfil Irregular) · venceu 4 Evies Choice · "quick away, always led, middle"
- 10:57 Valley: previsto 6 Darbyshill Bono (118p, perfil Irregular) · venceu 4 Mynydd Frank · "always led, wide"
- 11:01 Yarmouth: previsto 4 Bright Layla (116p, perfil Irregular) · venceu 6 Digby Girl · "middle to wide, led run-up, ran on"
- 11:04 Doncaster: previsto 4 Rebel Vienna (110p, perfil Irregular) · venceu 1 Duggies Flyboy · "rails, quick away, always led"
- 11:13 Valley: previsto 4 Sadele (106p, perfil Limpo) · venceu 3 Burkos Delaney · "middle, led run-in"
- 11:27 Sunderland: previsto 2 Cagey Nancy (104p, perfil Limpo) · venceu 3 Balmoral Lacy · "slow away, bumped first, led near line"
- 11:43 Sunderland: previsto 4 Kildonogue Bucks (104p, perfil Irregular) · venceu 1 Bawn Dawn · "rails, always led"
- 11:45 Valley: previsto 3 Hawkfield Jasmin (133p, perfil Limpo) · venceu 4 Coillbhui Catchy · "middle to wide, always led"
- 11:52 Yarmouth: previsto 6 Sansonnet (110p, perfil Limpo) · venceu 3 Cansherun · "middle to wide, led run-up to half, came again run-in"
- 11:54 Doncaster: previsto 4 Killduff Sasha (118p, perfil Trombador) · venceu 6 Walks The Talk · "wide, early pace, led from run up"
- 12:04 Valley: previsto 5 Cill Dubh Cohal (126p, perfil Limpo) · venceu 6 Taxi Joe · "wide, led near line"
- 12:18 Sunderland: previsto 5 Tullymurry Peg (56p, perfil Irregular) · venceu 6 Cape Quest · "quick away, wide, always led"
- 12:21 Valley: previsto 4 Roanna Jack (128p, perfil Limpo) · venceu 2 Sunnybank Fox · "rails, always led"
- 12:42 Yarmouth: previsto 1 Alberts Pat (108p, perfil Irregular) · venceu 5 Mac Darraghs Lad · "swerved start, middle to wide, led quarter"
- 12:51 Sunderland: previsto 1 Maes Star (0p, perfil Sem dados) · venceu 6 Colrose Lady · "wide, led second"
- 12:54 Valley: previsto 6 Not To Worrie (117p, perfil Limpo) · venceu 2 Evening Blues · "rails, soon led"
- 12:59 Yarmouth: previsto 4 Good Pearl (112p, perfil Limpo) · venceu 3 Sailorshomexocet · "middle, led run-up"
- 13:03 Doncaster: previsto 4 Real Gone Kid (113p, perfil Limpo) · venceu 2 Kanturk Bella · "rails to middle, led from second, finished well"
- 13:17 Yarmouth: previsto 4 Murrow Nakatomi (122p, perfil Irregular) · venceu 1 Slaneyside News · "rails to middle, led run up"
- 13:42 Sunderland: previsto 1 Gunner Blake (48p, perfil Irregular) · venceu 6 Kilara Viva · "wide, led first"
- 13:51 Yarmouth: previsto 4 Thymelea Swift (112p, perfil Limpo) · venceu 1 Gambets Reggie · "rails to middle, led first"
- 14:14 Sunderland: previsto 1 Emers Noddy (0p, perfil Sem dados) · venceu 4 Havana Loved Up · "quick away, always led"
- 14:23 Hove: previsto 3 Unlock The Ace (119p, perfil Irregular) · venceu 4 Droopys Runaway · "crowded wide first, ran on"
- 14:41 Hove: previsto 5 Lets Go Gavin (104p, perfil Irregular) · venceu 4 Yougo First · "crowded run-up, disputed lead first to three-quarters, led fourth"
- 14:48 Sheffield: previsto 1 Romeo Arran (0p, perfil Sem dados) · venceu 6 Romeo Dutch · "led run-up"
- 15:01 Hove: previsto 3 Southafrikka (130p, perfil Trombador) · venceu 4 Hypnodisc · "early pace, middle, always led"
- 11:01 Sheffield: previsto 6 Desconhecido (100p, perfil Limpo) · venceu 3 Coleridge Waves · "crowded run-up and second, led from three-quarters"
- 11:09 Newcastle: previsto 3 Santas Hurricane (110p, perfil Trombador) · venceu 6 Alnwick River · "slow away, wide, led near line"
- 12:04 Tralee: previsto 3 Savage Girl (127p, perfil Trombador) · venceu 2 Killahan Colin · ""
- 12:18 Newcastle: previsto 6 Desconhecido (117p, perfil Limpo) · venceu 2 Billys Baker · "early pace, led quarter"
- 12:21 Tralee: previsto 2 Desconhecido (112p, perfil Trombador) · venceu 4 Glory Dan · ""
- 12:54 Tralee: previsto 5 Desconhecido (113p, perfil Limpo) · venceu 1 Gleneffy Mary · ""
- 13:26 Newcastle: previsto 6 Desconhecido (96p, perfil Limpo) · venceu 1 Wraysbury Orchid · "quick away, rails, always led"
- 13:29 Tralee: previsto 6 Flashing Inferno (112p, perfil Limpo) · venceu 2 Oak Choice · ""
- 13:42 Newcastle: previsto 5 Desconhecido (129p, perfil Limpo) · venceu 3 Freedom Kestrel · "crowded quarter, led run-in"
- 13:47 Tralee: previsto 6 Woman In Love (119p, perfil Limpo) · venceu 1 Quiet Consort · ""
- 14:03 Tralee: previsto 6 Stayaway Meryl (125p, perfil Trombador) · venceu 3 Slanan Dream · ""
- 14:08 Valley: previsto 2 Random Vicky (129p, perfil Limpo) · venceu 5 Swift Kimberely · ""
- 10:57 Kilkenny: previsto 4 Kiltegan Shiv (117p, perfil Trombador) · venceu 3 Chiltern Emmie · "fast away, always led"
- 11:04 Harlow: previsto 2 Burkos Destiny (99p, perfil Limpo) · venceu 1 Cofam Girl · "slow away, crowded second, led near line"
- 11:09 Nottingham: previsto 4 Ballinabola Mona (147p, perfil Irregular) · venceu 5 Salacres Nando · "led half, middle"
- 11:13 Kilkenny: previsto 6 Florican Bucko (116p, perfil Trombador) · venceu 1 Quattro Molly · "always led, clear run"
- 11:14 Kinsley: previsto 2 Hazelgrove Sara (128p, perfil Limpo) · venceu 6 Russanda Macho · ""
- 11:29 Kilkenny: previsto 3 Kilkenny Sam (114p, perfil Limpo) · venceu 1 Cushie Storm · "led second, clear run"
- 11:36 Monmore: previsto 2 Whisky Time (115p, perfil Irregular) · venceu 3 Dellser Milo · "middle, crowded first, led near line"
- 11:52 Monmore: previsto 5 Chilledout Chick (129p, perfil Limpo) · venceu 1 Ballymac Babe · "quick away, rails, always led"
- 12:12 Harlow: previsto 2 Maxgrove Diamond (112p, perfil Limpo) · venceu 4 Manic Monday · ""
- 12:20 Kinsley: previsto 1 A Lucky Tom (101p, perfil Irregular) · venceu 4 Swift Charlotte · ""
- 12:31 Nottingham: previsto 4 Juicy Fruity (114p, perfil Irregular) · venceu 5 Yoguartpotjohn · "crowded first, led fourth"
- 12:46 Harlow: previsto 2 Adamant Breeze (111p, perfil Limpo) · venceu 4 Dashgrove Razzle · ""
- 12:48 Nottingham: previsto 3 Springwood Frida (104p, perfil Limpo) · venceu 2 Elite Max · "led first, crowded run-in"
- 13:03 Harlow: previsto 3 Da Danna (101p, perfil Trombador) · venceu 4 Coolruss Izzy · "always led, wide second, middle"
- 13:16 Monmore: previsto 5 Darver Spark (117p, perfil Limpo) · venceu 1 Stonepark Chick · "early pace, rails, led second, held on"
- 13:26 Kinsley: previsto 6 Twoshookmen (122p, perfil Limpo) · venceu 1 Markstreet Barry · ""
- 13:37 Harlow: previsto 4 Moaning Tini (112p, perfil Limpo) · venceu 6 Tanvalley Robin · ""
- 13:41 Kinsley: previsto 6 Velvet Vicky (109p, perfil Limpo) · venceu 1 Millroad Fifi · "led from third"
- 13:49 Valley: previsto 4 Chadwell Emra (129p, perfil Trombador) · venceu 5 Swift Backround · "quick away, always led, wide"
- 13:54 Harlow: previsto 4 Rathmeehan Judi (108p, perfil Limpo) · venceu 3 Chelms Vickie · "challenged and forced to check fourth, led run-in"
- 14:03 Kilkenny: previsto 5 Bogger Jumbo (106p, perfil Limpo) · venceu 6 Radical Dapper · "always led, clear run"
- 14:08 Valley: previsto 3 Miss Ball (110p, perfil Limpo) · venceu 4 Slid John · ""
- 14:09 Nottingham: previsto 5 Clonlost Deedee (131p, perfil Limpo) · venceu 3 Crack On Sam · "led second, rails to middle"
- 14:23 Hove: previsto 1 Cloud Blue (113p, perfil Irregular) · venceu 6 Punkrock Inuendo · "wide, led run-in"
- 14:36 Sunderland: previsto 6 Autumn Meadow (126p, perfil Limpo) · venceu 3 Bawn Whisper · "middle, bumped first, led near line"
- 14:41 Hove: previsto 4 Mad To Run (110p, perfil Trombador) · venceu 2 Radical Kylian · "rails to middle, crowded first to first"
- 14:44 Valley: previsto 6 Memories Clash (117p, perfil Limpo) · venceu 4 Burkos Buster · "quick away, always led, middle to wide"
- 14:48 Newcastle: previsto 6 Crokers Luna (108p, perfil Limpo) · venceu 4 Shesatorment · "slow away, middle, led run-in"
- 15:38 Hove: previsto 4 Lemon Cliff (131p, perfil Trombador) · venceu 2 Alien Chieftan · "crowded second, challenged and crowded third to three-quarters, led run-in"
- 15:44 Newcastle: previsto 3 Mister Dipper (120p, perfil Irregular) · venceu 5 Swift Alma · "middle to wide, soon led"
- 15:49 Doncaster: previsto 2 Have You Heard (113p, perfil Limpo) · venceu 3 Ferryforth Axel · "middle to rails, challenged til led third"
- 16:07 Doncaster: previsto 5 Posh Scart (124p, perfil Limpo) · venceu 3 Cockneys Zara · "middle, challenged to led first to third, challenged til led fourth"
- 16:16 Hove: previsto 2 Azura Star (120p, perfil Irregular) · venceu 6 Montalto Ranger · "quick away, middle to wide, always led"
- 17:06 Sunderland: previsto 4 Kilara Blush (117p, perfil Irregular) · venceu 5 Boom Boom Kenny · "middle, led first"
- 17:21 Doncaster: previsto 1 Favourite Place (98p, perfil Limpo) · venceu 4 Shackelton Ace · ""
- 17:24 Sunderland: previsto 2 Hands Off Enda (122p, perfil Limpo) · venceu 1 Thorntree Askim · "rails to middle, led run up, bumped first"
- 17:34 Harlow: previsto 3 Burgess Doireann (110p, perfil Trombador) · venceu 2 Toker Havana · ""
- 17:51 Harlow: previsto 3 Brandywell King (132p, perfil Irregular) · venceu 5 Plaza Bruno · ""
- 18:11 Harlow: previsto 5 Hollywood Jive (109p, perfil Irregular) · venceu 6 Yo Rons Wrecker · "early pace, crowded and led run-in, wide"
- 18:14 Yarmouth: previsto 5 Headford Rose (114p, perfil Limpo) · venceu 4 Essjay Lola · "middle to wide, soon led"
- 11:13 Waterford: previsto 4 Whiteys Belle (100p, perfil Limpo) · venceu 1 Harneys Marie · "quick away, always led"
- 11:14 Kinsley: previsto 6 Costly Chips (134p, perfil Irregular) · venceu 3 Move Over Manly · ""
- 11:41 Nottingham: previsto 3 Point Break (116p, perfil Irregular) · venceu 4 Salacres Showoff · "led first, middle"
- 11:46 Kinsley: previsto 5 Nurney Sniper (152p, perfil Limpo) · venceu 3 Norristown Hydro · ""
- 12:09 Sheffield: previsto 1 Dashgrove Hilda (128p, perfil Limpo) · venceu 6 Mid Tipp Sarah · ""
- 12:31 Nottingham: previsto 1 Swift Olivia (148p, perfil Irregular) · venceu 5 Hot Spot Lucy · "led run-in, middle to wide"
- 12:59 Sheffield: previsto 3 Drumdoit Juniper (127p, perfil Limpo) · venceu 1 Keplar Banshee · "early pace, led first"
- 13:11 Kinsley: previsto 5 Deelish Lucy (114p, perfil Limpo) · venceu 3 Golan Zara · ""
- 13:12 Waterford: previsto 1 Chapelstbruno (114p, perfil Irregular) · venceu 3 Slaneyside Lane · "led first, drew clear"
- 13:16 Sheffield: previsto 3 Emers Lola (107p, perfil Limpo) · venceu 4 Rowington Reign · "wide, quick away, led to third, came again"
- 13:47 Waterford: previsto 3 Colorspin (100p, perfil Limpo) · venceu 4 Fly Jet · "led first, held on"
- 13:49 Valley: previsto 5 Rollerball (120p, perfil Limpo) · venceu 3 No Dont Panic · ""
- 14:03 Waterford: previsto 1 Chiltern Boom (131p, perfil Limpo) · venceu 6 Crack On Ziggy · "early pace, strong finish"
- 15:01 Central Park: previsto 6 Intrinsic (132p, perfil Limpo) · venceu 4 Coillbhui Nora · ""
- 15:03 Valley: previsto 4 Cill Dubh Minnie (119p, perfil Irregular) · venceu 3 Fagans Bam Bam · ""
- 15:07 Dunstall Park: previsto 1 Moulton Maxine (111p, perfil Limpo) · venceu 2 Kanturk Rural · ""
- 15:32 Towcester: previsto 6 Jazzy Vibe (116p, perfil Irregular) · venceu 5 Ballymac Debdeb · "middle, quick away, always led"
- 15:57 Central Park: previsto 3 Good Rainbow (129p, perfil Irregular) · venceu 5 Ballymac Pyramid · "middle, quick away, always led, held on"
- 15:59 Valley: previsto 4 Baggios Wildcat (114p, perfil Irregular) · venceu 5 Ashway June · ""
- 16:56 Valley: previsto 1 Bale Out Lucy (117p, perfil Limpo) · venceu 5 Hawkfield Tweeny · ""
- 17:12 Central Park: previsto 1 Harlequin Upbeat (127p, perfil Irregular) · venceu 3 Super Trick · ""
- 17:29 Valley: previsto 3 Hawkfield Nina (111p, perfil Limpo) · venceu 4 Flomur Smokie · ""
- 17:31 Central Park: previsto 6 Wantthatone (127p, perfil Irregular) · venceu 1 Devonshire Lad · "rails, led run-in"
- 17:49 Central Park: previsto 5 Savana Mai (129p, perfil Irregular) · venceu 6 Roaming Pilot · "wide, early pace, soon led"
- 18:08 Hove: previsto 6 Stan And Deliver (130p, perfil Irregular) · venceu 2 Burrows Nova · "rails to middle, led run in"
- 18:14 Monmore: previsto 2 Joes Luck (114p, perfil Irregular) · venceu 5 Macs Furtrappen · "quick away, middle to wide, led run-in"
- 18:53 Newcastle: previsto 6 Betgoodwin Tom (104p, perfil Irregular) · venceu 5 Greenwell Gomez · "slow away, bumped first, finished well"
- 19:11 Newcastle: previsto 6 Fruity Minty (18p, perfil Irregular) · venceu 1 Crooks Mackemboy · ""
- 20:07 Hove: previsto 5 Lupi Lopez (95p, perfil Irregular) · venceu 2 Aeschylus · "crowded first, led run-in"
- 20:09 Enniscorthy: previsto 6 Whisper Kiki (122p, perfil Irregular) · venceu 1 Cant Be Silent · "crowded first, bumped"
- 20:10 Galway: previsto 6 Phantom Cerberus (114p, perfil Limpo) · venceu 2 Rendezvous Estel · "finished well, led near line"
- 20:30 Galway: previsto 2 Sophias Choice (144p, perfil Irregular) · venceu 4 Fortune Seven · ""
- 20:31 Monmore: previsto 4 Ballyboy News (112p, perfil Irregular) · venceu 3 Amka Raven · "quick away, middle, always led"
- 20:41 Hove: previsto 5 Curtin Raiser (125p, perfil Limpo) · venceu 4 Gin For Lisa · ""
- 20:54 Newcastle: previsto 3 Naochra (135p, perfil Limpo) · venceu 1 Montana Secret · "quick away, rails to middle, always led"
- 20:59 Hove: previsto 5 Boom Boom Bullet (111p, perfil Limpo) · venceu 1 Sussex Cyclone · "early pace, rails, led run-up"
- 21:04 Monmore: previsto 5 Aero Ella (152p, perfil Irregular) · venceu 1 Dromano Echo · ""
- 21:25 Enniscorthy: previsto 3 Lord Coby (126p, perfil Limpo) · venceu 1 Gimont Belle · "quick away, always led"
- 21:46 Newcastle: previsto 6 Greenwell Bolt (121p, perfil Irregular) · venceu 1 Nanna Betty · "led run-in"
- 11:01 Hove: previsto 5 Punkrockrhapsody (121p, perfil Limpo) · venceu 2 Courancove Cat · "middle to rails, ran on"
- 11:09 Central Park: previsto 4 Pearces Bluebell (117p, perfil Limpo) · venceu 5 Havana Skater · ""
- 11:13 Mullingar: previsto 4 Drumdoit Amad (116p, perfil Limpo) · venceu 5 Crunchie · "fast away, led third"
- 11:21 Harlow: previsto 3 Market (105p, perfil Trombador) · venceu 1 Makeit Sway · ""
- 11:38 Harlow: previsto 5 Ballintine Ten (102p, perfil Limpo) · venceu 6 Salems Margarita · "quick away, always led, wide"
- 11:45 Mullingar: previsto 1 Moyvoughly Shine (108p, perfil Limpo) · venceu 5 Umblievable Like · "disputed lead, stayed well"
- 11:54 Harlow: previsto 3 Sloyans Ace (118p, perfil Limpo) · venceu 6 Minnies Vika · ""
- 12:09 Hove: previsto 4 Mad Mouse (117p, perfil Trombador) · venceu 1 Ballyhimikin Pat · "rails, middle half, led fourth"
- 12:29 Harlow: previsto 6 Royston Rubble (123p, perfil Irregular) · venceu 4 Crying Jonesy · ""
- 12:59 Hove: previsto 3 Droopys Delux (120p, perfil Irregular) · venceu 1 Sheer Haze · ""
- 13:17 Hove: previsto 6 Public Warning (135p, perfil Limpo) · venceu 1 Romeo Havok · "rails to middle, led fourth"
- 13:19 Harlow: previsto 4 Jamaica Smiles (132p, perfil Irregular) · venceu 1 Essex Rosie · ""
- 13:37 Harlow: previsto 5 Mulrankin Hill (108p, perfil Limpo) · venceu 1 Battle Ariya · ""
- 13:42 Central Park: previsto 6 Droopys Samara (119p, perfil Irregular) · venceu 1 Millbank Rocco · "rails to middle, crowded first, led near line"
- 13:51 Hove: previsto 6 Montalto Star (125p, perfil Irregular) · venceu 4 Barley Mo · ""
- 14:48 Kinsley: previsto 4 Ballintuber Eve (122p, perfil Irregular) · venceu 1 Flyers Lemon · "quick away, always led"
- 15:01 Towcester: previsto 2 Speedy Painter (115p, perfil Limpo) · venceu 4 Frankton Dan · "middle, missed break, early pace, led first"
- 15:13 Newcastle: previsto 4 Wipe The Slate (134p, perfil Trombador) · venceu 2 Blackhouse Lewi · "rails, crowded first, led fourth"
- 15:51 Newcastle: previsto 3 Geordie Gordon (113p, perfil Trombador) · venceu 2 Chips Ahoy · "soon led ="
- 16:18 Star Pelaw: previsto 5 Quivers View (125p, perfil Limpo) · venceu 4 Inclement Dancer · ""
- 16:28 Newcastle: previsto 2 Solway Luna (120p, perfil Limpo) · venceu 3 Annies Wildcat · "slow away, badly bumped and led first"
- 16:34 Towcester: previsto 6 Ballymac Andre (129p, perfil Limpo) · venceu 1 Trapstyle Bluey · "rails, early pace, led first"
- 17:12 Towcester: previsto 2 Mustang Razor (114p, perfil Limpo) · venceu 3 Greencroft Jenga · ""
- 17:37 Kinsley: previsto 2 Grumpy Florence (112p, perfil Limpo) · venceu 5 Hazelgrove Pearl · ""
- 17:43 Newcastle: previsto 6 Annadown Alice (133p, perfil Limpo) · venceu 5 Hillhead Duke · "slow away, led run-in"
- 17:49 Towcester: previsto 4 Greencroft Style (111p, perfil Limpo) · venceu 2 Jimmyintheboot · ""
- 18:02 Newcastle: previsto 6 Drombeg Olive (125p, perfil Limpo) · venceu 5 Solway Pearl · "crowded second, led run-in"
- 18:08 Dunstall Park: previsto 4 Darbys Harlie (127p, perfil Limpo) · venceu 1 Skin Fade · "early pace, rails, crowded first, always led"
- 18:23 Sunderland: previsto 6 Shanmoyle Mary (115p, perfil Limpo) · venceu 1 Skeard Betty · "slow away, rails to middle, led near line"
- 18:28 Dunstall Park: previsto 6 Noels Wizard (132p, perfil Limpo) · venceu 2 Miss Milo · ""
- 18:38 Sheffield: previsto 1 Wellfield Kismet (144p, perfil Irregular) · venceu 6 Onlyfoolsnhorses · ""
- 18:43 Sunderland: previsto 3 Ambers Hope (98p, perfil Limpo) · venceu 6 Colrose Lady · "quick away, wide, always led"
- 18:53 Romford: previsto 2 Jays Bruno (123p, perfil Trombador) · venceu 5 Remember Ronnie · "quick away, wide, always led"
- 19:08 Dunstall Park: previsto 3 Stanthemann (125p, perfil Irregular) · venceu 4 Ashtons Deako · ""
- 19:24 Harlow: previsto 5 Green Giants (131p, perfil Limpo) · venceu 6 Drumdoit Mainoo · ""
- 19:28 Dunstall Park: previsto 5 Amys Star (102p, perfil Limpo) · venceu 3 Blazeaway Drip · ""
- 19:30 Kilkenny: previsto 5 Lemon Saffie (145p, perfil Irregular) · venceu 3 Eyup Andy · ""
- 19:31 Clonmel: previsto 3 Cuteen Harry (133p, perfil Limpo) · venceu 1 Tullovin Bucko · ""
- 19:39 Limerick: previsto 4 Money Spider (123p, perfil Irregular) · venceu 5 Bright Travis (Res) · ""
- 19:42 Harlow: previsto 5 Bouncy Jet (118p, perfil Trombador) · venceu 3 Swift Legacy · "very slow away, crowded third, led near line"
- 19:42 Shelbourne Park: previsto 4 Fercullen Ryan (118p, perfil Irregular) · venceu 5 Rios Miracle · "early pace, always led"
- 19:57 Limerick: previsto 5 Tyrap Jeff (114p, perfil Irregular) · venceu 4 Tromora Harry · ""
- 19:58 Sheffield: previsto 4 Jolly Busy Lizzy (144p, perfil Irregular) · venceu 2 Castlehill Gift · "early pace, soon led"
- 20:00 Lifford: previsto 4 Lotus Fara (102p, perfil Irregular) · venceu 2 Beetroot John · "early pace, always led"
- 20:00 Newbridge: previsto 1 Croghan Stella (0p, perfil Sem dados) · venceu 3 Ridgemount James · "fast away, held on"
- 20:03 Sunderland: previsto 1 Maes Star (104p, perfil Trombador) · venceu 4 Ballyquin Ash · "early pace, middle, soon led"
- 20:06 Tralee: previsto 6 Old Times (111p, perfil Limpo) · venceu 4 Millridge Mal · "led second, came again"
- 20:09 Clonmel: previsto 1 Tullovin Kokoro (111p, perfil Limpo) · venceu 2 Slaneyside Alert · "evenly away, led second"
- 20:15 Lifford: previsto 3 Steves Sapphire (141p, perfil Irregular) · venceu 5 Finnside Ruby · "challenged half, finished well"
- 20:15 Newbridge: previsto 1 Clonearl Megan (0p, perfil Sem dados) · venceu 5 Annual Rossa · "led first, drew clear"
- 20:18 Galway: previsto 6 Menlo Bishop (123p, perfil Irregular) · venceu 1 Hanover Bluebird · "led half, stayed well"
- 20:18 Sheffield: previsto 6 Brinkleys Louis (118p, perfil Limpo) · venceu 4 Hollyhill Ace · "quick away, always led"
- 20:20 Dundalk: previsto 6 Aunt Venus (118p, perfil Limpo) · venceu 3 Domingo Bella · ""
- 20:22 Shelbourne Park: previsto 2 Droopys Jones (101p, perfil Irregular) · venceu 1 Durty Mike · "led half, held on"
- 20:23 Sunderland: previsto 6 Hollyhill Dave (128p, perfil Limpo) · venceu 4 Timahoe Shark · ""
- 20:30 Newbridge: previsto 1 Salsa Lullaby (0p, perfil Sem dados) · venceu 5 Lowtown Fury · "challenged half, led fourth"
- 20:32 Galway: previsto 3 Run For Rum (113p, perfil Limpo) · venceu 4 Five Alley Chief · "led first, stayed well"
- 20:33 Limerick: previsto 1 Ballygibba Champ (103p, perfil Limpo) · venceu 4 Kitmins Amber · ""
- 20:34 Harlow: previsto 5 Outdoor Tunnes (128p, perfil Limpo) · venceu 4 Early Pace · ""
- 20:36 Kilkenny: previsto 2 Dance Terence (126p, perfil Irregular) · venceu 4 Clounbrane Olive · "quick away, always led"
- 20:38 Sheffield: previsto 5 Crystal Charlie (127p, perfil Irregular) · venceu 1 Colliers Cashel · "early pace, led first"
- 20:43 Sunderland: previsto 2 Fruity Pebbles (108p, perfil Trombador) · venceu 1 Strike It Minton · "rails, always led"
- 20:45 Lifford: previsto 5 Boston Burglar (111p, perfil Irregular) · venceu 2 Braveheart Di · "crowded run-up, strong finish"
- 20:51 Limerick: previsto 6 Starson Sally (154p, perfil Irregular) · venceu 5 Bathway Chief · ""
- 20:58 Sheffield: previsto 4 Finnery Wendy (117p, perfil Limpo) · venceu 6 Cotswold Prince · "led quarter to three quarters and from run in"
- 21:02 Kilkenny: previsto 2 Boozed Akela (126p, perfil Limpo) · venceu 3 Kells Ruby · "led third, clear run"
- 21:08 Dunstall Park: previsto 2 Mercia Raven (106p, perfil Limpo) · venceu 4 Mohican Ruby · "early pace, middle, always led"
- 21:15 Lifford: previsto 3 Kilbobbin Gerd (61p, perfil Irregular) · venceu 2 Bogger Chloe · "early pace, finished well"
- 21:15 Newbridge: previsto 1 Sassy Sammy (138p, perfil Irregular) · venceu 6 Mulreilly · ""
- 21:16 Kilkenny: previsto 6 Ambitious Sussie (110p, perfil Trombador) · venceu 3 Comer Shannon · "clear run, led near line"
- 21:20 Dundalk: previsto 6 Highview Tips (127p, perfil Trombador) · venceu 3 Two Old Street · ""
- 21:22 Shelbourne Park: previsto 1 Doctor Dolittle (95p, perfil Irregular) · venceu 6 Ballyhooly Cliff · "early pace, led first"
- 21:25 Waterford: previsto 6 Allstar Duffer (52p, perfil Irregular) · venceu 3 Harlequin Diann · "quick away, led first"
- 21:30 Kilkenny: previsto 4 Droopys Mezza (88p, perfil Limpo) · venceu 3 Foyle Milo · "quick away, always led"
- 21:30 Lifford: previsto 1 Drimeen Allia (113p, perfil Irregular) · venceu 2 Maggies Meo · ""
- 21:31 Clonmel: previsto 5 Glenbervie Jess (120p, perfil Limpo) · venceu 3 Glencroft Avatar · ""
- 21:35 Dundalk: previsto 1 Deckies Tornado (112p, perfil Trombador) · venceu 3 Neverhadadream · ""
- 10:32 Doncaster: previsto 6 Dark Eddie (125p, perfil Limpo) · venceu 2 Water Diviner · "middle, crowded first, led run-in"
- 11:01 Monmore: previsto 4 Tromora Diamond (138p, perfil Irregular) · venceu 1 Anglesey Lola · ""
- 11:34 Monmore: previsto 2 Tullymurry India (105p, perfil Limpo) · venceu 4 Aero Glengar · ""
- 11:43 Romford: previsto 4 Hollywood Hustle (104p, perfil Trombador) · venceu 6 Dontkidakidder · "early pace, wide, led run-up, held on"
- 11:54 Doncaster: previsto 1 Pulleen Princess (129p, perfil Irregular) · venceu 6 Footfield Nala · "wide, led run-in"
- 12:01 Romford: previsto 6 Holding Suzie (109p, perfil Limpo) · venceu 2 London Lights · "quick away, rails to middle, always led"
- 12:12 Doncaster: previsto 2 Limerick Boy (110p, perfil Irregular) · venceu 6 Keefill Bandit · "wide, challenged from third to led near line"
- 12:18 Romford: previsto 3 Pavilion Hoggie (126p, perfil Irregular) · venceu 1 Aminutetooten · "quick away, rails, always led"
- 12:59 Monmore: previsto 6 Alone All Alone (120p, perfil Irregular) · venceu 1 Freedom Spirit · ""
- 13:51 Monmore: previsto 4 Swift Jam (99p, perfil Irregular) · venceu 5 Tell Me Nova · "early pace, middle, led third"
- 14:26 Youghal: previsto 3 Come On Yvonne (118p, perfil Limpo) · venceu 6 Slaneyside Alex · "quick away, held on"
- 15:08 Newcastle: previsto 5 A Bit Of Ebony (107p, perfil Limpo) · venceu 1 Vixons Eggshell · "rails, led run-in"
- 15:38 Towcester: previsto 3 Toomevara Sheera (138p, perfil Limpo) · venceu 2 Brentfordpenguin · "rails to middle, early pace, soon led, won well"
- 15:48 Newcastle: previsto 6 Swift Becca (108p, perfil Irregular) · venceu 3 Cals Thunder · "led first"
- 16:18 Towcester: previsto 1 Grayroy Duke (120p, perfil Limpo) · venceu 2 Klassical Hoffa · ""
- 16:37 Youghal: previsto 2 Witches Giza (123p, perfil Limpo) · venceu 4 Canvas Gold · "very quick away, held on"
- 16:58 Towcester: previsto 5 Loher Mag (118p, perfil Irregular) · venceu 6 Flitwick Del Boy · "middle, quick away, slightly crowded first, led near line"
- 17:43 Newcastle: previsto 1 Woe Colette (105p, perfil Limpo) · venceu 6 Lexis Bullet · ""
- 17:47 Star Pelaw: previsto 5 Tromora Grace (129p, perfil Limpo) · venceu 6 Mitches Marra · ""
- 17:50 Central Park: previsto 1 Princess Pipsie (113p, perfil Limpo) · venceu 4 Insane Jonny · ""
- 18:06 Hove: previsto 6 Millers Gem (106p, perfil Limpo) · venceu 1 Clairekeith Jago · ""
- 18:11 Doncaster: previsto 5 Vair Misinformed (36p, perfil Irregular) · venceu 2 Lightfoot Elle · ""
- 18:20 Nottingham: previsto 4 Crafty Merino (118p, perfil Irregular) · venceu 5 After That · "crowded and led first"
- 18:21 Star Pelaw: previsto 1 Violets Girl (0p, perfil Sem dados) · venceu 5 Jaydee Baby · ""
- 19:00 Thurles: previsto 6 Falcon Park (129p, perfil Limpo) · venceu 3 Dafairatshinrone · ""
- 19:04 Doncaster: previsto 2 Millhill May (135p, perfil Limpo) · venceu 1 Tromora Cross · "rails to middle, very quick away, always led"
- 19:08 Yarmouth: previsto 6 Romantic Jack (134p, perfil Irregular) · venceu 5 Drombeg Lyra · ""
- 19:14 Monmore: previsto 5 Datona Vamoose (105p, perfil Irregular) · venceu 6 Vixons Fin · "early pace, crowded and led first, ran on well"
- 19:18 Nottingham: previsto 4 Worra Cuddle (128p, perfil Irregular) · venceu 2 Mongys Tiger · "led first, middle to rails"
- 19:26 Hove: previsto 3 Blanca Bullet (152p, perfil Irregular) · venceu 5 Burrows Fizz · "middle, badly baulked first, led third"
- 19:30 Central Park: previsto 1 Coppice Dakota (123p, perfil Irregular) · venceu 2 Gothic Abbess · "quick away, rails to middle, always led"
- 19:30 Thurles: previsto 3 Cabra Kim (112p, perfil Trombador) · venceu 6 Encanto · ""
- 19:35 Waterford: previsto 1 Bogger Phoebe (0p, perfil Sem dados) · venceu 4 Hollywell Swift · "always handy, led near line"
- 19:38 Nottingham: previsto 4 Hardy Bucko (135p, perfil Limpo) · venceu 2 Judes Law · "crowded and stumbled and led first"
- 19:40 Sheffield: previsto 3 Dromrich Penny (132p, perfil Limpo) · venceu 1 Ronpauls Lass · ""
- 19:45 Thurles: previsto 6 Oh There Joy (112p, perfil Irregular) · venceu 4 Gealltanas Alex · ""
- 19:46 Tralee: previsto 3 Oh No Bonnie (44p, perfil Irregular) · venceu 4 West Milford · "early pace, stayed well"
- 19:50 Dundalk: previsto 4 Hallies Ozark (123p, perfil Irregular) · venceu 2 Gizmo Rocky · ""
- 19:51 Star Pelaw: previsto 5 Wanganui Wanda (103p, perfil Limpo) · venceu 3 Triple Upgrade · ""
- 19:54 Monmore: previsto 6 Whisky Hunter (135p, perfil Irregular) · venceu 4 Cashin Nell · "early pace, rails, forced to check first, led third"
- 19:55 Sheffield: previsto 3 Superb Morning (150p, perfil Limpo) · venceu 1 Swift Mega · "early pace, led from first and drew clear"
- 19:58 Nottingham: previsto 4 Jet Gunner (131p, perfil Limpo) · venceu 2 Platinumsunshine · "early pace, always led, rails to middle"
- 19:59 Yarmouth: previsto 5 Hunsdon Major (143p, perfil Limpo) · venceu 4 Laugh Alot · "middle, always led"
- 20:00 Lifford: previsto 2 Train Magic (108p, perfil Irregular) · venceu 3 Neon Storm · ""
- 20:00 Thurles: previsto 3 Carneys Firmino (114p, perfil Limpo) · venceu 5 Rathfalla Swift · ""
- 20:01 Tralee: previsto 5 Ballyverry Fly (135p, perfil Irregular) · venceu 2 Imported · ""
- 20:05 Dundalk: previsto 6 Country Hunter (104p, perfil Limpo) · venceu 1 Swift Zachery · ""
- 20:05 Mullingar: previsto 1 Micklem Nando (0p, perfil Sem dados) · venceu 3 Flutter Fairy · "evenly away, led third"
- 20:06 Hove: previsto 4 Burrows Charm (122p, perfil Irregular) · venceu 1 Avarua Zlatan · "early pace, rails to middle, led run up"
- 20:08 Cork: previsto 5 Sportsmans Dice (145p, perfil Irregular) · venceu 3 Clongeel Galaxy · "led second, drew clear"
- 20:09 Star Pelaw: previsto 2 Here Comes Bob (6p, perfil Irregular) · venceu 1 Rapido Benny · "rails, bumped start and first, led near line"
- 20:15 Lifford: previsto 6 Do It Bluff (108p, perfil Limpo) · venceu 4 Mallogs Wallen · ""
- 20:17 Yarmouth: previsto 5 Emers Honeybee (126p, perfil Limpo) · venceu 3 Infortherun · "middle to rails, led second"
- 20:18 Nottingham: previsto 5 Silverwing (100p, perfil Limpo) · venceu 2 Slipalong Mai · "led run-in, rails to middle"
- 20:20 Mullingar: previsto 4 Some Bassett (121p, perfil Irregular) · venceu 3 Gallant Oscar · "evenly away, ran on"
- 20:25 Sheffield: previsto 1 Good Hermes (0p, perfil Sem dados) · venceu 4 Fabulous Ellen · "middle, crowded half, led run-in"
- 20:26 Star Pelaw: previsto 2 Dower Skippy (126p, perfil Limpo) · venceu 5 Untold Flare · "wide, always handy, led third"
- 20:30 Central Park: previsto 3 Donishall Sam (87p, perfil Irregular) · venceu 2 Headford Dane · "quick away, rails to middle, always led"
- 20:30 Thurles: previsto 3 Cabra Keiser (128p, perfil Limpo) · venceu 6 Mumbai Pickle · ""
- 20:31 Thurles: previsto 2 Gortkelly Ely (22p, perfil Irregular) · venceu 4 Ballysloe Max · ""
- 20:33 Limerick: previsto 2 Right Lively (107p, perfil Limpo) · venceu 6 Knoppogue Carrie · "quick away, always led"
- 20:35 Mullingar: previsto 3 Jurys Out (122p, perfil Irregular) · venceu 1 Gallant Whisper · "led run-up, drew clear"
- 20:37 Yarmouth: previsto 4 Droopys Nitebird (109p, perfil Limpo) · venceu 5 American Aray · "middle to wide, crowded quarter, strong finish"
- 20:40 Sheffield: previsto 5 Coleridgekingdom (64p, perfil Irregular) · venceu 1 Terrys Maverick · ""
- 20:40 Waterford: previsto 3 Comical Dubh (111p, perfil Limpo) · venceu 4 Rastafari Rafa · "led fourth, finished well"
- 20:42 Romford: previsto 3 Phoenix Izzy (112p, perfil Irregular) · venceu 4 Hollywood Samba · "quick away, middle to wide, always led"
- 20:43 Star Pelaw: previsto 3 Dairyland Champ (136p, perfil Irregular) · venceu 5 Bloos Miss Macy · "quick away, wide, soon clear"
- 20:45 Lifford: previsto 2 Dilly Mac Best (119p, perfil Limpo) · venceu 4 On The Wire · ""
- 20:46 Hove: previsto 6 Harley Quinn (112p, perfil Limpo) · venceu 1 Crohane Pearl · "quick away, rails to middle, led to third, came again fourth"
- 20:46 Tralee: previsto 2 Toremore Jet (40p, perfil Irregular) · venceu 4 Inside Draw · ""
- 20:51 Limerick: previsto 4 Doubtful Miami (126p, perfil Irregular) · venceu 3 Private Lola · "fast away, drew clear"
- 21:00 Lifford: previsto 2 Saimer Mist (120p, perfil Irregular) · venceu 4 Darraghs Dreamer · ""
- 21:10 Sheffield: previsto 5 Teasys Pet (116p, perfil Limpo) · venceu 3 Bonnies Luna · ""
- 21:15 Thurles: previsto 1 Cabra Katara (123p, perfil Limpo) · venceu 5 Whizzing Johnny · ""
- 21:16 Tralee: previsto 2 Coill Bhui Daisy (116p, perfil Irregular) · venceu 4 Starson Echo · ""
- 21:18 Nottingham: previsto 4 Vair Sweet Gem (126p, perfil Irregular) · venceu 3 Charcoal · "early pace, soon led, middle to rails"
- 21:22 Romford: previsto 1 Easy Flossy (111p, perfil Trombador) · venceu 5 Droopys Chef · "quick away, wide, always led"
- 10:32 Doncaster: previsto 2 Abigails Marina (118p, perfil Limpo) · venceu 3 Ballymac Ivanna · "middle, early pace, second throughout to led near line"
- 10:41 Valley: previsto 2 Tickets Holly (118p, perfil Limpo) · venceu 5 Gavins Cake · ""
- 10:48 Doncaster: previsto 3 Cockneys Sal (132p, perfil Limpo) · venceu 6 Gotacrushonyou · "wide, middle, early pace, always led, held on"
- 11:01 Yarmouth: previsto 2 My Kneecap (103p, perfil Limpo) · venceu 6 Value Added · "swerved start, wide, led run-up"
- 11:34 Yarmouth: previsto 1 Derrygrath Freya (96p, perfil Irregular) · venceu 4 Lady Szarbo · "middle, always led"
- 11:43 Sunderland: previsto 2 Swift Oriel (118p, perfil Irregular) · venceu 6 Play On Words · ""
- 11:52 Yarmouth: previsto 1 Cockneys Mufasa (111p, perfil Trombador) · venceu 5 Cryptography · "middle to wide, led run-in"
- 11:54 Doncaster: previsto 3 Run In Water (102p, perfil Limpo) · venceu 6 Ketchup On Me · "wide, early pace, led quarter to third and near line"
- 12:26 Yarmouth: previsto 2 After Work (120p, perfil Irregular) · venceu 3 Murrow Nakatomi · "quick away, middle, led third"
- 12:34 Sunderland: previsto 6 False Witness (112p, perfil Limpo) · venceu 2 Kildonogue Derek · "early pace, rails to middle, crowded third, led run-in"
- 12:51 Sunderland: previsto 5 Shelikethemother (113p, perfil Trombador) · venceu 2 Jessabelle Lizzy · "rails to middle, crowded first, led second, stayed"
- 12:54 Valley: previsto 4 Ballyhealy Zip (119p, perfil Irregular) · venceu 1 Lucky Luciano · ""
- 12:59 Yarmouth: previsto 5 Harlequin Essex (109p, perfil Limpo) · venceu 1 Trip No Bother · "rails to middle, led first"
- 13:17 Yarmouth: previsto 4 Murrow Tambora (114p, perfil Trombador) · venceu 3 Oh Vienna · "middle, led near line"
- 14:07 Yarmouth: previsto 1 Somersham Wolf (134p, perfil Limpo) · venceu 4 Morning Delight · "middle, led second"
- 14:23 Hove: previsto 1 Amazing Force (126p, perfil Limpo) · venceu 6 Droopys Bafta · "wide, led second"
- 14:26 Lifford: previsto 6 Puckane Novel (135p, perfil Limpo) · venceu 5 Past Tense · "early pace, led first"
- 14:36 Towcester: previsto 2 Sub Station (122p, perfil Irregular) · venceu 5 Rahyvira Cross · "middle, early pace, second from quarter to led half"
- 14:41 Hove: previsto 5 Bu Han Tag (131p, perfil Limpo) · venceu 2 Here We Are · "early pace, middle to rails, led first"
- 14:48 Sheffield: previsto 2 Thats Mikeys (136p, perfil Trombador) · venceu 3 Romeo Arran · "crowded and led quarter"
- 15:01 Hove: previsto 4 Chisem Dodger (114p, perfil Trombador) · venceu 5 Sly Ash · "baulked first, middle, led near line"
- 15:38 Hove: previsto 3 Gingers Paddy (120p, perfil Trombador) · venceu 1 Droopys String · "quick away, rails to middle, always led"
- 15:41 Lifford: previsto 2 Kandoo Kid (102p, perfil Limpo) · venceu 6 Mineola Man From · "led third, drew clear"
- 15:44 Sheffield: previsto 2 Musical Prince (106p, perfil Irregular) · venceu 3 Betgoodwin Bob · "led from third"
- 15:51 Towcester: previsto 3 Vinegarhill Bell (115p, perfil Irregular) · venceu 2 Dunbolg Luna · ""
- 15:59 Lifford: previsto 2 Do It Sal (116p, perfil Limpo) · venceu 6 Pharis Peak · "early pace, always led"
- 16:16 Hove: previsto 3 Southafrikka (115p, perfil Trombador) · venceu 2 Irrelevent · "early pace, rails to middle, led first"
- 16:18 Lifford: previsto 5 Autumn Darcy (129p, perfil Limpo) · venceu 3 Porthall Boatman · "came again, led near line"
- 16:22 Sheffield: previsto 1 Romeo Empire (139p, perfil Irregular) · venceu 2 King Nilsson · "crowded and led second"
- 17:12 Hove: previsto 6 Chisem Izzie (101p, perfil Limpo) · venceu 4 Leslies King · "crowded wide first, middle to wide, led three quarters"
- 17:49 Hove: previsto 3 Speedy Sadie (100p, perfil Trombador) · venceu 2 Inzane Sasha · "rails to middle, led near line"
- 17:56 Sheffield: previsto 5 Fabulous Regard (86p, perfil Irregular) · venceu 4 Romeo Liberty · "very quick away, soon clear"
- 18:46 Clonmel: previsto 2 Gerpats Jackpot (129p, perfil Limpo) · venceu 6 Sparks Pepsi · "early pace, drew clear"
- 19:24 Clonmel: previsto 4 Rathdown Lucy (115p, perfil Limpo) · venceu 5 Minor Queen · "quick away, always led"
- 19:49 Kinsley: previsto 6 Crystal Buck (132p, perfil Limpo) · venceu 1 Chosen Lady · ""
- 19:58 Clonmel: previsto 2 Miss Jelly Beans (118p, perfil Limpo) · venceu 4 Minor Pest · "slow away, strong finish"
- 20:07 Kinsley: previsto 2 Grouchos Gift (119p, perfil Limpo) · venceu 6 Crystal Aurora · "quick away, always led"
- 20:16 Clonmel: previsto 6 Foxrock Sandy (129p, perfil Limpo) · venceu 1 Kerryroad Jessie · "quick away, led first"
- 20:24 Kinsley: previsto 6 Swift Paddle (124p, perfil Limpo) · venceu 1 Markstreet Barry · ""
- 20:34 Clonmel: previsto 2 Kerryroad Fancy (139p, perfil Limpo) · venceu 4 Ivy Ace · "slow away, led near line"
- 20:41 Kinsley: previsto 3 Zebedee Vienna (113p, perfil Limpo) · venceu 2 Carra Em · "led from half"
- 21:16 Kinsley: previsto 4 Hazelgrove Vixen (119p, perfil Limpo) · venceu 5 Hazelgrove Siren · "forced to check third, finished well"
- 10:32 Harlow: previsto 5 Brindle Bomber (144p, perfil Irregular) · venceu 4 Alfies Jet · ""
- 10:48 Harlow: previsto 1 Fenview Ladygrey (99p, perfil Limpo) · venceu 5 Bolt Chiefwisdom · ""
- 11:00 Youghal: previsto 2 Glenfinn Wild (44p, perfil Irregular) · venceu 5 Canvas Mojo · ""
- 11:04 Harlow: previsto 2 Moaning Digger (96p, perfil Trombador) · venceu 3 Chelms Vickie · "forced to check run up, led second, middle"
- 11:09 Romford: previsto 5 Keefill Darwin (117p, perfil Irregular) · venceu 6 Orange Ryan · "quick away, wide, always led"
- 11:27 Romford: previsto 3 Bedrock Pearl (94p, perfil Trombador) · venceu 6 Rising Chimes · "quick away, wide, led third"
- 11:34 Dunstall Park: previsto 4 Springfield Ella (117p, perfil Irregular) · venceu 3 Camp Robin · "middle, crowded first, finished well"
- 11:43 Romford: previsto 2 Undergroundnicky (124p, perfil Irregular) · venceu 5 Stormy Pat · "quick away, wide, bumped first, always led"
- 11:45 Youghal: previsto 3 Ballydorgan Val (122p, perfil Limpo) · venceu 2 Jovial Lucy · "led second, drew clear"
- 12:01 Romford: previsto 5 Not Now Alan (93p, perfil Irregular) · venceu 1 Lightfoot Jamie · "quick away, rails, always led"
- 12:21 Youghal: previsto 3 Ballydorgan Ruby (134p, perfil Limpo) · venceu 6 Renata · "quick away, led first"
- 12:59 Dunstall Park: previsto 2 Deecee Dusty (113p, perfil Limpo) · venceu 4 Hollyhill Ger · ""
- 13:12 Youghal: previsto 1 Joyces Mustang (125p, perfil Limpo) · venceu 6 Lady Bing · "quick away, always led"
- 13:17 Dunstall Park: previsto 2 Pharis Roxy (110p, perfil Irregular) · venceu 5 Roseville Rex · "slow away, middle to wide, led fourth, ran on"
- 13:26 Romford: previsto 1 Tip Top Katie (102p, perfil Limpo) · venceu 6 Bernies Wishes · "quick away, wide, always led"
- 13:29 Youghal: previsto 6 Corrin Dorothy (118p, perfil Limpo) · venceu 3 Ballydorgan Echo · "led half, drew clear"
- 13:33 Dunstall Park: previsto 4 Barnagrane Dream (109p, perfil Trombador) · venceu 5 Kellsboro Cilla · "early pace, wide, soon led to first, came again second"
- 13:37 Harlow: previsto 1 Lye In Wait (99p, perfil Irregular) · venceu 5 Doggy Parton · ""
- 13:42 Romford: previsto 6 Headford Srange (116p, perfil Limpo) · venceu 2 Jeopardy Andy · "early pace, rails, led second, held on"
- 13:51 Dunstall Park: previsto 3 Bombay Tilda (114p, perfil Limpo) · venceu 1 Final Opal · "early pace, rails, always led"
- 14:11 Harlow: previsto 6 Edermine Bucks (118p, perfil Limpo) · venceu 1 Edgeofseventeen · ""
- 14:14 Romford: previsto 6 Lavan Minstrelle (122p, perfil Irregular) · venceu 1 Zenith Ottoman · ""
- 14:29 Sunderland: previsto 4 Real Action (117p, perfil Limpo) · venceu 2 Zari Socks · "early pace, rails to middle, led second"
- 14:41 Monmore: previsto 5 Flyhigh Bel Air (113p, perfil Irregular) · venceu 4 Dellser Milo · ""
- 14:44 Doncaster: previsto 5 Natural Clover (119p, perfil Limpo) · venceu 1 Easy Kite · ""
- 15:03 Doncaster: previsto 6 Up North (128p, perfil Limpo) · venceu 3 Club Dream · ""
- 15:07 Sunderland: previsto 5 Sarahs Hope (118p, perfil Irregular) · venceu 3 Ballyquin Izzy · "early pace, middle, soon led"
- 15:22 Doncaster: previsto 1 Tommys Dolly (114p, perfil Limpo) · venceu 3 Hollyhill Blake · ""
- 15:26 Sunderland: previsto 6 Comeonyouares (120p, perfil Limpo) · venceu 2 Charge It · ""
- 15:38 Monmore: previsto 6 Angleseyparadise (105p, perfil Irregular) · venceu 4 Hello Katie · "slow away, crowded first, led near line"
- 15:41 Doncaster: previsto 6 Jazza Belle (118p, perfil Limpo) · venceu 4 Savana Trike · ""
- 16:16 Monmore: previsto 5 Tullymurry Floss (118p, perfil Limpo) · venceu 6 Titanium Annie · ""
- 16:28 Central Park: previsto 5 Broadway Mist (127p, perfil Limpo) · venceu 1 Eire Marko · ""
- 16:34 Monmore: previsto 4 Priceless Buzz (131p, perfil Irregular) · venceu 1 Son Of Odin · "early pace, rails, led run-in"
- 16:41 Sunderland: previsto 4 Balmoral Ada (123p, perfil Limpo) · venceu 2 Pickoftheparish · "quick away, rails to middle, always led"
- 16:47 Central Park: previsto 3 Ferryforth Bluey (115p, perfil Trombador) · venceu 4 The Other Coco · "middle, very quick away, always led, drew clear"
- 16:53 Monmore: previsto 5 Droopys Melon (122p, perfil Limpo) · venceu 6 Definitely Gone · "quick away, wide, ran on well"
- 17:12 Monmore: previsto 4 Bogger Rapid (145p, perfil Irregular) · venceu 3 Spots Of Money · ""
- 17:14 Doncaster: previsto 6 Redbrick Nuke (116p, perfil Limpo) · venceu 2 Gethoffame · "middle to rails, early pace, soon led, held on"
- 17:18 Sunderland: previsto 4 Barnfield Muffin (101p, perfil Limpo) · venceu 5 Halo Stephen · "wide, led third"
- 17:31 Monmore: previsto 4 Cashin Trigger (106p, perfil Irregular) · venceu 3 Droopys Fusion · "middle, led third, ran on"
- 17:43 Central Park: previsto 1 Burgess Sailor (109p, perfil Trombador) · venceu 4 Swift Ellis · "middle, quick away, always led"
- 17:59 Doncaster: previsto 3 Grouchos Holly (120p, perfil Limpo) · venceu 4 Easy Find · ""
- 18:02 Central Park: previsto 6 Chloes Lexie (128p, perfil Limpo) · venceu 2 De Lollipop · "rails, slow away, led fourth"
- 18:11 Harlow: previsto 3 Aughermon Pat (120p, perfil Trombador) · venceu 4 Buzzinger · "quick away, always led, middle"
- 18:14 Yarmouth: previsto 3 Charlie Loves Me (139p, perfil Irregular) · venceu 4 Whyaye Lass · "swerved start, middle, led run-up"
- 18:31 Yarmouth: previsto 4 Bankrobber (100p, perfil Irregular) · venceu 1 Naphill · "quick away, rails, led run-in"
- 18:42 Towcester: previsto 3 Swift Rally (113p, perfil Limpo) · venceu 4 Vinies Pet · "middle, early pace, led first"
- 18:53 Nottingham: previsto 6 Honeyhill Olivia (114p, perfil Limpo) · venceu 3 Kuma Sapphire · "led third, rails to middle"
- 19:11 Nottingham: previsto 2 Corleones Lady (124p, perfil Irregular) · venceu 1 Milos Delivery · "led near line, rails"
- 19:39 Yarmouth: previsto 2 Brownsdon Lexi (92p, perfil Trombador) · venceu 3 Make Sail · "middle, very wide quarter, led run-in"
- 20:01 Nottingham: previsto 5 Skeard Daisy May (132p, perfil Irregular) · venceu 3 Mitches Yorkie · "early pace, always led, rails to middle"
- 20:07 Towcester: previsto 2 Makeit Lauren (98p, perfil Limpo) · venceu 4 Hiya Salah · ""
- 20:13 Yarmouth: previsto 2 Tigermilk (119p, perfil Trombador) · venceu 4 Essjay Violetta · "middle, led run-up"
- 20:31 Yarmouth: previsto 5 Swift Engine (107p, perfil Limpo) · venceu 3 Savana Clowns · "rails to middle, crowded first, rails run-in, strong finish, stayed on"
- 20:36 Nottingham: previsto 2 Blackstone Ten (52p, perfil Irregular) · venceu 6 Magical Eloise · ""
- 20:47 Yarmouth: previsto 1 Harlequin Eugene (97p, perfil Irregular) · venceu 4 Dark Rum Chaser · "middle, bumped start, challenged third to led fourth"
- 21:09 Harlow: previsto 1 Nolas Bigfoot (114p, perfil Limpo) · venceu 4 Tyford Spot · ""
- 21:26 Harlow: previsto 2 Savana Empress (127p, perfil Trombador) · venceu 6 Bisto Rio · ""
- 21:28 Nottingham: previsto 6 Salacres Nando (104p, perfil Irregular) · venceu 1 Ballyboss Abi · "early pace, always led, rails"
- 10:30 Hove: previsto 4 Avarua Flojo (119p, perfil Irregular) · venceu 6 Kerrs Apex · "early pace, wide, always led"
- 11:04 Doncaster: previsto 2 Abigails Marina (111p, perfil Limpo) · venceu 3 Rebel Eclipse · "middle, early pace, second throughout to led near line"
- 11:17 Yarmouth: previsto 4 Coolside King (138p, perfil Irregular) · venceu 2 Marwell · ""
- 11:19 Monmore: previsto 4 Hitit Agendavy (152p, perfil Irregular) · venceu 1 Goldstar Michael · "early pace, rails, led first, held on"
- 11:27 Hove: previsto 5 Clonkeen Jim (123p, perfil Limpo) · venceu 2 Sheer Haze · "early pace, rails to middle, crowded and led first"
- 11:46 Nottingham: previsto 3 Unlikely Tom (133p, perfil Limpo) · venceu 5 Worra Babe · "slow away, led near line, middle"
- 11:51 Yarmouth: previsto 1 Lottie Blue (127p, perfil Trombador) · venceu 3 Illumination · ""
- 11:54 Sheffield: previsto 1 Drumdoit Fern (138p, perfil Limpo) · venceu 6 Sparta Pro · ""
