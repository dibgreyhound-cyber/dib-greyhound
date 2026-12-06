# Relatório do dia 2026-12-06 — modelo unico-10
Corridas analisadas: 28 · com resultado: 28 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **4/28 (14%)**
- Vencedor real estava no nosso top 3: **15/28 (54%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.82 de 3**
- Chance média que demos ao vencedor real: 18.4% (ao acaso seria ~17%) · log-loss 2.041 · Brier 0.955 (por corrida)
- Posição prevista do vencedor real: 1º: 4 · 2º: 5 · 3º: 6 · 4º: 6 · 5º: 5 · 6º: 2

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 6 | 6.6% | 1 | 17% |
| 10–15% | 30 | 12.9% | 4 | 13% |
| 15–20% | 48 | 17.3% | 10 | 21% |
| 20–30% | 49 | 23.5% | 8 | 16% |
| 30–100% | 10 | 38.9% | 3 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| cat | 6.23 | 5.68 | +0.55 | 6.15 | 5.10 |
| mtime | 6.18 | 5.68 | +0.50 | 5.87 | 5.44 |
| tadj | 7.96 | 7.58 | +0.39 | 7.95 | 7.10 |
| time | 1.95 | 1.86 | +0.08 | 1.94 | 1.77 |
| cons_time | 1.91 | 1.87 | +0.04 | 1.81 | 1.93 |
| transito | -0.20 | -0.12 | -0.08 | -0.16 | -0.08 |
| split | 3.63 | 3.74 | -0.11 | 3.85 | 3.60 |
| cons_split | 1.72 | 1.87 | -0.14 | 1.81 | 1.94 |
| rec | 6.41 | 6.63 | -0.22 | 6.87 | 6.32 |
| msplit | 5.22 | 5.60 | -0.39 | 5.59 | 5.62 |
| largada | 5.87 | 6.42 | -0.55 | 6.06 | 6.87 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 20 | 1 (5%) | 14 (70%) |
| Irregular | 6 | 2 (33%) | 4 (67%) |
| Trombador | 2 | 1 (50%) | 1 (50%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 5 | 3 | 1 | 62% |
| Padrão | 13 | 8 | 3 | 62% |
| Pontos + Tempo concordam | 11 | 9 | 3 | 55% |
| Todos | 18 | 11 | 4 | 62% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 3 | 1 | 1 |
| 8 | 1 | 1 | 0 |
| 7 | 3 | 1 | 0 |
| 6 | 11 | 8 | 3 |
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

Corridas com resultado e sem nenhum AvB aprovado: 13/28

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 7 | 4 (57%) | 5 (71%) |
| Sunderland | 5 | 0 (0%) | 1 (20%) |
| Valley | 9 | 0 (0%) | 5 (56%) |
| Yarmouth | 7 | 0 (0%) | 4 (57%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 2 | 0 (0%) | 0 (0%) |
| 275 | 3 | 0 (0%) | 1 (33%) |
| 450 | 8 | 3 (38%) | 4 (50%) |
| 460 | 5 | 0 (0%) | 4 (80%) |
| 462 | 7 | 0 (0%) | 4 (57%) |
| 483 | 1 | 1 (100%) | 1 (100%) |
| 645 | 2 | 0 (0%) | 1 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 54 (0%)
  - médio: 0 de 22 (0%)
  - alto: 0 de 2 (0%)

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
