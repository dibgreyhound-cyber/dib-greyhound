# Relatório do dia 2026-12-17 — modelo novo-1j
Corridas analisadas: 152 · com resultado: 152 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **46/152 (30%)**
- Vencedor real estava no nosso top 3: **104/152 (68%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.90 de 3**
- Chance média que demos ao vencedor real: 21.9% (ao acaso seria ~17%) · log-loss 2.118 · Brier 0.883 (por corrida)
- Posição prevista do vencedor real: 1º: 46 · 2º: 30 · 3º: 28 · 4º: 20 · 5º: 21 · 6º: 7

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 145
- Favorito do mercado venceu: **62/145 (43%)** · nosso 1º venceu: **43/145 (30%)**
- Concordamos com o favorito em 50 corridas: venceu 23 (46%)
- Discordamos em 95: nosso 1º venceu 20 (21%) · o favorito venceu 39 (41%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **+96.5** (+67%) · favorito **+104.4** (+72%) · só nas discordâncias **-14.3**
- Log-loss no vencedor (menor = melhor): modelo 2.160 · mercado 1.491
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 143 | 7.7% | 12 | 8% |
| 10–15% | 188 | 12.6% | 23 | 12% |
| 15–20% | 130 | 17.4% | 26 | 20% |
| 20–30% | 182 | 24.4% | 37 | 20% |
| 30–100% | 118 | 41.0% | 38 | 32% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.72 | 44.26 | +9.46 | 50.27 | 37.40 |
| catpt | 12.63 | 12.11 | +0.53 | 12.37 | 11.81 |
| brtpt | 3.81 | 3.37 | +0.43 | 3.64 | 3.07 |
| mspt | 16.96 | 16.68 | +0.28 | 17.01 | 16.31 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 69 | 17 (25%) | 51 (74%) |
| Irregular | 72 | 22 (31%) | 51 (71%) |
| Trombador | 9 | 7 (78%) | 9 (100%) |
| Sem dados | 2 | 0 (0%) | 2 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 214 | 82 | 2 | 72% |
| Pontos + Tempo concordam | 157 | 48 | 2 | 77% |
| Todos | 214 | 82 | 2 | 72% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 157 | 60 | 0 |
| 10 | 57 | 22 | 2 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 60/152

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 2 (17%) | 7 (58%) |
| Dunstall Park | 12 | 5 (42%) | 8 (67%) |
| Enniscorthy | 10 | 4 (40%) | 8 (80%) |
| Galway | 7 | 4 (57%) | 7 (100%) |
| Hove | 12 | 4 (33%) | 8 (67%) |
| Kinsley | 11 | 2 (18%) | 7 (64%) |
| Monmore | 12 | 5 (42%) | 8 (67%) |
| Newcastle | 12 | 2 (17%) | 6 (50%) |
| Nottingham | 8 | 1 (12%) | 3 (38%) |
| Sheffield | 11 | 4 (36%) | 10 (91%) |
| Shelbourne Park | 9 | 0 (0%) | 6 (67%) |
| Towcester | 12 | 6 (50%) | 12 (100%) |
| Valley | 13 | 4 (31%) | 7 (54%) |
| Waterford | 11 | 3 (27%) | 7 (64%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 6 | 1 (17%) | 3 (50%) |
| 264 | 2 | 1 (50%) | 1 (50%) |
| 268 | 5 | 0 (0%) | 3 (60%) |
| 270 | 9 | 4 (44%) | 8 (89%) |
| 277 | 4 | 0 (0%) | 2 (50%) |
| 280 | 4 | 2 (50%) | 4 (100%) |
| 285 | 2 | 1 (50%) | 2 (100%) |
| 290 | 3 | 0 (0%) | 1 (33%) |
| 305 | 1 | 0 (0%) | 1 (100%) |
| 320 | 3 | 1 (33%) | 3 (100%) |
| 460 | 10 | 5 (50%) | 7 (70%) |
| 462 | 6 | 2 (33%) | 4 (67%) |
| 480 | 58 | 18 (31%) | 40 (69%) |
| 491 | 8 | 2 (25%) | 5 (62%) |
| 500 | 26 | 8 (31%) | 16 (62%) |
| 630 | 2 | 1 (50%) | 1 (50%) |
| 645 | 1 | 0 (0%) | 1 (100%) |
| 695 | 1 | 0 (0%) | 1 (100%) |
| 712 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 535 (0%)
  - médio: 0 de 176 (0%)
  - alto: 0 de 28 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
