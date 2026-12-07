# Relatório do dia 2026-12-06 — modelo unico-11
Corridas analisadas: 71 · com resultado: 71 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **14/71 (20%)**
- Vencedor real estava no nosso top 3: **39/71 (55%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.87 de 3**
- Chance média que demos ao vencedor real: 18.6% (ao acaso seria ~17%) · log-loss 1.857 · Brier 0.912 (por corrida)
- Posição prevista do vencedor real: 1º: 14 · 2º: 9 · 3º: 16 · 4º: 12 · 5º: 14 · 6º: 6

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 19 | 8.5% | 3 | 16% |
| 10–15% | 97 | 12.7% | 15 | 15% |
| 15–20% | 129 | 17.6% | 23 | 18% |
| 20–30% | 122 | 23.7% | 24 | 20% |
| 30–100% | 15 | 36.8% | 4 | 27% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| mtime | 6.16 | 5.86 | +0.30 | 6.05 | 5.63 |
| cat | 6.08 | 5.86 | +0.22 | 6.12 | 5.56 |
| tadj | 8.00 | 7.82 | +0.18 | 8.16 | 7.40 |
| time | 1.99 | 1.91 | +0.08 | 1.97 | 1.84 |
| rec | 6.85 | 6.84 | +0.01 | 7.15 | 6.47 |
| largada | 6.68 | 6.69 | -0.01 | 6.46 | 6.95 |
| cons_split | 1.89 | 1.91 | -0.02 | 1.93 | 1.89 |
| cons_time | 1.88 | 1.91 | -0.03 | 1.90 | 1.93 |
| transito | -0.20 | -0.15 | -0.05 | -0.19 | -0.09 |
| msplit | 5.62 | 5.68 | -0.06 | 5.77 | 5.59 |
| split | 3.72 | 3.79 | -0.07 | 3.85 | 3.72 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 43 | 5 (12%) | 24 (56%) |
| Irregular | 16 | 6 (38%) | 12 (75%) |
| Trombador | 12 | 3 (25%) | 8 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 5 | 3 | 1 | 62% |
| Padrão | 36 | 21 | 12 | 63% |
| Pontos + Tempo concordam | 33 | 19 | 12 | 63% |
| Todos | 41 | 24 | 13 | 63% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 1 | 1 |
| 8 | 1 | 1 | 0 |
| 7 | 3 | 1 | 0 |
| 6 | 34 | 21 | 12 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:11 Valley | ⭐ Forte | 6 Affleck Airborne | 2 Knockroe Ace | 90% | 9 | 3º | fora top3 | ✅ acertou |
| 10:11 Valley | ⭐ Forte | 1 Spice Bag | 2 Knockroe Ace | 88% | 9 | fora top3 | fora top3 | — |
| 10:11 Valley | Padrão | 3 Slid John | 2 Knockroe Ace | 82% | 8 | 2º | fora top3 | ✅ acertou |
| 10:32 Doncaster | ⭐ Forte | 1 Cockneys Gals | 3 Ferryforth Axel | 82% | 6 | 1º | fora top3 | ✅ acertou |
| 10:32 Doncaster | Padrão | 1 Cockneys Gals | 2 Have You Heard | 72% | 7 | 1º | 3º | ✅ acertou |
| 10:41 Valley | ⭐ Forte | 3 Trionas Tangle | 2 Burgess Julie | 92% | 9 | 2º | fora top3 | ✅ acertou |
| 10:41 Valley | Padrão | 3 Trionas Tangle | 5 Gavins Cake | 73% | 6 | 2º | fora top3 | ✅ acertou |
| 10:48 Doncaster | ⭐ Forte | 5 Redbrick Beckham | 4 Rebel Vienna | 77% | 7 | 1º | 2º | ✅ acertou |
| 10:48 Doncaster | Padrão | 5 Redbrick Beckham | 1 Duggies Flyboy | 74% | 6 | 1º | 3º | ✅ acertou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 1 Grovenor Anna | 93% | 9 | fora top3 | 2º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 3 Baggios Raha | 92% | 8 | fora top3 | 3º | ❌ errou |
| 10:57 Valley | ⭐ Forte | 5 Droopys Fearless | 2 Baggios Wildcat | 82% | 7 | fora top3 | 1º | ❌ errou |
| 10:57 Valley | Padrão | 2 Baggios Wildcat | 3 Baggios Raha | 73% | 6 | 1º | 3º | ✅ acertou |
| 11:01 Yarmouth | ⭐ Forte | 5 Brendas Bluebell | 6 Kilara Rodrigo | 91% | 9 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 5 Brendas Bluebell | 3 Somersham Lexie | 84% | 7 | 3º | fora top3 | ✅ acertou |
| 11:01 Yarmouth | Padrão | 2 Chelms Charmer | 3 Somersham Lexie | 79% | 6 | 1º | fora top3 | ✅ acertou |
| 11:09 Sunderland | Padrão | 1 Zesty Blueberry | 2 Rockstar Ronnie | 68% | 6 | 1º | fora top3 | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Miss Mini Lulu | 4 Hollyhill Blake | 60% | 6 | 3º | 2º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 6 Somersham Sox | 67% | 6 | fora top3 | 3º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 1 Murrow Khatani | 66% | 6 | fora top3 | 2º | ❌ errou |
| 11:34 Yarmouth | Padrão | 3 Swift Airy | 4 Rosie Be Quick | 63% | 6 | fora top3 | fora top3 | — |
| 11:34 Yarmouth | Padrão | 5 Digby Girl | 1 Murrow Khatani | 63% | 6 | 1º | 2º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 5 Digby Girl | 4 Rosie Be Quick | 61% | 6 | 1º | fora top3 | ✅ acertou |
| 11:45 Valley | Padrão | 4 First Sight | 5 Mynydd Frank | 72% | 6 | fora top3 | fora top3 | — |
| 11:45 Valley | Padrão | 6 Tri Bella | 1 Baggios Bliss | 64% | 6 | fora top3 | 2º | ❌ errou |
| 11:52 Yarmouth | Padrão | 4 Tigermilk | 2 Sidestrand Trixi | 66% | 6 | fora top3 | fora top3 | — |
| 11:52 Yarmouth | Padrão | 4 Tigermilk | 3 Thymelea Swift | 59% | 6 | fora top3 | 3º | ❌ errou |
| 12:04 Valley | Padrão | 5 Crokers Cian | 2 Odds And Nods | 61% | 6 | fora top3 | 1º | ❌ errou |
| 12:09 Yarmouth | Padrão | 5 Headford Rose | 3 Derrygrath Laura | 59% | 6 | 3º | fora top3 | ✅ acertou |
| 12:09 Yarmouth | Padrão | 4 Slight Delay | 3 Derrygrath Laura | 58% | 6 | 2º | fora top3 | ✅ acertou |
| 12:12 Doncaster | Padrão | 5 Gotacrushonyou | 6 Foxwood Carter | 71% | 6 | 2º | fora top3 | ✅ acertou |
| 12:29 Doncaster | Padrão | 2 Tommys Flavour | 1 Ruffian Floss | 64% | 6 | fora top3 | 2º | ❌ errou |
| 12:29 Doncaster | Padrão | 2 Tommys Flavour | 3 Farney Sums | 59% | 6 | fora top3 | 3º | ❌ errou |
| 13:08 Sunderland | Padrão | 3 Bawn Whisper | 2 Seefin Bobby | 65% | 6 | fora top3 | 3º | ❌ errou |
| 13:08 Sunderland | Padrão | 4 Farnahoe Pearl | 2 Seefin Bobby | 64% | 6 | 1º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 1 Balmoral Lucy | 2 Seefin Bobby | 63% | 6 | 2º | 3º | ✅ acertou |
| 13:33 Yarmouth | Padrão | 6 Silver Thread | 5 Danielles Lass | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 13:33 Yarmouth | Padrão | 2 Danielles Pride | 5 Danielles Lass | 66% | 6 | 2º | fora top3 | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Murrow Tambora | 2 Trip No Bother | 79% | 6 | 3º | fora top3 | ✅ acertou |
| 14:07 Yarmouth | Padrão | 4 Murrow Tambora | 3 Oh Vienna | 66% | 6 | 3º | 2º | ❌ errou |
| 14:36 Towcester | Padrão | 3 Dunbolg Formula | 2 Droopys Erlybird | 65% | 6 | 3º | 1º | ❌ errou |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 3 Phoenix Twinkle | 70% | 6 | fora top3 | fora top3 | — |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 1 Romeo Shadow | 69% | 6 | fora top3 | 3º | ❌ errou |
| 14:54 Towcester | Padrão | 6 No Jockey Needed | 5 Chaise Lorraine | 68% | 6 | fora top3 | fora top3 | — |
| 15:01 Hove | Padrão | 5 Lupi Lopez | 6 Mr Dreamaker | 66% | 6 | fora top3 | 2º | ❌ errou |
| 15:03 Lifford | Padrão | 4 Leannes Time | 6 Walk My Way | 64% | 6 | 3º | fora top3 | ✅ acertou |
| 15:07 Sheffield | Padrão | 3 Betgoodwin Tutts | 6 Droopys Cardi | 73% | 6 | 1º | 2º | ✅ acertou |
| 15:32 Towcester | Padrão | 3 Maree Shola | 1 Velvet Isabelle | 67% | 6 | fora top3 | 3º | ❌ errou |
| 15:41 Lifford | Padrão | 5 False Rumour | 1 Cullmac Treasa | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 15:44 Sheffield | Padrão | 3 Trewmunt Slippy | 6 Hawk So Black | 73% | 6 | 2º | 3º | ✅ acertou |
| 15:44 Sheffield | Padrão | 5 Gallant Taylor | 6 Hawk So Black | 64% | 6 | fora top3 | 3º | ❌ errou |
| 15:51 Towcester | Padrão | 4 Toomevara Sheera | 3 Fabulous Camilla | 73% | 6 | 1º | 3º | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 1 Nicky Swithin | 75% | 6 | 1º | fora top3 | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 5 Ballymac Kandoo | 73% | 6 | 1º | 2º | ✅ acertou |
| 16:03 Sheffield | Padrão | 3 Fortanach John | 1 Nicky Swithin | 69% | 6 | fora top3 | fora top3 | — |
| 16:03 Sheffield | Padrão | 6 Holding Blaze | 1 Nicky Swithin | 67% | 6 | fora top3 | fora top3 | — |
| 16:03 Sheffield | Padrão | 3 Fortanach John | 5 Ballymac Kandoo | 67% | 6 | fora top3 | 2º | ❌ errou |
| 16:03 Sheffield | Padrão | 6 Holding Blaze | 5 Ballymac Kandoo | 64% | 6 | fora top3 | 2º | ❌ errou |
| 16:03 Sheffield | Padrão | 4 Grouchos Cossie | 1 Nicky Swithin | 60% | 6 | 3º | fora top3 | ✅ acertou |
| 16:03 Sheffield | Padrão | 2 Moss King | 6 Holding Blaze | 60% | 6 | 1º | fora top3 | ✅ acertou |
| 16:18 Lifford | Padrão | 6 Finnside Diamond | 5 Roanna Rex | 65% | 6 | fora top3 | fora top3 | — |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 4 Keefill Walker | 74% | 6 | 3º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 3 Anglesey Milo | 4 Keefill Walker | 66% | 6 | fora top3 | fora top3 | — |
| 16:22 Sheffield | Padrão | 1 Romeo Sicario | 4 Keefill Walker | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 6 Untold Dinero | 64% | 6 | 3º | fora top3 | ✅ acertou |
| 16:22 Sheffield | Padrão | 5 Made To Measure | 3 Anglesey Milo | 59% | 6 | 3º | fora top3 | ✅ acertou |
| 16:28 Towcester | Padrão | 4 Glencoe Queen | 1 Ballycowen Lil | 64% | 6 | fora top3 | 2º | ❌ errou |
| 16:37 Lifford | Padrão | 1 Do It Sal | 4 Hi Sonny | 70% | 6 | 2º | fora top3 | ✅ acertou |
| 16:37 Lifford | Padrão | 2 Kiskeam Alice | 4 Hi Sonny | 70% | 6 | 3º | fora top3 | ✅ acertou |
| 16:37 Lifford | Padrão | 3 Monroe Max | 4 Hi Sonny | 66% | 6 | fora top3 | fora top3 | — |
| 16:41 Sheffield | Padrão | 3 Romeo Arran | 1 Romeo Astron | 69% | 6 | 3º | fora top3 | ✅ acertou |
| 16:41 Sheffield | Padrão | 5 Signet Nayla | 1 Romeo Astron | 65% | 6 | 2º | fora top3 | ✅ acertou |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 2 King Nilsson | 73% | 6 | fora top3 | 1º | ❌ errou |
| 16:59 Sheffield | Padrão | 6 Romeo Tomcat | 2 King Nilsson | 67% | 6 | 2º | 1º | ❌ errou |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 5 Bonville Cody | 65% | 6 | fora top3 | fora top3 | — |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 1 Coppice Dakota | 63% | 6 | fora top3 | fora top3 | — |
| 16:59 Sheffield | Padrão | 3 Jazzy Design | 4 Romeo Liberty | 60% | 6 | fora top3 | 3º | ❌ errou |
| 16:59 Sheffield | Padrão | 6 Romeo Tomcat | 5 Bonville Cody | 59% | 6 | 2º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 37/71

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 7 | 4 (57%) | 5 (71%) |
| Hove | 8 | 2 (25%) | 4 (50%) |
| Kinsley | 1 | 0 (0%) | 1 (100%) |
| Lifford | 8 | 1 (12%) | 4 (50%) |
| Limerick | 2 | 0 (0%) | 1 (50%) |
| Sheffield | 9 | 2 (22%) | 4 (44%) |
| Sunderland | 9 | 1 (11%) | 4 (44%) |
| Towcester | 7 | 3 (43%) | 5 (71%) |
| Valley | 10 | 0 (0%) | 5 (50%) |
| Yarmouth | 10 | 1 (10%) | 6 (60%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 2 | 0 (0%) | 0 (0%) |
| 261 | 1 | 0 (0%) | 1 (100%) |
| 275 | 3 | 0 (0%) | 1 (33%) |
| 280 | 2 | 0 (0%) | 0 (0%) |
| 285 | 1 | 0 (0%) | 1 (100%) |
| 450 | 11 | 4 (36%) | 6 (55%) |
| 460 | 8 | 2 (25%) | 6 (75%) |
| 462 | 11 | 1 (9%) | 7 (64%) |
| 480 | 11 | 1 (9%) | 6 (55%) |
| 483 | 1 | 1 (100%) | 1 (100%) |
| 500 | 16 | 4 (25%) | 8 (50%) |
| 645 | 2 | 0 (0%) | 1 (50%) |
| 660 | 1 | 1 (100%) | 1 (100%) |
| 712 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 128 (0%)
  - médio: 0 de 68 (0%)
  - alto: 0 de 11 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:11 Valley R1 | A6 460m | 6 Affleck Airborne 57p 24% > 1 Spice Bag 56p 20% > 4 Arrigle Buster 53p 20% | 4 Arrigle Buster 5/2 > 3 Slid John 6/1 > 6 Affleck Airborne 11/4 | ❌ | ✅ |
| 10:32 Doncaster R1 | B2 450m | 1 Cockneys Gals 60p 35% > 4 Real Gone Kid 51p 18% > 2 Have You Heard 49p 16% | 1 Cockneys Gals 6/4 > 4 Real Gone Kid 10/3 > 2 Have You Heard 11/4 | ✅ | ✅ |
| 10:41 Valley R3 | A5 460m | 3 Trionas Tangle 60p 29% > 6 Hawkfield Jazz 58p 28% > 4 Gizmo Cashout 51p 21% | 4 Gizmo Cashout 8/15 > 3 Trionas Tangle 5/2 > 6 Hawkfield Jazz 3/1 | ❌ | ✅ |
| 10:48 Doncaster R2 | B2 450m | 5 Redbrick Beckham 61p 34% > 1 Duggies Flyboy 49p 20% > 4 Rebel Vienna 47p 17% | 5 Redbrick Beckham 11/8 > 4 Rebel Vienna 15/8 > 1 Duggies Flyboy 7/1 | ✅ | ✅ |
| 10:57 Valley RValley Stayers Open | OR 645m | 5 Droopys Fearless 69p 51% > 2 Baggios Wildcat 51p 16% > 6 Ashway Joe 45p 13% | 2 Baggios Wildcat 5/6 > 1 Grovenor Anna 7/1 > 3 Baggios Raha 25/1 | ❌ | ✅ |
| 11:01 Yarmouth R1 | A2 462m | 5 Brendas Bluebell 60p 31% > 4 Backing It Up 60p 28% > 2 Chelms Charmer 56p 23% | 2 Chelms Charmer 6/4 > 4 Backing It Up 11/8 > 5 Brendas Bluebell 9/4 | ❌ | ✅ |
| 11:09 Sunderland R1 | A9 450m | 6 Lazy Loo 59p 21% > 1 Zesty Blueberry 58p 21% > 4 Barnfield Muffin 56p 21% | 1 Zesty Blueberry 5/2 > 5 Creevagh Boom 5/2 > 6 Lazy Loo 5/2 | ❌ | ✅ |
| 11:13 Valley RValley Standard Maiden | OR 460m | 3 Heres Tommy 55p 20% > 4 Beaming Kim 48p 19% > 1 Rory Bellows 47p 18% | 1 Rory Bellows 4/1 > 3 Heres Tommy 11/10 > 4 Beaming Kim 7/1 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A7 462m | 6 Sansonnet 61p 28% > 1 Murrow Toaster 54p 23% > 5 Isla Bonita 53p 21% | 2 Cherry Pie 10/11 > 6 Sansonnet 10/3 > 4 Perpendicular 7/1 | ❌ | ❌ |
| 11:21 Doncaster R4 | D3 275m | 3 Cockneys Zeus 60p 28% > 5 Miss Mini Lulu 54p 21% > 1 Grouchos Gail 48p 17% | 6 Killieford Zoe 6/1 > 4 Hollyhill Blake 11/10 > 5 Miss Mini Lulu 9/2 | ❌ | ❌ |
| 11:27 Sunderland R2 | A6 450m | 5 Watermill Aurora 63p 30% > 1 Regent Curious 53p 22% > 3 Charlies Maddie 49p 18% | 6 Kilara Viva 13/8 > 2 Fireball Simon 9/2 > 4 Vegas Good Night 2/1 | ❌ | ❌ |
| 11:29 Valley RValley Maidens Stayers | OR 645m | 3 Ashway Dolly 59p 65% > 5 Constitution 40p 35% > 2 Hawkfield Elvis 0p 0% | 4 Badminton Mahler 7/4 > 3 Ashway Dolly 7/4 > 2 Hawkfield Elvis 12/1 | ❌ | ❌ |
| 11:34 Yarmouth R3 | A7 462m | 3 Swift Airy 62p 27% > 5 Digby Girl 58p 24% > 4 Rosie Be Quick 45p 18% | 5 Digby Girl 4/6 > 1 Murrow Khatani 6/4 > 6 Somersham Sox 18/1 | ❌ | ✅ |
| 11:38 Doncaster R5 | D2 275m | 2 Donishall Emily 60p 28% > 4 Send For You 55p 23% > 3 Hawthorn Speed 54p 21% | 3 Hawthorn Speed 3/1 > 2 Donishall Emily 4/1 > 1 Duggies Dance 7/1 | ❌ | ✅ |
| 11:43 Sunderland R3 | A2 450m | 1 Strike It Ali 62p 29% > 2 Leos Loki 56p 23% > 4 Abbys Hope 44p 17% | 3 Antigua Iceman 11/2 > 2 Leos Loki 10/3 > 1 Strike It Ali 4/7 | ❌ | ❌ |
| 11:45 Valley RValley Sprint Open B | OR 260m | 4 First Sight 72p 32% > 6 Tri Bella 58p 20% > 5 Mynydd Frank 44p 15% | 2 Cathals Rock 25/1 > 1 Baggios Bliss 10/3 > 3 Burkos Buster 7/1 | ❌ | ❌ |
| 11:52 Yarmouth R4 | A4 462m | 4 Tigermilk 60p 21% > 6 Ballycowen Alfie 57p 20% > 5 Scam Dem Mick 55p 19% | 6 Ballycowen Alfie 9/2 > 5 Scam Dem Mick Evs > 3 Thymelea Swift 9/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | D3 275m | 3 Grouchos Holly 60p 27% > 6 Easy Who 52p 22% > 5 Skirk Mia 51p 21% | 1 Manx Saskia 11/4 > 5 Skirk Mia 7/1 > 2 Get Away Sadie 8/1 | ❌ | ❌ |
| 12:01 Sunderland R4 | HP 450m | 3 Lillys Red Hope 54p 36% > 4 Polerone Kop 50p 34% > 6 Droopys Marie 46p 30% | 2 As Mo Bhealach 5/2 > 1 Dirty Cash 4/6 > 3 Lillys Red Hope 9/2 | ❌ | ❌ |
| 12:04 Valley R8 | A5 460m | 5 Crokers Cian 62p 23% > 6 Honeygar Prince 54p 18% > 1 Ashway Granite 52p 17% | 2 Odds And Nods 8/1 > 3 Ashway Danny 4/7 > 1 Ashway Granite 8/1 | ❌ | ❌ |
| 12:09 Yarmouth R5 | A4 462m | 5 Headford Rose 53p 22% > 4 Slight Delay 53p 22% > 2 My Kneecap 52p 21% | 1 Naphill 11/2 > 4 Slight Delay 2/5 > 5 Headford Rose 5/1 | ❌ | ❌ |
| 12:12 Doncaster R7 | A1 483m | 4 Killduff Sasha 60p 25% > 5 Gotacrushonyou 57p 24% > 1 Fast And Fierce 56p 23% | 4 Killduff Sasha 6/4 > 5 Gotacrushonyou 6/5 > 1 Fast And Fierce 11/2 | ✅ | ✅ |
| 12:18 Sunderland R5 | A6 450m | 5 Croaghill Mandy 58p 22% > 3 Frankies Wildcat 54p 19% > 4 Easy Act 53p 18% | 2 Kildonogue Derek 3/1 > 4 Easy Act 10/1 > 6 Homework Diary 9/2 | ❌ | ❌ |
| 12:21 Valley RValley Sprint Open A | OR 260m | 6 Hawkfield Dash 59p 26% > 1 Random Vicky 53p 21% > 2 Crokers Sun 49p 21% | 5 Swift Kimberely 11/10 > 1 Random Vicky 11/4 > 6 Hawkfield Dash 5/4 | ❌ | ❌ |
| 12:26 Yarmouth R6 | A5 462m | 3 Good Pearl 60p 23% > 6 Ardera Abigail 55p 19% > 5 Crypto Wallet 53p 17% | 4 Fastnet Ranger 15/8 > 5 Crypto Wallet 8/1 > 3 Good Pearl 2/1 | ❌ | ❌ |
| 12:29 Doncaster R8 | B2 450m | 6 Redbrick Daisy 68p 35% > 2 Tommys Flavour 53p 21% > 4 Daleroad Dasher 48p 17% | 6 Redbrick Daisy 11/8 > 1 Ruffian Floss 7/1 > 3 Farney Sums 7/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A2 462m | 3 Roro Coco 60p 28% > 5 Easy Liberty 50p 19% > 4 Romantic Storm 49p 19% | 4 Romantic Storm 3/1 > 5 Easy Liberty 4/1 > 3 Roro Coco 8/11 | ❌ | ✅ |
| 12:54 Valley RValley Monkey Standard Heat 2 | OR 460m | 2 Droopys Edit 62p 28% > 6 Roanna Justin 51p 20% > 4 Fastlane George 48p 20% | 6 Roanna Justin 10/3 > 4 Fastlane George 5/2 > 2 Droopys Edit 13/8 | ❌ | ✅ |
| 13:08 Sunderland R8 | A5 450m | 5 Fagans Diva 54p 18% > 3 Bawn Whisper 53p 18% > 4 Farnahoe Pearl 52p 17% | 4 Farnahoe Pearl 11/2 > 1 Balmoral Lucy 9/1 > 2 Seefin Bobby 9/2 | ❌ | ✅ |
| 13:29 Valley RValley Standard Open | OR 460m | 1 Ashway Diva 56p 30% > 2 Grovenor Sienna 50p 24% > 6 Good Streak 47p 24% | 5 Kingsholm Road 4/6 > 1 Ashway Diva 7/2 > 2 Grovenor Sienna 9/2 | ❌ | ❌ |
| 13:33 Yarmouth R10 | A9 462m | 6 Silver Thread 62p 26% > 3 Nanna Jean 57p 25% > 2 Danielles Pride 50p 19% | 1 Alberts Pat 5/4 > 2 Danielles Pride 7/4 > 6 Silver Thread 6/1 | ❌ | ❌ |
| 13:42 Sunderland R10 | D4 261m | 1 Manor Wife 61p 24% > 5 Canya Peggy 58p 20% > 6 Hollyhill Dave 56p 20% | 6 Hollyhill Dave 11/4 > 5 Canya Peggy 6/4 > 1 Manor Wife 3/1 | ❌ | ✅ |
| 13:51 Yarmouth R11 | A6 462m | 3 Rules Dont Apply 62p 29% > 6 Nova Boots 50p 21% > 1 Tetra Kenny 49p 18% | 3 Rules Dont Apply 15/8 > 2 Bingo Jean 11/4 > 1 Tetra Kenny 5/1 | ✅ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 3 Archers Lane 54p 23% > 2 Fagans Rachel 53p 22% > 4 Hollyhill Layla 49p 19% | 1 Lacken Fun 11/8 > 3 Archers Lane 2/1 > 4 Hollyhill Layla 13/2 | ❌ | ❌ |
| 14:07 Yarmouth R12 | A8 462m | 4 Murrow Tambora 73p 31% > 6 Lady Wright 54p 17% > 3 Oh Vienna 53p 16% | 6 Lady Wright 9/4 > 3 Oh Vienna 13/8 > 4 Murrow Tambora 11/4 | ❌ | ✅ |
| 14:14 Sunderland R12 | A7 450m | 5 Endova Chance 61p 23% > 4 Baby Centurion 56p 20% > 2 An Gaoithe Rua 55p 19% | 5 Endova Chance 11/10 > 2 An Gaoithe Rua 2/1 > 3 Ballyquin Ash 10/1 | ✅ | ✅ |
| 14:23 Hove R1 | A1 500m | 2 Letter Eileen 55p 25% > 6 Bu Han Tag 55p 22% > 3 Slick Scout 50p 19% | 3 Slick Scout 10/3 > 1 Sussex Cyclone 10/11 > 6 Bu Han Tag 4/1 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 3 Rathore Star 70p 30% > 4 Sniper Leo Messi 54p 18% > 2 Ballinulty Brick 49p 15% | 1 Chancer Jim 4/1 > 2 Ballinulty Brick 3/1 > 6 Fridays Fort 5/1 | ❌ | ❌ |
| 14:29 Sheffield ROwlerton 2026 Maiden 500 | IV 500m | 2 Trickys Matilda 65p 27% > 1 Shirehill Mona 57p 22% > 3 Mahomes Magic 48p 17% | 6 Aayamza Hawk 13/2 > 5 Fortanach Jim 15/2 > 1 Shirehill Mona 9/4 | ❌ | ❌ |
| 14:36 Towcester R1 | A1 500m | 5 Jazzy Soul 60p 27% > 6 Knockard Joe 58p 25% > 3 Dunbolg Formula 51p 19% | 2 Droopys Erlybird 2/1 > 1 Hackney Toast 13/2 > 3 Dunbolg Formula 7/4 | ❌ | ❌ |
| 14:41 Hove R2 | A10 500m | 6 Sharp Surprise 59p 22% > 5 Reefer Madness 59p 22% > 4 Yougo First 51p 17% | 6 Sharp Surprise 3/1 > 4 Yougo First 10/3 > 5 Reefer Madness 2/1 | ✅ | ✅ |
| 14:44 Lifford R2 | A7 480m | 4 Droopys Azalea 59p 23% > 6 Fridays Van Gaal 53p 19% > 5 Tippenyaki 52p 18% | 3 Nonie 6/1 > 5 Tippenyaki 7/2 > 6 Fridays Van Gaal 11/4 | ❌ | ❌ |
| 14:48 Sheffield ROwlerton Stadium 480 Competition Final | OR3 480m | 6 Terrys Belle 60p 28% > 4 Tiermana Rocky 58p 24% > 1 Grouchos Frank 53p 21% | 1 Grouchos Frank 1/4 > 4 Tiermana Rocky 15/2 > 2 Good Molly 15/2 | ❌ | ✅ |
| 14:54 Towcester RBetway Maiden | OR 500m | 6 No Jockey Needed 64p 26% > 4 Annual Bucko 59p 24% > 5 Chaise Lorraine 41p 13% | 4 Annual Bucko 1/5 > 2 Wee Mac Kate 28/1 > 1 Romeo Shadow 18/1 | ❌ | ✅ |
| 15:01 Hove R3 | A6 500m | 5 Lupi Lopez 60p 22% > 3 Sharp Monty 52p 18% > 1 Ballyhimikin Pat 51p 18% | 4 Alright Grace 8/1 > 6 Mr Dreamaker 7/2 > 1 Ballyhimikin Pat 4/1 | ❌ | ❌ |
| 15:03 Lifford R3 | A5 480m | 1 Porthall Hannah 62p 25% > 4 Leannes Time 56p 18% > 3 Seomra Biscuit 49p 17% | 5 Geezer Mccool 9/2 > 1 Porthall Hannah 5/1 > 4 Leannes Time 9/4 | ❌ | ❌ |
| 15:07 Sheffield ROwlerton Stadium Stayers | IV 660m | 3 Betgoodwin Tutts 63p 30% > 1 Co Down Beauty 55p 26% > 2 Ivanhoe Rose 44p 17% | 3 Betgoodwin Tutts 1/5 > 6 Droopys Cardi 18/1 > 4 Romeo Talisker 7/2 | ✅ | ✅ |
| 15:13 Towcester R3 | A2 500m | 5 Jacktavern Susie 58p 25% > 3 Unlikely Nando 55p 21% > 1 Roanna Sharp 48p 20% | 1 Roanna Sharp 9/4 > 5 Jacktavern Susie 10/3 > 3 Unlikely Nando 7/2 | ❌ | ✅ |
| 15:19 Hove R4 | D4 285m | 5 Ardera Sal 61p 23% > 6 Flyers Geezer 56p 20% > 4 Small Boss 55p 20% | 6 Flyers Geezer 9/4 > 4 Small Boss 7/2 > 2 Blackheartedpunk 11/4 | ❌ | ✅ |
| 15:22 Lifford R4 | A6 480m | 1 Sally Mai 66p 27% > 2 Is Mise Connie 60p 20% > 5 Swift Knox 51p 16% | 5 Swift Knox 3/1 > 2 Is Mise Connie 3/1 > 1 Sally Mai 6/4 | ❌ | ✅ |
| 15:26 Sheffield ROwlerton Stadium Sprint  Maiden 2026 | IV 280m | 4 Droopys Role 68p 33% > 2 Newinn Polly 56p 25% > 6 Rozys Wild 47p 16% | 5 Howay Matteo 4/1 > 6 Rozys Wild 13/2 > 2 Newinn Polly 7/2 | ❌ | ❌ |
| 15:32 Towcester RBetway Standard | OR 500m | 4 Alright Precious 60p 29% > 3 Maree Shola 55p 24% > 2 Carrigoon Milo 45p 18% | 4 Alright Precious 5/2 > 2 Carrigoon Milo 11/4 > 1 Velvet Isabelle 7/1 | ✅ | ✅ |
| 15:38 Hove R5 | A3 500m | 6 Public Warning 61p 29% > 3 Cloheena Del Boy 52p 20% > 4 Swap Around 51p 20% | 1 Kerrs Soon 5/1 > 2 Silverhill Woody 11/2 > 4 Swap Around 9/2 | ❌ | ❌ |
| 15:41 Lifford R5 | A4 480m | 4 Kerryroad Laura 56p 21% > 3 Porthall Boatman 56p 19% > 5 False Rumour 55p 18% | 5 False Rumour 5/2 > 3 Porthall Boatman 15/8 > 2 Solo Mia 13/2 | ❌ | ✅ |
| 15:44 Sheffield ROwlerton Stadium Sprint | IV 280m | 4 Brickhill Patsy 68p 27% > 3 Trewmunt Slippy 59p 21% > 2 Blastoff Tiger 59p 20% | 1 Kanturk Ace 4/1 > 3 Trewmunt Slippy 2/1 > 6 Hawk So Black 11/2 | ❌ | ❌ |
| 15:51 Towcester R5 | B2 460m | 4 Toomevara Sheera 65p 38% > 2 Dreamin Francis 56p 28% > 1 Hansford Hero 40p 17% | 4 Toomevara Sheera 5/4 > 1 Hansford Hero 5/2 > 3 Fabulous Camilla 15/2 | ✅ | ✅ |
| 15:57 Hove R6 | A2 500m | 2 Burrows Dilemma 57p 24% > 6 Mertonaby Simon 51p 21% > 1 Shes Welcome 51p 21% | 3 Brideside Belle 13/2 > 2 Burrows Dilemma 3/1 > 1 Shes Welcome 9/2 | ❌ | ❌ |
| 15:59 Lifford R6 | A2 480m | 6 Highview Mike 59p 23% > 4 Ravenswood Kenny 57p 19% > 2 Moyola Sliabh 51p 18% | 1 Dilly Mac Best 6/1 > 6 Highview Mike 13/8 > 3 Duarigle Millie 6/1 | ❌ | ❌ |
| 16:03 Sheffield ROwlerton Stadium Standard | IV 500m | 2 Moss King 66p 28% > 3 Fortanach John 58p 21% > 6 Holding Blaze 54p 18% | 2 Moss King 2/1 > 5 Ballymac Kandoo 40/1 > 4 Grouchos Cossie 4/1 | ✅ | ✅ |
| 16:09 Towcester RBetway 460 Maiden | OR 460m | 6 Headford Shelby 59p 22% > 3 Neat Replica 51p 19% > 5 Fabulous Geneva 51p 17% | 6 Headford Shelby Evs > 3 Neat Replica 11/2 > 5 Fabulous Geneva 14/1 | ✅ | ✅ |
| 16:16 Hove R7 | A3 500m | 1 Seomra Gobi 61p 28% > 3 Newinn Ginger 50p 19% > 2 Saw Blaze 47p 18% | 1 Seomra Gobi 9/4 > 4 Droopys Prospect 15/8 > 2 Saw Blaze 6/4 | ✅ | ✅ |
| 16:18 Lifford R7 | A4 480m | 4 False Impression 61p 22% > 2 Solo Nia 58p 21% > 1 De Bonds Bend 56p 20% | 1 De Bonds Bend 3/1 > 4 False Impression 6/5 > 2 Solo Nia 3/1 | ❌ | ✅ |
| 16:22 Sheffield RBGBF British Bred Derby - Heat 1 | OR1 500m | 5 Made To Measure 63p 26% > 3 Anglesey Milo 53p 18% > 1 Romeo Sicario 52p 18% | 1 Romeo Sicario 7/4 > 2 Tre Cool 6/1 > 5 Made To Measure 11/2 | ❌ | ✅ |
| 16:28 Towcester R7 | S2 712m | 4 Glencoe Queen 62p 29% > 6 Ashway Marshy 61p 27% > 2 Coffee Time Guys 48p 18% | 3 Fabulous Miley 5/1 > 1 Ballycowen Lil 5/1 > 6 Ashway Marshy 3/1 | ❌ | ❌ |
| 16:30 Limerick R1 | A8 480m | 2 Astro Belle 59p 22% > 5 Lingrawn Bonnie 56p 20% > 3 Asiam Wild 53p 19% | 1 Tally Ho Belle - > 5 Lingrawn Bonnie - > 3 Asiam Wild - | ❌ | ❌ |
| 16:34 Hove R8 | A6 500m | 2 Speedy Sadie 57p 25% > 3 Turbine Tilly 55p 23% > 6 Kates Bart 54p 22% | 1 Spot On Tpol 7/1 > 2 Speedy Sadie 11/4 > 3 Turbine Tilly 7/1 | ❌ | ❌ |
| 16:37 Lifford R8 | A5 480m | 6 Swift Calm 58p 21% > 1 Do It Sal 56p 19% > 2 Kiskeam Alice 56p 18% | 6 Swift Calm 7/2 > 1 Do It Sal 7/4 > 2 Kiskeam Alice 9/4 | ✅ | ✅ |
| 16:41 Sheffield RBGBF British Bred Derby - Heat 2 | OR1 500m | 3 Romeo Arran 62p 26% > 5 Signet Nayla 57p 22% > 2 Shes Gone 48p 16% | 4 King Aaron 5/1 > 5 Signet Nayla 1/2 > 3 Romeo Arran 16/1 | ❌ | ❌ |
| 16:45 Limerick R2 | A6 480m | 4 Missouri Live 62p 24% > 5 Roscomroe Regie 61p 22% > 1 Lickadoon Range 47p 15% | 5 Roscomroe Regie 9/4 > 3 Brickfield Fin 3/1 > 1 Lickadoon Range 5/2 | ❌ | ✅ |
| 16:59 Sheffield RBGBF British Bred Derby - Heat 3 | OR1 500m | 3 Jazzy Design 60p 24% > 6 Romeo Tomcat 52p 18% > 4 Romeo Liberty 47p 17% | 2 King Nilsson 11/2 > 6 Romeo Tomcat 4/7 > 4 Romeo Liberty 10/3 | ❌ | ❌ |
| 18:42 Kinsley R3 | A8 462m | 1 Mohican Yoshi 59p 23% > 6 Crystal Aurora 58p 20% > 5 Laylas Friend 54p 18% | 5 Laylas Friend 8/1 > 2 Shady Della 11/2 > 1 Mohican Yoshi 3/1 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:57 Valley: previsto 5 Droopys Fearless (69p, perfil Limpo) · venceu 2 Baggios Wildcat · ""
- 11:21 Doncaster: previsto 3 Cockneys Zeus (60p, perfil Limpo) · venceu 6 Killieford Zoe · ""
- 11:27 Sunderland: previsto 5 Watermill Aurora (63p, perfil Trombador) · venceu 6 Kilara Viva · ""
- 11:34 Yarmouth: previsto 3 Swift Airy (62p, perfil Irregular) · venceu 5 Digby Girl · ""
- 11:45 Valley: previsto 4 First Sight (72p, perfil Limpo) · venceu 2 Cathals Rock · ""
- 11:52 Yarmouth: previsto 4 Tigermilk (60p, perfil Limpo) · venceu 6 Ballycowen Alfie · ""
- 11:54 Doncaster: previsto 3 Grouchos Holly (60p, perfil Limpo) · venceu 1 Manx Saskia · ""
- 12:04 Valley: previsto 5 Crokers Cian (62p, perfil Irregular) · venceu 2 Odds And Nods · ""
- 12:18 Sunderland: previsto 5 Croaghill Mandy (58p, perfil Limpo) · venceu 2 Kildonogue Derek · ""
- 13:08 Sunderland: previsto 5 Fagans Diva (54p, perfil Trombador) · venceu 4 Farnahoe Pearl · ""
- 14:23 Hove: previsto 2 Letter Eileen (55p, perfil Limpo) · venceu 3 Slick Scout · ""
- 14:26 Lifford: previsto 3 Rathore Star (70p, perfil Limpo) · venceu 1 Chancer Jim · ""
- 14:29 Sheffield: previsto 2 Trickys Matilda (65p, perfil Limpo) · venceu 6 Aayamza Hawk · ""
- 14:36 Towcester: previsto 5 Jazzy Soul (60p, perfil Limpo) · venceu 2 Droopys Erlybird · ""
- 14:44 Lifford: previsto 4 Droopys Azalea (59p, perfil Limpo) · venceu 3 Nonie · ""
- 14:48 Sheffield: previsto 6 Terrys Belle (60p, perfil Limpo) · venceu 1 Grouchos Frank · ""
- 14:54 Towcester: previsto 6 No Jockey Needed (64p, perfil Trombador) · venceu 4 Annual Bucko · ""
- 15:01 Hove: previsto 5 Lupi Lopez (60p, perfil Limpo) · venceu 4 Alright Grace · ""
- 15:19 Hove: previsto 5 Ardera Sal (61p, perfil Limpo) · venceu 6 Flyers Geezer · ""
- 15:26 Sheffield: previsto 4 Droopys Role (68p, perfil Irregular) · venceu 5 Howay Matteo · ""
- 15:38 Hove: previsto 6 Public Warning (61p, perfil Limpo) · venceu 1 Kerrs Soon · ""
- 15:41 Lifford: previsto 4 Kerryroad Laura (56p, perfil Limpo) · venceu 5 False Rumour · ""
- 15:44 Sheffield: previsto 4 Brickhill Patsy (68p, perfil Irregular) · venceu 1 Kanturk Ace · ""
- 16:28 Towcester: previsto 4 Glencoe Queen (62p, perfil Limpo) · venceu 3 Fabulous Miley · ""
- 16:30 Limerick: previsto 2 Astro Belle (59p, perfil Limpo) · venceu 1 Tally Ho Belle · ""
- 16:45 Limerick: previsto 4 Missouri Live (62p, perfil Trombador) · venceu 5 Roscomroe Regie · ""
- 16:59 Sheffield: previsto 3 Jazzy Design (60p, perfil Limpo) · venceu 2 King Nilsson · ""
