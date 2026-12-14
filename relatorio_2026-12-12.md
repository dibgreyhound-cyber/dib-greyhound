# Relatório do dia 2026-12-12 — modelo novo-1i
Corridas analisadas: 134 · com resultado: 134 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **31/134 (23%)**
- Vencedor real estava no nosso top 3: **82/134 (61%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.76 de 3**
- Chance média que demos ao vencedor real: 17.1% (ao acaso seria ~17%) · log-loss 2.996 · Brier 1.007 (por corrida)
- Posição prevista do vencedor real: 1º: 31 · 2º: 28 · 3º: 23 · 4º: 16 · 5º: 25 · 6º: 11

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 122
- Favorito do mercado venceu: **47/122 (39%)** · nosso 1º venceu: **31/122 (25%)**
- Concordamos com o favorito em 41 corridas: venceu 19 (46%)
- Discordamos em 81: nosso 1º venceu 12 (15%) · o favorito venceu 28 (35%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-35.9** (-29%) · favorito **-16.5** (-13%) · só nas discordâncias **-35.0**
- Log-loss no vencedor (menor = melhor): modelo 2.868 · mercado 1.475
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 95 | 8.0% | 11 | 12% |
| 10–15% | 122 | 12.6% | 18 | 15% |
| 15–20% | 113 | 17.3% | 18 | 16% |
| 20–30% | 134 | 23.9% | 27 | 20% |
| 30–100% | 94 | 46.2% | 25 | 27% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 37.62 | 35.58 | +2.03 | 37.30 | 33.60 |
| mspt | 14.46 | 13.84 | +0.62 | 14.15 | 13.48 |
| catpt | 9.44 | 9.01 | +0.44 | 9.17 | 8.82 |
| brtpt | 3.17 | 2.87 | +0.30 | 3.09 | 2.62 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 50 | 8 (16%) | 28 (56%) |
| Sem dados | 16 | 3 (19%) | 11 (69%) |
| Limpo | 54 | 13 (24%) | 32 (59%) |
| Trombador | 14 | 7 (50%) | 10 (71%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 65 | 30 | 0 | 68% |
| Pontos + Tempo concordam | 49 | 20 | 0 | 71% |
| Todos | 65 | 30 | 0 | 68% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 48 | 23 | 0 |
| 10 | 17 | 7 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 85/134

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 8 | 1 (12%) | 4 (50%) |
| Cork | 1 | 0 (0%) | 1 (100%) |
| Doncaster | 15 | 4 (27%) | 10 (67%) |
| Dundalk | 1 | 0 (0%) | 0 (0%) |
| Galway | 1 | 0 (0%) | 0 (0%) |
| Hove | 6 | 2 (33%) | 5 (83%) |
| Lifford | 1 | 1 (100%) | 1 (100%) |
| Limerick | 1 | 0 (0%) | 0 (0%) |
| Monmore | 16 | 7 (44%) | 11 (69%) |
| Mullingar | 1 | 0 (0%) | 0 (0%) |
| Newcastle | 12 | 2 (17%) | 8 (67%) |
| Nottingham | 5 | 0 (0%) | 4 (80%) |
| Romford | 13 | 2 (15%) | 9 (69%) |
| Sheffield | 2 | 0 (0%) | 1 (50%) |
| Shelbourne Park | 1 | 0 (0%) | 1 (100%) |
| Star Pelaw | 6 | 2 (33%) | 3 (50%) |
| Thurles | 11 | 3 (27%) | 5 (45%) |
| Towcester | 12 | 2 (17%) | 6 (50%) |
| Tralee | 1 | 1 (100%) | 1 (100%) |
| Valley | 5 | 0 (0%) | 3 (60%) |
| Waterford | 1 | 0 (0%) | 1 (100%) |
| Yarmouth | 3 | 2 (67%) | 3 (100%) |
| Youghal | 11 | 2 (18%) | 5 (45%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 3 | 0 (0%) | 2 (67%) |
| 264 | 5 | 2 (40%) | 4 (80%) |
| 270 | 5 | 1 (20%) | 3 (60%) |
| 275 | 6 | 3 (50%) | 3 (50%) |
| 277 | 5 | 1 (20%) | 3 (60%) |
| 285 | 1 | 0 (0%) | 1 (100%) |
| 290 | 1 | 0 (0%) | 0 (0%) |
| 297 | 2 | 1 (50%) | 1 (50%) |
| 305 | 1 | 0 (0%) | 1 (100%) |
| 400 | 13 | 2 (15%) | 9 (69%) |
| 435 | 4 | 1 (25%) | 2 (50%) |
| 450 | 7 | 1 (14%) | 6 (86%) |
| 460 | 3 | 1 (33%) | 2 (67%) |
| 462 | 2 | 1 (50%) | 2 (100%) |
| 480 | 50 | 13 (26%) | 28 (56%) |
| 483 | 2 | 0 (0%) | 1 (50%) |
| 491 | 3 | 1 (33%) | 2 (67%) |
| 500 | 16 | 1 (6%) | 9 (56%) |
| 590 | 2 | 1 (50%) | 1 (50%) |
| 630 | 1 | 0 (0%) | 1 (100%) |
| 664 | 1 | 0 (0%) | 0 (0%) |
| 695 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 3 de 388 (1%)
  - médio: 0 de 127 (0%)
  - alto: 0 de 25 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
