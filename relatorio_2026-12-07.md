# Relatório do dia 2026-12-07 — modelo unico-13
Corridas analisadas: 46 · com resultado: 46 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **12/46 (26%)**
- Vencedor real estava no nosso top 3: **24/46 (52%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.67 de 3**
- Chance média que demos ao vencedor real: 18.4% (ao acaso seria ~17%) · log-loss 1.918 · Brier 0.884 (por corrida)
- Posição prevista do vencedor real: 1º: 12 · 2º: 10 · 3º: 2 · 4º: 8 · 5º: 9 · 6º: 5

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 7 | 9.1% | 1 | 14% |
| 10–15% | 67 | 12.9% | 12 | 18% |
| 15–20% | 91 | 17.2% | 12 | 13% |
| 20–30% | 81 | 23.5% | 18 | 22% |
| 30–100% | 6 | 33.7% | 1 | 17% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 11.24 | 10.22 | +1.02 | 10.77 | 9.59 |
| mtime | 8.34 | 7.78 | +0.56 | 8.09 | 7.44 |
| rec | 7.63 | 7.30 | +0.33 | 7.47 | 7.10 |
| time | 2.11 | 1.94 | +0.17 | 2.00 | 1.87 |
| cat | 5.90 | 5.84 | +0.06 | 5.91 | 5.76 |
| cons_split | 1.99 | 1.93 | +0.06 | 1.94 | 1.93 |
| transito | -0.04 | -0.05 | +0.02 | -0.09 | -0.02 |
| cons_time | 1.90 | 1.94 | -0.04 | 1.94 | 1.95 |
| msplit | 4.12 | 4.29 | -0.17 | 4.15 | 4.45 |
| split | 3.05 | 3.34 | -0.30 | 3.17 | 3.55 |
| largada | 3.25 | 3.82 | -0.57 | 3.58 | 4.09 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 13 | 5 (38%) | 10 (77%) |
| Limpo | 22 | 4 (18%) | 12 (55%) |
| Irregular | 11 | 3 (27%) | 7 (64%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 13 | 7 | 2 | 65% |
| Pontos + Tempo concordam | 9 | 5 | 1 | 64% |
| Todos | 13 | 7 | 2 | 65% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 6 | 13 | 7 | 2 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | Padrão | 2 Soldeu | 6 Westfield Aida | 72% | 6 | fora top3 | 3º | ❌ errou |
| 10:32 Harlow | Padrão | 1 Salems Gladiator | 6 Westfield Aida | 69% | 6 | 2º | 3º | ✅ acertou |
| 10:32 Harlow | Padrão | 3 Campside Nelly | 6 Westfield Aida | 68% | 6 | fora top3 | 3º | ❌ errou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 2 Whitty Mac | 71% | 6 | 1º | fora top3 | ✅ acertou |
| 11:13 Youghal | Padrão | 6 Lady Bing | 5 Jovial Jason | 66% | 6 | 1º | fora top3 | ✅ acertou |
| 13:12 Youghal | Padrão | 3 Wagga Carr On | 2 Trixs Delight | 72% | 6 | fora top3 | fora top3 | — |
| 13:12 Youghal | Padrão | 1 Witches Adam | 6 Slaneyside Jen | 69% | 6 | 3º | 2º | ❌ errou |
| 13:12 Youghal | Padrão | 3 Wagga Carr On | 6 Slaneyside Jen | 66% | 6 | fora top3 | 2º | ❌ errou |
| 13:42 Romford | Padrão | 1 Olwinn Seen It | 3 Gurtnacrehy Halo | 69% | 6 | fora top3 | fora top3 | — |
| 15:22 Doncaster | Padrão | 1 Grouchos Ivy | 5 Hollyhill Jimmy | 69% | 6 | 2º | fora top3 | ✅ acertou |
| 15:22 Doncaster | Padrão | 2 Hawkfield Kopek | 5 Hollyhill Jimmy | 59% | 6 | 1º | fora top3 | ✅ acertou |
| 15:32 Central Park | Padrão | 1 Turbulent Teddy | 5 Lemon Maxine | 67% | 6 | 2º | fora top3 | ✅ acertou |
| 15:38 Monmore | Padrão | 5 Hawkfield Noah | 6 Swift Iceland | 65% | 6 | 3º | fora top3 | ✅ acertou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 6 Perfecto Dupont | 75% | 6 | 2º | fora top3 | ✅ acertou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 4 Club Dream | 64% | 6 | 2º | 1º | ❌ errou |
| 15:59 Doncaster | Padrão | 3 Rapido Ramona | 1 Alno Dee | 62% | 6 | 2º | fora top3 | ✅ acertou |
| 16:03 Sunderland | Padrão | 5 Neon Rebel | 2 Swift Neutral | 64% | 6 | fora top3 | 3º | ❌ errou |
| 16:18 Doncaster | Padrão | 1 Hollyhill Sandy | 6 China Des | 68% | 6 | 3º | fora top3 | ✅ acertou |
| 16:47 Central Park | Padrão | 5 Batter Away | 2 Deelish Nice | 66% | 6 | fora top3 | 2º | ❌ errou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 3 Hollyoak Lisa | 74% | 6 | 1º | 3º | ✅ acertou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 2 Robinsons Clan | 73% | 6 | 1º | 2º | ✅ acertou |
| 17:24 Central Park | Padrão | 4 Bucks Queen | 1 Socrates Smiled | 66% | 6 | 1º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 34/46

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 7 | 3 (43%) | 3 (43%) |
| Doncaster | 9 | 2 (22%) | 4 (44%) |
| Dunstall Park | 3 | 1 (33%) | 2 (67%) |
| Harlow | 3 | 0 (0%) | 0 (0%) |
| Monmore | 8 | 2 (25%) | 4 (50%) |
| Nottingham | 1 | 0 (0%) | 0 (0%) |
| Romford | 3 | 1 (33%) | 2 (67%) |
| Sunderland | 8 | 2 (25%) | 5 (62%) |
| Yarmouth | 1 | 0 (0%) | 1 (100%) |
| Youghal | 3 | 1 (33%) | 3 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 2 | 0 (0%) | 0 (0%) |
| 261 | 2 | 0 (0%) | 1 (50%) |
| 264 | 2 | 0 (0%) | 1 (50%) |
| 270 | 2 | 1 (50%) | 2 (100%) |
| 275 | 3 | 1 (33%) | 2 (67%) |
| 277 | 4 | 2 (50%) | 3 (75%) |
| 400 | 3 | 1 (33%) | 2 (67%) |
| 415 | 1 | 0 (0%) | 0 (0%) |
| 450 | 11 | 3 (27%) | 6 (55%) |
| 480 | 10 | 3 (30%) | 6 (60%) |
| 483 | 1 | 0 (0%) | 0 (0%) |
| 491 | 4 | 1 (25%) | 1 (25%) |
| 500 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 86 (0%)
  - médio: 0 de 42 (0%)
  - alto: 0 de 5 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | D5 238m | 2 Soldeu 58p 20% > 1 Salems Gladiator 54p 19% > 3 Campside Nelly 52p 18% | 4 Tullymurry Croft 15/8 > 1 Salems Gladiator 5/4 > 6 Westfield Aida 5/1 | ❌ | ❌ |
| 11:01 Dunstall Park R1 | D2 270m | 4 Timahoe Rocky 66p 32% > 6 Elsies Aoife 60p 25% > 2 Belindas Royal 44p 15% | 6 Elsies Aoife 15/8 > 2 Belindas Royal 17/2 > 5 Quivers Jazz 4/1 | ❌ | ✅ |
| 11:13 Youghal R1 | A6 480m | 4 Witches Giza 63p 23% > 6 Lady Bing 60p 20% > 3 Carefree Raven 54p 19% | 6 Lady Bing 5/2 > 4 Witches Giza 9/2 > 1 Band Of Velvet 9/2 | ❌ | ✅ |
| 12:04 Youghal R4 | A3 480m | 2 Slaneyside Rian 60p 23% > 4 Corrin Dorothy 59p 19% > 1 Shanbally Gem 53p 17% | 2 Slaneyside Rian 13/8 > 4 Corrin Dorothy 11/2 > 1 Shanbally Gem 9/4 | ✅ | ✅ |
| 12:59 Dunstall Park R8 | D4 270m | 2 Six Seven 58p 21% > 5 Jimmys Gadgets 56p 20% > 4 Work Mate 51p 16% | 2 Six Seven 4/9 > 5 Jimmys Gadgets 10/3 > 6 Brosna Dave 12/1 | ✅ | ✅ |
| 13:03 Harlow R10 | D4 238m | 6 Tanvalley Robin 58p 23% > 1 Lye In Wait 53p 18% > 5 Doggy Parton 52p 17% | 4 Random Izzy 10/3 > 1 Lye In Wait 11/4 > 6 Tanvalley Robin 10/3 | ❌ | ❌ |
| 13:08 Romford R8 | A10 400m | 4 Chasing Liam 62p 28% > 1 Aero Sasha 50p 21% > 5 Crafty San Siro 48p 20% | 1 Aero Sasha 10/11 > 2 Noreason Jess 8/1 > 4 Chasing Liam 13/8 | ❌ | ✅ |
| 13:12 Youghal R8 | A2 480m | 1 Witches Adam 64p 24% > 3 Wagga Carr On 61p 22% > 4 Hangover Girl 53p 17% | 4 Hangover Girl 8/1 > 6 Slaneyside Jen 9/2 > 1 Witches Adam 14/1 | ❌ | ✅ |
| 13:17 Dunstall Park R9 | A6 480m | 5 Swift Wife 56p 21% > 6 Lynnia Trubbys 53p 18% > 4 Swift Wander 52p 17% | 2 Lizies Legacy 3/1 > 1 Tantalising Joy 9/4 > 6 Lynnia Trubbys 13/2 | ❌ | ❌ |
| 13:19 Harlow R11 | A6 415m | 6 For Noreen 59p 27% > 5 Westway Nelson 51p 22% > 4 Cofam Spurs 47p 18% | 3 Nipper 10/3 > 6 For Noreen 6/4 > 1 Likeyoustoleit 9/4 | ❌ | ❌ |
| 13:42 Romford R10 | A7 400m | 5 Pitchestoriches 64p 28% > 1 Olwinn Seen It 58p 24% > 4 Kingdom Galaxy 49p 20% | 5 Pitchestoriches 6/5 > 6 Ashbury Woody 5/1 > 4 Kingdom Galaxy 9/2 | ✅ | ✅ |
| 14:14 Romford R12 | A4 400m | 1 Ink Black Honey 66p 27% > 3 Young Beat 56p 20% > 2 Ballinabola Ruth 47p 16% | 6 Headford Srange 5/1 > 2 Ballinabola Ruth 5/2 > 1 Ink Black Honey 7/4 | ❌ | ❌ |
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
| 18:53 Nottingham R2 | A3 500m | 6 Roanna Ash 58p 21% > 5 Farneys Tilly 57p 20% > 3 Skeard Noah 56p 19% | 4 Broomfleet Flyer 10/3 > 5 Farneys Tilly 10/3 > 2 Mid Tipp Festy 5/2 | ❌ | ❌ |
| 19:06 Yarmouth R4 | D2 277m | 5 Foxrock Sive 53p 23% > 2 Whisper Dolly 52p 21% > 4 Radical Bear 52p 21% | 2 Whisper Dolly 9/4 > 3 Savana Robbie 9/2 > 6 Foxrock Sarrita 2/1 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Harlow: previsto 2 Soldeu (58p, perfil Trombador) · venceu 4 Tullymurry Croft · ""
- 11:01 Dunstall Park: previsto 4 Timahoe Rocky (66p, perfil Trombador) · venceu 6 Elsies Aoife · ""
- 13:17 Dunstall Park: previsto 5 Swift Wife (56p, perfil Limpo) · venceu 2 Lizies Legacy · ""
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
- 18:53 Nottingham: previsto 6 Roanna Ash (58p, perfil Limpo) · venceu 4 Broomfleet Flyer · ""
- 19:06 Yarmouth: previsto 5 Foxrock Sive (53p, perfil Limpo) · venceu 2 Whisper Dolly · ""
