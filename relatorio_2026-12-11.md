# Relatório do dia 2026-12-11 — modelo novo-1i
Corridas analisadas: 89 · com resultado: 89 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **23/89 (26%)**
- Vencedor real estava no nosso top 3: **52/89 (58%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.70 de 3**
- Chance média que demos ao vencedor real: 20.2% (ao acaso seria ~17%) · log-loss 2.087 · Brier 0.904 (por corrida)
- Posição prevista do vencedor real: 1º: 23 · 2º: 20 · 3º: 9 · 4º: 16 · 5º: 11 · 6º: 10

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 82
- Favorito do mercado venceu: **24/82 (29%)** · nosso 1º venceu: **19/82 (23%)**
- Concordamos com o favorito em 27 corridas: venceu 8 (30%)
- Discordamos em 55: nosso 1º venceu 11 (20%) · o favorito venceu 16 (29%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-6.8** (-8%) · favorito **-23.0** (-28%) · só nas discordâncias **+2.9**
- Log-loss no vencedor (menor = melhor): modelo 2.101 · mercado 1.696
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 74 | 7.8% | 15 | 20% |
| 10–15% | 112 | 12.3% | 15 | 13% |
| 15–20% | 96 | 17.4% | 9 | 9% |
| 20–30% | 117 | 24.7% | 29 | 25% |
| 30–100% | 62 | 36.9% | 14 | 23% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 52.03 | 47.07 | +4.96 | 48.89 | 44.91 |
| brtpt | 3.51 | 3.55 | -0.04 | 3.65 | 3.44 |
| catpt | 11.81 | 12.04 | -0.22 | 11.92 | 12.18 |
| mspt | 16.38 | 17.51 | -1.13 | 16.69 | 18.48 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 12 | 2 (17%) | 7 (58%) |
| Limpo | 49 | 15 (31%) | 32 (65%) |
| Irregular | 27 | 6 (22%) | 11 (41%) |
| Sem dados | 1 | 0 (0%) | 1 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 51 | 34 | 0 | 60% |
| Pontos + Tempo concordam | 31 | 15 | 0 | 67% |
| Todos | 51 | 34 | 0 | 60% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 41 | 22 | 0 |
| 10 | 10 | 12 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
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

Corridas com resultado e sem nenhum AvB aprovado: 47/89

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 5 (42%) | 8 (67%) |
| Dunstall Park | 1 | 1 (100%) | 1 (100%) |
| Harlow | 16 | 5 (31%) | 10 (62%) |
| Hove | 12 | 1 (8%) | 4 (33%) |
| Kinsley | 11 | 3 (27%) | 6 (55%) |
| Mullingar | 8 | 1 (12%) | 4 (50%) |
| Newcastle | 11 | 3 (27%) | 7 (64%) |
| Star Pelaw | 7 | 1 (14%) | 3 (43%) |
| Towcester | 11 | 3 (27%) | 9 (82%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 8 | 3 (38%) | 5 (62%) |
| 245 | 3 | 1 (33%) | 1 (33%) |
| 268 | 4 | 2 (50%) | 3 (75%) |
| 270 | 5 | 1 (20%) | 3 (60%) |
| 277 | 5 | 2 (40%) | 3 (60%) |
| 285 | 2 | 0 (0%) | 0 (0%) |
| 415 | 8 | 2 (25%) | 5 (62%) |
| 435 | 4 | 0 (0%) | 2 (50%) |
| 460 | 4 | 2 (50%) | 4 (100%) |
| 462 | 7 | 1 (14%) | 3 (43%) |
| 480 | 20 | 5 (25%) | 12 (60%) |
| 491 | 7 | 3 (43%) | 5 (71%) |
| 500 | 12 | 1 (8%) | 6 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 302 (0%)
  - médio: 0 de 131 (0%)
  - alto: 0 de 23 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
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

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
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
