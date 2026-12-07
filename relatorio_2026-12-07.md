# Relatório do dia 2026-12-07 — modelo unico-13
Corridas analisadas: 16 · com resultado: 16 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **5/16 (31%)**
- Vencedor real estava no nosso top 3: **9/16 (56%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.81 de 3**
- Chance média que demos ao vencedor real: 19.3% (ao acaso seria ~17%) · log-loss 1.678 · Brier 0.848 (por corrida)
- Posição prevista do vencedor real: 1º: 5 · 2º: 3 · 3º: 1 · 4º: 2 · 5º: 5

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 3 | 8.9% | 0 | 0% |
| 10–15% | 22 | 12.9% | 3 | 14% |
| 15–20% | 39 | 17.2% | 6 | 15% |
| 20–30% | 25 | 23.5% | 7 | 28% |
| 30–100% | 1 | 31.8% | 0 | 0% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| tadj | 12.25 | 10.38 | +1.86 | 11.27 | 9.40 |
| mtime | 9.13 | 7.91 | +1.21 | 8.46 | 7.30 |
| rec | 8.52 | 7.42 | +1.10 | 8.03 | 6.73 |
| cat | 6.37 | 5.93 | +0.43 | 5.95 | 5.92 |
| time | 2.31 | 1.98 | +0.33 | 2.04 | 1.91 |
| cons_time | 2.03 | 1.98 | +0.05 | 2.12 | 1.82 |
| transito | -0.11 | -0.08 | -0.02 | -0.16 | 0.00 |
| cons_split | 1.91 | 1.96 | -0.05 | 1.99 | 1.93 |
| split | 3.32 | 3.40 | -0.08 | 3.37 | 3.45 |
| msplit | 4.16 | 4.36 | -0.20 | 4.34 | 4.39 |
| largada | 3.23 | 3.87 | -0.64 | 3.66 | 4.10 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Trombador | 5 | 2 (40%) | 3 (60%) |
| Limpo | 8 | 1 (12%) | 5 (62%) |
| Irregular | 3 | 2 (67%) | 3 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 4 | 4 | 2 | 50% |
| Pontos + Tempo concordam | 1 | 3 | 1 | 25% |
| Todos | 4 | 4 | 2 | 50% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 6 | 4 | 4 | 2 |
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
| 15:32 Central Park | Padrão | 1 Turbulent Teddy | 5 Lemon Maxine | 67% | 6 | 2º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 11/16

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 1 | 0 (0%) | 0 (0%) |
| Doncaster | 1 | 0 (0%) | 0 (0%) |
| Dunstall Park | 3 | 1 (33%) | 2 (67%) |
| Harlow | 3 | 0 (0%) | 0 (0%) |
| Monmore | 1 | 1 (100%) | 1 (100%) |
| Romford | 3 | 1 (33%) | 2 (67%) |
| Sunderland | 1 | 1 (100%) | 1 (100%) |
| Youghal | 3 | 1 (33%) | 3 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 2 | 0 (0%) | 0 (0%) |
| 270 | 2 | 1 (50%) | 2 (100%) |
| 400 | 3 | 1 (33%) | 2 (67%) |
| 415 | 1 | 0 (0%) | 0 (0%) |
| 450 | 1 | 1 (100%) | 1 (100%) |
| 480 | 5 | 2 (40%) | 4 (80%) |
| 483 | 1 | 0 (0%) | 0 (0%) |
| 491 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 27 (0%)
  - médio: 0 de 18 (0%)
  - alto: 0 de 3 (0%)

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
| 15:26 Sunderland R4 | A6 450m | 4 Ambers Hope 64p 28% > 6 Colrose Lady 55p 21% > 2 Zesty Lime 47p 18% | 4 Ambers Hope 13/8 > 5 Hollyhill Beauty 8/1 > 6 Colrose Lady 13/8 | ✅ | ✅ |
| 15:32 Central Park R4 | A4 491m | 6 Insane Investa 62p 23% > 1 Turbulent Teddy 59p 21% > 2 Harlequin Flick 52p 17% | 3 Midian Pearl 6/1 > 1 Turbulent Teddy 6/5 > 2 Harlequin Flick 7/1 | ❌ | ❌ |
| 15:41 Doncaster R5 | A2 483m | 5 Keady Cashout 65p 30% > 2 Cockneys Sal 55p 22% > 6 Transfer Girl 47p 19% | 4 Canageo 13/8 > 2 Cockneys Sal 5/4 > 3 Grouchos Emily 7/1 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Harlow: previsto 2 Soldeu (58p, perfil Trombador) · venceu 4 Tullymurry Croft · ""
- 11:01 Dunstall Park: previsto 4 Timahoe Rocky (66p, perfil Trombador) · venceu 6 Elsies Aoife · ""
- 13:17 Dunstall Park: previsto 5 Swift Wife (56p, perfil Limpo) · venceu 2 Lizies Legacy · ""
- 15:32 Central Park: previsto 6 Insane Investa (62p, perfil Limpo) · venceu 3 Midian Pearl · ""
- 15:41 Doncaster: previsto 5 Keady Cashout (65p, perfil Limpo) · venceu 4 Canageo · ""
