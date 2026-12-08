# Relatório do dia 2026-12-07 — modelo unico-13
Corridas analisadas: 143 · com resultado: 143 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **43/143 (30%)**
- Vencedor real estava no nosso top 3: **85/143 (59%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.77 de 3**
- Chance média que demos ao vencedor real: 19.9% (ao acaso seria ~17%) · log-loss 1.845 · Brier 0.872 (por corrida)
- Posição prevista do vencedor real: 1º: 43 · 2º: 30 · 3º: 12 · 4º: 24 · 5º: 23 · 6º: 11

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 21 | 9.2% | 2 | 10% |
| 10–15% | 204 | 12.9% | 29 | 14% |
| 15–20% | 259 | 17.4% | 36 | 14% |
| 20–30% | 247 | 23.7% | 60 | 24% |
| 30–100% | 32 | 35.1% | 10 | 31% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 11.38 | 10.06 | +1.31 | 10.72 | 9.30 |
| mtime | 8.54 | 7.67 | +0.88 | 8.15 | 7.11 |
| time | 2.12 | 1.89 | +0.22 | 1.97 | 1.80 |
| rec | 7.38 | 7.19 | +0.19 | 7.52 | 6.81 |
| cat | 5.92 | 5.75 | +0.17 | 5.83 | 5.66 |
| transito | -0.05 | -0.13 | +0.08 | -0.11 | -0.16 |
| msplit | 4.24 | 4.17 | +0.07 | 4.11 | 4.23 |
| cons_split | 1.91 | 1.87 | +0.04 | 1.88 | 1.86 |
| cons_time | 1.92 | 1.89 | +0.03 | 1.93 | 1.84 |
| split | 3.26 | 3.24 | +0.01 | 3.18 | 3.32 |
| largada | 3.59 | 3.76 | -0.17 | 3.59 | 3.96 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 46 | 17 (37%) | 33 (72%) |
| Irregular | 37 | 10 (27%) | 23 (62%) |
| Limpo | 60 | 16 (27%) | 38 (63%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 47 | 14 | 12 | 77% |
| Pontos + Tempo concordam | 42 | 10 | 9 | 81% |
| Todos | 47 | 14 | 12 | 77% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 6 | 47 | 14 | 12 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 104/143

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 6 (50%) | 7 (58%) |
| Doncaster | 13 | 4 (31%) | 8 (62%) |
| Dunstall Park | 12 | 2 (17%) | 7 (58%) |
| Harlow | 25 | 6 (24%) | 11 (44%) |
| Monmore | 12 | 4 (33%) | 8 (67%) |
| Nottingham | 12 | 6 (50%) | 8 (67%) |
| Romford | 12 | 4 (33%) | 11 (92%) |
| Sunderland | 12 | 2 (17%) | 5 (42%) |
| Towcester | 12 | 2 (17%) | 4 (33%) |
| Yarmouth | 12 | 4 (33%) | 10 (83%) |
| Youghal | 9 | 3 (33%) | 6 (67%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 13 | 3 (23%) | 5 (38%) |
| 261 | 2 | 0 (0%) | 1 (50%) |
| 264 | 3 | 0 (0%) | 2 (67%) |
| 270 | 14 | 3 (21%) | 7 (50%) |
| 275 | 3 | 1 (33%) | 2 (67%) |
| 277 | 10 | 5 (50%) | 8 (80%) |
| 305 | 6 | 3 (50%) | 4 (67%) |
| 400 | 12 | 4 (33%) | 11 (92%) |
| 415 | 12 | 3 (25%) | 6 (50%) |
| 450 | 19 | 5 (26%) | 10 (53%) |
| 460 | 3 | 0 (0%) | 1 (33%) |
| 462 | 8 | 3 (38%) | 6 (75%) |
| 480 | 27 | 9 (33%) | 17 (63%) |
| 483 | 1 | 0 (0%) | 0 (0%) |
| 491 | 6 | 2 (33%) | 3 (50%) |
| 500 | 3 | 1 (33%) | 1 (33%) |
| 680 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 260 (0%)
  - médio: 0 de 134 (0%)
  - alto: 0 de 16 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
