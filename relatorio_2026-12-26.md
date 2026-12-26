# Relatório do dia 2026-12-26 — modelo novo-1s
Corridas analisadas: 31 · com resultado: 31 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **7/31 (23%)**
- Vencedor real estava no nosso top 3: **21/31 (68%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **2.06 de 3**
- Chance média que demos ao vencedor real: 20.8% (ao acaso seria ~17%) · log-loss 1.791 · Brier 0.883 (por corrida)
- Posição prevista do vencedor real: 1º: 7 · 2º: 8 · 3º: 6 · 4º: 4 · 5º: 5 · 6º: 1

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 30
- Favorito do mercado venceu: **14/30 (47%)** · nosso 1º venceu: **7/30 (23%)**
- Concordamos com o favorito em 11 corridas: venceu 6 (55%)
- Discordamos em 19: nosso 1º venceu 1 (5%) · o favorito venceu 8 (42%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-12.5** (-42%) · favorito **+6.1** (+20%) · só nas discordâncias **-16.0**
- Log-loss no vencedor (menor = melhor): modelo 1.621 · mercado 1.618
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 7 | 8.7% | 0 | 0% |
| 10–15% | 42 | 12.8% | 8 | 19% |
| 15–20% | 42 | 17.2% | 7 | 17% |
| 20–30% | 49 | 24.1% | 11 | 22% |
| 30–100% | 15 | 39.7% | 4 | 27% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.90 | 44.86 | +9.03 | 51.49 | 37.08 |
| catpt | 14.73 | 13.34 | +1.39 | 14.02 | 12.54 |
| brtpt | 3.90 | 3.48 | +0.43 | 3.69 | 3.23 |
| mspt | 16.37 | 17.36 | -0.99 | 18.22 | 16.34 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 16 | 4 (25%) | 12 (75%) |
| Irregular | 11 | 2 (18%) | 8 (73%) |
| Trombador | 4 | 1 (25%) | 3 (75%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 30 | 14 | 0 | 68% |
| Pontos + Tempo concordam | 26 | 11 | 0 | 70% |
| Todos | 30 | 14 | 0 | 68% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 12 | 7 | 0 |
| 7 | 14 | 5 | 0 |
| 6 | 4 | 2 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:17 Doncaster | Padrão | 4 Private Soul | 2 Qwerty | 72% | 8 | 1º | 5º | ✅ acertou |
| 10:17 Doncaster | Padrão | 4 Private Soul | 1 Vixons Cocktail | 69% | 7 | 1º | 2º | ✅ acertou |
| 10:48 Doncaster | Padrão | 6 Dark Eddie | 5 Greenhill Mac | 68% | 8 | 3º | 4º | ✅ acertou |
| 10:48 Doncaster | Padrão | 6 Dark Eddie | 4 Millhouse Ian | 66% | 6 | 3º | 2º | ❌ errou |
| 10:49 Hove | Padrão | 6 Seefin Dot | 1 Burrows Titan | 69% | 7 | 2º | 3º | ✅ acertou |
| 11:03 Monmore | Padrão | 3 Clonearl Swift | 2 Battery Jack | 66% | 6 | 2º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 6 Razldazl Royco | 5 Amys Onthe Run | 68% | 7 | 5º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 2 Fabulous Opera | 5 Amys Onthe Run | 67% | 6 | 2º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 3 Coppice Denver | 5 Amys Onthe Run | 66% | 6 | 3º | 6º | ✅ acertou |
| 11:08 Hove | Padrão | 3 Coppice Denver | 1 Never Let Go | 65% | 8 | 3º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 3 Bet Shes No Fool | 4 Kingdom Galaxy | 73% | 7 | 2º | 4º | ✅ acertou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 4 Kingdom Galaxy | 73% | 7 | 1º | 4º | ✅ acertou |
| 11:09 Romford | Padrão | 2 Velvet Kaela | 4 Kingdom Galaxy | 71% | 7 | 5º | 4º | ❌ errou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 6 Da Capsule | 70% | 8 | 1º | 3º | ✅ acertou |
| 11:09 Romford | Padrão | 3 Bet Shes No Fool | 5 Carlow Road | 68% | 7 | 2º | 6º | ✅ acertou |
| 11:09 Romford | Padrão | 1 Zazzeras Iris | 5 Carlow Road | 67% | 6 | 1º | 6º | ✅ acertou |
| 11:14 Nottingham | Padrão | 5 Proper Sandy | 4 Crafty Merino | 66% | 7 | 4º | 2º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 1 Westway Buzz | 71% | 7 | 5º | 2º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 5 Hawkfield Garry | 71% | 8 | 5º | 6º | ✅ acertou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 2 Marwell | 70% | 7 | 5º | 1º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 3 Backing It Up | 69% | 8 | 5º | 4º | ❌ errou |
| 11:17 Yarmouth | Padrão | 4 Coolside King | 6 Coolruss Ronnie | 67% | 7 | 5º | 3º | ❌ errou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 1 Duggies Flyboy | 76% | 8 | 3º | 4º | ✅ acertou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 2 Tommys Flavour | 74% | 8 | 3º | 1º | ❌ errou |
| 11:21 Doncaster | Padrão | 6 Redbrick Daisy | 4 Real Gone Kid | 72% | 7 | 3º | 5º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Beckham | 1 Duggies Flyboy | 71% | 8 | 2º | 4º | ✅ acertou |
| 11:21 Doncaster | Padrão | 5 Redbrick Beckham | 2 Tommys Flavour | 70% | 8 | 2º | 1º | ❌ errou |
| 11:25 Romford | Padrão | 1 Tasty Turkish | 6 Droopys Granny | 67% | 7 | 2º | 5º | ✅ acertou |
| 11:25 Romford | Padrão | 1 Tasty Turkish | 3 Lesleys Memory | 66% | 8 | 2º | 3º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 1 Crossfield Bella | 6 Aero Swordsmith | 68% | 8 | 1º | 4º | ✅ acertou |
| 11:34 Yarmouth | Padrão | 1 Crossfield Bella | 2 Don Garyoni | 68% | 7 | 1º | 2º | ✅ acertou |
| 11:36 Monmore | Padrão | 1 Noruffsorscruffs | 5 Englewood | 70% | 7 | 3º | 5º | ✅ acertou |
| 11:36 Monmore | Padrão | 4 Aero Fuengi | 5 Englewood | 69% | 7 | 1º | 5º | ✅ acertou |
| 11:41 Romford | Padrão | 6 Houdini Lass | 2 Droopys Pedigree | 71% | 7 | 1º | 5º | ✅ acertou |
| 11:41 Romford | Padrão | 6 Houdini Lass | 3 Bedrock Bobby | 69% | 7 | 1º | 6º | ✅ acertou |
| 11:41 Romford | Padrão | 5 Surely Mad | 3 Bedrock Bobby | 66% | 8 | 4º | 6º | ✅ acertou |
| 11:46 Nottingham | Padrão | 3 Unlikely Tom | 6 Lavender Blue | 70% | 7 | 4º | 5º | ✅ acertou |
| 11:46 Nottingham | Padrão | 1 Tally Ho Molly | 6 Lavender Blue | 66% | 6 | 6º | 5º | ❌ errou |
| 11:51 Yarmouth | Padrão | 1 Lottie Blue | 5 Bookseller | 71% | 8 | 4º | 6º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 4 Cashed Irita | 71% | 8 | 2º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 1 Hello Youngfella | 69% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Droopys Vanity | 3 Amka Raven | 66% | 8 | 2º | 5º | ✅ acertou |
| 11:54 Sheffield | Padrão | 1 Drumdoit Fern | 3 Slippy Keith | 70% | 8 | 4º | 3º | ❌ errou |
| 11:54 Sheffield | Padrão | 1 Drumdoit Fern | 4 Robbiethepostie | 70% | 8 | 4º | 2º | ❌ errou |

Corridas com resultado e sem nenhum AvB aprovado: 14/31

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 8 | 2 (25%) | 5 (62%) |
| Hove | 5 | 1 (20%) | 3 (60%) |
| Monmore | 4 | 0 (0%) | 3 (75%) |
| Nottingham | 3 | 1 (33%) | 2 (67%) |
| Romford | 4 | 2 (50%) | 3 (75%) |
| Sheffield | 3 | 1 (33%) | 3 (100%) |
| Yarmouth | 4 | 0 (0%) | 2 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 264 | 2 | 0 (0%) | 2 (100%) |
| 275 | 4 | 1 (25%) | 2 (50%) |
| 280 | 1 | 0 (0%) | 1 (100%) |
| 285 | 1 | 0 (0%) | 1 (100%) |
| 305 | 1 | 1 (100%) | 1 (100%) |
| 400 | 4 | 2 (50%) | 3 (75%) |
| 450 | 3 | 1 (33%) | 2 (67%) |
| 462 | 4 | 0 (0%) | 2 (50%) |
| 480 | 2 | 0 (0%) | 1 (50%) |
| 483 | 1 | 0 (0%) | 1 (100%) |
| 500 | 8 | 2 (25%) | 5 (62%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 1 de 104 (1%)
  - médio: 0 de 42 (0%)
  - alto: 0 de 6 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:02 Doncaster R1 | D3 275m | 5 Caher Rosie 116p 27% > 3 Black River 112p 25% > 4 Send For You 93p 19% | 2 Grouchos Davy 13/8J > 5 Caher Rosie 11/4 > 3 Black River 13/8J | ❌ | ❌ |
| 10:17 Doncaster R2 | D2 275m | 4 Private Soul 139p 36% > 3 Doubtful Tommy 98p 20% > 6 Hollyhill Mojo 93p 19% | 4 Private Soul 5/6F > 1 Vixons Cocktail 7/4 > 6 Hollyhill Mojo 8/1 | ✅ | ✅ |
| 10:30 Hove R1 | A4 500m | 4 Avarua Flojo 119p 25% > 6 Kerrs Apex 108p 22% > 3 Ballydarley Jack 88p 16% | 6 Kerrs Apex 5/2F > 2 Franco Jim 3/1 > 5 Dinner Billycat 5/1 | ❌ | ✅ |
| 10:32 Doncaster R3 | D3 275m | 6 Mcdara Bob 131p 40% > 5 Easy Find 101p 26% > 3 Ballinabola Moly 75p 18% | 4 Soonaddsup 6/5F > 3 Ballinabola Moly 5/4 > 6 Mcdara Bob 11/4 | ❌ | ❌ |
| 10:48 Doncaster R4 | B3 450m | 3 Knockdrum Crypto 109p 25% > 6 Dark Eddie 105p 24% > 2 Gethoffame 102p 23% | 3 Knockdrum Crypto 5/4F > 4 Millhouse Ian 7/1 > 6 Dark Eddie 11/8 | ✅ | ✅ |
| 10:49 Hove R2 | D1 285m | 6 Seefin Dot 122p 29% > 4 Avarua Herbie 114p 25% > 5 Oziblue 92p 19% | 5 Oziblue 4/1 > 6 Seefin Dot 2/1F > 1 Burrows Titan 7/1 | ❌ | ✅ |
| 11:00 Yarmouth R1 |  462m | 6 Masha 112p 26% > 3 Amber Bob 84p 17% > 1 Galinism 82p 17% | 3 Amber Bob 11/10F > 6 Masha 9/4 > 4 Make Sail 20/1 | ❌ | ✅ |
| 11:03 Monmore R1 | D2 264m | 3 Clonearl Swift 104p 24% > 4 Soap Box Heads 95p 21% > 5 Longacres Bertie 89p 19% | 4 Soap Box Heads 14/1 > 3 Clonearl Swift 9/2 > 6 Dorada Bionic 9/2 | ❌ | ✅ |
| 11:04 Doncaster R5 | B2 450m | 2 Abigails Marina 111p 30% > 5 Oakfield Lass 103p 27% > 3 Rebel Eclipse 94p 24% | 3 Rebel Eclipse 6/5F > 5 Oakfield Lass 9/4 > 1 Droopys Handyout 7/2 | ❌ | ✅ |
| 11:08 Hove R3 | A4 500m | 2 Fabulous Opera 110p 23% > 6 Razldazl Royco 105p 22% > 3 Coppice Denver 84p 16% | 4 Azura Skye 5/1 > 2 Fabulous Opera 5/2J > 1 Never Let Go 4/1 | ❌ | ❌ |
| 11:09 Romford R1 | A6 400m | 3 Bet Shes No Fool 117p 27% > 2 Velvet Kaela 101p 21% > 1 Zazzeras Iris 90p 18% | 1 Zazzeras Iris 6/4F > 3 Bet Shes No Fool 7/2 > 6 Da Capsule 4/1 | ❌ | ✅ |
| 11:10 Sheffield R1 | D3 280m | 4 Killeacle Heidi 142p 38% > 1 Angelwood 96p 20% > 6 Onlyfoolsnhorses 77p 15% | 6 Onlyfoolsnhorses 7/2 > 4 Killeacle Heidi 11/4 > 1 Angelwood 3/1 | ❌ | ✅ |
| 11:14 Nottingham R1 | A3 500m | 1 Fortanach Elsie 109p 22% > 2 Salacres Select 105p 21% > 5 Proper Sandy 94p 18% | 2 Salacres Select 3/1 > 4 Crafty Merino 7/4F > 1 Fortanach Elsie 15/2 | ❌ | ✅ |
| 11:17 Yarmouth R2 |  462m | 4 Coolside King 138p 31% > 6 Coolruss Ronnie 108p 20% > 3 Backing It Up 78p 13% | 2 Marwell 4/1 > 1 Westway Buzz 10/1 > 6 Coolruss Ronnie 7/2 | ❌ | ❌ |
| 11:19 Monmore R2 | A2 480m | 4 Hitit Agendavy 152p 81% > 1 Goldstar Michael 50p 19% > 2 Zenith Sultan 0p 0% | 1 Goldstar Michael 13/2 > 2 Good Maverick (Res) 2/1F > 5 Son Of Balder 5/1 | ❌ | ✅ |
| 11:21 Doncaster R6 | B2 450m | 6 Redbrick Daisy 140p 36% > 5 Redbrick Beckham 113p 24% > 4 Real Gone Kid 88p 17% | 2 Tommys Flavour 8/1 > 5 Redbrick Beckham 5/4 > 6 Redbrick Daisy 5/6F | ❌ | ❌ |
| 11:25 Romford R2 | A5 400m | 1 Tasty Turkish 102p 25% > 4 Thread Of Hope 102p 25% > 3 Lesleys Memory 83p 19% | 5 Yahoo Orla 15/2 > 1 Tasty Turkish 11/2 > 3 Lesleys Memory 7/2 | ❌ | ❌ |
| 11:27 Hove R4 | A1 500m | 5 Clonkeen Jim 123p 26% > 4 Unlock The Ace 103p 19% > 6 Mertonaby Simon 97p 18% | 2 Sheer Haze 9/4F > 4 Unlock The Ace 7/2 > 3 Droopys Delux 4/1 | ❌ | ❌ |
| 11:30 Nottingham R2 | D4 305m | 2 Eagles Dare 112p 41% > 1 Sudoky Zoom 97p 33% > 3 Swift Zebu 81p 26% | 2 Eagles Dare 13/8F > 1 Sudoky Zoom 5/2 > 3 Swift Zebu 9/4 | ✅ | ✅ |
| 11:32 Sheffield R2 | A3 500m | 5 Swift Quaid 141p 45% > 1 Gurtnacrehy Rhys 94p 23% > 2 Coleridge Jet 73p 17% | 5 Swift Quaid 7/4F > 2 Coleridge Jet 5/2 > 3 Romeo Zone 3/1 | ✅ | ✅ |
| 11:34 Yarmouth R3 |  462m | 3 Blue Robbie 115p 29% > 1 Crossfield Bella 103p 24% > 2 Don Garyoni 76p 17% | 1 Crossfield Bella 13/8F > 2 Don Garyoni 11/4 > 3 Blue Robbie 2/1 | ❌ | ✅ |
| 11:36 Monmore R3 | D3 264m | 1 Noruffsorscruffs 111p 26% > 4 Aero Fuengi 107p 24% > 6 Clonroosk Tom 106p 24% | 4 Aero Fuengi 9/4 > 6 Clonroosk Tom 2/1F > 1 Noruffsorscruffs 10/3 | ❌ | ✅ |
| 11:38 Doncaster R7 | D1 275m | 2 Skidrow Luna 127p 37% > 4 Shots Fired 106p 27% > 1 Hollyhill Sandy 83p 20% | 1 Hollyhill Sandy 7/2 > 4 Shots Fired 7/2 > 2 Skidrow Luna 11/4 | ❌ | ✅ |
| 11:41 Romford R3 | A12 400m | 6 Houdini Lass 99p 24% > 4 Dunbolg Gale 96p 22% > 5 Surely Mad 82p 18% | 6 Houdini Lass 6/4F > 4 Dunbolg Gale 7/2 > 1 Pharis Cashout 5/1 | ✅ | ✅ |
| 11:46 Hove R5 | A2 500m | 5 Hello Maggie 130p 28% > 6 Pour Decisions 108p 20% > 4 Jackpot Mpressiv 91p 16% | 5 Hello Maggie 6/4F > 6 Pour Decisions 7/2 > 1 Seomra Gobi 4/1 | ✅ | ✅ |
| 11:46 Nottingham R3 | A4 500m | 3 Unlikely Tom 133p 31% > 1 Tally Ho Molly 91p 17% > 2 Saleen Barry 88p 16% | 5 Worra Babe 4/1 > 4 Hollys Magic 11/2 > 2 Saleen Barry 11/8F | ❌ | ❌ |
| 11:51 Yarmouth R4 |  462m | 1 Lottie Blue 127p 26% > 2 Infortherun 122p 24% > 6 Murrow Pinatubo 103p 18% | 3 Illumination 15/8F > 6 Murrow Pinatubo 11/2 > 2 Infortherun 100/30 | ❌ | ❌ |
| 11:52 Monmore R4 | A6 480m | 6 Droopys Vanity 127p 34% > 3 Amka Raven 95p 21% > 5 Tullymurry Skies 92p 21% | 4 Cashed Irita 14/1 > 6 Droopys Vanity 2/1F > 5 Tullymurry Skies 4/1 | ❌ | ❌ |
| 11:54 Doncaster R8 | A1 483m | 4 Canageo 121p 28% > 1 Azeman 109p 23% > 3 Killduff Sasha 101p 21% | 3 Killduff Sasha 3/1 > 1 Azeman 7/1 > 4 Canageo 15/8 | ❌ | ✅ |
| 11:54 Sheffield R3 | A1 500m | 1 Drumdoit Fern 138p 42% > 6 Sparta Pro 104p 26% > 3 Slippy Keith 76p 17% | 6 Sparta Pro 3/1 > 4 Robbiethepostie 5/1 > 3 Slippy Keith 2/1 | ❌ | ✅ |
| 11:58 Romford R4 | A1 400m | 1 Inclement Shelby 137p 41% > 6 Another Solution 108p 27% > 4 Xtra Length 80p 18% | 1 Inclement Shelby 2/1 > 6 Another Solution 9/2 > 2 Bacon Burrger 11/2 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:30 Hove: previsto 4 Avarua Flojo (119p, perfil Irregular) · venceu 6 Kerrs Apex · "early pace, wide, always led"
- 11:04 Doncaster: previsto 2 Abigails Marina (111p, perfil Limpo) · venceu 3 Rebel Eclipse · "middle, early pace, second throughout to led near line"
- 11:17 Yarmouth: previsto 4 Coolside King (138p, perfil Irregular) · venceu 2 Marwell · ""
- 11:19 Monmore: previsto 4 Hitit Agendavy (152p, perfil Irregular) · venceu 1 Goldstar Michael · "early pace, rails, led first, held on"
- 11:27 Hove: previsto 5 Clonkeen Jim (123p, perfil Limpo) · venceu 2 Sheer Haze · "early pace, rails to middle, crowded and led first"
- 11:46 Nottingham: previsto 3 Unlikely Tom (133p, perfil Limpo) · venceu 5 Worra Babe · "slow away, led near line, middle"
- 11:51 Yarmouth: previsto 1 Lottie Blue (127p, perfil Trombador) · venceu 3 Illumination · ""
- 11:54 Sheffield: previsto 1 Drumdoit Fern (138p, perfil Limpo) · venceu 6 Sparta Pro · ""
