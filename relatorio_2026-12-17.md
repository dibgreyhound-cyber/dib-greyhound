# Relatório do dia 2026-12-17 — modelo novo-1j
Corridas analisadas: 58 · com resultado: 58 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **17/58 (29%)**
- Vencedor real estava no nosso top 3: **39/58 (67%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.91 de 3**
- Chance média que demos ao vencedor real: 21.3% (ao acaso seria ~17%) · log-loss 2.116 · Brier 0.886 (por corrida)
- Posição prevista do vencedor real: 1º: 17 · 2º: 15 · 3º: 7 · 4º: 6 · 5º: 9 · 6º: 4

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 53
- Favorito do mercado venceu: **19/53 (36%)** · nosso 1º venceu: **14/53 (26%)**
- Concordamos com o favorito em 20 corridas: venceu 7 (35%)
- Discordamos em 33: nosso 1º venceu 7 (21%) · o favorito venceu 12 (36%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-10.7** (-20%) · favorito **-6.9** (-13%) · só nas discordâncias **-6.7**
- Log-loss no vencedor (menor = melhor): modelo 2.195 · mercado 1.488
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 58 | 7.5% | 6 | 10% |
| 10–15% | 66 | 12.6% | 5 | 8% |
| 15–20% | 59 | 17.3% | 10 | 17% |
| 20–30% | 81 | 24.6% | 18 | 22% |
| 30–100% | 37 | 41.1% | 13 | 35% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.66 | 46.24 | +7.42 | 52.01 | 39.73 |
| catpt | 12.56 | 12.03 | +0.53 | 12.15 | 11.91 |
| brtpt | 3.73 | 3.53 | +0.21 | 3.80 | 3.22 |
| mspt | 17.54 | 17.39 | +0.15 | 17.67 | 17.08 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 38 | 11 (29%) | 27 (71%) |
| Irregular | 17 | 4 (24%) | 12 (71%) |
| Trombador | 3 | 2 (67%) | 3 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 92 | 24 | 2 | 79% |
| Pontos + Tempo concordam | 73 | 14 | 2 | 84% |
| Todos | 92 | 24 | 2 | 79% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 66 | 19 | 0 |
| 10 | 26 | 5 | 2 |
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
| 13:29 Waterford | Padrão | 1 Almighty Laura | 5 Four Monkeys | 77% | 10 | 1º | fora top3 | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 5 Four Monkeys | 73% | 10 | 2º | fora top3 | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 3 Crack On Mylo | 69% | 9 | 1º | fora top3 | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 6 Ealas Pride | 67% | 10 | 1º | fora top3 | ✅ acertou |
| 13:29 Waterford | Padrão | 1 Almighty Laura | 4 Slaneyside Fame | 67% | 10 | 1º | 3º | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 3 Crack On Mylo | 64% | 9 | 2º | fora top3 | ✅ acertou |
| 13:29 Waterford | Padrão | 2 Classy Wild | 6 Ealas Pride | 63% | 9 | 2º | fora top3 | ✅ acertou |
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

Corridas com resultado e sem nenhum AvB aprovado: 24/58

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 4 | 1 (25%) | 3 (75%) |
| Dunstall Park | 4 | 2 (50%) | 3 (75%) |
| Kinsley | 11 | 2 (18%) | 7 (64%) |
| Nottingham | 8 | 1 (12%) | 3 (38%) |
| Sheffield | 11 | 4 (36%) | 10 (91%) |
| Towcester | 3 | 2 (67%) | 3 (100%) |
| Valley | 6 | 2 (33%) | 3 (50%) |
| Waterford | 11 | 3 (27%) | 7 (64%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 3 | 1 (33%) | 2 (67%) |
| 268 | 5 | 0 (0%) | 3 (60%) |
| 270 | 2 | 2 (100%) | 2 (100%) |
| 277 | 2 | 0 (0%) | 2 (100%) |
| 280 | 4 | 2 (50%) | 4 (100%) |
| 305 | 1 | 0 (0%) | 1 (100%) |
| 460 | 4 | 2 (50%) | 2 (50%) |
| 462 | 6 | 2 (33%) | 4 (67%) |
| 480 | 14 | 4 (29%) | 9 (64%) |
| 491 | 2 | 1 (50%) | 1 (50%) |
| 500 | 15 | 3 (20%) | 9 (60%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 213 (0%)
  - médio: 0 de 65 (0%)
  - alto: 0 de 10 (0%)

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
