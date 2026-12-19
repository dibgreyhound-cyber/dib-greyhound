# Relatório do dia 2026-12-19 — modelo novo-1l
Corridas analisadas: 39 · com resultado: 39 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **9/39 (23%)**
- Vencedor real estava no nosso top 3: **25/39 (64%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.97 de 3**
- Chance média que demos ao vencedor real: 20.8% (ao acaso seria ~17%) · log-loss 1.996 · Brier 0.911 (por corrida)
- Posição prevista do vencedor real: 1º: 9 · 2º: 12 · 3º: 4 · 4º: 7 · 5º: 4 · 6º: 3

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 33
- Favorito do mercado venceu: **12/33 (36%)** · nosso 1º venceu: **7/33 (21%)**
- Concordamos com o favorito em 9 corridas: venceu 2 (22%)
- Discordamos em 24: nosso 1º venceu 5 (21%) · o favorito venceu 10 (42%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-11.0** (-33%) · favorito **+51.8** (+157%) · só nas discordâncias **-6.2**
- Log-loss no vencedor (menor = melhor): modelo 2.089 · mercado 1.558
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 22 | 8.2% | 1 | 5% |
| 10–15% | 46 | 12.9% | 9 | 20% |
| 15–20% | 42 | 17.5% | 10 | 24% |
| 20–30% | 53 | 24.0% | 7 | 13% |
| 30–100% | 27 | 37.6% | 9 | 33% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 51.81 | 45.65 | +6.16 | 50.38 | 39.76 |
| catpt | 11.47 | 10.64 | +0.83 | 10.78 | 10.47 |
| brtpt | 3.73 | 3.52 | +0.21 | 3.62 | 3.39 |
| mspt | 17.82 | 17.63 | +0.19 | 18.31 | 16.78 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 12 | 3 (25%) | 9 (75%) |
| Irregular | 16 | 4 (25%) | 10 (62%) |
| Trombador | 10 | 2 (20%) | 9 (90%) |
| Sem dados | 1 | 0 (0%) | 1 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 36 | 16 | 3 | 69% |
| Pontos + Tempo concordam | 29 | 11 | 3 | 72% |
| Todos | 36 | 16 | 3 | 69% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 20 | 3 | 0 |
| 7 | 11 | 11 | 1 |
| 6 | 5 | 2 | 2 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Doncaster | Padrão | 6 Dark Eddie | 1 Droopys Trendy | 66% | 8 | 4º | 2º | ❌ errou |
| 11:21 Doncaster | Padrão | 2 Skidrow Luna | 5 Mustang Mile | 81% | 8 | 3º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 4 Icecool Pestana | 86% | 8 | 2º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 5 Surely Mad | 4 Icecool Pestana | 81% | 8 | 3º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 6 Swift Kelvin | 4 Icecool Pestana | 79% | 7 | 1º | 4º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 3 Reeva | 71% | 8 | 2º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 5 Surely Mad | 3 Reeva | 63% | 8 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 6 Swift Kelvin | 62% | 8 | 2º | 1º | ❌ errou |
| 11:27 Romford | Padrão | 6 Swift Kelvin | 3 Reeva | 61% | 8 | 1º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 2 Brandywell Queen | 5 Surely Mad | 59% | 7 | 2º | 3º | ✅ acertou |
| 11:43 Romford | Padrão | 4 Hollywood Hustle | 6 Dontkidakidder | 81% | 7 | 4º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 1 Romantic Jade | 6 Dontkidakidder | 77% | 7 | 3º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 2 Underground Debs | 6 Dontkidakidder | 72% | 7 | 6º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 5 Mollycoddle | 6 Dontkidakidder | 66% | 7 | 2º | 1º | ❌ errou |
| 11:43 Romford | Padrão | 3 Stonepark Shine | 6 Dontkidakidder | 61% | 6 | 5º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 4 Blue Jazz | 2 Bandit Poppy | 80% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 4 Blue Jazz | 5 Green Road | 76% | 7 | 2º | 3º | ✅ acertou |
| 12:01 Romford | Padrão | 6 Holding Suzie | 3 Gurtnacrehy Halo | 83% | 6 | fora top3 | fora top3 | — |
| 12:01 Romford | Padrão | 4 Grouchos Panther | 3 Gurtnacrehy Halo | 75% | 6 | 3º | fora top3 | ✅ acertou |
| 12:01 Romford | Padrão | 5 Distant Diana | 3 Gurtnacrehy Halo | 74% | 6 | 2º | fora top3 | ✅ acertou |
| 12:01 Romford | Padrão | 1 Lemming Panna | 3 Gurtnacrehy Halo | 73% | 7 | fora top3 | fora top3 | — |
| 12:12 Doncaster | Padrão | 2 Limerick Boy | 1 Duggies Flyboy | 68% | 8 | 4º | 5º | ✅ acertou |
| 12:18 Romford | Padrão | 3 Pavilion Hoggie | 6 Droopys Granny | 80% | 8 | 5º | 2º | ❌ errou |
| 12:18 Romford | Padrão | 3 Pavilion Hoggie | 4 Bubbly Queenie | 65% | 7 | 5º | 4º | ❌ errou |
| 12:26 Monmore | Padrão | 5 Hollywell Sky | 4 Garnacanty Rob | 76% | 8 | 1º | 4º | ✅ acertou |
| 12:26 Monmore | Padrão | 6 Longacres Noah | 4 Garnacanty Rob | 63% | 8 | 2º | 4º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 5 Baran Ghost | 82% | 7 | 1º | 4º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 3 Good Azzaro | 80% | 8 | 1º | 5º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Hawkfield Impact | 3 Good Azzaro | 68% | 8 | 3º | 5º | ✅ acertou |
| 12:29 Doncaster | Padrão | 6 Millhouse Charm | 2 Crystal Pixie | 68% | 8 | 1º | 2º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Hawkfield Impact | 2 Crystal Pixie | 52% | 7 | 3º | 2º | ❌ errou |
| 12:42 Monmore | Padrão | 5 Prove Em Wrong | 4 Suave Scarlet | 67% | 7 | 4º | 3º | ❌ errou |
| 12:51 Romford | Padrão | 2 Roxana | 4 Kingdom Galaxy | 67% | 7 | 2º | 4º | ✅ acertou |
| 12:51 Romford | Padrão | 2 Roxana | 1 Bonfire Bullet | 64% | 7 | 2º | 1º | ❌ errou |
| 13:03 Doncaster | Padrão | 5 Rebel Paris | 6 Malbay Thor | 66% | 7 | 4º | 1º | ❌ errou |
| 13:08 Romford | Padrão | 4 Union Reever | 3 Bubbly Cinders | 84% | 7 | 2º | 3º | ✅ acertou |
| 13:08 Romford | Padrão | 5 Kingdom Tilly | 3 Bubbly Cinders | 81% | 7 | 6º | 3º | ❌ errou |
| 13:08 Romford | Padrão | 6 False Time | 3 Bubbly Cinders | 66% | 6 | 4º | 3º | ❌ errou |
| 13:08 Romford | Padrão | 1 Sparkling Katie | 3 Bubbly Cinders | 64% | 6 | 1º | 3º | ✅ acertou |
| 13:17 Monmore | Padrão | 2 Beating Statues | 1 Fourpenny Jill | 76% | 8 | 3º | 6º | ✅ acertou |
| 13:17 Monmore | Padrão | 2 Beating Statues | 5 Clonroosk Tom | 71% | 8 | 3º | 4º | ✅ acertou |
| 13:17 Monmore | Padrão | 4 Lukey Bee | 1 Fourpenny Jill | 59% | 7 | 2º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 6 Seomra Miska | 4 Fishesninetynine | 60% | 8 | 3º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 1 Velvet Murillo | 4 Fishesninetynine | 58% | 8 | 2º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 5 Old Fort Monaco | 4 Fishesninetynine | 58% | 6 | 4º | 6º | ✅ acertou |
| 13:49 Youghal | Padrão | 6 Witches Venus | 4 Opee Dasher | 75% | 8 | 2º | fora top3 | ✅ acertou |
| 13:49 Youghal | Padrão | 3 Affane Fanta | 1 Unlikely Harp | 66% | 7 | 3º | fora top3 | ✅ acertou |
| 13:49 Youghal | Padrão | 2 Cavies Spike | 1 Unlikely Harp | 62% | 8 | 1º | fora top3 | ✅ acertou |
| 13:59 Romford | Padrão | 3 Showgirl Lola | 4 Rondatortoise | 66% | 7 | 2º | fora top3 | ✅ acertou |
| 13:59 Romford | Padrão | 1 Jogon Flo Joe | 4 Rondatortoise | 62% | 8 | 1º | fora top3 | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 5 Witches Bronte | 78% | 7 | 1º | fora top3 | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 4 Witches Hum | 72% | 7 | 1º | 3º | ✅ acertou |
| 14:08 Youghal | Padrão | 2 Rallying Molly | 6 Lavish Lady | 51% | 7 | fora top3 | 2º | ❌ errou |
| 14:14 Romford | Padrão | 5 Yahoo Poppy | 4 Roanna General | 79% | 6 | 1º | fora top3 | ✅ acertou |
| 14:14 Romford | Padrão | 2 Crystal Cash | 4 Roanna General | 69% | 6 | fora top3 | fora top3 | — |

Corridas com resultado e sem nenhum AvB aprovado: 19/39

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 11 | 2 (18%) | 8 (73%) |
| Monmore | 12 | 4 (33%) | 8 (67%) |
| Romford | 12 | 2 (17%) | 7 (58%) |
| Youghal | 4 | 1 (25%) | 2 (50%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 264 | 6 | 2 (33%) | 4 (67%) |
| 275 | 5 | 2 (40%) | 4 (80%) |
| 400 | 11 | 2 (18%) | 6 (55%) |
| 450 | 6 | 0 (0%) | 4 (67%) |
| 480 | 10 | 3 (30%) | 6 (60%) |
| 575 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 105 (0%)
  - médio: 0 de 61 (0%)
  - alto: 0 de 10 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Doncaster R1 | B3 450m | 6 Dark Eddie 125p 37% > 2 Water Diviner 94p 20% > 1 Droopys Trendy 92p 19% | 2 Water Diviner 7/1 > 1 Droopys Trendy 3/1 > 3 Ballinabola Moly 10/3 | ❌ | ✅ |
| 10:48 Doncaster R2 | D2 275m | 1 Romantic Geezer 123p 34% > 6 Makeit Whisper 94p 19% > 2 Grouchos Joe 91p 18% | 1 Romantic Geezer 5/2 > 2 Grouchos Joe 11/2 > 3 Sparks Charm 7/1 | ✅ | ✅ |
| 11:01 Monmore R1 | D4 264m | 4 Tromora Diamond 138p 52% > 1 Anglesey Lola 83p 17% > 6 Slipalong Lotto 82p 17% | 1 Anglesey Lola 7/2 > 2 Flyhigh Cerberus 18/1 > 3 Aero Hamilton 11/10F | ❌ | ✅ |
| 11:04 Doncaster R3 | D3 275m | 3 Thirty Bear 113p 31% > 4 Miss Mini Lulu 107p 28% > 2 Grouchos Eubank 95p 22% | 4 Miss Mini Lulu 6/1 > 3 Thirty Bear 15/8 > 5 Keefill Chilli 5/6F | ❌ | ✅ |
| 11:09 Romford R1 | A7 400m | 4 Yahoo Aoife 106p 36% > 6 Young Bert 87p 25% > 5 Haverhill Ellie 83p 23% | 4 Yahoo Aoife 3/1 > 5 Haverhill Ellie 9/4F > 6 Young Bert 7/2 | ✅ | ✅ |
| 11:18 Monmore R2 | A10 480m | 4 Photo Package 85p 22% > 2 Stormy Bonito 83p 22% > 5 Winterfield Star 79p 20% | 4 Photo Package 2/1 > 6 Longacres Spider 6/1 > 1 Pas Daly 11/4 | ✅ | ✅ |
| 11:21 Doncaster R4 | D1 275m | 2 Skidrow Luna 136p 41% > 1 Annual Mason 112p 25% > 6 China Des 80p 13% | 4 Kanturk Signet 7/4 > 1 Annual Mason EvsF > 2 Skidrow Luna 4/1 | ❌ | ❌ |
| 11:27 Romford R2 | A12 400m | 2 Brandywell Queen 109p 31% > 5 Surely Mad 91p 21% > 6 Swift Kelvin 85p 19% | 6 Swift Kelvin 13/8 > 2 Brandywell Queen 11/10F > 5 Surely Mad 6/1 | ❌ | ✅ |
| 11:34 Monmore R3 | D2 264m | 2 Tullymurry India 105p 25% > 3 Clonearl Swift 101p 23% > 6 Longacres Bertie 96p 21% | 4 Aero Glengar 7/2 > 1 Staffordstownash 4/1 > 3 Clonearl Swift 9/2 | ❌ | ❌ |
| 11:38 Doncaster R5 | D3 275m | 4 Even Stevens 124p 51% > 6 Skirk Mia 108p 37% > 3 Get Away Sadie 55p 13% | 6 Skirk Mia 7/1 > 4 Even Stevens 4/1 > 2 Crystal Freya 6/5J | ❌ | ✅ |
| 11:43 Romford R3 | A11 400m | 4 Hollywood Hustle 104p 29% > 1 Romantic Jade 94p 23% > 2 Underground Debs 79p 17% | 6 Dontkidakidder 11/2 > 5 Mollycoddle 22/1 > 1 Romantic Jade 11/8 | ❌ | ❌ |
| 11:52 Monmore R4 | A8 480m | 4 Blue Jazz 127p 52% > 6 Longacres Fee 77p 19% > 5 Green Road 69p 16% | 6 Longacres Fee 7/4F > 4 Blue Jazz 4/1 > 5 Green Road 9/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | B3 450m | 1 Pulleen Princess 129p 39% > 6 Footfield Nala 87p 17% > 3 Times Are Bad 84p 16% | 6 Footfield Nala 4/1 > 4 Redbrick Gerrard 11/10F > 3 Times Are Bad 15/8 | ❌ | ✅ |
| 12:01 Romford R4 | A7 400m | 6 Holding Suzie 109p 28% > 2 London Lights 91p 20% > 4 Grouchos Panther 83p 17% | 2 London Lights 9/4 > 5 Distant Diana 9/2 > 4 Grouchos Panther 2/1F | ❌ | ✅ |
| 12:09 Monmore R5 | D2 264m | 2 Jayavakno 114p 29% > 3 Paradise Gomez 114p 29% > 6 Kittys Shop 93p 19% | 2 Jayavakno 5/2 > 1 Casino Brody 4/1 > 3 Paradise Gomez 13/8F | ✅ | ✅ |
| 12:12 Doncaster R7 | B2 450m | 2 Limerick Boy 110p 32% > 6 Keefill Bandit 108p 30% > 4 Real Gone Kid 93p 23% | 6 Keefill Bandit 3/1 > 5 Good Fleet 7/4 > 4 Real Gone Kid 8/1 | ❌ | ✅ |
| 12:18 Romford R5 | A4 400m | 3 Pavilion Hoggie 126p 32% > 1 Aminutetooten 103p 20% > 4 Bubbly Queenie 94p 17% | 1 Aminutetooten 6/4F > 6 Droopys Granny 4/1 > 2 My Agne 4/1 | ❌ | ✅ |
| 12:26 Monmore R6 | D3 264m | 5 Hollywell Sky 134p 41% > 6 Longacres Noah 102p 22% > 3 Marsh Mello 84p 15% | 5 Hollywell Sky 11/4 > 6 Longacres Noah 11/4 > 1 Mahomes Magic 13/8F | ✅ | ✅ |
| 12:29 Doncaster R8 | D4 275m | 6 Millhouse Charm 131p 41% > 4 Hawkfield Impact 98p 21% > 2 Crystal Pixie 94p 19% | 6 Millhouse Charm 11/8F > 2 Crystal Pixie 15/8 > 4 Hawkfield Impact 15/8 | ✅ | ✅ |
| 12:34 Romford R6 | S4 575m | 3 Snoopys Star 127p 42% > 4 Aint Bothered 103p 26% > 6 Sunshine Lass 103p 26% | 4 Aint Bothered EvsF > 6 Sunshine Lass 7/1 > 3 Snoopys Star 3/1 | ❌ | ✅ |
| 12:42 Monmore R7 | A7 480m | 3 Newinn Carole 143p 52% > 2 Jenyfromtheblock 87p 17% > 5 Prove Em Wrong 77p 14% | 3 Newinn Carole 5/6F > 2 Jenyfromtheblock 4/1 > 4 Suave Scarlet 11/2 | ✅ | ✅ |
| 12:46 Doncaster R9 | B2 450m | 1 Ruffian Floss 117p 32% > 2 Tommys Flavour 97p 22% > 3 Farney Sums 83p 16% | 3 Farney Sums 9/4 > 6 Canya Queue 7/2 > 1 Ruffian Floss 7/4F | ❌ | ✅ |
| 12:51 Romford R7 | A6 400m | 5 Carlow Road 109p 31% > 2 Roxana 98p 25% > 3 Stormtrooper 76p 16% | 1 Bonfire Bullet 7/2 > 2 Roxana 9/4J > 5 Carlow Road 3/1 | ❌ | ❌ |
| 12:59 Monmore R8 | D4 264m | 6 Alone All Alone 120p 29% > 5 Jayjays Ace 113p 25% > 4 Easy Bubbles 92p 16% | 1 Freedom Spirit 9/2 > 2 Shadow Dash 11/2 > 4 Easy Bubbles 13/8F | ❌ | ❌ |
| 13:03 Doncaster R10 | B4 450m | 3 Zari Sam 112p 29% > 5 Rebel Paris 102p 24% > 4 Easy Guy 96p 22% | 6 Malbay Thor 3/1 > 3 Zari Sam 10/3 > 2 Comer Penny 5/1 | ❌ | ❌ |
| 13:08 Romford R8 | A9 400m | 4 Union Reever 120p 36% > 5 Kingdom Tilly 111p 30% > 6 False Time 72p 14% | 1 Sparkling Katie 7/2 > 4 Union Reever 13/8F > 3 Bubbly Cinders 9/1 | ❌ | ❌ |
| 13:10 Youghal R1 | ON3 480m | 1 Rising Pickles 0p 0% > 2 Cavies Luna 0p 0% > 3 Sweet Honeylucey 0p 0% | 6 Rising Iris 30.23 > 1 Rising Pickles 1½ 30.33 > 3 Sweet Honeylucey 3½ 30.58 | ❌ | ❌ |
| 13:17 Monmore R9 | D3 264m | 2 Beating Statues 120p 29% > 3 Velvet Fernando 104p 21% > 6 Suave Echo 90p 16% | 3 Velvet Fernando 2/1F > 4 Lukey Bee 9/4 > 2 Beating Statues 11/2 | ❌ | ✅ |
| 13:19 Doncaster R11 | B1 450m | 5 Swift Kev 128p 42% > 2 Stoney Bono 111p 30% > 4 Easy Legend 72p 14% | 1 Sandwood Gabby 1/5F > 4 Easy Legend 8/1 > 5 Swift Kev 8/1 | ❌ | ❌ |
| 13:26 Romford R9 | A4 400m | 2 Undergroundphebs 104p 26% > 5 Up The Fulham 91p 20% > 4 Silvertown Blues 90p 20% | 1 Stouke Henry 15/8F > 4 Silvertown Blues 4/1 > 2 Undergroundphebs 9/4 | ❌ | ❌ |
| 13:33 Monmore R10 | A9 480m | 6 Aero Bassett 99p 34% > 3 Tickets Bang 85p 26% > 4 Holding Fergie 73p 20% | 2 Lady Luck 11/8J > 6 Aero Bassett 3/1 > 4 Holding Fergie (Res) 11/8J | ❌ | ❌ |
| 13:34 Youghal R3 | A5 480m | 2 Moyne Maestro 112p 33% > 6 Shlowdown Ranger 106p 29% > 3 Thorny Wire 92p 22% | 4 Hollyhill Joejoe 30.01 > 3 Thorny Wire nk 30.03 > 2 Moyne Maestro 2 30.17 | ❌ | ❌ |
| 13:42 Romford R10 | A8 400m | 6 Seomra Miska 95p 22% > 1 Velvet Murillo 90p 20% > 5 Old Fort Monaco 89p 20% | 2 Roxys Starlight 9/4F > 1 Velvet Murillo 11/4 > 6 Seomra Miska 11/2 | ❌ | ❌ |
| 13:49 Youghal R4 | A7 480m | 6 Witches Venus 105p 26% > 3 Affane Fanta 94p 21% > 2 Cavies Spike 85p 18% | 2 Cavies Spike 3/1 > 6 Witches Venus 15/8F > 3 Affane Fanta 7/2 | ❌ | ✅ |
| 13:51 Monmore R11 | A9 480m | 4 Swift Jam 99p 28% > 1 Fourpenny Jack 94p 25% > 6 Butterbean 88p 23% | 5 Tell Me Nova 13/2 > 6 Butterbean 4/5F > 1 Fourpenny Jack 5/1 | ❌ | ❌ |
| 13:59 Romford R11 | A8 400m | 6 Ashbury Woody 97p 23% > 3 Showgirl Lola 94p 22% > 1 Jogon Flo Joe 84p 18% | 1 Jogon Flo Joe 5/2F > 3 Showgirl Lola 4/1 > 6 Ashbury Woody 11/4 | ❌ | ✅ |
| 14:07 Monmore R12 | A6 480m | 3 Vampire Vic 100p 27% > 6 Boxing Friends 92p 23% > 1 Green Mans Girl 83p 19% | 6 Boxing Friends 7/4J > 3 Vampire Vic 7/4J > 1 Green Mans Girl 5/1 | ❌ | ✅ |
| 14:08 Youghal R5 | A3 480m | 3 Seaview Ally 124p 32% > 1 Skylight Jacko 101p 20% > 2 Rallying Molly 83p 14% | 3 Seaview Ally 5/2 > 6 Lavish Lady 7/2 > 4 Witches Hum 14/1 | ✅ | ✅ |
| 14:14 Romford R12 | A3 400m | 5 Yahoo Poppy 124p 35% > 3 Essex Crazy 100p 22% > 2 Crystal Cash 97p 21% | 5 Yahoo Poppy 5/4F > 3 Essex Crazy 11/8 > 1 Easy Vegas 11/2 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Doncaster: previsto 6 Dark Eddie (125p, perfil Limpo) · venceu 2 Water Diviner · "middle, crowded first, led run-in"
- 11:01 Monmore: previsto 4 Tromora Diamond (138p, perfil Irregular) · venceu 1 Anglesey Lola · ""
- 11:34 Monmore: previsto 2 Tullymurry India (105p, perfil Limpo) · venceu 4 Aero Glengar · ""
- 11:43 Romford: previsto 4 Hollywood Hustle (104p, perfil Trombador) · venceu 6 Dontkidakidder · "early pace, wide, led run-up, held on"
- 11:54 Doncaster: previsto 1 Pulleen Princess (129p, perfil Irregular) · venceu 6 Footfield Nala · "wide, led run-in"
- 12:01 Romford: previsto 6 Holding Suzie (109p, perfil Limpo) · venceu 2 London Lights · ""
- 12:12 Doncaster: previsto 2 Limerick Boy (110p, perfil Irregular) · venceu 6 Keefill Bandit · "wide, challenged from third to led near line"
- 12:18 Romford: previsto 3 Pavilion Hoggie (126p, perfil Irregular) · venceu 1 Aminutetooten · "quick away, rails, always led"
- 12:59 Monmore: previsto 6 Alone All Alone (120p, perfil Irregular) · venceu 1 Freedom Spirit · ""
- 13:51 Monmore: previsto 4 Swift Jam (99p, perfil Irregular) · venceu 5 Tell Me Nova · "early pace, middle, led third"
