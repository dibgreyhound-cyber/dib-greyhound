# Relatório do dia 2026-12-06 — modelo unico-13
Corridas analisadas: 128 · com resultado: 128 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **28/128 (22%)**
- Vencedor real estava no nosso top 3: **72/128 (56%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.85 de 3**
- Chance média que demos ao vencedor real: 18.2% (ao acaso seria ~17%) · log-loss 1.917 · Brier 0.901 (por corrida)
- Posição prevista do vencedor real: 1º: 28 · 2º: 20 · 3º: 24 · 4º: 22 · 5º: 24 · 6º: 10

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 36 | 8.7% | 5 | 14% |
| 10–15% | 185 | 12.9% | 25 | 14% |
| 15–20% | 228 | 17.5% | 46 | 20% |
| 20–30% | 222 | 23.5% | 42 | 19% |
| 30–100% | 22 | 35.5% | 5 | 23% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| cat | 6.12 | 5.82 | +0.30 | 6.10 | 5.50 |
| mtime | 6.98 | 6.69 | +0.28 | 7.14 | 6.18 |
| tadj | 9.03 | 8.85 | +0.18 | 9.48 | 8.12 |
| cons_time | 1.97 | 1.91 | +0.06 | 1.95 | 1.86 |
| time | 1.92 | 1.88 | +0.05 | 1.96 | 1.77 |
| cons_split | 1.95 | 1.90 | +0.05 | 1.95 | 1.85 |
| largada | 5.38 | 5.37 | +0.01 | 5.29 | 5.48 |
| transito | -0.11 | -0.10 | -0.01 | -0.13 | -0.06 |
| msplit | 4.85 | 4.95 | -0.10 | 5.01 | 4.88 |
| split | 3.38 | 3.51 | -0.12 | 3.53 | 3.48 |
| rec | 6.88 | 7.01 | -0.14 | 7.33 | 6.64 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 75 | 13 (17%) | 46 (61%) |
| Irregular | 29 | 11 (38%) | 22 (76%) |
| Trombador | 23 | 4 (17%) | 16 (70%) |
| ? | 1 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 5 | 3 | 1 | 62% |
| Padrão | 75 | 38 | 20 | 66% |
| Pontos + Tempo concordam | 65 | 31 | 17 | 68% |
| Todos | 80 | 41 | 21 | 66% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 1 | 1 |
| 8 | 1 | 1 | 0 |
| 7 | 3 | 1 | 0 |
| 6 | 73 | 38 | 20 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 65/128

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Clonmel | 12 | 3 (25%) | 6 (50%) |
| Doncaster | 11 | 4 (36%) | 6 (55%) |
| Hove | 12 | 3 (25%) | 6 (50%) |
| Kinsley | 12 | 1 (8%) | 6 (50%) |
| Lifford | 10 | 2 (20%) | 6 (60%) |
| Limerick | 10 | 3 (30%) | 7 (70%) |
| Sheffield | 12 | 3 (25%) | 6 (50%) |
| Sunderland | 12 | 2 (17%) | 7 (58%) |
| Towcester | 11 | 3 (27%) | 6 (55%) |
| Valley | 14 | 2 (14%) | 9 (64%) |
| Yarmouth | 12 | 2 (17%) | 7 (58%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 4 | 1 (25%) | 2 (50%) |
| 261 | 1 | 0 (0%) | 1 (100%) |
| 268 | 5 | 0 (0%) | 2 (40%) |
| 270 | 1 | 0 (0%) | 0 (0%) |
| 275 | 4 | 0 (0%) | 2 (50%) |
| 280 | 2 | 0 (0%) | 0 (0%) |
| 285 | 2 | 0 (0%) | 2 (100%) |
| 450 | 17 | 5 (29%) | 9 (53%) |
| 460 | 11 | 3 (27%) | 9 (82%) |
| 462 | 19 | 3 (16%) | 11 (58%) |
| 480 | 30 | 7 (23%) | 18 (60%) |
| 483 | 1 | 1 (100%) | 1 (100%) |
| 500 | 24 | 6 (25%) | 11 (46%) |
| 503 | 2 | 1 (50%) | 1 (50%) |
| 645 | 2 | 0 (0%) | 1 (50%) |
| 660 | 1 | 1 (100%) | 1 (100%) |
| 686 | 1 | 0 (0%) | 1 (100%) |
| 712 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 252 (0%)
  - médio: 0 de 105 (0%)
  - alto: 0 de 17 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
