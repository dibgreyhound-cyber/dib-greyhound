# Relatório do dia 2026-12-08 — modelo novo-1e
Corridas analisadas: 114 · com resultado: 114 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **35/114 (31%)**
- Vencedor real estava no nosso top 3: **78/114 (68%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.86 de 3**
- Chance média que demos ao vencedor real: 21.0% (ao acaso seria ~17%) · log-loss 1.936 · Brier 0.895 (por corrida)
- Posição prevista do vencedor real: 1º: 35 · 2º: 19 · 3º: 24 · 4º: 17 · 5º: 11 · 6º: 8

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 110 | 8.0% | 9 | 8% |
| 10–15% | 139 | 12.6% | 21 | 15% |
| 15–20% | 107 | 17.4% | 19 | 18% |
| 20–30% | 152 | 24.4% | 34 | 22% |
| 30–100% | 84 | 38.0% | 24 | 29% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.05 | 46.81 | +6.24 | 51.34 | 41.45 |
| mspt | 18.38 | 17.16 | +1.22 | 18.09 | 16.05 |
| brtpt | 3.72 | 3.59 | +0.13 | 3.71 | 3.45 |
| catpt | 6.65 | 6.57 | +0.08 | 6.55 | 6.59 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 18 | 3 (17%) | 15 (83%) |
| Limpo | 53 | 17 (32%) | 41 (77%) |
| Irregular | 43 | 15 (35%) | 31 (72%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 96 | 43 | 12 | 69% |
| Pontos + Tempo concordam | 62 | 24 | 5 | 72% |
| Todos | 96 | 43 | 12 | 69% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 2 | 0 |
| 8 | 38 | 13 | 3 |
| 7 | 55 | 28 | 9 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 54/114

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 5 (42%) | 9 (75%) |
| Monmore | 12 | 3 (25%) | 7 (58%) |
| Newcastle | 12 | 4 (33%) | 8 (67%) |
| Romford | 12 | 2 (17%) | 7 (58%) |
| Sheffield | 12 | 2 (17%) | 9 (75%) |
| Star Pelaw | 9 | 4 (44%) | 7 (78%) |
| Sunderland | 12 | 3 (25%) | 9 (75%) |
| Towcester | 12 | 5 (42%) | 10 (83%) |
| Tralee | 11 | 3 (27%) | 6 (55%) |
| Valley | 10 | 4 (40%) | 6 (60%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 245 | 3 | 1 (33%) | 3 (100%) |
| 260 | 6 | 1 (17%) | 2 (33%) |
| 264 | 2 | 0 (0%) | 1 (50%) |
| 270 | 3 | 2 (67%) | 3 (100%) |
| 277 | 6 | 5 (83%) | 5 (83%) |
| 280 | 4 | 0 (0%) | 2 (50%) |
| 290 | 1 | 0 (0%) | 0 (0%) |
| 400 | 10 | 2 (20%) | 6 (60%) |
| 435 | 6 | 3 (50%) | 4 (67%) |
| 450 | 12 | 3 (25%) | 9 (75%) |
| 460 | 9 | 4 (44%) | 7 (78%) |
| 480 | 31 | 10 (32%) | 20 (65%) |
| 491 | 6 | 0 (0%) | 4 (67%) |
| 500 | 11 | 4 (36%) | 10 (91%) |
| 575 | 2 | 0 (0%) | 1 (50%) |
| 630 | 1 | 0 (0%) | 0 (0%) |
| 712 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 1 de 316 (0%)
  - médio: 0 de 131 (0%)
  - alto: 0 de 17 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
