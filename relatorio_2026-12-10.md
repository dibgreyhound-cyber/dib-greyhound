# Relatório do dia 2026-12-10 — modelo novo-1g
Corridas analisadas: 159 · com resultado: 159 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **39/159 (25%)**
- Vencedor real estava no nosso top 3: **110/159 (69%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.78 de 3**
- Chance média que demos ao vencedor real: 19.8% (ao acaso seria ~17%) · log-loss 2.237 · Brier 0.915 (por corrida)
- Posição prevista do vencedor real: 1º: 39 · 2º: 29 · 3º: 42 · 4º: 17 · 5º: 25 · 6º: 7

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 153 | 7.6% | 15 | 10% |
| 10–15% | 190 | 12.4% | 20 | 11% |
| 15–20% | 158 | 17.3% | 38 | 24% |
| 20–30% | 189 | 24.6% | 35 | 19% |
| 30–100% | 122 | 39.2% | 32 | 26% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 51.31 | 45.09 | +6.22 | 48.20 | 41.54 |
| mspt | 16.93 | 16.56 | +0.38 | 16.77 | 16.31 |
| brtpt | 3.57 | 3.43 | +0.14 | 3.63 | 3.21 |
| catpt | 11.83 | 11.91 | -0.08 | 12.06 | 11.75 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 72 | 17 (24%) | 47 (65%) |
| Irregular | 61 | 17 (28%) | 41 (67%) |
| Trombador | 24 | 5 (21%) | 15 (62%) |
| Sem dados | 2 | 0 (0%) | 0 (0%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 120 | 51 | 0 | 70% |
| Pontos + Tempo concordam | 81 | 38 | 0 | 68% |
| Todos | 120 | 51 | 0 | 70% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 91 | 36 | 0 |
| 10 | 29 | 15 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 82/159

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 2 (17%) | 7 (58%) |
| Dunstall Park | 12 | 3 (25%) | 10 (83%) |
| Enniscorthy | 10 | 3 (30%) | 9 (90%) |
| Hove | 12 | 3 (25%) | 9 (75%) |
| Kinsley | 12 | 2 (17%) | 8 (67%) |
| Limerick | 10 | 1 (10%) | 6 (60%) |
| Monmore | 12 | 2 (17%) | 7 (58%) |
| Newcastle | 12 | 3 (25%) | 9 (75%) |
| Nottingham | 12 | 2 (17%) | 5 (42%) |
| Sheffield | 12 | 3 (25%) | 10 (83%) |
| Shelbourne Park | 8 | 2 (25%) | 6 (75%) |
| Towcester | 12 | 4 (33%) | 8 (67%) |
| Valley | 11 | 7 (64%) | 10 (91%) |
| Waterford | 12 | 2 (17%) | 6 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 6 | 4 (67%) | 5 (83%) |
| 264 | 3 | 1 (33%) | 2 (67%) |
| 268 | 7 | 2 (29%) | 5 (71%) |
| 270 | 9 | 1 (11%) | 4 (44%) |
| 277 | 5 | 1 (20%) | 3 (60%) |
| 280 | 4 | 1 (25%) | 3 (75%) |
| 285 | 2 | 1 (50%) | 2 (100%) |
| 305 | 3 | 0 (0%) | 1 (33%) |
| 460 | 7 | 5 (71%) | 7 (100%) |
| 462 | 5 | 0 (0%) | 3 (60%) |
| 480 | 67 | 14 (21%) | 46 (69%) |
| 491 | 7 | 1 (14%) | 4 (57%) |
| 500 | 31 | 8 (26%) | 22 (71%) |
| 630 | 2 | 0 (0%) | 2 (100%) |
| 645 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 1 de 562 (0%)
  - médio: 0 de 209 (0%)
  - alto: 0 de 32 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
