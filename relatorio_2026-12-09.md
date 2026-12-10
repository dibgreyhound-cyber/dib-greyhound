# Relatório do dia 2026-12-09 — modelo novo-1f
Corridas analisadas: 171 · com resultado: 171 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **53/171 (31%)**
- Vencedor real estava no nosso top 3: **117/171 (68%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.84 de 3**
- Chance média que demos ao vencedor real: 21.6% (ao acaso seria ~17%) · log-loss 1.952 · Brier 0.896 (por corrida)
- Posição prevista do vencedor real: 1º: 53 · 2º: 33 · 3º: 31 · 4º: 27 · 5º: 24 · 6º: 3

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 155 | 7.7% | 10 | 6% |
| 10–15% | 216 | 12.5% | 32 | 15% |
| 15–20% | 173 | 17.5% | 33 | 19% |
| 20–30% | 195 | 24.5% | 42 | 22% |
| 30–100% | 138 | 39.0% | 42 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.77 | 45.84 | +7.93 | 49.72 | 41.24 |
| mspt | 18.70 | 17.30 | +1.40 | 17.69 | 16.83 |
| catpt | 6.03 | 5.75 | +0.28 | 5.81 | 5.68 |
| brtpt | 3.77 | 3.54 | +0.23 | 3.60 | 3.47 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 66 | 18 (27%) | 42 (64%) |
| Limpo | 79 | 26 (33%) | 57 (72%) |
| Trombador | 26 | 9 (35%) | 18 (69%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 138 | 59 | 1 | 70% |
| Pontos + Tempo concordam | 93 | 36 | 1 | 72% |
| Todos | 138 | 59 | 1 | 70% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 29 | 12 | 1 |
| 8 | 109 | 47 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 84/171

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 11 | 3 (27%) | 8 (73%) |
| Dunstall Park | 10 | 1 (10%) | 5 (50%) |
| Harlow | 25 | 8 (32%) | 16 (64%) |
| Hove | 12 | 5 (42%) | 9 (75%) |
| Kilkenny | 12 | 4 (33%) | 8 (67%) |
| Kinsley | 12 | 5 (42%) | 8 (67%) |
| Monmore | 12 | 5 (42%) | 9 (75%) |
| Mullingar | 8 | 3 (38%) | 7 (88%) |
| Newcastle | 12 | 2 (17%) | 6 (50%) |
| Nottingham | 12 | 3 (25%) | 10 (83%) |
| Romford | 11 | 1 (9%) | 8 (73%) |
| Sunderland | 12 | 3 (25%) | 8 (67%) |
| Valley | 10 | 5 (50%) | 8 (80%) |
| Yarmouth | 12 | 5 (42%) | 7 (58%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 225 | 1 | 0 (0%) | 1 (100%) |
| 238 | 11 | 5 (45%) | 8 (73%) |
| 260 | 8 | 5 (62%) | 7 (88%) |
| 261 | 2 | 1 (50%) | 1 (50%) |
| 264 | 6 | 3 (50%) | 5 (83%) |
| 268 | 4 | 3 (75%) | 4 (100%) |
| 270 | 4 | 0 (0%) | 2 (50%) |
| 275 | 9 | 2 (22%) | 6 (67%) |
| 277 | 2 | 0 (0%) | 1 (50%) |
| 285 | 2 | 0 (0%) | 1 (50%) |
| 400 | 7 | 0 (0%) | 4 (57%) |
| 415 | 14 | 3 (21%) | 8 (57%) |
| 450 | 11 | 2 (18%) | 8 (73%) |
| 460 | 2 | 0 (0%) | 1 (50%) |
| 462 | 18 | 7 (39%) | 10 (56%) |
| 480 | 43 | 12 (28%) | 29 (67%) |
| 483 | 1 | 1 (100%) | 1 (100%) |
| 500 | 21 | 8 (38%) | 17 (81%) |
| 575 | 3 | 1 (33%) | 3 (100%) |
| 630 | 1 | 0 (0%) | 0 (0%) |
| 640 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 2 de 572 (0%)
  - médio: 0 de 259 (0%)
  - alto: 0 de 37 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
