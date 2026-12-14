# Relatório do dia 2026-12-13 — modelo novo-1i
Corridas analisadas: 56 · com resultado: 56 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **11/56 (20%)**
- Vencedor real estava no nosso top 3: **36/56 (64%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.86 de 3**
- Chance média que demos ao vencedor real: 16.0% (ao acaso seria ~17%) · log-loss 3.138 · Brier 1.086 (por corrida)
- Posição prevista do vencedor real: 1º: 11 · 2º: 11 · 3º: 14 · 4º: 6 · 5º: 6 · 6º: 8

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 50
- Favorito do mercado venceu: **20/50 (40%)** · nosso 1º venceu: **10/50 (20%)**
- Concordamos com o favorito em 14 corridas: venceu 4 (29%)
- Discordamos em 36: nosso 1º venceu 6 (17%) · o favorito venceu 16 (44%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-16.0** (-32%) · favorito **-3.3** (-7%) · só nas discordâncias **-11.0**
- Log-loss no vencedor (menor = melhor): modelo 3.185 · mercado 1.525
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 24 | 8.1% | 5 | 21% |
| 10–15% | 60 | 12.9% | 8 | 13% |
| 15–20% | 38 | 17.1% | 7 | 18% |
| 20–30% | 56 | 25.4% | 14 | 25% |
| 30–100% | 37 | 47.6% | 6 | 16% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 36.51 | 35.59 | +0.92 | 38.12 | 32.34 |
| mspt | 14.29 | 14.05 | +0.24 | 14.00 | 14.10 |
| catpt | 9.14 | 9.11 | +0.03 | 9.16 | 9.05 |
| brtpt | 2.84 | 2.91 | -0.07 | 3.05 | 2.74 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 23 | 4 (17%) | 13 (57%) |
| Trombador | 6 | 2 (33%) | 4 (67%) |
| Irregular | 19 | 4 (21%) | 9 (47%) |
| Sem dados | 8 | 1 (12%) | 5 (62%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 43 | 7 | 0 | 86% |
| Pontos + Tempo concordam | 33 | 4 | 0 | 89% |
| Todos | 43 | 7 | 0 | 86% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 34 | 6 | 0 |
| 10 | 9 | 1 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:11 Valley | Padrão | 4 No Dont Panic | 2 Most Dapper | 82% | 9 | 2º | 5º | ✅ acertou |
| 10:11 Valley | Padrão | 5 Hawkfield Zoom | 2 Most Dapper | 75% | 9 | 3º | 5º | ✅ acertou |
| 10:11 Valley | Padrão | 4 No Dont Panic | 6 Hawkfield Tweeny | 74% | 10 | 2º | 4º | ✅ acertou |
| 10:26 Valley | Padrão | 5 Hawkfield Zippy | 4 Flomur Smokie | 73% | 9 | 2º | 4º | ✅ acertou |
| 10:26 Valley | Padrão | 5 Hawkfield Zippy | 1 Captainannie | 72% | 9 | 2º | 1º | ❌ errou |
| 10:41 Valley | Padrão | 4 Kansas City Life | 5 Livingonaprayer | 80% | 10 | 1º | 4º | ✅ acertou |
| 10:41 Valley | Padrão | 2 Spice Bag | 5 Livingonaprayer | 79% | 9 | 3º | 4º | ✅ acertou |
| 10:48 Doncaster | Padrão | 1 Cricket Bank | 6 Swift Homer | 60% | 10 | 1º | 5º | ✅ acertou |
| 11:04 Doncaster | Padrão | 4 Rebel Vienna | 1 Duggies Flyboy | 59% | 9 | 4º | 1º | ❌ errou |
| 11:04 Doncaster | Padrão | 1 Duggies Flyboy | 6 Ketchup On Me | 54% | 9 | 1º | 2º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 2 Somersham Wolf | 1 Naphill | 77% | 10 | 3º | 6º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 3 Murrow Catatumbo | 1 Naphill | 68% | 10 | 5º | 6º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Daisy | 1 Magical Boss | 70% | 9 | 2º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 5 Cyclers Deran | 4 Kelseys Velma | 65% | 10 | 2º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 1 Zesty Blueberry | 4 Kelseys Velma | 60% | 9 | 3º | 4º | ✅ acertou |
| 11:27 Sunderland | Padrão | 3 Balmoral Lacy | 4 Kelseys Velma | 50% | 10 | 1º | 4º | ✅ acertou |
| 11:29 Valley | Padrão | 4 Crokers Grayson | 2 Baggios Dilemma | 65% | 9 | 3º | 4º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Redbrick Beyonce | 1 Droopys Trendy | 71% | 9 | 2º | 3º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Redbrick Beyonce | 4 Tromora Cherish | 60% | 9 | 2º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 2 Water Diviner | 1 Droopys Trendy | 54% | 9 | 4º | 3º | ❌ errou |
| 11:52 Yarmouth | Padrão | 3 Cansherun | 1 Followdelite | 68% | 9 | 1º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 5 Cill Dubh Cohal | 4 Rollover Lucy | 81% | 9 | 4º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 3 Roanna Smiley | 4 Rollover Lucy | 75% | 9 | 2º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 6 Taxi Joe | 4 Rollover Lucy | 63% | 9 | 1º | 5º | ✅ acertou |
| 12:04 Valley | Padrão | 2 Kippagh Epic | 4 Rollover Lucy | 62% | 9 | 3º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 2 Harlequin Eugene | 4 Danielles Lass | 87% | 9 | 1º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 5 Silver Thread | 4 Danielles Lass | 78% | 9 | 3º | 5º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 2 Harlequin Eugene | 3 Nanna Jean | 69% | 9 | 1º | 4º | ✅ acertou |
| 12:12 Doncaster | Padrão | 4 Da President | 6 Easy Who | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:12 Doncaster | Padrão | 1 Tommys Dolly | 6 Easy Who | 51% | 9 | 2º | 4º | ✅ acertou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 1 Pandy Daffy | 88% | 9 | 4º | 3º | ❌ errou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 5 Hawkfield Beebee | 75% | 9 | 4º | 2º | ❌ errou |
| 12:21 Valley | Padrão | 4 Roanna Jack | 2 Sunnybank Fox | 54% | 10 | 4º | 1º | ❌ errou |
| 12:26 Yarmouth | Padrão | 4 Murrow Tambora | 1 Jinksy Lass | 69% | 9 | 2º | 4º | ✅ acertou |
| 12:26 Yarmouth | Padrão | 4 Murrow Tambora | 2 Trip No Bother | 67% | 9 | 2º | 6º | ✅ acertou |
| 12:54 Valley | Padrão | 3 Roseberry Beanri | 5 Flomur Fiona | 65% | 9 | 2º | 5º | ✅ acertou |
| 13:12 Valley | Padrão | 5 Tagalong Bucko | 3 Crokers Procecco | 60% | 9 | 4º | 5º | ✅ acertou |
| 13:17 Yarmouth | Padrão | 6 Queen Gracie | 3 Fastnet Ranger | 72% | 9 | 2º | 5º | ✅ acertou |
| 13:33 Yarmouth | Padrão | 4 Crypto Wallet | 3 Bingo Jean | 56% | 9 | 3º | 4º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Brendas Bluebell | 1 Farneys Mabel | 73% | 10 | 1º | 3º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Brendas Bluebell | 6 Fleetwood Breeze | 59% | 9 | 1º | 6º | ✅ acertou |
| 14:41 Hove | Padrão | 6 Sly Ash | 1 We Are Leeds | 67% | 9 | 2º | 4º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 5 Ballymac Connery | 80% | 9 | 1º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 4 Parkview Jack | 5 Ballymac Connery | 75% | 9 | 4º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 3 Brentfordpenguin | 5 Ballymac Connery | 70% | 9 | 2º | 5º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 3 Brentfordpenguin | 63% | 9 | 1º | 2º | ✅ acertou |
| 14:54 Towcester | Padrão | 1 Ballymac Cedrick | 4 Parkview Jack | 57% | 9 | 1º | 4º | ✅ acertou |
| 15:01 Hove | Padrão | 3 Southafrikka | 6 Mr Dreamaker | 76% | 10 | 4º | 6º | ✅ acertou |
| 15:01 Hove | Padrão | 3 Southafrikka | 5 Courty Ash | 65% | 9 | 4º | 3º | ❌ errou |
| 15:01 Hove | Padrão | 5 Courty Ash | 6 Mr Dreamaker | 63% | 9 | 3º | 6º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 32/56

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 10 | 4 (40%) | 8 (80%) |
| Hove | 3 | 0 (0%) | 1 (33%) |
| Lifford | 3 | 1 (33%) | 3 (100%) |
| Sheffield | 2 | 0 (0%) | 0 (0%) |
| Sunderland | 12 | 0 (0%) | 5 (42%) |
| Towcester | 2 | 2 (100%) | 2 (100%) |
| Valley | 12 | 3 (25%) | 11 (92%) |
| Yarmouth | 12 | 1 (8%) | 6 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 9 | 2 (22%) | 8 (89%) |
| 261 | 2 | 0 (0%) | 1 (50%) |
| 275 | 3 | 3 (100%) | 3 (100%) |
| 450 | 16 | 1 (6%) | 8 (50%) |
| 460 | 4 | 2 (50%) | 4 (100%) |
| 462 | 12 | 1 (8%) | 6 (50%) |
| 480 | 3 | 1 (33%) | 3 (100%) |
| 483 | 1 | 0 (0%) | 1 (100%) |
| 500 | 6 | 1 (17%) | 2 (33%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 1 de 137 (1%)
  - médio: 0 de 60 (0%)
  - alto: 0 de 4 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:11 Valley R1 | D3 260m | 4 No Dont Panic 124p 34% > 5 Hawkfield Zoom 105p 24% > 3 Coding 102p 22% | 3 Coding Evs > 4 No Dont Panic 6/4 > 5 Hawkfield Zoom 7/2 | ❌ | ✅ |
| 10:26 Valley R2 | D6 260m | 5 Hawkfield Zippy 119p 44% > 3 Sheadogue Babs 86p 22% > 1 Captainannie 72p 17% | 1 Captainannie 7/1 > 5 Hawkfield Zippy 1/4 > 3 Sheadogue Babs 7/1 | ❌ | ✅ |
| 10:32 Doncaster R1 | D2 275m | 3 Hollyhill Tiny 117p 31% > 4 Private Soul 106p 25% > 6 Makeit Whisper 83p 16% | 3 Hollyhill Tiny 6/4 > 4 Private Soul 11/8 > 6 Makeit Whisper 7/1 | ✅ | ✅ |
| 10:41 Valley R3 | A6 460m | 4 Kansas City Life 119p 40% > 2 Spice Bag 117p 38% > 3 Breffni Tina 60p 12% | 4 Kansas City Life 4/5 > 1 Texas Dolly 14/1 > 2 Spice Bag 11/10 | ✅ | ✅ |
| 10:48 Doncaster R2 | B4 450m | 3 Listen Rosie 114p 27% > 1 Cricket Bank 110p 25% > 6 Swift Homer 90p 17% | 1 Cricket Bank 7/4 > 2 Lonsome Boatman 2/1 > 3 Listen Rosie 11/2 | ❌ | ✅ |
| 10:57 Valley RValley Sprint Open B | OR 260m | 6 Darbyshill Bono 118p 46% > 2 Vixons Cruise 95p 29% > 1 First Sight 74p 19% | 4 Mynydd Frank 15/8 > 1 First Sight 8/11 > 5 Pandy Chris 11/2 | ❌ | ❌ |
| 11:01 Yarmouth R1 | A5 462m | 4 Bright Layla 116p 30% > 5 Cryptography 107p 25% > 6 Digby Girl 77p 14% | 6 Digby Girl 9/2 > 2 Billy And Bob 12/1 > 1 Cherry Pie 4/1 | ❌ | ✅ |
| 11:04 Doncaster R3 | B2 450m | 4 Rebel Vienna 110p 28% > 2 Knockdrum Crypto 93p 20% > 1 Duggies Flyboy 92p 20% | 1 Duggies Flyboy 11/2 > 6 Ketchup On Me 12/1 > 3 Farney Sums 7/4 | ❌ | ✅ |
| 11:09 Sunderland R1 | A2 450m | 1 Strike It Minton 109p 27% > 4 Pretending 108p 27% > 3 Sunnyside Penny 90p 19% | 4 Pretending 7/2 > 1 Strike It Minton 2/1 > 5 Shelikethemother 10/3 | ❌ | ✅ |
| 11:13 Valley RValley Sprint Open A | OR 260m | 4 Sadele 106p 72% > 2 Crokers Venus 60p 28% > 3 Burkos Delaney 0p 0% | 3 Burkos Delaney 6/1 > 2 Crokers Venus 14/1 > 5 Da Bold Paris 4/9 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A3 462m | 2 Somersham Wolf 129p 34% > 3 Murrow Catatumbo 104p 21% > 5 Kilara Rodrigo 83p 14% | 4 Good Hero 4/7 > 6 Made Of Stone 11/2 > 2 Somersham Wolf 11/4 | ❌ | ❌ |
| 11:21 Doncaster R4 | B2 450m | 5 Redbrick Daisy 127p 35% > 2 Abigails Marina 116p 28% > 1 Magical Boss 85p 15% | 6 Two Headcases 5/1 > 5 Redbrick Daisy 9/4 > 2 Abigails Marina 5/1 | ❌ | ❌ |
| 11:27 Sunderland R2 | A8 450m | 2 Cagey Nancy 104p 30% > 5 Cyclers Deran 93p 24% > 1 Zesty Blueberry 83p 20% | 3 Balmoral Lacy Evs > 5 Cyclers Deran 6/4 > 1 Zesty Blueberry 15/2 | ❌ | ❌ |
| 11:29 Valley R6 | A5 460m | 5 Gizmo Cashout 124p 44% > 4 Crokers Grayson 98p 26% > 3 Trump World 73p 16% | 3 Trump World 8/1 > 5 Gizmo Cashout 4/9 > 4 Crokers Grayson 7/1 | ❌ | ✅ |
| 11:34 Yarmouth R3 | A7 462m | 2 Galinism 133p 48% > 5 Isla Bonita 81p 17% > 3 Rosie Be Quick 66p 12% | 5 Isla Bonita 5/1 > 2 Galinism 9/4 > 1 Murrow Khatani 2/1 | ❌ | ✅ |
| 11:38 Doncaster R5 | B3 450m | 3 Redbrick Beyonce 120p 34% > 4 Tromora Cherish 99p 22% > 2 Water Diviner 84p 17% | 6 Footfield Nala 7/1 > 3 Redbrick Beyonce 2/1 > 1 Droopys Trendy 4/1 | ❌ | ❌ |
| 11:43 Sunderland R3 | A6 450m | 4 Kildonogue Bucks 104p 28% > 1 Bawn Dawn 95p 23% > 6 Bangersandsmash 82p 18% | 1 Bawn Dawn 7/4 > 2 Ferndale Bucko 6/1 > 6 Bangersandsmash 12/1 | ❌ | ✅ |
| 11:45 Valley R7 | D4 260m | 3 Hawkfield Jasmin 133p 57% > 5 Mohican Ramsey 108p 35% > 4 Coillbhui Catchy 39p 9% | 4 Coillbhui Catchy 7/1 > 2 Winaway Sweetie 15/8 > 5 Mohican Ramsey 11/2 | ❌ | ✅ |
| 11:52 Yarmouth R4 | A7 462m | 6 Sansonnet 110p 36% > 2 Derrygrath Freya 99p 29% > 3 Cansherun 89p 24% | 3 Cansherun 13/2 > 4 Amber Bob 4/9 > 2 Derrygrath Freya 15/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | A1 483m | 4 Killduff Sasha 118p 30% > 6 Walks The Talk 110p 26% > 3 Canageo 100p 21% | 6 Walks The Talk 6/5 > 1 Fast And Fierce 7/1 > 3 Canageo 9/4 | ❌ | ✅ |
| 12:01 Sunderland R4 | HP 450m | 5 Hot Sully 106p 41% > 3 Lillys Red Hope 80p 25% > 4 Droopys Marie 54p 15% | 3 Lillys Red Hope 6/4 > 4 Droopys Marie 11/2 > 5 Hot Sully 10/3 | ❌ | ✅ |
| 12:04 Valley R8 | D4 260m | 5 Cill Dubh Cohal 126p 37% > 3 Roanna Smiley 108p 26% > 6 Taxi Joe 78p 14% | 6 Taxi Joe 11/2 > 3 Roanna Smiley 4/7 > 2 Kippagh Epic 11/4 | ❌ | ✅ |
| 12:09 Yarmouth R5 | A9 462m | 1 Oh So Lucy 123p 38% > 2 Harlequin Eugene 109p 29% > 5 Silver Thread 78p 16% | 2 Harlequin Eugene 2/1 > 1 Oh So Lucy 4/5 > 5 Silver Thread 6/1 | ❌ | ✅ |
| 12:12 Doncaster R7 | D2 275m | 3 Are You Sure 139p 45% > 4 Da President 90p 17% > 1 Tommys Dolly 81p 14% | 3 Are You Sure 8/1 > 1 Tommys Dolly 3/1 > 4 Da President 3/1 | ✅ | ✅ |
| 12:18 Sunderland R5 | D2 261m | 5 Tullymurry Peg 56p 100% > 1 Essex Jewel 0p 0% > 2 Drimeen Blue 0p 0% | 6 Cape Quest 5/2 > 4 Marinas Ivory 5/2 > 1 Essex Jewel 9/2 | ❌ | ❌ |
| 12:21 Valley R9 | A6 460m | 4 Roanna Jack 128p 37% > 2 Sunnybank Fox 120p 31% > 3 Pure Panfila 83p 15% | 2 Sunnybank Fox 2/1 > 5 Hawkfield Beebee 15/8 > 1 Pandy Daffy 25/1 | ❌ | ✅ |
| 12:26 Yarmouth R6 | A8 462m | 4 Murrow Tambora 113p 31% > 6 Lemon Missy 79p 16% > 2 Trip No Bother 78p 15% | 5 Micks Peace 2/1 > 4 Murrow Tambora 11/4 > 3 Harlequin Rose 5/1 | ❌ | ❌ |
| 12:29 Doncaster R8 | D1 275m | 1 Annual Mason 116p 29% > 2 Oi Oi John 111p 27% > 6 Good Fleet 99p 21% | 1 Annual Mason 9/4 > 4 Shots Fired 8/1 > 6 Good Fleet 6/4 | ✅ | ✅ |
| 12:34 Sunderland R6 | A5 450m | 1 Kildonogue Derek 42p 100% > 2 Balmoral Ella 0p 0% > 3 Ambers Hope 0p 0% | 5 Fredas Kahlo 15/8 > 1 Kildonogue Derek 10/3 > 3 Ambers Hope 17/2 | ❌ | ❌ |
| 12:38 Valley RValley Maiden Sprint | OR 260m | 1 Crokers Lisa 0p 0% > 2 Country Skipper 0p 0% > 4 Faradays Larry 0p 0% | 1 Crokers Lisa 5/2 > 5 Killimor Canya 11/2 > 6 Mucky Danno 10/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A8 462m | 1 Alberts Pat 108p 26% > 3 Oh Vienna 98p 21% > 2 Swift Airy 87p 17% | 5 Mac Darraghs Lad 2/1 > 4 Cheery Girl 13/2 > 3 Oh Vienna 11/8 | ❌ | ❌ |
| 12:46 Doncaster R9 | B3 450m | 1 Good Berry 110p 28% > 2 Donishall Vicki 106p 25% > 4 Redbrick Gerrard 92p 19% | 1 Good Berry 9/4 > 3 Ballinabola Moly 20/1 > 2 Donishall Vicki 6/5 | ✅ | ✅ |
| 12:51 Sunderland R7 | A6 450m | 1 Maes Star 0p 0% > 2 Zesty Lime 0p 0% > 3 You Dont Know 0p 0% | 6 Colrose Lady 5/1 > 4 Vegas Good Night 5/4 > 3 You Dont Know 9/1 | ❌ | ❌ |
| 12:54 Valley R11 | D5 260m | 6 Not To Worrie 117p 33% > 3 Roseberry Beanri 108p 27% > 2 Evening Blues 84p 17% | 2 Evening Blues 8/11 > 3 Roseberry Beanri 4/1 > 4 Playdate Jasper 16/1 | ❌ | ✅ |
| 12:59 Yarmouth R8 | A5 462m | 4 Good Pearl 112p 28% > 2 Derrygrath Laura 108p 26% > 6 Value Added 97p 21% | 3 Sailorshomexocet 9/4 > 2 Derrygrath Laura 7/1 > 6 Value Added 11/4 | ❌ | ❌ |
| 13:03 Doncaster R10 | B2 450m | 4 Real Gone Kid 113p 29% > 3 Run In Water 99p 22% > 2 Kanturk Bella 90p 18% | 2 Kanturk Bella 10/3 > 1 Ruffian Floss 7/4 > 6 Redbrick Nuke 11/2 | ❌ | ✅ |
| 13:08 Sunderland R8 | A3 450m | 5 Shanmoyle Mary 152p 90% > 4 Westforth Calvin 42p 10% > 1 Skeard Betty 0p 0% | 6 Westforth Avayla 7/2 > 3 Sophias Hope 7/2 > 5 Shanmoyle Mary 5/2 | ❌ | ❌ |
| 13:12 Valley R12 | D5 260m | 1 Report The Story 106p 27% > 4 Droopys Glaze 100p 24% > 2 Home Colleen 94p 21% | 1 Report The Story 5/2 > 4 Droopys Glaze 5/1 > 2 Home Colleen 15/8 | ✅ | ✅ |
| 13:17 Yarmouth R9 | A3 462m | 4 Murrow Nakatomi 122p 31% > 5 Bookseller 95p 18% > 6 Queen Gracie 93p 17% | 1 Slaneyside News 7/2 > 6 Queen Gracie 11/4 > 5 Bookseller 9/2 | ❌ | ❌ |
| 13:26 Sunderland R9 | D3 261m | 3 Blackwonderboss 151p 89% > 6 Sleepy Bale 46p 11% > 2 Lukes Stellar 0p 0% | 2 Lukes Stellar 4/7 > 5 Hollyhill Dave 9/2 > 3 Blackwonderboss 9/1 | ❌ | ✅ |
| 13:33 Yarmouth R10 | A6 462m | 4 Crypto Wallet 114p 37% > 3 Bingo Jean 101p 29% > 1 Zoo Da Man 91p 24% | 2 Ballyregan Donna 6/1 > 6 Pharos 3/1 > 4 Crypto Wallet 5/4 | ❌ | ❌ |
| 13:42 Sunderland R10 | A5 450m | 1 Gunner Blake 48p 100% > 2 Fardoe Majestic 0p 0% > 3 Dellser King 0p 0% | 6 Kilara Viva 10/11 > 2 Fardoe Majestic 10/3 > 3 Dellser King 5/1 | ❌ | ❌ |
| 13:51 Yarmouth R11 | A4 462m | 4 Thymelea Swift 112p 30% > 1 Gambets Reggie 103p 25% > 2 Somersham Faith 80p 16% | 1 Gambets Reggie 9/2 > 6 Murrow Magic 11/8 > 5 Highview Laura 9/1 | ❌ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 1 Moulton Debbie 0p 0% > 2 Kilara Accord 0p 0% > 3 Marlfield Rapido 0p 0% | 2 Kilara Accord 8/11 > 1 Moulton Debbie 11/2 > 3 Marlfield Rapido 6/1 | ❌ | ✅ |
| 14:07 Yarmouth R12 | A2 462m | 4 Brendas Bluebell 114p 26% > 6 Fleetwood Breeze 95p 18% > 5 Head And Tales 91p 17% | 4 Brendas Bluebell 13/8 > 2 Somersham Lexie 11/1 > 1 Farneys Mabel 16/1 | ✅ | ✅ |
| 14:14 Sunderland R12 | A2 450m | 1 Emers Noddy 0p 0% > 2 Bethlehems Star 0p 0% > 3 Leos Loki 0p 0% | 4 Havana Loved Up 4/5 > 3 Leos Loki 4/1 > 5 Moyvane Alice 17/2 | ❌ | ❌ |
| 14:23 Hove R1 | A1 500m | 3 Unlock The Ace 119p 28% > 6 Bu Han Tag 107p 22% > 4 Droopys Runaway 95p 17% | 4 Droopys Runaway 10/1 > 6 Bu Han Tag 6/1 > 5 Droopys Invasion 5/1 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 1 Larkintheevening 0p 0% > 2 Ballinulty Brick 0p 0% > 3 Chancer Jim 0p 0% | 3 Chancer Jim 100/30 > 6 Fridays Fort 9/2 > 1 Larkintheevening 5/2 | ❌ | ✅ |
| 14:29 Sheffield ROwlerton Stadium Winner Of One | IV 500m | 1 The Other Myra 0p 0% > 2 Musical Prince 0p 0% > 3 Aero Tempo 0p 0% | 5 Aayamza Hawk 15/8 > 2 Musical Prince 9/2 > 1 The Other Myra 6/4 | ❌ | ❌ |
| 14:36 Towcester R1 | A3 500m | 1 Faypoint Harlow 152p 60% > 2 Ballymac Minella 92p 18% > 3 Signet Morgan 74p 13% | 1 Faypoint Harlow 15/8 > 2 Ballymac Minella 13/8 > 3 Signet Morgan 4/1 | ✅ | ✅ |
| 14:41 Hove R2 | A10 500m | 5 Lets Go Gavin 104p 31% > 6 Sly Ash 95p 26% > 3 Punk Rock Puff 68p 15% | 4 Yougo First 15/8 > 6 Sly Ash 10/3 > 3 Punk Rock Puff 5/1 | ❌ | ❌ |
| 14:44 Lifford R2 | A7 480m | 1 Is Mise Connie 21p 52% > 6 Shes A Showgirl 17p 48% > 3 Garren Echo 0p 0% | 1 Is Mise Connie 6/4 > 3 Garren Echo 5/2 > 6 Shes A Showgirl 9/4 | ✅ | ✅ |
| 14:48 Sheffield RBGBF Britsh Bred Derby Semi Final 1 | OR1 500m | 1 Romeo Arran 0p 0% > 2 Singalong Cherry 0p 0% > 3 Sandwood Mia 0p 0% | 6 Romeo Dutch 4/1 > 4 Eagles Respect 5/1 > 5 Romeo Tomcat 11/10 | ❌ | ❌ |
| 14:54 Towcester R2 | B1 460m | 1 Ballymac Cedrick 118p 30% > 2 Arthur Portion 106p 24% > 4 Parkview Jack 103p 22% | 1 Ballymac Cedrick 11/10 > 3 Brentfordpenguin 6/1 > 2 Arthur Portion 3/1 | ✅ | ✅ |
| 15:01 Hove R3 | A6 500m | 3 Southafrikka 130p 42% > 5 Courty Ash 99p 23% > 2 Speedy Sadie 73p 14% | 4 Hypnodisc 15/8 > 2 Speedy Sadie 11/4 > 5 Courty Ash 15/2 | ❌ | ❌ |
| 15:03 Lifford R3 | A6 480m | 1 Rains Bridie 0p 0% > 2 Abbeyside Bono 0p 0% > 3 Threebagsofmeat 0p 0% | 2 Abbeyside Bono 9/2 > 4 Woodbrook Monty 100/30 > 1 Rains Bridie 9/4 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:57 Valley: previsto 6 Darbyshill Bono (118p, perfil Irregular) · venceu 4 Mynydd Frank · "always led, wide"
- 11:01 Yarmouth: previsto 4 Bright Layla (116p, perfil Irregular) · venceu 6 Digby Girl · "middle to wide, led run-up, ran on"
- 11:04 Doncaster: previsto 4 Rebel Vienna (110p, perfil Irregular) · venceu 1 Duggies Flyboy · "rails, quick away, always led"
- 11:13 Valley: previsto 4 Sadele (106p, perfil Limpo) · venceu 3 Burkos Delaney · "middle, led run-in"
- 11:27 Sunderland: previsto 2 Cagey Nancy (104p, perfil Limpo) · venceu 3 Balmoral Lacy · "slow away, bumped first, led near line"
- 11:43 Sunderland: previsto 4 Kildonogue Bucks (104p, perfil Irregular) · venceu 1 Bawn Dawn · "rails, always led"
- 11:45 Valley: previsto 3 Hawkfield Jasmin (133p, perfil Limpo) · venceu 4 Coillbhui Catchy · "middle to wide, always led"
- 11:52 Yarmouth: previsto 6 Sansonnet (110p, perfil Limpo) · venceu 3 Cansherun · "middle to wide, led run-up to half, came again run-in"
- 11:54 Doncaster: previsto 4 Killduff Sasha (118p, perfil Trombador) · venceu 6 Walks The Talk · "wide, early pace, led from run up"
- 12:04 Valley: previsto 5 Cill Dubh Cohal (126p, perfil Limpo) · venceu 6 Taxi Joe · "wide, led near line"
- 12:18 Sunderland: previsto 5 Tullymurry Peg (56p, perfil Irregular) · venceu 6 Cape Quest · "quick away, wide, always led"
- 12:21 Valley: previsto 4 Roanna Jack (128p, perfil Limpo) · venceu 2 Sunnybank Fox · "rails, always led"
- 12:42 Yarmouth: previsto 1 Alberts Pat (108p, perfil Irregular) · venceu 5 Mac Darraghs Lad · "swerved start, middle to wide, led quarter"
- 12:51 Sunderland: previsto 1 Maes Star (0p, perfil Sem dados) · venceu 6 Colrose Lady · "wide, led second"
- 12:54 Valley: previsto 6 Not To Worrie (117p, perfil Limpo) · venceu 2 Evening Blues · "rails, soon led"
- 12:59 Yarmouth: previsto 4 Good Pearl (112p, perfil Limpo) · venceu 3 Sailorshomexocet · "middle, led run-up"
- 13:03 Doncaster: previsto 4 Real Gone Kid (113p, perfil Limpo) · venceu 2 Kanturk Bella · "rails to middle, led from second, finished well"
- 13:17 Yarmouth: previsto 4 Murrow Nakatomi (122p, perfil Irregular) · venceu 1 Slaneyside News · "rails to middle, led run up"
- 13:42 Sunderland: previsto 1 Gunner Blake (48p, perfil Irregular) · venceu 6 Kilara Viva · "wide, led first"
- 13:51 Yarmouth: previsto 4 Thymelea Swift (112p, perfil Limpo) · venceu 1 Gambets Reggie · "rails to middle, led first"
- 14:14 Sunderland: previsto 1 Emers Noddy (0p, perfil Sem dados) · venceu 4 Havana Loved Up · "quick away, always led"
- 14:23 Hove: previsto 3 Unlock The Ace (119p, perfil Irregular) · venceu 4 Droopys Runaway · "crowded wide first, ran on"
- 14:41 Hove: previsto 5 Lets Go Gavin (104p, perfil Irregular) · venceu 4 Yougo First · "crowded run-up, disputed lead first to three-quarters, led fourth"
- 14:48 Sheffield: previsto 1 Romeo Arran (0p, perfil Sem dados) · venceu 6 Romeo Dutch · "led run-up"
- 15:01 Hove: previsto 3 Southafrikka (130p, perfil Trombador) · venceu 4 Hypnodisc · "early pace, middle, always led"
