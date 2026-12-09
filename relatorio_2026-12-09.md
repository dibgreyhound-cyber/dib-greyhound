# Relatório do dia 2026-12-09 — modelo novo-1e
Corridas analisadas: 57 · com resultado: 57 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **19/57 (33%)**
- Vencedor real estava no nosso top 3: **41/57 (72%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.86 de 3**
- Chance média que demos ao vencedor real: 22.6% (ao acaso seria ~17%) · log-loss 1.729 · Brier 0.848 (por corrida)
- Posição prevista do vencedor real: 1º: 19 · 2º: 12 · 3º: 10 · 4º: 9 · 5º: 7

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 55 | 7.8% | 1 | 2% |
| 10–15% | 80 | 12.7% | 12 | 15% |
| 15–20% | 58 | 17.4% | 12 | 21% |
| 20–30% | 65 | 24.9% | 16 | 25% |
| 30–100% | 43 | 37.8% | 14 | 33% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 57.28 | 47.49 | +9.79 | 51.94 | 42.34 |
| mspt | 20.88 | 17.82 | +3.06 | 18.32 | 17.25 |
| brtpt | 3.97 | 3.58 | +0.39 | 3.69 | 3.46 |
| catpt | 5.93 | 5.59 | +0.34 | 5.53 | 5.66 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 25 | 8 (32%) | 16 (64%) |
| Limpo | 21 | 8 (38%) | 16 (76%) |
| Trombador | 11 | 3 (27%) | 7 (64%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 49 | 18 | 1 | 73% |
| Pontos + Tempo concordam | 29 | 7 | 1 | 81% |
| Todos | 49 | 18 | 1 | 73% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 13 | 6 | 1 |
| 8 | 36 | 12 | 0 |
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

Corridas com resultado e sem nenhum AvB aprovado: 26/57

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Harlow | 13 | 3 (23%) | 9 (69%) |
| Kilkenny | 11 | 3 (27%) | 7 (64%) |
| Kinsley | 10 | 4 (40%) | 7 (70%) |
| Monmore | 11 | 5 (45%) | 8 (73%) |
| Nottingham | 11 | 3 (27%) | 9 (82%) |
| Valley | 1 | 1 (100%) | 1 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 5 | 1 (20%) | 4 (80%) |
| 260 | 1 | 1 (100%) | 1 (100%) |
| 264 | 5 | 3 (60%) | 4 (80%) |
| 268 | 4 | 3 (75%) | 4 (100%) |
| 415 | 8 | 2 (25%) | 5 (62%) |
| 462 | 6 | 1 (17%) | 3 (50%) |
| 480 | 17 | 5 (29%) | 12 (71%) |
| 500 | 10 | 3 (30%) | 8 (80%) |
| 630 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 189 (0%)
  - médio: 0 de 90 (0%)
  - alto: 0 de 18 (0%)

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
