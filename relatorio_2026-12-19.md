# Relatório do dia 2026-12-19 — modelo novo-1l
Corridas analisadas: 100 · com resultado: 100 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **21/100 (21%)**
- Vencedor real estava no nosso top 3: **64/100 (64%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.92 de 3**
- Chance média que demos ao vencedor real: 19.9% (ao acaso seria ~17%) · log-loss 2.207 · Brier 0.913 (por corrida)
- Posição prevista do vencedor real: 1º: 21 · 2º: 29 · 3º: 14 · 4º: 16 · 5º: 9 · 6º: 11

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 93
- Favorito do mercado venceu: **35/93 (38%)** · nosso 1º venceu: **21/93 (23%)**
- Concordamos com o favorito em 29 corridas: venceu 7 (24%)
- Discordamos em 64: nosso 1º venceu 14 (22%) · o favorito venceu 28 (44%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-24.4** (-26%) · favorito **+101.2** (+109%) · só nas discordâncias **-12.3**
- Log-loss no vencedor (menor = melhor): modelo 2.245 · mercado 1.566
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 79 | 7.8% | 9 | 11% |
| 10–15% | 118 | 12.4% | 16 | 14% |
| 15–20% | 95 | 17.4% | 19 | 20% |
| 20–30% | 130 | 24.2% | 28 | 22% |
| 30–100% | 71 | 39.7% | 17 | 24% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 48.93 | 43.45 | +5.49 | 48.62 | 37.38 |
| mspt | 17.40 | 16.62 | +0.78 | 16.93 | 16.25 |
| brtpt | 3.58 | 3.36 | +0.23 | 3.55 | 3.13 |
| catpt | 10.48 | 10.53 | -0.04 | 10.70 | 10.33 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 43 | 8 (19%) | 29 (67%) |
| Irregular | 40 | 8 (20%) | 28 (70%) |
| Trombador | 14 | 5 (36%) | 13 (93%) |
| Sem dados | 3 | 0 (0%) | 2 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 108 | 57 | 1 | 65% |
| Pontos + Tempo concordam | 79 | 43 | 1 | 65% |
| Todos | 108 | 57 | 1 | 65% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 54 | 22 | 1 |
| 7 | 36 | 30 | 0 |
| 6 | 18 | 5 | 0 |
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
| 12:01 Romford | Padrão | 6 Holding Suzie | 3 Gurtnacrehy Halo | 83% | 6 | 4º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 4 Grouchos Panther | 3 Gurtnacrehy Halo | 75% | 6 | 3º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 5 Distant Diana | 3 Gurtnacrehy Halo | 74% | 6 | 2º | 6º | ✅ acertou |
| 12:01 Romford | Padrão | 1 Lemming Panna | 3 Gurtnacrehy Halo | 73% | 7 | 5º | 6º | ✅ acertou |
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
| 13:22 Youghal | Padrão | 1 Burgess Dream | 5 Witches Iris | 70% | 8 | 1º | 5º | ✅ acertou |
| 13:22 Youghal | Padrão | 1 Burgess Dream | 6 Barnfield Trudi | 70% | 7 | 1º | 4º | ✅ acertou |
| 13:42 Romford | Padrão | 6 Seomra Miska | 4 Fishesninetynine | 60% | 8 | 3º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 1 Velvet Murillo | 4 Fishesninetynine | 58% | 8 | 2º | 6º | ✅ acertou |
| 13:42 Romford | Padrão | 5 Old Fort Monaco | 4 Fishesninetynine | 58% | 6 | 4º | 6º | ✅ acertou |
| 13:49 Youghal | Padrão | 6 Witches Venus | 4 Opee Dasher | 75% | 8 | 2º | 6º | ✅ acertou |
| 13:49 Youghal | Padrão | 3 Affane Fanta | 1 Unlikely Harp | 66% | 7 | 3º | 5º | ✅ acertou |
| 13:49 Youghal | Padrão | 2 Cavies Spike | 1 Unlikely Harp | 62% | 8 | 1º | 5º | ✅ acertou |
| 13:59 Romford | Padrão | 3 Showgirl Lola | 4 Rondatortoise | 66% | 7 | 2º | 4º | ✅ acertou |
| 13:59 Romford | Padrão | 1 Jogon Flo Joe | 4 Rondatortoise | 62% | 8 | 1º | 4º | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 5 Witches Bronte | 78% | 7 | 1º | 6º | ✅ acertou |
| 14:08 Youghal | Padrão | 3 Seaview Ally | 4 Witches Hum | 72% | 7 | 1º | 3º | ✅ acertou |
| 14:08 Youghal | Padrão | 2 Rallying Molly | 6 Lavish Lady | 51% | 7 | 4º | 2º | ❌ errou |
| 14:14 Romford | Padrão | 5 Yahoo Poppy | 4 Roanna General | 79% | 6 | 1º | 4º | ✅ acertou |
| 14:14 Romford | Padrão | 2 Crystal Cash | 4 Roanna General | 69% | 6 | 5º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 5 Coolmeen Chloe | 75% | 8 | 1º | 4º | ✅ acertou |
| 14:18 Towcester | Padrão | 4 Lamorna Rudie | 5 Coolmeen Chloe | 72% | 8 | 5º | 4º | ❌ errou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 3 Club Lily | 71% | 8 | 1º | 3º | ✅ acertou |
| 14:18 Towcester | Padrão | 1 Swift Undergo | 2 Doohoma Sam | 68% | 7 | 1º | 2º | ✅ acertou |
| 14:18 Towcester | Padrão | 4 Lamorna Rudie | 2 Doohoma Sam | 65% | 7 | 5º | 2º | ❌ errou |
| 14:18 Towcester | Padrão | 3 Club Lily | 5 Coolmeen Chloe | 55% | 8 | 3º | 4º | ✅ acertou |
| 14:26 Youghal | Padrão | 1 Mumhan Jet | 2 Canvas Eyeman | 55% | 7 | 4º | 6º | ✅ acertou |
| 14:26 Youghal | Padrão | 1 Mumhan Jet | 6 Slaneyside Alex | 53% | 8 | 4º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 2 Highmeadow Mover | 1 Clona Levi | 85% | 6 | 2º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 4 False Step | 1 Clona Levi | 84% | 7 | 3º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 5 Greenwell Genuis | 1 Clona Levi | 80% | 8 | 3º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 6 A Bit Of Paige | 1 Clona Levi | 73% | 7 | 6º | 1º | ❌ errou |
| 14:28 Newcastle | Padrão | 3 Alnwick Megan | 1 Clona Levi | 71% | 7 | 5º | 1º | ❌ errou |
| 14:44 Youghal | Padrão | 2 Cunnigar Bubbles | 6 Seaview Sally | 84% | 6 | 1º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 4 Marys Wisdom | 6 Seaview Sally | 74% | 7 | 2º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 1 Ashville Flight | 6 Seaview Sally | 73% | 7 | 5º | 6º | ✅ acertou |
| 14:44 Youghal | Padrão | 3 Seaview Hoffa | 6 Seaview Sally | 71% | 6 | 4º | 6º | ✅ acertou |
| 15:03 Youghal | Padrão | 1 Whitty Mac | 2 Caireal Katie | 64% | 8 | 3º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 5 A Bit Of Ebony | 6 Alnwick Barney | 75% | 7 | 5º | 4º | ❌ errou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 6 Alnwick Barney | 73% | 6 | 1º | 4º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 2 Orchid Simone | 65% | 6 | 1º | 6º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 4 Lady Of Bebba | 62% | 6 | 1º | 3º | ✅ acertou |
| 15:08 Newcastle | Padrão | 1 Vixons Eggshell | 3 Mcdara Julie | 56% | 7 | 1º | 2º | ✅ acertou |
| 15:18 Towcester | Padrão | 3 Lion King | 6 St Edmunds Joe | 74% | 7 | 3º | 5º | ✅ acertou |
| 15:22 Youghal | Padrão | 3 Hollyhill Sienna | 1 Canvas Ellie | 70% | 8 | 1º | 6º | ✅ acertou |
| 15:38 Towcester | Padrão | 3 Toomevara Sheera | 4 Salthill Selby | 85% | 8 | 5º | 4º | ❌ errou |
| 15:38 Towcester | Padrão | 3 Toomevara Sheera | 1 Ballymac Dashel | 83% | 8 | 5º | 3º | ❌ errou |
| 15:38 Towcester | Padrão | 5 Catunda Faye | 4 Salthill Selby | 77% | 7 | 2º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Catunda Faye | 1 Ballymac Dashel | 74% | 8 | 2º | 3º | ✅ acertou |
| 15:38 Towcester | Padrão | 2 Brentfordpenguin | 4 Salthill Selby | 73% | 8 | 1º | 4º | ✅ acertou |
| 15:41 Youghal | Padrão | 3 In A Moment | 1 Gagas Gubble Gun | 74% | 7 | 2º | 5º | ✅ acertou |
| 15:41 Youghal | Padrão | 3 In A Moment | 6 Witches South | 72% | 8 | 2º | 4º | ✅ acertou |
| 15:41 Youghal | Padrão | 5 Carefree Hoffa | 1 Gagas Gubble Gun | 71% | 7 | 6º | 5º | ❌ errou |
| 15:41 Youghal | Padrão | 5 Carefree Hoffa | 6 Witches South | 70% | 7 | 6º | 4º | ❌ errou |
| 15:41 Youghal | Padrão | 4 Dower Hurricane | 1 Gagas Gubble Gun | 67% | 6 | 1º | 5º | ✅ acertou |
| 15:41 Youghal | Padrão | 4 Dower Hurricane | 6 Witches South | 65% | 7 | 1º | 4º | ✅ acertou |
| 15:58 Towcester | Padrão | 6 Ashway Marshy | 3 Distant Dahlia | 87% | 8 | 3º | 2º | ❌ errou |
| 15:58 Towcester | Padrão | 2 Ballycowen Lil | 3 Distant Dahlia | 77% | 8 | 1º | 2º | ✅ acertou |
| 15:58 Towcester | Padrão | 4 Glencoe Queen | 3 Distant Dahlia | 69% | 8 | 5º | 2º | ❌ errou |
| 15:59 Youghal | Padrão | 4 Caireal Gold | 1 Whitty Island | 74% | 6 | 3º | 6º | ✅ acertou |
| 15:59 Youghal | Padrão | 6 Joyces Melody | 1 Whitty Island | 70% | 6 | 4º | 6º | ✅ acertou |
| 15:59 Youghal | Padrão | 4 Caireal Gold | 6 Joyces Melody | 55% | 7 | 3º | 4º | ✅ acertou |
| 16:18 Towcester | Padrão | 4 Sweet Blackbird | 6 Tolpuddleduchess | 68% | 8 | 5º | 2º | ❌ errou |
| 16:18 Youghal | Padrão | 6 Witches Addis | 2 Cavies Champ | 76% | 8 | 2º | 4º | ✅ acertou |
| 16:18 Youghal | Padrão | 6 Witches Addis | 1 Slaneyside Silk | 69% | 8 | 2º | 6º | ✅ acertou |
| 16:18 Youghal | Padrão | 3 Glenfinn Paddy | 2 Cavies Champ | 68% | 8 | 5º | 4º | ❌ errou |
| 16:28 Newcastle | Padrão | 5 A Bit Of Betty | 3 Alnwick Nidge | 76% | 8 | 1º | 6º | ✅ acertou |
| 16:37 Youghal | Padrão | 2 Witches Giza | 4 Canvas Gold | 73% | 8 | 4º | 1º | ❌ errou |
| 16:37 Youghal | Padrão | 1 Slaheny Steeple | 4 Canvas Gold | 70% | 7 | 2º | 1º | ❌ errou |
| 16:38 Towcester | Padrão | 6 Blue Sensation | 2 Swift Delicious | 74% | 7 | 6º | 4º | ❌ errou |
| 16:38 Towcester | Padrão | 1 Sapphire Wolf | 2 Swift Delicious | 63% | 7 | 1º | 4º | ✅ acertou |
| 16:48 Newcastle | Padrão | 6 Strictly Vito | 2 Bullyz Boy | 80% | 7 | 2º | 1º | ❌ errou |
| 17:18 Towcester | Padrão | 1 Railwayclub Bob | 3 Unlikely Sadie | 63% | 7 | 2º | 3º | ✅ acertou |
| 17:18 Towcester | Padrão | 2 Dunbolg Grove | 3 Unlikely Sadie | 60% | 7 | 4º | 3º | ❌ errou |
| 17:18 Towcester | Padrão | 4 Flitwick Raquel | 3 Unlikely Sadie | 57% | 6 | 5º | 3º | ❌ errou |
| 17:30 Central Park | Padrão | 1 Capel Icon | 5 Glenhead Tom | 68% | 8 | 2º | 5º | ✅ acertou |
| 17:30 Central Park | Padrão | 1 Capel Icon | 6 Windsor Times | 55% | 7 | 2º | 4º | ✅ acertou |
| 17:36 Towcester | Padrão | 1 Roanna Sharp | 4 Ballymac Connery | 78% | 8 | 1º | 6º | ✅ acertou |
| 17:36 Towcester | Padrão | 1 Roanna Sharp | 3 Dunbolg Formula | 65% | 6 | 1º | 3º | ✅ acertou |
| 17:43 Newcastle | Padrão | 6 Lexis Bullet | 3 Wraysbury Pearl | 63% | 8 | 1º | 3º | ✅ acertou |
| 17:43 Newcastle | Padrão | 4 Blackhouse Bobby | 3 Wraysbury Pearl | 63% | 8 | 2º | 3º | ✅ acertou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 2 Shramore Lady | 80% | 8 | 2º | 5º | ✅ acertou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 3 Septimus | 72% | 8 | 2º | 1º | ❌ errou |
| 17:55 Towcester | Padrão | 1 Miss Monaco | 6 St Edmunds Steve | 69% | 8 | 2º | 3º | ✅ acertou |
| 18:01 Newcastle | Padrão | 4 Trinity Coco | 5 Fwesh Bambino | 68% | 7 | 2º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 1 Fine By Me | 5 Fwesh Bambino | 67% | 7 | 1º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 3 Sixsevensixseven | 5 Fwesh Bambino | 65% | 7 | 4º | 5º | ✅ acertou |
| 18:01 Newcastle | Padrão | 6 Strictly Alijaz | 5 Fwesh Bambino | 55% | 6 | 3º | 5º | ✅ acertou |
| 18:04 Star Pelaw | Padrão | 5 Westfield Sorrel | 4 Lincoln Sonnet | 87% | 8 | 1º | 3º | ✅ acertou |
| 18:06 Hove | Padrão | 6 Millers Gem | 2 Miss Internet | 75% | 7 | fora top3 | 2º | ❌ errou |
| 18:06 Hove | Padrão | 4 Fastlane Reg | 2 Miss Internet | 72% | 7 | fora top3 | 2º | ❌ errou |
| 18:06 Hove | Padrão | 3 As Happy As Bryn | 2 Miss Internet | 60% | 7 | 3º | 2º | ❌ errou |
| 18:10 Central Park | Padrão | 3 Noire Bella | 1 Deelish Nice | 67% | 8 | 2º | 5º | ✅ acertou |
| 18:10 Central Park | Padrão | 5 Notorious Sue | 1 Deelish Nice | 56% | 6 | 3º | 5º | ✅ acertou |
| 18:20 Nottingham | Padrão | 3 Darley Fatty | 5 After That | 74% | 8 | 6º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 1 Blackfriars Buzz | 5 After That | 72% | 8 | 2º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 3 Darley Fatty | 2 Mid Tipp Festy | 67% | 7 | 6º | 4º | ❌ errou |
| 18:20 Nottingham | Padrão | 1 Blackfriars Buzz | 2 Mid Tipp Festy | 65% | 8 | 2º | 4º | ✅ acertou |
| 18:20 Nottingham | Padrão | 6 Hillend Maise | 5 After That | 64% | 8 | 3º | 1º | ❌ errou |
| 18:20 Nottingham | Padrão | 6 Hillend Maise | 2 Mid Tipp Festy | 56% | 8 | 3º | 4º | ✅ acertou |
| 18:26 Hove | Padrão | 3 Fwesh Julie Rose | 1 Annie Eva Afta | 77% | 8 | 2º | 3º | ✅ acertou |
| 18:26 Hove | Padrão | 6 Reefer Madness | 1 Annie Eva Afta | 74% | 8 | 1º | 3º | ✅ acertou |
| 18:26 Hove | Padrão | 6 Reefer Madness | 5 Lets Go Gavin | 65% | 6 | 1º | fora top3 | ✅ acertou |
| 18:29 Doncaster | Padrão | 1 Grovenor Sophie | 2 Caseys Dylan | 73% | 8 | fora top3 | fora top3 | — |
| 18:29 Doncaster | Padrão | 3 No Dreamers | 2 Caseys Dylan | 69% | 8 | 1º | fora top3 | ✅ acertou |
| 18:30 Central Park | Padrão | 6 Swithins Woolie | 1 Deelish Lady | 84% | 7 | 1º | 2º | ✅ acertou |
| 18:30 Central Park | Padrão | 6 Swithins Woolie | 5 Myles Faster | 79% | 7 | 1º | 4º | ✅ acertou |
| 18:30 Central Park | Padrão | 3 Crossbar | 1 Deelish Lady | 72% | 8 | 6º | 2º | ❌ errou |
| 18:38 Nottingham | Padrão | 1 Tally Ho Molly | 5 Mind The Dresser | 84% | 8 | 2º | 6º | ✅ acertou |
| 18:38 Nottingham | Padrão | 2 Dower Holly | 5 Mind The Dresser | 57% | 8 | 4º | 6º | ✅ acertou |
| 18:39 Star Pelaw | Padrão | 4 Catunda Leo | 1 Hells Babe | 80% | 8 | 5º | 3º | ❌ errou |
| 18:46 Doncaster | Padrão | 6 Stitch Smurph | 5 Grumpy Jacko | 56% | 7 | 3º | 1º | ❌ errou |
| 18:46 Hove | Padrão | 5 Gert Lush | 1 Speed Time | 76% | 7 | 1º | 3º | ✅ acertou |
| 18:46 Hove | Padrão | 3 Butterbridge Fiz | 1 Speed Time | 72% | 7 | 2º | 3º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 3 Clona Crystal | 79% | 8 | 3º | 6º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 5 Magical Faye | 73% | 8 | 3º | 1º | ❌ errou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 6 Velvet Harper | 71% | 8 | 3º | 5º | ✅ acertou |
| 18:54 Monmore | Padrão | 4 Venetian Jojo | 6 Velvet Harper | 62% | 7 | 4º | 5º | ✅ acertou |
| 18:54 Monmore | Padrão | 2 Sams Magic | 4 Venetian Jojo | 59% | 8 | 3º | 4º | ✅ acertou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 4 Blackfriars Gold | 70% | 8 | 6º | 4º | ❌ errou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 1 Honeygar Flow | 68% | 7 | 6º | 5º | ❌ errou |
| 18:58 Nottingham | Padrão | 5 Bradley Banana | 2 Swift Cortez | 67% | 7 | 6º | 3º | ❌ errou |
| 19:00 Thurles | Padrão | 6 Falcon Park | 3 Dafairatshinrone | 81% | 7 | 5º | 1º | ❌ errou |
| 19:00 Thurles | Padrão | 1 Whizzing Meg | 3 Dafairatshinrone | 73% | 8 | 3º | 1º | ❌ errou |
| 19:02 Romford | Padrão | 4 Dans Peach | 2 Joescourtsad | 85% | 8 | 2º | 5º | ✅ acertou |
| 19:02 Romford | Padrão | 4 Dans Peach | 5 Barkingmad Ozzie | 76% | 7 | 2º | 3º | ✅ acertou |
| 19:02 Romford | Padrão | 6 Da Capsule | 2 Joescourtsad | 70% | 8 | 1º | 5º | ✅ acertou |
| 19:02 Romford | Padrão | 6 Da Capsule | 5 Barkingmad Ozzie | 56% | 7 | 1º | 3º | ✅ acertou |
| 19:06 Hove | Padrão | 5 Seefin Dot | 6 Breakout Bullet | 75% | 8 | 3º | 6º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 39/100

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 6 | 3 (50%) | 5 (83%) |
| Doncaster | 15 | 2 (13%) | 11 (73%) |
| Hove | 4 | 1 (25%) | 4 (100%) |
| Monmore | 16 | 4 (25%) | 10 (62%) |
| Newcastle | 10 | 1 (10%) | 5 (50%) |
| Nottingham | 3 | 0 (0%) | 0 (0%) |
| Romford | 14 | 3 (21%) | 9 (64%) |
| Star Pelaw | 5 | 1 (20%) | 3 (60%) |
| Thurles | 1 | 0 (0%) | 0 (0%) |
| Towcester | 12 | 3 (25%) | 9 (75%) |
| Yarmouth | 1 | 0 (0%) | 0 (0%) |
| Youghal | 13 | 3 (23%) | 8 (62%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 245 | 2 | 1 (50%) | 1 (50%) |
| 264 | 8 | 2 (25%) | 5 (62%) |
| 270 | 3 | 0 (0%) | 2 (67%) |
| 275 | 7 | 2 (29%) | 5 (71%) |
| 277 | 4 | 2 (50%) | 2 (50%) |
| 285 | 1 | 0 (0%) | 1 (100%) |
| 297 | 1 | 1 (100%) | 1 (100%) |
| 400 | 13 | 3 (23%) | 8 (62%) |
| 435 | 3 | 0 (0%) | 2 (67%) |
| 450 | 7 | 0 (0%) | 5 (71%) |
| 460 | 3 | 1 (33%) | 2 (67%) |
| 480 | 32 | 5 (16%) | 17 (53%) |
| 483 | 1 | 0 (0%) | 1 (100%) |
| 491 | 3 | 1 (33%) | 3 (100%) |
| 500 | 10 | 3 (30%) | 7 (70%) |
| 575 | 1 | 0 (0%) | 1 (100%) |
| 712 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 316 (0%)
  - médio: 0 de 139 (0%)
  - alto: 0 de 18 (0%)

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
| 13:22 Youghal R2 | A3 480m | 2 Witches Adam 114p 33% > 1 Burgess Dream 100p 25% > 4 Slaneyside Bride 88p 20% | 1 Burgess Dream 29.21 > 4 Slaneyside Bride 2 29.35 > 2 Witches Adam 3 29.56 | ❌ | ✅ |
| 13:26 Romford R9 | A4 400m | 2 Undergroundphebs 104p 26% > 5 Up The Fulham 91p 20% > 4 Silvertown Blues 90p 20% | 1 Stouke Henry 15/8F > 4 Silvertown Blues 4/1 > 2 Undergroundphebs 9/4 | ❌ | ❌ |
| 13:33 Monmore R10 | A9 480m | 6 Aero Bassett 99p 34% > 3 Tickets Bang 85p 26% > 4 Holding Fergie 73p 20% | 2 Lady Luck 11/8J > 6 Aero Bassett 3/1 > 4 Holding Fergie (Res) 11/8J | ❌ | ❌ |
| 13:34 Youghal R3 | A5 480m | 2 Moyne Maestro 112p 33% > 6 Shlowdown Ranger 106p 29% > 3 Thorny Wire 92p 22% | 4 Hollyhill Joejoe 30.01 > 3 Thorny Wire nk 30.03 > 2 Moyne Maestro 2 30.17 | ❌ | ❌ |
| 13:42 Romford R10 | A8 400m | 6 Seomra Miska 95p 22% > 1 Velvet Murillo 90p 20% > 5 Old Fort Monaco 89p 20% | 2 Roxys Starlight 9/4F > 1 Velvet Murillo 11/4 > 6 Seomra Miska 11/2 | ❌ | ❌ |
| 13:49 Youghal R4 | A7 480m | 6 Witches Venus 105p 26% > 3 Affane Fanta 94p 21% > 2 Cavies Spike 85p 18% | 2 Cavies Spike 3/1 > 6 Witches Venus 15/8F > 3 Affane Fanta 7/2 | ❌ | ✅ |
| 13:51 Monmore R11 | A9 480m | 4 Swift Jam 99p 28% > 1 Fourpenny Jack 94p 25% > 6 Butterbean 88p 23% | 5 Tell Me Nova 13/2 > 6 Butterbean 4/5F > 1 Fourpenny Jack 5/1 | ❌ | ❌ |
| 13:59 Romford R11 | A8 400m | 6 Ashbury Woody 97p 23% > 3 Showgirl Lola 94p 22% > 1 Jogon Flo Joe 84p 18% | 1 Jogon Flo Joe 5/2F > 3 Showgirl Lola 4/1 > 6 Ashbury Woody 11/4 | ❌ | ✅ |
| 14:07 Monmore R12 | A6 480m | 3 Vampire Vic 100p 27% > 6 Boxing Friends 92p 23% > 1 Green Mans Girl 83p 19% | 6 Boxing Friends 7/4J > 3 Vampire Vic 7/4J > 1 Green Mans Girl 5/1 | ❌ | ✅ |
| 14:08 Youghal R5 | A3 480m | 3 Seaview Ally 124p 32% > 1 Skylight Jacko 101p 20% > 2 Rallying Molly 83p 14% | 3 Seaview Ally 5/2 > 6 Lavish Lady 7/2 > 4 Witches Hum 14/1 | ✅ | ✅ |
| 14:14 Romford R12 | A3 400m | 5 Yahoo Poppy 124p 35% > 3 Essex Crazy 100p 22% > 2 Crystal Cash 97p 21% | 5 Yahoo Poppy 6/4 > 3 Essex Crazy 5/4F > 1 Easy Vegas 5/1 | ✅ | ✅ |
| 14:18 Towcester R1 | B5 460m | 1 Swift Undergo 115p 33% > 4 Lamorna Rudie 108p 28% > 2 Doohoma Sam 77p 15% | 1 Swift Undergo 8/11F > 2 Doohoma Sam 4/1 > 3 Club Lily 9/4 | ✅ | ✅ |
| 14:26 Youghal R6 | A5 480m | 3 Come On Yvonne 118p 31% > 1 Mumhan Jet 84p 16% > 4 Baunfaun Banana 84p 16% | 6 Slaneyside Alex 3/1 > 4 Baunfaun Banana 11/4F > 5 Dellser Sunshine 3/1 | ❌ | ❌ |
| 14:28 Newcastle R1 | A4 480m | 2 Highmeadow Mover 117p 27% > 4 False Step 113p 25% > 5 Greenwell Genuis 100p 19% | 1 Clona Levi 8/1 > 2 Highmeadow Mover 11/8F > 4 False Step 5/1 | ❌ | ❌ |
| 14:38 Towcester R2 | A2 500m | 6 Knockard Joe 122p 41% > 2 Dunbolg Sharon 101p 27% > 1 Faypoint Harlow 77p 17% | 2 Dunbolg Sharon 4/5F > 5 Jacktavern Susie 5/2 > 6 Knockard Joe 11/2 | ❌ | ✅ |
| 14:44 Youghal R7 | S2 297m | 2 Cunnigar Bubbles 120p 28% > 5 Yazia 107p 22% > 4 Marys Wisdom 90p 16% | 2 Cunnigar Bubbles 5/2 > 4 Marys Wisdom 9/4J > 5 Yazia 7/2 | ✅ | ✅ |
| 14:48 Newcastle R2 | A2 480m | 1 Good Teddy 115p 25% > 5 Swift King 108p 22% > 6 Droopys Blondie 102p 20% | 4 Opera Boy 14/1 > 1 Good Teddy 6/4F > 2 Drombeg Angel 10/3 | ❌ | ❌ |
| 14:58 Towcester R3 | A3 500m | 2 Ballymac Minella 125p 43% > 5 Flitwick Trigger 99p 25% > 3 Miss Newbury 88p 21% | 2 Ballymac Minella EvsF > 5 Flitwick Trigger 7/2 > 1 Wee Mac Kate 9/2 | ✅ | ✅ |
| 15:03 Youghal R8 | A7 480m | 3 Beanos Tiara 108p 27% > 6 Carefree Raven 94p 20% > 1 Whitty Mac 92p 20% | 6 Carefree Raven 5/2 > 3 Beanos Tiara 2/1F > 1 Whitty Mac 5/1 | ❌ | ✅ |
| 15:08 Newcastle R3 | A6 480m | 5 A Bit Of Ebony 107p 26% > 1 Vixons Eggshell 100p 22% > 3 Mcdara Julie 88p 18% | 1 Vixons Eggshell 7/4F > 3 Mcdara Julie 11/2 > 4 Lady Of Bebba 9/4 | ❌ | ✅ |
| 15:18 Towcester R4 | D3 270m | 3 Lion King 136p 42% > 2 Vicky Stanicky 98p 20% > 4 Graigues Downey 91p 17% | 2 Vicky Stanicky 4/1 > 5 Tyne View 9/2 > 3 Lion King 5/2J | ❌ | ✅ |
| 15:22 Youghal R9 | A4 480m | 3 Hollyhill Sienna 126p 33% > 2 Hillcrest Bandit 97p 18% > 5 Witches North 88p 16% | 3 Hollyhill Sienna 9/4F > 4 Slaneyside Anna 3/1 > 2 Hillcrest Bandit 4/1 | ✅ | ✅ |
| 15:38 Towcester R5 | B1 460m | 3 Toomevara Sheera 138p 42% > 5 Catunda Faye 110p 24% > 2 Brentfordpenguin 100p 19% | 2 Brentfordpenguin 7/4 > 5 Catunda Faye 9/2 > 1 Ballymac Dashel 15/2 | ❌ | ✅ |
| 15:41 Youghal R10 | A6 480m | 3 In A Moment 111p 27% > 5 Carefree Hoffa 104p 23% > 4 Dower Hurricane 95p 19% | 4 Dower Hurricane 5/2F > 3 In A Moment 3/1 > 2 In Jeopardy 11/4 | ❌ | ✅ |
| 15:48 Newcastle R5 | A5 480m | 6 Swift Becca 108p 25% > 4 Blackhouse Jean 102p 22% > 1 Hollyhope Lilly 85p 16% | 3 Cals Thunder 4/1 > 2 Wanted Bocko 3/1 > 4 Blackhouse Jean 6/1 | ❌ | ❌ |
| 15:58 Towcester R6 | S2 712m | 6 Ashway Marshy 143p 52% > 2 Ballycowen Lil 106p 25% > 4 Glencoe Queen 85p 16% | 2 Ballycowen Lil 3/1 > 3 Distant Dahlia 4/1 > 6 Ashway Marshy 7/2 | ❌ | ✅ |
| 15:59 Youghal R11 | A7 480m | 4 Caireal Gold 121p 31% > 6 Joyces Melody 112p 26% > 2 Lucky Steen 77p 13% | 3 Hollyhill Verona 4/1 > 2 Lucky Steen 5/1 > 4 Caireal Gold 15/8F | ❌ | ❌ |
| 16:18 Towcester R7 | D5 270m | 1 Grayroy Duke 120p 29% > 4 Sweet Blackbird 108p 23% > 2 Klassical Hoffa 103p 21% | 2 Klassical Hoffa EvsF > 6 Tolpuddleduchess 25/1 > 3 Gentleman Thief 2/1 | ❌ | ✅ |
| 16:18 Youghal R12 | A4 480m | 6 Witches Addis 112p 26% > 5 Serens Sonic 98p 20% > 3 Glenfinn Paddy 91p 17% | 5 Serens Sonic 2/1F > 6 Witches Addis 5/2 > 4 Ashville Gem 100/30 | ❌ | ✅ |
| 16:28 Newcastle R7 | A2 480m | 5 A Bit Of Betty 125p 29% > 1 Bonnie Sues Luck 120p 26% > 6 Wraysbury Shadow 104p 19% | 5 A Bit Of Betty 11/4 > 2 Greenwell Crazy 5/2F > 6 Wraysbury Shadow 10/3 | ✅ | ✅ |
| 16:37 Youghal R13 | A6 480m | 2 Witches Giza 123p 32% > 1 Slaheny Steeple 114p 27% > 3 Caireal Fire 81p 14% | 4 Canvas Gold 5/1 > 1 Slaheny Steeple 6/5F > 3 Caireal Fire 5/2 | ❌ | ❌ |
| 16:38 Towcester R8 | A8 500m | 3 Runlike Skippy 128p 41% > 4 Homebound Blanko 109p 28% > 6 Blue Sensation 81p 16% | 1 Sapphire Wolf 9/2 > 3 Runlike Skippy 2/1J > 4 Homebound Blanko 4/1 | ❌ | ❌ |
| 16:48 Newcastle R8 | A7 480m | 6 Strictly Vito 119p 31% > 1 Alnwick Abby 103p 23% > 5 Erebor 90p 17% | 2 Bullyz Boy 3/1 > 6 Strictly Vito 13/8F > 1 Alnwick Abby 9/2 | ❌ | ❌ |
| 16:58 Towcester R9 | B3 460m | 5 Loher Mag 118p 32% > 2 Romeo Big Shot 108p 26% > 3 Barbara 83p 16% | 6 Flitwick Del Boy 17/2 > 1 Salthill Joker 13/8F > 2 Romeo Big Shot 8/1 | ❌ | ❌ |
| 17:08 Newcastle R9 | A1 480m | 5 Elena The Best 152p 89% > 3 Slingshot Louie 48p 11% > 2 Zenith Tanju 0p 0% | 2 Zenith Tanju 4/5F > 5 Elena The Best 12/1 > 6 Zenith Duke 3/1 | ❌ | ✅ |
| 17:18 Towcester R10 | A5 500m | 1 Railwayclub Bob 98p 24% > 5 Adamant Hawk 98p 23% > 2 Dunbolg Grove 91p 21% | 5 Adamant Hawk 4/1 > 1 Railwayclub Bob 11/4 > 3 Unlikely Sadie 4/1 | ❌ | ✅ |
| 17:24 Newcastle R10 | A8 480m | 1 Brickkiln Matty 99p 27% > 5 Alnwick Louise 94p 25% > 2 In The Bunker 93p 24% | 3 Trusted Ally 11/8F > 5 Alnwick Louise 10/3 > 1 Brickkiln Matty 9/1 | ❌ | ❌ |
| 17:30 Central Park R1 | A2 491m | 2 Mydras Supreme 133p 32% > 1 Capel Icon 121p 25% > 6 Windsor Times 110p 20% | 2 Mydras Supreme 5/2 > 1 Capel Icon 6/5F > 3 Hot Jackie 6/1 | ✅ | ✅ |
| 17:36 Towcester R11 | A1 500m | 1 Roanna Sharp 117p 27% > 2 Cul Na Braithre 114p 25% > 6 Jazzy Soul 88p 15% | 1 Roanna Sharp 11/4F > 2 Cul Na Braithre 3/1 > 3 Dunbolg Formula 3/1 | ✅ | ✅ |
| 17:43 Newcastle R11 | A7 480m | 1 Woe Colette 105p 26% > 6 Lexis Bullet 92p 20% > 4 Blackhouse Bobby 92p 20% | 6 Lexis Bullet 13/2 > 4 Blackhouse Bobby 3/1 > 3 Wraysbury Pearl 11/10F | ❌ | ✅ |
| 17:47 Star Pelaw R1 | A2 435m | 5 Tromora Grace 129p 31% > 1 Popper Jon 114p 23% > 4 Mcdara Bella 108p 20% | 6 Mitches Marra 9/2 > 3 Tromora Sweetie 5/2 > 1 Popper Jon 13/8F | ❌ | ❌ |
| 17:50 Central Park R2 | D3 277m | 1 Princess Pipsie 113p 30% > 3 Scilly Willow 102p 24% > 2 Winnet The Pooh 88p 18% | 4 Insane Jonny 6/5F > 6 Harlequin Messi 11/2 > 2 Winnet The Pooh 15/2 | ❌ | ❌ |
| 17:55 Towcester R12 | D4 270m | 1 Miss Monaco 135p 37% > 4 Hitthelids Romeo 97p 18% > 6 St Edmunds Steve 96p 17% | 3 Septimus 4/1 > 1 Miss Monaco 5/2F > 6 St Edmunds Steve 4/1 | ❌ | ❌ |
| 18:01 Newcastle R12 | A5 480m | 4 Trinity Coco 97p 20% > 1 Fine By Me 97p 20% > 2 Trevorfoot 95p 19% | 1 Fine By Me 4/1 > 4 Trinity Coco 7/4F > 6 Strictly Alijaz 5/2 | ❌ | ✅ |
| 18:04 Star Pelaw R2 | OR 245m | 5 Westfield Sorrel 126p 63% > 2 Westfield Basil 85p 28% > 4 Lincoln Sonnet 29p 9% | 5 Westfield Sorrel EvsF > 2 Westfield Basil 7/2 > 4 Lincoln Sonnet 14/1 | ✅ | ✅ |
| 18:06 Hove R1 | A4 500m | 6 Millers Gem 106p 27% > 1 Clairekeith Jago 104p 26% > 4 Fastlane Reg 100p 24% | 1 Clairekeith Jago 5/4F > 2 Miss Internet 7/2 > 3 As Happy As Bryn 5/1 | ❌ | ✅ |
| 18:10 Central Park R3 | A3 491m | 3 Noire Bella 111p 29% > 2 Carrick Ole 92p 20% > 5 Notorious Sue 89p 19% | 2 Carrick Ole 10/11F > 3 Noire Bella 4/1 > 5 Notorious Sue 5/1 | ❌ | ✅ |
| 18:11 Doncaster R12 | OR 275m | 5 Vair Misinformed 36p 60% > 4 Caseys Oisin 16p 40% > 1 Hollyhill Sandy 0p 0% | 2 Lightfoot Elle 11/8F > 1 Hollyhill Sandy 9/2 > 3 Shots Fired 7/2 | ❌ | ❌ |
| 18:14 Monmore R13 | D4 264m | 3 Winterfield Dot 119p 37% > 1 Hawkfield Bionic 114p 33% > 6 Mucky Danno 96p 23% | 4 Fawntastic 17/2 > 3 Winterfield Dot 5/1 > 1 Hawkfield Bionic 5/4F | ❌ | ❌ |
| 18:20 Nottingham R1 | A3 500m | 4 Crafty Merino 118p 29% > 3 Darley Fatty 103p 21% > 1 Blackfriars Buzz 98p 19% | 5 After That 17/2 > 1 Blackfriars Buzz 14/1 > 6 Hillend Maise 5/1 | ❌ | ❌ |
| 18:21 Star Pelaw R3 | OR 245m | 1 Violets Girl 0p 0% > 2 Glengar Onyx 0p 0% > 3 Burgess Siun 0p 0% | 5 Jaydee Baby 9/4 > 6 Favourite Rogue 10/11F > 2 Glengar Onyx 5/1 | ❌ | ❌ |
| 18:26 Hove R2 | A11 500m | 3 Fwesh Julie Rose 99p 25% > 6 Reefer Madness 91p 22% > 2 Riambo Rocket 80p 18% | 6 Reefer Madness 5/6F > 3 Fwesh Julie Rose 6/1 > 1 Annie Eva Afta 15/2 | ❌ | ✅ |
| 18:29 Doncaster R13 | OR 275m | 6 Roanna Nena 115p 40% > 1 Grovenor Sophie 77p 19% > 3 No Dreamers 68p 16% | 3 No Dreamers 4/1 > 5 Mossend Brute 5/2 > 6 Roanna Nena EvsF | ❌ | ✅ |
| 18:30 Central Park R4 | OR 277m | 6 Swithins Woolie 118p 34% > 2 Nightingale Crew 100p 23% > 3 Crossbar 83p 17% | 6 Swithins Woolie 6/4 > 1 Deelish Lady 5/1 > 2 Nightingale Crew 11/8F | ✅ | ✅ |
| 18:34 Monmore R14 | OR 264m | 1 Chickys Sally 0p 0% > 2 Battery Jack 0p 0% > 4 Allowdale Risoto 0p 0% | 4 Allowdale Risoto 11/10F > 1 Chickys Sally 10/3 > 5 Cashin Alvin 10/3 | ❌ | ✅ |
| 18:38 Nottingham R2 | B4 480m | 1 Tally Ho Molly 145p 69% > 2 Dower Holly 76p 18% > 5 Mind The Dresser 62p 13% | 4 Vair Twinkletoes 6/4F > 1 Tally Ho Molly 4/1 > 6 Worra Babe 10/1 | ❌ | ❌ |
| 18:39 Star Pelaw R4 | A5 435m | 2 Am The Gaffer 122p 39% > 4 Catunda Leo 116p 35% > 3 Easy Kentucky 83p 18% | 3 Easy Kentucky 9/2 > 2 Am The Gaffer 6/5F > 1 Hells Babe 8/1 | ❌ | ✅ |
| 18:42 Romford R13 | A10 400m | 2 Noreason Jess 95p 23% > 3 Abel Mabel 92p 22% > 6 Fastlane Frankie 89p 21% | 2 Noreason Jess 4/1 > 3 Abel Mabel 9/2 > 6 Fastlane Frankie 9/2 | ✅ | ✅ |
| 18:46 Doncaster R14 | OR 483m | 6 Stitch Smurph 84p 41% > 5 Grumpy Jacko 72p 31% > 2 Corcass Ranger 50p 20% | 5 Grumpy Jacko 5/1 > 4 Sandwood Annie 11/2 > 6 Stitch Smurph 11/8F | ❌ | ✅ |
| 18:46 Hove R3 | A11 500m | 5 Gert Lush 95p 27% > 2 Spot On Cheeks 90p 25% > 3 Butterbridge Fiz 86p 23% | 5 Gert Lush 13/2 > 3 Butterbridge Fiz 6/5F > 1 Speed Time 5/1 | ✅ | ✅ |
| 18:50 Central Park R5 | OR 491m | 5 Droopys Weaver 141p 44% > 3 Insane Cuddles 112p 25% > 4 Butterbridge Seb 93p 17% | 3 Insane Cuddles 7/1 > 1 Stradbally Tj 9/4 > 5 Droopys Weaver 13/8F | ❌ | ✅ |
| 18:54 Monmore R15 | OR 480m | 2 Sams Magic 101p 34% > 4 Venetian Jojo 83p 24% > 6 Velvet Harper 57p 14% | 5 Magical Faye 14/1 > 1 Strike It Skye 2/5F > 2 Sams Magic 3/1 | ❌ | ❌ |
| 18:56 Star Pelaw R5 |  435m | 3 The Other Cruz 67p 46% > 2 Cockney Summer 28p 21% > 6 Savanabetgoodwin 24p 19% | 6 Savanabetgoodwin 4/11F > 1 Razldazl Barkley 9/4 > 3 The Other Cruz 7/1 | ❌ | ✅ |
| 18:58 Nottingham R3 | A6 500m | 6 Bub Huddy 126p 35% > 5 Bradley Banana 103p 23% > 2 Swift Cortez 68p 11% | 3 Platinum Lark 15/8F > 6 Bub Huddy 6/1 > 2 Swift Cortez 11/4 | ❌ | ❌ |
| 19:00 Thurles R1 | A5 480m | 6 Falcon Park 129p 36% > 1 Whizzing Meg 104p 22% > 5 My Mother Said 80p 14% | 3 Dafairatshinrone 29.62 > 2 Code Emily 2½ 29.79 > 1 Whizzing Meg hd 29.80 | ❌ | ❌ |
| 19:02 Romford R14 | A7 400m | 4 Dans Peach 123p 36% > 1 Tip Top Niamh 116p 31% > 6 Da Capsule 78p 15% | 6 Da Capsule 7/2 > 4 Dans Peach 15/8 > 5 Barkingmad Ozzie 14/1 | ❌ | ✅ |
| 19:04 Doncaster R15 | OR 450m | 2 Millhill May 135p 46% > 1 Tromora Cross 111p 29% > 6 Cockneys Zachery 54p 9% | 1 Tromora Cross 6/5F > 3 Redbrick Asp 5/1 > 6 Cockneys Zachery 5/1 | ❌ | ✅ |
| 19:06 Hove R4 | D1 285m | 5 Seefin Dot 125p 32% > 2 Millbank Buster 121p 30% > 4 Avarua Herbie 96p 18% | 2 Millbank Buster 9/4 > 4 Avarua Herbie 9/2 > 5 Seefin Dot 7/2 | ❌ | ✅ |
| 19:08 Yarmouth R1 | D2 277m | 6 Romantic Jack 134p 35% > 4 Nothing Less 98p 17% > 1 Two Slip Jigs 84p 13% | 5 Drombeg Lyra 9/2 > 3 Stormy Neymar 11/8F > 1 Two Slip Jigs 6/1 | ❌ | ❌ |
| 19:10 Central Park R6 | OR 277m | 6 Front Risk 136p 89% > 3 Stophers Spirit 30p 11% > 1 King Deano 0p 0% | 6 Front Risk 6/5 > 5 Proud Warrior 9/1 > 2 False Arrest 11/10F | ✅ | ✅ |
| 19:14 Monmore R16 | OR 480m | 5 Datona Vamoose 105p 47% > 2 Aero Tempo 89p 34% > 6 Vixons Fin 60p 19% | 6 Vixons Fin 2/5F > 2 Aero Tempo 7/2 > 3 Pappa Gallo 28/1 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Doncaster: previsto 6 Dark Eddie (125p, perfil Limpo) · venceu 2 Water Diviner · "middle, crowded first, led run-in"
- 11:01 Monmore: previsto 4 Tromora Diamond (138p, perfil Irregular) · venceu 1 Anglesey Lola · ""
- 11:34 Monmore: previsto 2 Tullymurry India (105p, perfil Limpo) · venceu 4 Aero Glengar · ""
- 11:43 Romford: previsto 4 Hollywood Hustle (104p, perfil Trombador) · venceu 6 Dontkidakidder · "early pace, wide, led run-up, held on"
- 11:54 Doncaster: previsto 1 Pulleen Princess (129p, perfil Irregular) · venceu 6 Footfield Nala · "wide, led run-in"
- 12:01 Romford: previsto 6 Holding Suzie (109p, perfil Limpo) · venceu 2 London Lights · "quick away, rails to middle, always led"
- 12:12 Doncaster: previsto 2 Limerick Boy (110p, perfil Irregular) · venceu 6 Keefill Bandit · "wide, challenged from third to led near line"
- 12:18 Romford: previsto 3 Pavilion Hoggie (126p, perfil Irregular) · venceu 1 Aminutetooten · "quick away, rails, always led"
- 12:59 Monmore: previsto 6 Alone All Alone (120p, perfil Irregular) · venceu 1 Freedom Spirit · ""
- 13:51 Monmore: previsto 4 Swift Jam (99p, perfil Irregular) · venceu 5 Tell Me Nova · "early pace, middle, led third"
- 14:26 Youghal: previsto 3 Come On Yvonne (118p, perfil Limpo) · venceu 6 Slaneyside Alex · "quick away, held on"
- 15:08 Newcastle: previsto 5 A Bit Of Ebony (107p, perfil Limpo) · venceu 1 Vixons Eggshell · "rails, led run-in"
- 15:38 Towcester: previsto 3 Toomevara Sheera (138p, perfil Limpo) · venceu 2 Brentfordpenguin · "rails to middle, early pace, soon led, won well"
- 15:48 Newcastle: previsto 6 Swift Becca (108p, perfil Irregular) · venceu 3 Cals Thunder · "led first"
- 16:18 Towcester: previsto 1 Grayroy Duke (120p, perfil Limpo) · venceu 2 Klassical Hoffa · ""
- 16:37 Youghal: previsto 2 Witches Giza (123p, perfil Limpo) · venceu 4 Canvas Gold · "very quick away, held on"
- 16:58 Towcester: previsto 5 Loher Mag (118p, perfil Irregular) · venceu 6 Flitwick Del Boy · "middle, quick away, slightly crowded first, led near line"
- 17:43 Newcastle: previsto 1 Woe Colette (105p, perfil Limpo) · venceu 6 Lexis Bullet · ""
- 17:47 Star Pelaw: previsto 5 Tromora Grace (129p, perfil Limpo) · venceu 6 Mitches Marra · ""
- 17:50 Central Park: previsto 1 Princess Pipsie (113p, perfil Limpo) · venceu 4 Insane Jonny · ""
- 18:06 Hove: previsto 6 Millers Gem (106p, perfil Limpo) · venceu 1 Clairekeith Jago · ""
- 18:11 Doncaster: previsto 5 Vair Misinformed (36p, perfil Irregular) · venceu 2 Lightfoot Elle · ""
- 18:20 Nottingham: previsto 4 Crafty Merino (118p, perfil Irregular) · venceu 5 After That · "crowded and led first"
- 18:21 Star Pelaw: previsto 1 Violets Girl (0p, perfil Sem dados) · venceu 5 Jaydee Baby · ""
- 19:00 Thurles: previsto 6 Falcon Park (129p, perfil Limpo) · venceu 3 Dafairatshinrone · ""
- 19:04 Doncaster: previsto 2 Millhill May (135p, perfil Limpo) · venceu 1 Tromora Cross · "rails to middle, very quick away, always led"
- 19:08 Yarmouth: previsto 6 Romantic Jack (134p, perfil Irregular) · venceu 5 Drombeg Lyra · ""
- 19:14 Monmore: previsto 5 Datona Vamoose (105p, perfil Irregular) · venceu 6 Vixons Fin · "early pace, crowded and led first, ran on well"
