# Relatório do dia 2026-12-19 — modelo novo-1l
Corridas analisadas: 219 · com resultado: 219 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **54/219 (25%)**
- Vencedor real estava no nosso top 3: **151/219 (69%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.83 de 3**
- Chance média que demos ao vencedor real: 20.7% (ao acaso seria ~17%) · log-loss 2.314 · Brier 0.929 (por corrida)
- Posição prevista do vencedor real: 1º: 54 · 2º: 53 · 3º: 44 · 4º: 28 · 5º: 28 · 6º: 12

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 205
- Favorito do mercado venceu: **99/205 (48%)** · nosso 1º venceu: **53/205 (26%)**
- Concordamos com o favorito em 73 corridas: venceu 30 (41%)
- Discordamos em 132: nosso 1º venceu 23 (17%) · o favorito venceu 69 (52%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **+79.3** (+39%) · favorito **+641.3** (+313%) · só nas discordâncias **-20.4**
- Log-loss no vencedor (menor = melhor): modelo 2.262 · mercado 1.529
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 192 | 7.5% | 21 | 11% |
| 10–15% | 234 | 12.5% | 30 | 13% |
| 15–20% | 195 | 17.3% | 36 | 18% |
| 20–30% | 252 | 24.4% | 60 | 24% |
| 30–100% | 167 | 43.8% | 42 | 25% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 46.02 | 38.70 | +7.33 | 42.63 | 34.18 |
| mspt | 15.79 | 15.07 | +0.72 | 15.37 | 14.73 |
| catpt | 10.93 | 10.45 | +0.48 | 10.55 | 10.33 |
| brtpt | 3.55 | 3.12 | +0.43 | 3.33 | 2.87 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 82 | 17 (21%) | 48 (59%) |
| Irregular | 107 | 30 (28%) | 71 (66%) |
| Trombador | 23 | 7 (30%) | 20 (87%) |
| Sem dados | 7 | 0 (0%) | 3 (43%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 205 | 102 | 1 | 67% |
| Pontos + Tempo concordam | 165 | 79 | 1 | 68% |
| Todos | 205 | 102 | 1 | 67% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 110 | 47 | 1 |
| 7 | 69 | 38 | 0 |
| 6 | 26 | 17 | 0 |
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
| 19:22 Romford | Padrão | 2 Nikkis Nut Job | 4 Lil Bo Beep | 62% | 6 | 5º | 1º | ❌ errou |
| 19:24 Doncaster | Padrão | 3 Coonough Scobie | 1 Caseys Jake | 78% | 8 | 5º | 6º | ✅ acertou |
| 19:24 Doncaster | Padrão | 4 Butterbride Fiz | 1 Caseys Jake | 69% | 8 | 2º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Essjay Whisper | 6 Ballycowen Harry | 82% | 7 | 2º | 3º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 5 Mystical Otis | 6 Ballycowen Harry | 77% | 6 | 1º | 3º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 4 Essjay Whisper | 1 Ryee | 74% | 7 | 2º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 5 Mystical Otis | 1 Ryee | 68% | 7 | 1º | 6º | ✅ acertou |
| 19:25 Yarmouth | Padrão | 3 Rapido Camilla | 1 Ryee | 51% | 7 | 4º | 6º | ✅ acertou |
| 19:30 Central Park | Padrão | 1 Coppice Dakota | 6 Barnfield Story | 87% | 8 | 5º | 4º | ❌ errou |
| 19:30 Central Park | Padrão | 3 Shes A Gooner | 6 Barnfield Story | 75% | 8 | 3º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 3 Cabra Kim | 2 Bull Run Beast | 76% | 8 | fora top3 | 4º | ❌ errou |
| 19:30 Thurles | Padrão | 3 Cabra Kim | 4 Self Propelled | 75% | 8 | fora top3 | 5º | ❌ errou |
| 19:30 Thurles | Padrão | 1 Tourniquet | 2 Bull Run Beast | 68% | 8 | 3º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 1 Tourniquet | 4 Self Propelled | 67% | 8 | 3º | 5º | ✅ acertou |
| 19:30 Thurles | Padrão | 6 Encanto | 2 Bull Run Beast | 67% | 8 | 1º | 4º | ✅ acertou |
| 19:30 Thurles | Padrão | 6 Encanto | 4 Self Propelled | 67% | 8 | 1º | 5º | ✅ acertou |
| 19:30 Thurles | Padrão | 5 Code Bella | 4 Self Propelled | 63% | 7 | 2º | 5º | ✅ acertou |
| 19:38 Nottingham | Padrão | 4 Hardy Bucko | 3 Mossrich Mossy | 74% | 8 | 4º | 3º | ❌ errou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 1 Blackrosepopcorn | 85% | 7 | 1º | 4º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 6 Cape Exile | 1 Blackrosepopcorn | 82% | 6 | 2º | 4º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 4 Blackrose Justin | 70% | 7 | 1º | 6º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 6 Cape Exile | 4 Blackrose Justin | 65% | 7 | 2º | 6º | ✅ acertou |
| 19:41 Yarmouth | Padrão | 2 Blackrose Blue | 5 Radical Bear | 61% | 7 | 1º | 3º | ✅ acertou |
| 19:42 Romford | Padrão | 1 Underground Ruby | 4 Bumble Gus | 67% | 6 | 3º | 2º | ❌ errou |
| 19:42 Romford | Padrão | 5 Lollipop Lucy | 4 Bumble Gus | 52% | 6 | 5º | 2º | ❌ errou |
| 19:45 Thurles | Padrão | 1 Cloneen Oscar | 4 Gealltanas Alex | 77% | 8 | 2º | 1º | ❌ errou |
| 19:45 Thurles | Padrão | 2 Try Again Ruby | 4 Gealltanas Alex | 71% | 8 | 4º | 1º | ❌ errou |
| 19:45 Thurles | Padrão | 5 Florida Major | 4 Gealltanas Alex | 59% | 7 | 3º | 1º | ❌ errou |
| 19:50 Central Park | Padrão | 3 Droopys Topnotch | 2 Quivers Cassie | 81% | 7 | 2º | 6º | ✅ acertou |
| 19:50 Mullingar | Padrão | 6 Horseleap Lilly | 3 Creevy Sparrow | 76% | 8 | 1º | 6º | ✅ acertou |
| 19:50 Mullingar | Padrão | 1 Granree Janey | 3 Creevy Sparrow | 72% | 8 | 4º | 6º | ✅ acertou |
| 19:54 Monmore | Padrão | 6 Whisky Hunter | 4 Cashin Nell | 84% | 8 | 5º | 1º | ❌ errou |
| 19:55 Sheffield | Padrão | 3 Superb Morning | 5 Blue Danube | 86% | 7 | 4º | 3º | ❌ errou |
| 19:57 Limerick | Padrão | 5 Roscomroe Ruban | 6 Kitmins Rian | 85% | 8 | 3º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 2 Asiam Awesome | 6 Kitmins Rian | 82% | 8 | 5º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 3 Tyrap Duke | 6 Kitmins Rian | 79% | 8 | 1º | 6º | ✅ acertou |
| 19:57 Limerick | Padrão | 5 Roscomroe Ruban | 4 Rockmount Kismet | 67% | 8 | 3º | 2º | ❌ errou |
| 19:57 Limerick | Padrão | 3 Tyrap Duke | 4 Rockmount Kismet | 58% | 7 | 1º | 2º | ✅ acertou |
| 20:00 Lifford | Padrão | 5 Margan Minnie | 1 Bit Of Cheddar | 66% | 8 | 5º | 4º | ❌ errou |
| 20:00 Thurles | Padrão | 3 Carneys Firmino | 6 Beat The Chasers | 83% | 7 | 5º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 4 Giddyup Cash | 6 Beat The Chasers | 81% | 7 | 2º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 5 Rathfalla Swift | 6 Beat The Chasers | 78% | 7 | 1º | 6º | ✅ acertou |
| 20:00 Thurles | Padrão | 2 Tonagha Cabra | 6 Beat The Chasers | 76% | 7 | 4º | 6º | ✅ acertou |
| 20:01 Tralee | Padrão | 1 Supersonic Pete | 6 Oak Cabra | 68% | 8 | 2º | 3º | ✅ acertou |
| 20:02 Romford | Padrão | 4 Underground Bell | 1 Nylas Dancer | 84% | 8 | 3º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 5 Run Away Terry | 1 Nylas Dancer | 81% | 8 | 2º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 2 Blackrose Ruth | 1 Nylas Dancer | 74% | 8 | 5º | 6º | ✅ acertou |
| 20:02 Romford | Padrão | 4 Underground Bell | 6 Yahoo Elsie | 64% | 8 | 3º | 4º | ✅ acertou |
| 20:02 Romford | Padrão | 5 Run Away Terry | 6 Yahoo Elsie | 59% | 8 | 2º | 4º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 5 Ever So Cheerio | 90% | 7 | 1º | 5º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 4 Distant Rover | 80% | 7 | 1º | 6º | ✅ acertou |
| 20:10 Central Park | Padrão | 3 Ballymac Blanco | 1 Slaneyside Ross | 80% | 7 | 1º | 4º | ✅ acertou |
| 20:14 Monmore | Padrão | 1 Anglesey Milo | 5 Droopys Pioneer | 91% | 7 | 2º | 5º | ✅ acertou |
| 20:14 Monmore | Padrão | 2 Moanteen Hatton | 5 Droopys Pioneer | 79% | 6 | 6º | 5º | ❌ errou |
| 20:14 Monmore | Padrão | 1 Anglesey Milo | 6 Lincoln Impact | 79% | 8 | 2º | 4º | ✅ acertou |
| 20:15 Thurles | Padrão | 3 Cabra Kostas | 5 Bull Run Red | 86% | 8 | 2º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 3 Cabra Kostas | 1 Tonagha Whiskey | 82% | 8 | 2º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 2 Giddyup Dash | 5 Bull Run Red | 77% | 8 | 3º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 2 Giddyup Dash | 1 Tonagha Whiskey | 71% | 7 | 3º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 4 Millsy | 5 Bull Run Red | 71% | 7 | 4º | 5º | ✅ acertou |
| 20:15 Thurles | Padrão | 4 Millsy | 1 Tonagha Whiskey | 64% | 6 | 4º | 6º | ✅ acertou |
| 20:15 Thurles | Padrão | 6 Lonesome Day | 1 Tonagha Whiskey | 57% | 6 | 1º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 4 Some Bassett | 5 Bawn Noah | 85% | 8 | 5º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 2 Bold | 5 Bawn Noah | 83% | 8 | 3º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 1 Knockmant Luna | 5 Bawn Noah | 83% | 8 | 4º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 6 Wee Ava | 5 Bawn Noah | 81% | 8 | 2º | 6º | ✅ acertou |
| 20:20 Mullingar | Padrão | 2 Bold | 3 Gallant Oscar | 78% | 8 | 3º | 1º | ❌ errou |
| 20:20 Mullingar | Padrão | 6 Wee Ava | 3 Gallant Oscar | 74% | 8 | 2º | 1º | ❌ errou |
| 20:20 Mullingar | Padrão | 3 Gallant Oscar | 5 Bawn Noah | 59% | 8 | 1º | 6º | ✅ acertou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 3 Ten Pound | 84% | 8 | 3º | 2º | ❌ errou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 1 Hollywood Lilly | 75% | 8 | 3º | 1º | ❌ errou |
| 20:22 Romford | Padrão | 2 Derrygrath Lisa | 4 Swabys Romily | 69% | 8 | 3º | 4º | ✅ acertou |
| 20:22 Romford | Padrão | 1 Hollywood Lilly | 3 Ten Pound | 63% | 7 | 1º | 2º | ✅ acertou |
| 20:30 Central Park | Padrão | 3 Donishall Sam | 5 Danas Star | 76% | 8 | 4º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 2 Rosmult Shorty | 81% | 8 | 5º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 5 Gunters Charlie | 77% | 8 | 5º | 2º | ❌ errou |
| 20:30 Thurles | Padrão | 3 Cabra Keiser | 1 Bull Run Buggy | 73% | 8 | 5º | 4º | ❌ errou |
| 20:30 Thurles | Padrão | 4 Enchanted Diva | 2 Rosmult Shorty | 65% | 7 | 6º | 3º | ❌ errou |
| 20:30 Thurles | Padrão | 5 Gunters Charlie | 2 Rosmult Shorty | 56% | 8 | 2º | 3º | ✅ acertou |
| 20:31 Tralee | Padrão | 3 Steeple Rd Enoch | 1 Ballinabola Tom | 61% | 8 | 3º | 5º | ✅ acertou |
| 20:40 Waterford | Padrão | 4 Rastafari Rafa | 5 Rains Trev | 75% | 8 | 1º | 3º | ✅ acertou |
| 20:40 Waterford | Padrão | 4 Rastafari Rafa | 6 Mystical Ranger | 58% | 8 | 1º | 2º | ✅ acertou |
| 20:42 Romford | Padrão | 1 Crossfield Jazz | 6 Four Votes | 69% | 7 | 3º | 2º | ❌ errou |
| 20:42 Romford | Padrão | 2 Paradise Clover | 6 Four Votes | 68% | 8 | 6º | 2º | ❌ errou |
| 20:42 Romford | Padrão | 1 Crossfield Jazz | 5 Klassical Emily | 68% | 8 | 3º | 5º | ✅ acertou |
| 20:42 Romford | Padrão | 4 Hollywood Samba | 5 Klassical Emily | 59% | 8 | 1º | 5º | ✅ acertou |
| 20:45 Lifford | Padrão | 2 Dilly Mac Best | 6 Lotus Regie | 81% | 8 | 5º | 3º | ❌ errou |
| 20:45 Lifford | Padrão | 4 On The Wire | 6 Lotus Regie | 80% | 8 | 1º | 3º | ✅ acertou |
| 20:45 Lifford | Padrão | 2 Dilly Mac Best | 3 False Statement | 71% | 8 | 5º | 4º | ❌ errou |
| 20:45 Lifford | Padrão | 4 On The Wire | 3 False Statement | 70% | 8 | 1º | 4º | ✅ acertou |
| 20:46 Hove | Padrão | 5 Drive On Annie | 3 Spot On Bodge It | 82% | 8 | 4º | 2º | ❌ errou |
| 20:46 Hove | Padrão | 5 Drive On Annie | 1 Crohane Pearl | 71% | 8 | 4º | 1º | ❌ errou |
| 20:50 Dundalk | Padrão | 3 Drumlough Flyer | 2 Freshly Squeezed | 70% | 7 | 3º | 5º | ✅ acertou |
| 20:50 Dundalk | Padrão | 4 Ravenswood Boss | 2 Freshly Squeezed | 62% | 7 | 6º | 5º | ❌ errou |
| 20:51 Limerick | Padrão | 3 Private Lola | 1 Rallying Solo | 60% | 8 | 1º | 3º | ✅ acertou |
| 21:00 Lifford | Padrão | 4 Darraghs Dreamer | 3 More Porter | 67% | 8 | 1º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 6 Ardrahan Hotspot | 83% | 8 | 1º | 5º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 6 Ardrahan Hotspot | 80% | 8 | 3º | 5º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 1 Hunca Munca | 79% | 8 | 1º | 4º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 1 Hunca Munca | 76% | 7 | 3º | 4º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 2 Millridge Mac | 74% | 8 | 1º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 5 Ardrahan Tilly | 2 Millridge Mac | 70% | 8 | 3º | 6º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 5 Ardrahan Tilly | 54% | 8 | 1º | 3º | ✅ acertou |
| 21:01 Tralee | Padrão | 3 Hype Reaction | 4 Millridge Ciri | 53% | 7 | 1º | 2º | ✅ acertou |
| 21:05 Dundalk | Padrão | 3 Hearsay | 5 Cullmac Roney | 82% | 6 | fora top3 | 3º | ❌ errou |
| 21:05 Dundalk | Padrão | 3 Hearsay | 4 Kilcarn Scobie | 79% | 6 | fora top3 | 1º | ❌ errou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 5 Bogger Callie | 93% | 7 | 1º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 3 Connemara Lady | 5 Bogger Callie | 85% | 7 | 3º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 2 Tubber Ace | 85% | 8 | 1º | 2º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 4 Town Kitten | 5 Bogger Callie | 83% | 8 | 4º | 5º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 1 Fahrenheit Jess | 6 Magical Be Nifty | 80% | 7 | 1º | 6º | ✅ acertou |
| 21:06 Shelbourne Park | Padrão | 6 Magical Be Nifty | 5 Bogger Callie | 78% | 7 | 6º | 5º | ❌ errou |
| 21:10 Waterford | Padrão | 3 Rosegarland Mist | 1 Yellow Miley | 87% | 8 | 1º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 1 Yellow Miley | 85% | 8 | 3º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 5 Slaneyside Alan | 1 Yellow Miley | 84% | 8 | 2º | 6º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 6 Esmonde Ekitike | 77% | 8 | 3º | 5º | ✅ acertou |
| 21:10 Waterford | Padrão | 3 Rosegarland Mist | 2 Knockdrinna Cara | 72% | 8 | 1º | 4º | ✅ acertou |
| 21:10 Waterford | Padrão | 4 Barnahask Bruce | 2 Knockdrinna Cara | 70% | 7 | 3º | 4º | ✅ acertou |
| 21:10 Waterford | Padrão | 5 Slaneyside Alan | 2 Knockdrinna Cara | 68% | 7 | 2º | 4º | ✅ acertou |
| 21:14 Monmore | Padrão | 1 Early Tiger | 2 Adelinesfirstdog | 77% | 6 | 1º | 2º | ✅ acertou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 2 Adelinesfirstdog | 73% | 6 | 5º | 2º | ❌ errou |
| 21:14 Monmore | Padrão | 1 Early Tiger | 6 Dubliners Flyer | 64% | 7 | 1º | 3º | ✅ acertou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 6 Dubliners Flyer | 58% | 8 | 5º | 3º | ❌ errou |
| 21:14 Monmore | Padrão | 5 Ballymac Odin | 3 Speedy Teddy Mac | 54% | 8 | 5º | 4º | ❌ errou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 2 Whizzing Daisy | 78% | 6 | 5º | 3º | ❌ errou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 2 Whizzing Daisy | 75% | 6 | 2º | 3º | ✅ acertou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 3 Cash Out Lad | 74% | 8 | 5º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 1 Cabra Katara | 6 Rathfalla Salah | 71% | 8 | 5º | 4º | ❌ errou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 3 Cash Out Lad | 71% | 8 | 2º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 6 Rathfalla Salah | 67% | 8 | 2º | 4º | ✅ acertou |
| 21:15 Thurles | Padrão | 4 Holiday Molly | 5 Whizzing Johnny | 62% | 7 | 2º | 1º | ❌ errou |
| 21:15 Thurles | Padrão | 5 Whizzing Johnny | 3 Cash Out Lad | 60% | 8 | 1º | 6º | ✅ acertou |
| 21:15 Thurles | Padrão | 6 Rathfalla Salah | 3 Cash Out Lad | 54% | 6 | 4º | 6º | ✅ acertou |
| 21:20 Dundalk | Padrão | 3 Kilcarn Chloe | 6 Coolemount Blaze | 79% | 7 | 1º | 4º | ✅ acertou |
| 21:20 Dundalk | Padrão | 1 New Caledonia | 6 Coolemount Blaze | 75% | 8 | 3º | 4º | ✅ acertou |
| 21:20 Dundalk | Padrão | 5 Drumnafern Balor | 6 Coolemount Blaze | 74% | 7 | 6º | 4º | ❌ errou |
| 21:22 Romford | Padrão | 1 Easy Flossy | 4 Hams Twin Turbo | 76% | 6 | 5º | 3º | ❌ errou |
| 21:22 Romford | Padrão | 2 Bee Inmy Bonnet | 4 Hams Twin Turbo | 74% | 6 | 4º | 3º | ❌ errou |
| 21:22 Romford | Padrão | 1 Easy Flossy | 3 Gothic Apache | 70% | 6 | 5º | 2º | ❌ errou |
| 21:22 Romford | Padrão | 2 Bee Inmy Bonnet | 3 Gothic Apache | 68% | 6 | 4º | 2º | ❌ errou |
| 21:22 Romford | Padrão | 5 Droopys Chef | 4 Hams Twin Turbo | 65% | 7 | 1º | 3º | ✅ acertou |
| 21:22 Romford | Padrão | 3 Gothic Apache | 4 Hams Twin Turbo | 57% | 6 | 2º | 3º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 117/219

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 4 (33%) | 10 (83%) |
| Cork | 6 | 2 (33%) | 5 (83%) |
| Doncaster | 19 | 4 (21%) | 15 (79%) |
| Dundalk | 7 | 4 (57%) | 4 (57%) |
| Hove | 10 | 2 (20%) | 9 (90%) |
| Lifford | 7 | 1 (14%) | 5 (71%) |
| Limerick | 6 | 2 (33%) | 6 (100%) |
| Monmore | 22 | 7 (32%) | 14 (64%) |
| Mullingar | 6 | 3 (50%) | 5 (83%) |
| Newcastle | 10 | 1 (10%) | 5 (50%) |
| Nottingham | 10 | 1 (10%) | 5 (50%) |
| Romford | 21 | 4 (19%) | 13 (62%) |
| Sheffield | 8 | 1 (12%) | 7 (88%) |
| Shelbourne Park | 5 | 1 (20%) | 2 (40%) |
| Star Pelaw | 13 | 3 (23%) | 10 (77%) |
| Thurles | 10 | 1 (10%) | 6 (60%) |
| Towcester | 12 | 3 (25%) | 9 (75%) |
| Tralee | 7 | 1 (14%) | 1 (14%) |
| Waterford | 7 | 4 (57%) | 6 (86%) |
| Yarmouth | 8 | 2 (25%) | 6 (75%) |
| Youghal | 13 | 3 (23%) | 8 (62%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 245 | 4 | 3 (75%) | 3 (75%) |
| 264 | 8 | 2 (25%) | 5 (62%) |
| 270 | 3 | 0 (0%) | 2 (67%) |
| 275 | 7 | 2 (29%) | 5 (71%) |
| 277 | 5 | 3 (60%) | 3 (60%) |
| 280 | 1 | 0 (0%) | 1 (100%) |
| 285 | 2 | 0 (0%) | 2 (100%) |
| 297 | 8 | 2 (25%) | 4 (50%) |
| 302 | 2 | 1 (50%) | 2 (100%) |
| 320 | 1 | 0 (0%) | 0 (0%) |
| 366 | 6 | 3 (50%) | 3 (50%) |
| 400 | 19 | 4 (21%) | 11 (58%) |
| 435 | 8 | 0 (0%) | 6 (75%) |
| 450 | 9 | 1 (11%) | 7 (78%) |
| 460 | 3 | 1 (33%) | 2 (67%) |
| 462 | 6 | 1 (17%) | 5 (83%) |
| 480 | 71 | 14 (20%) | 43 (61%) |
| 483 | 3 | 1 (33%) | 3 (100%) |
| 491 | 7 | 2 (29%) | 6 (86%) |
| 500 | 27 | 6 (22%) | 21 (78%) |
| 503 | 3 | 3 (100%) | 3 (100%) |
| 521 | 3 | 1 (33%) | 2 (67%) |
| 526 | 2 | 0 (0%) | 1 (50%) |
| 549 | 1 | 1 (100%) | 1 (100%) |
| 575 | 2 | 0 (0%) | 2 (100%) |
| 590 | 1 | 0 (0%) | 1 (100%) |
| 630 | 1 | 1 (100%) | 1 (100%) |
| 664 | 2 | 0 (0%) | 2 (100%) |
| 668 | 1 | 1 (100%) | 1 (100%) |
| 684 | 1 | 1 (100%) | 1 (100%) |
| 695 | 1 | 0 (0%) | 1 (100%) |
| 712 | 1 | 0 (0%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 3 de 669 (0%)
  - médio: 0 de 277 (0%)
  - alto: 0 de 47 (0%)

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
| 19:14 Star Pelaw R6 | OR 245m | 6 Foulkscourt Bono 124p 63% > 3 Kilshenane Diva 72p 22% > 1 Fruity Flyer 50p 14% | 6 Foulkscourt Bono 4/5F > 4 Singalong Hazel 7/2 > 1 Fruity Flyer 16/1 | ✅ | ✅ |
| 19:15 Thurles R2 | A1 521m | 4 Coolroo Jet 65p 31% > 6 Code Dakota 48p 22% > 3 Gortkelly Love 22p 13% | 4 Coolroo Jet 31.27 > 2 Oriental Moon ½ 31.30 > 5 Group Silverstar 1 31.37 | ✅ | ✅ |
| 19:18 Nottingham R4 | A2 500m | 4 Worra Cuddle 128p 31% > 2 Mongys Tiger 126p 30% > 3 Saleen Swan 87p 14% | 2 Mongys Tiger 7/2 > 5 Hollyhill Bullet 13/2 > 1 Ballymac Otti 6/1 | ❌ | ✅ |
| 19:22 Romford R15 | A3 400m | 1 Pin Point 108p 27% > 6 Kilara Zach 107p 27% > 3 Good Striker 90p 19% | 4 Lil Bo Beep 4/1 > 6 Kilara Zach 4/1 > 1 Pin Point 4/1 | ❌ | ❌ |
| 19:24 Doncaster R16 | OR 450m | 5 Terrys Belle 110p 34% > 6 Grovenor Ozzy 93p 24% > 3 Coonough Scobie 80p 19% | 6 Grovenor Ozzy 11/10F > 4 Butterbride Fiz 11/4 > 5 Terrys Belle 9/2 | ❌ | ✅ |
| 19:25 Sheffield R1 | A2 500m | 4 Honour Vacation 128p 36% > 2 Slippy Keith 109p 24% > 5 Honour Secret 84p 15% | 2 Slippy Keith 6/4F > 4 Honour Vacation 9/4 > 3 Small Fun 5/1 | ❌ | ✅ |
| 19:25 Yarmouth R2 | A4 462m | 4 Essjay Whisper 128p 33% > 5 Mystical Otis 113p 25% > 3 Rapido Camilla 77p 12% | 5 Mystical Otis 3/1 > 4 Essjay Whisper 9/4F > 6 Ballycowen Harry 7/1 | ❌ | ✅ |
| 19:26 Hove R5 | OR 500m | 3 Blanca Bullet 152p 64% > 1 Ballydoyle Eile 81p 16% > 5 Burrows Fizz 81p 15% | 5 Burrows Fizz 10/3 > 1 Ballydoyle Eile 11/4 > 2 Clairkeith Candy 9/1 | ❌ | ✅ |
| 19:30 Central Park R7 | OR 491m | 1 Coppice Dakota 123p 51% > 3 Shes A Gooner 83p 23% > 2 Gothic Abbess 59p 14% | 2 Gothic Abbess 4/1 > 5 Punk Rock Rose 8/1 > 3 Shes A Gooner 15/8F | ❌ | ✅ |
| 19:30 Thurles R3 | A5 480m | 3 Cabra Kim 112p 28% > 1 Tourniquet 92p 19% > 6 Encanto 91p 18% | 6 Encanto 29.33 > 5 Code Bella ½ 29.36 > 1 Tourniquet 5 29.71 | ❌ | ✅ |
| 19:31 Star Pelaw R7 | D2 245m | 6 Mitches Cocker 133p 36% > 5 Statsman 101p 19% > 4 Lucy Jay 82p 13% | 6 Mitches Cocker 2/1F > 4 Lucy Jay 14/1 > 3 Meenagh Milan 9/4 | ✅ | ✅ |
| 19:34 Monmore R17 | OR 630m | 1 Beatties Shelby 102p 71% > 6 Ballymac Axel 30p 17% > 5 Gruszka 16p 13% | 1 Beatties Shelby 5/6F > 6 Ballymac Axel 11/10 > 3 Rallying Cash 14/1 | ✅ | ✅ |
| 19:35 Waterford R1 | ON2 480m | 1 Bogger Phoebe 0p 0% > 2 Crunchy Roll 0p 0% > 3 Bowes Hill Syd 0p 0% | 4 Hollywell Swift 5/2 > 5 Toker Claire 2/1 > 2 Crunchy Roll 3/1 | ❌ | ❌ |
| 19:38 Nottingham R5 | A1 500m | 4 Hardy Bucko 135p 36% > 5 Wynwuff 101p 18% > 2 Judes Law 89p 14% | 2 Judes Law 7/2 > 1 Bandit Outlaw 8/1 > 3 Mossrich Mossy 9/2 | ❌ | ✅ |
| 19:39 Limerick R1 | A4 526m | 3 Knockbawn Lizzie 16p 18% > 1 Bling Bling Mint 15p 18% > 2 Bright Malachi 12p 17% | 1 Bling Bling Mint 31.91 > 3 Knockbawn Lizzie 2 32.05 > 5 Fast Fit Holly 3 32.26 | ❌ | ✅ |
| 19:40 Sheffield R2 | D4 280m | 3 Dromrich Penny 132p 42% > 1 Ronpauls Lass 98p 21% > 2 Drumdoit Sarabi 91p 18% | 1 Ronpauls Lass EvsF > 5 Hardy Devil 6/1 > 2 Drumdoit Sarabi 4/1 | ❌ | ✅ |
| 19:41 Yarmouth R3 | D3 277m | 2 Blackrose Blue 124p 33% > 6 Cape Exile 113p 26% > 5 Radical Bear 103p 21% | 2 Blackrose Blue 15/8 > 6 Cape Exile 11/10F > 5 Radical Bear 4/1 | ✅ | ✅ |
| 19:42 Doncaster R17 | OR 450m | 5 Keefill Bingo 64p 47% > 6 Caseys Jarod 35p 26% > 3 Kuma Safran 0p 13% | 5 Keefill Bingo 6/4 > 3 Kuma Safran 7/2 > 2 Droopys Role 5/6F | ✅ | ✅ |
| 19:42 Romford R16 | A5 400m | 1 Underground Ruby 102p 26% > 2 Kingsroad Rocket 99p 25% > 3 My Sweet Boy 92p 22% | 3 My Sweet Boy 7/1 > 4 Bumble Gus 11/2 > 1 Underground Ruby 11/10F | ❌ | ✅ |
| 19:45 Lifford R1 | S4 297m | 3 Eager Marty 128p 39% > 1 Feret Jet 113p 29% > 5 Dungannon Harry 94p 20% | 5 Dungannon Harry 17.61 > 6 Lacken Eagle 2½ 17.78 > 3 Eager Marty 2¾ 17.98 | ❌ | ✅ |
| 19:45 Thurles R4 | A4 480m | 6 Oh There Joy 112p 29% > 1 Cloneen Oscar 112p 29% > 2 Try Again Ruby 96p 21% | 4 Gealltanas Alex 29.14 > 1 Cloneen Oscar ½ 29.17 > 5 Florida Major 3 29.38 | ❌ | ❌ |
| 19:46 Hove R6 | A1 500m | 1 Droopys Invent 150p 87% > 4 No Jockey Needed 56p 13% > 2 Carrigoon Milo 0p 0% | 1 Droopys Invent 13/8F > 3 Dereks Legend 11/1 > 2 Carrigoon Milo 3/1 | ✅ | ✅ |
| 19:46 Tralee R1 | A9 480m | 3 Oh No Bonnie 44p 100% > 1 Ardrahan Hi Way 0p 0% > 2 Confident Tara 0p 0% | 4 West Milford 4/6F > 1 Ardrahan Hi Way EVS > 5 Tan Hill Taylor 2/1 | ❌ | ❌ |
| 19:50 Central Park R8 | OR 664m | 3 Droopys Topnotch 102p 73% > 2 Quivers Cassie 30p 17% > 1 Bluebells Looker 0p 10% | 1 Bluebells Looker 2/9F > 3 Droopys Topnotch 9/2 > 5 Poppadom Tom 16/1 | ❌ | ✅ |
| 19:50 Dundalk R1 | S2 366m | 4 Hallies Ozark 123p 45% > 5 Noahs Cashout 83p 20% > 3 Marks Mystery 79p 19% | 2 Gizmo Rocky 21.60 > 5 Noahs Cashout 1½ 21.70 > 6 Darraghs Cashout 1¾ 21.83 | ❌ | ❌ |
| 19:50 Mullingar R1 | A4 480m | 6 Horseleap Lilly 116p 29% > 1 Granree Janey 105p 23% > 4 Thin Izzy 99p 20% | 6 Horseleap Lilly 5/4 > 5 Clonkeen Rob 4/1 > 2 Ratava EvsF | ✅ | ✅ |
| 19:50 Waterford R2 | A3 503m | 1 Fagans Bianco 26p 24% > 3 Rains Benny Boy 16p 20% > 2 Banagher Angie 16p 19% | 1 Fagans Bianco EvsF > 4 Gymstar Jimball 2/1 > 5 Almighty Pete 5/2 | ✅ | ✅ |
| 19:51 Star Pelaw R8 | OR 590m | 5 Wanganui Wanda 103p 56% > 3 Triple Upgrade 63p 25% > 1 Fruity Helper 24p 12% | 3 Triple Upgrade 4/6F > 6 Droopys Verdict 9/2 > 1 Fruity Helper 8/1 | ❌ | ✅ |
| 19:53 Cork R1 | ON3 480m | 3 Lemon Lors 119p 28% > 1 Rosstemple Ted 108p 22% > 6 Pink Pony Pup 98p 18% | 3 Lemon Lors 4/5F > 2 Ferryforth Flora 10/1 > 1 Rosstemple Ted 3/1 | ✅ | ✅ |
| 19:54 Monmore R18 | OR 480m | 6 Whisky Hunter 135p 51% > 1 Son Of Athena 73p 15% > 2 Aero Hope 62p 12% | 4 Cashin Nell 9/2 > 3 Velvet Isabelle 10/1 > 1 Son Of Athena 6/5F | ❌ | ❌ |
| 19:55 Sheffield R3 | A1 500m | 3 Superb Morning 150p 58% > 2 Good Molly 88p 17% > 1 Swift Mega 84p 16% | 1 Swift Mega 11/4 > 4 Coleridge Rudi 11/2 > 5 Blue Danube 6/1 | ❌ | ✅ |
| 19:57 Limerick R2 | A3 480m | 5 Roscomroe Ruban 117p 31% > 2 Asiam Awesome 107p 26% > 3 Tyrap Duke 98p 21% | 3 Tyrap Duke 28.85 > 4 Rockmount Kismet 3 29.06 > 5 Roscomroe Ruban 1½ 29.16 | ❌ | ✅ |
| 19:58 Doncaster R18 | OR 483m | 3 Droopys Trigger 129p 48% > 2 Snazzy Bolger 99p 27% > 4 Headford Asher 66p 14% | 3 Droopys Trigger 5/1 > 5 Magical Supreme 2/1 > 2 Snazzy Bolger 6/4F | ✅ | ✅ |
| 19:58 Nottingham R6 | A2 500m | 4 Jet Gunner 131p 35% > 2 Platinumsunshine 97p 18% > 3 Pennylane Ya Ya 90p 15% | 2 Platinumsunshine 2/1F > 3 Pennylane Ya Ya 7/2 > 6 Maree Solano 11/2 | ❌ | ✅ |
| 19:59 Yarmouth R4 | A3 462m | 5 Hunsdon Major 143p 45% > 4 Laugh Alot 117p 26% > 2 Ashwood Tuono 71p 11% | 4 Laugh Alot 6/5F > 3 Moneypoint Band 3/1 > 2 Ashwood Tuono 9/2 | ❌ | ✅ |
| 20:00 Lifford R2 | A3 480m | 2 Train Magic 108p 30% > 6 Youanmeboth 94p 23% > 3 Neon Storm 82p 18% | 3 Neon Storm 28.83 > 6 Youanmeboth 6¾ 29.30 > 4 False Deal 2½ 29.48 | ❌ | ✅ |
| 20:00 Thurles R5 | A4 480m | 3 Carneys Firmino 114p 29% > 4 Giddyup Cash 106p 25% > 5 Rathfalla Swift 97p 21% | 5 Rathfalla Swift 28.83 > 4 Giddyup Cash 5 29.18 > 1 Ballymackie hd 29.19 | ❌ | ✅ |
| 20:01 Tralee R2 | S6 297m | 5 Ballyverry Fly 135p 50% > 4 Toremore Iris 95p 23% > 1 Supersonic Pete 86p 19% | 2 Imported 2/1 > 1 Supersonic Pete 4/1 > 6 Oak Cabra 4/1 | ❌ | ❌ |
| 20:02 Romford R17 | A11 400m | 4 Underground Bell 106p 29% > 5 Run Away Terry 94p 23% > 6 Yahoo Elsie 76p 16% | 3 Pouldarrig Beaut 10/3 > 5 Run Away Terry 9/2 > 4 Underground Bell 11/8F | ❌ | ❌ |
| 20:03 Shelbourne Park R1 | A1 480m | 1 Bricken Sober 107p 36% > 2 Dippy 101p 32% > 4 Omey Fog 67p 16% | 2 Dippy 4/1 > 1 Bricken Sober 7/4F > 5 Ballintine Wild 4/1 | ❌ | ✅ |
| 20:05 Dundalk R2 | S5 366m | 6 Country Hunter 104p 31% > 3 Bruces Cure 103p 30% > 5 Blueview Ruby 98p 27% | 1 Swift Zachery 22.05 > 2 Quare Battle 1¾ 22.17 > 4 Wichita Star ¾ 22.22 | ❌ | ❌ |
| 20:05 Mullingar R2 | ON2 480m | 1 Micklem Nando 0p 0% > 2 Hanstown Dion 0p 0% > 3 Flutter Fairy 0p 0% | 3 Flutter Fairy 1/2F > 6 Gorgina 6/4 > 2 Hanstown Dion 2/1 | ❌ | ✅ |
| 20:06 Hove R7 | OR 500m | 4 Burrows Charm 122p 47% > 1 Avarua Zlatan 103p 33% > 3 Tea For Me 52p 12% | 1 Avarua Zlatan 4/6F > 5 Blarney Roy 5/1 > 3 Tea For Me 4/1 | ❌ | ✅ |
| 20:08 Cork R2 | ON3 480m | 5 Sportsmans Dice 145p 39% > 3 Clongeel Galaxy 123p 25% > 4 Mylasthurrah 100p 16% | 3 Clongeel Galaxy 6/4J > 1 Citizen Singer 3/1 > 2 Ferryforth Grace 3/1 | ❌ | ✅ |
| 20:08 Waterford R3 | ON2 480m | 3 Pappys Peregrine 149p 44% > 4 Bogger Chappie 100p 16% > 6 Here Comes Ace 94p 14% | 4 Bogger Chappie 2/1 > 1 Geneva Puma 5/1 > 3 Pappys Peregrine 2/5F | ❌ | ✅ |
| 20:09 Star Pelaw R9 | IV 435m | 2 Here Comes Bob 6p 100% > 1 Rapido Benny 0p 0% > 3 Loxleys Ace 0p 0% | 1 Rapido Benny 13/8F > 6 Clonlost Dexter 9/4 > 3 Loxleys Ace 11/2 | ❌ | ✅ |
| 20:10 Central Park R9 | OR3 491m | 3 Ballymac Blanco 139p 37% > 2 Alright Bullet 115p 23% > 6 Watcha Gotcookin 101p 17% | 3 Ballymac Blanco 11/8F > 6 Watcha Gotcookin 7/4 > 2 Alright Bullet 9/4 | ✅ | ✅ |
| 20:10 Sheffield R4 | IT 500m | 1 Devs Hannah 0p 0% > 2 Coleridge Hunter 0p 0% > 3 Fabulous Rey 0p 0% | 3 Fabulous Rey 7/4 > 1 Devs Hannah 3/1 > 5 Fabulous Tamiko 6/1 | ❌ | ✅ |
| 20:14 Monmore R19 | OR 480m | 1 Anglesey Milo 141p 42% > 2 Moanteen Hatton 90p 15% > 3 Vixons Hitman 84p 14% | 4 Annual Bucko 4/1 > 1 Anglesey Milo 6/4F > 3 Vixons Hitman 7/1 | ❌ | ❌ |
| 20:15 Lifford R3 | S3 297m | 6 Do It Bluff 108p 28% > 3 Drveen Pump 96p 21% > 5 That Man 87p 18% | 4 Mallogs Wallen 17.72 > 3 Drveen Pump 1 17.79 > 5 That Man 2 17.93 | ❌ | ❌ |
| 20:15 Limerick R3 | A3 503m | 6 Malbay Mel 75p 35% > 5 Mojoe Express 49p 21% > 1 Highview Elegant 17p 11% | 6 Malbay Mel 6/4F > 1 Highview Elegant 5/1 > 3 Snuggie Dash 5/1 | ✅ | ✅ |
| 20:15 Thurles R6 | A6 480m | 3 Cabra Kostas 131p 39% > 2 Giddyup Dash 100p 21% > 4 Millsy 83p 15% | 6 Lonesome Day 29.57 > 3 Cabra Kostas 3 29.78 > 2 Giddyup Dash 2 29.92 | ❌ | ❌ |
| 20:16 Doncaster R19 | OR 483m | 1 Move Over Ellie 93p 36% > 3 Headford Megan 85p 31% > 5 Wachovia Clown 62p 20% | 3 Headford Megan 8/13F > 1 Move Over Ellie 2/1 > 5 Wachovia Clown 6/1 | ❌ | ✅ |
| 20:16 Tralee R3 | A8 480m | 6 Confident Cutie 137p 87% > 1 Lilys Snowdrop 41p 13% > 2 Fast Hurler 0p 0% | 4 Earls Galaxy EvsF > 5 Ardrahan Savvy 6/4 > 6 Confident Cutie 2/1 | ❌ | ❌ |
| 20:17 Yarmouth R5 | A2 462m | 5 Emers Honeybee 126p 43% > 3 Infortherun 107p 29% > 2 Decoy Harper 71p 14% | 3 Infortherun 11/4 > 4 Alfies Lad 6/1 > 1 Droopys Mamie 5/1 | ❌ | ✅ |
| 20:18 Nottingham R7 | A6 500m | 5 Silverwing 100p 22% > 6 Plaza Kathleen 97p 21% > 4 Loco Les 91p 19% | 2 Slipalong Mai EvsF > 3 Swift Sale 11/2 > 6 Plaza Kathleen 11/2 | ❌ | ❌ |
| 20:18 Shelbourne Park R2 | OR 320m | 5 Ridgemount Sky 135p 57% > 1 Stonepark Browne 96p 26% > 4 Carrick Bruno 46p 10% | 2 Bomber Nina 4/1 > 5 Ridgemount Sky 100/30 > 4 Carrick Bruno 5/1 | ❌ | ❌ |
| 20:20 Dundalk R3 | ON2 366m | 3 Fair Machine 104p 27% > 5 Newinn Pickles 103p 27% > 1 Meenagh Maybe 88p 20% | 3 Fair Machine 21.48 > 1 Meenagh Maybe 1½ 21.58 > 5 Newinn Pickles 2½ 21.76 | ✅ | ✅ |
| 20:20 Mullingar R3 | ON2 480m | 4 Some Bassett 121p 26% > 2 Bold 113p 22% > 1 Knockmant Luna 112p 22% | 3 Gallant Oscar 4/1 > 6 Wee Ava 4/5F > 2 Bold 5/2 | ❌ | ❌ |
| 20:22 Romford R18 | S4 575m | 2 Derrygrath Lisa 137p 51% > 4 Swabys Romily 96p 23% > 1 Hollywood Lilly 81p 17% | 1 Hollywood Lilly 9/4 > 3 Ten Pound 11/1 > 2 Derrygrath Lisa 1/2F | ❌ | ✅ |
| 20:24 Cork R3 | S2 302m | 1 Ballymoon Rose 154p 59% > 4 Bluejohnnyblue 105p 22% > 2 Brandy Snout 71p 11% | 1 Ballymoon Rose 5/4F > 4 Bluejohnnyblue 5/2 > 5 Kerryroad Tulip 4/1 | ✅ | ✅ |
| 20:25 Sheffield R5 | IT 500m | 1 Good Hermes 0p 0% > 2 Catunda Tyson 0p 0% > 4 Fabulous Ellen 0p 0% | 4 Fabulous Ellen 5/2 > 2 Catunda Tyson 9/4 > 5 Fabulous Islay 10/3 | ❌ | ✅ |
| 20:25 Waterford R4 | A7 480m | 3 Nametab Horus 139p 87% > 1 Southwood Sally 42p 13% > 2 Theres A Bigun 0p 0% | 3 Crash Bang Kobe (Res) 5/4F > 2 Theres A Bigun 2/1 > 1 El Prado (Res) 5/1 | ✅ | ✅ |
| 20:26 Hove R8 | D2 285m | 6 Guzzler 140p 82% > 1 Makeyamindup 63p 18% > 2 Perfect Sense 0p 0% | 1 Makeyamindup 5/4 > 6 Guzzler 8/11F > 5 Kamikaze Daisy 16/1 | ❌ | ✅ |
| 20:26 Star Pelaw R10 | A4 435m | 2 Dower Skippy 126p 44% > 5 Untold Flare 106p 30% > 3 Donishall Op 73p 15% | 5 Untold Flare 15/8 > 3 Donishall Op 11/4 > 4 Shesasassylassy 11/8F | ❌ | ✅ |
| 20:30 Central Park R10 | OR 491m | 3 Donishall Sam 87p 31% > 4 Cluain Denis 85p 29% > 6 Bubbly Hogan 72p 23% | 2 Headford Dane 8/13F > 6 Bubbly Hogan 7/4 > 5 Danas Star 25/1 | ❌ | ❌ |
| 20:30 Lifford R4 | ON2 297m | 2 Fridays Coco 145p 35% > 5 Artic Queen 127p 25% > 6 Bambino Fever 109p 17% | 4 Hangover Boy 17.80 > 3 Sudden Flight 1½ 17.90 > 2 Fridays Coco 3¼ 18.13 | ❌ | ❌ |
| 20:30 Thurles R7 | A3 480m | 3 Cabra Keiser 128p 33% > 6 Mumbai Pickle 108p 22% > 4 Enchanted Diva 86p 15% | 6 Mumbai Pickle 29.25 > 5 Gunters Charlie 1 29.32 > 2 Rosmult Shorty ½ 29.35 | ❌ | ✅ |
| 20:31 Thurles R8 | A2 521m | 2 Gortkelly Ely 22p 18% > 3 Gortkelly Shem 21p 18% > 1 Too Easy 21p 18% | 4 Ballysloe Max 31.16 > 6 Stephens Bliss 4 31.44 > 1 Too Easy 1 31.51 | ❌ | ❌ |
| 20:31 Tralee R4 | A3 480m | 3 Steeple Rd Enoch 104p 40% > 6 Mystic Electric 96p 34% > 1 Ballinabola Tom 81p 26% | 2 Baltovin Eddie EvsJ > 4 Unlikely Ollie EvsJ > 3 Steeple Rd Enoch 5/2 | ❌ | ❌ |
| 20:32 Shelbourne Park R3 | OR 480m | 1 Slippery Felix 95p 40% > 5 Dear Sir 67p 23% > 4 Bushpark Lennie 59p 20% | 3 Hackney Dancer 9/4J > 6 Fourbellsup 7/2 > 1 Slippery Felix 9/4J | ❌ | ❌ |
| 20:33 Limerick R4 | A3 480m | 2 Right Lively 107p 26% > 4 Tally Ho Storm 106p 25% > 6 Knoppogue Carrie 97p 21% | 6 Knoppogue Carrie 5/1 > 5 Snuggie Rhino 9/2 > 4 Tally Ho Storm 6/1 | ❌ | ✅ |
| 20:34 Monmore R20 | OR 480m | 2 Cashin Lee 131p 38% > 6 Vixons Toaster 107p 23% > 5 Headford Cian 86p 15% | 5 Headford Cian 6/4F > 1 Carrick Scholsey 9/2 > 2 Cashin Lee 2/1 | ❌ | ✅ |
| 20:35 Dundalk R4 | S3 366m | 1 Tree Top Eoghan 132p 47% > 4 Watermellon Wine 90p 20% > 6 Times Like These 86p 19% | 1 Tree Top Eoghan 21.58 > 2 Gallant Rocket hd 21.59 > 4 Watermellon Wine shd 21.60 | ✅ | ✅ |
| 20:35 Mullingar R4 | A7 480m | 3 Jurys Out 122p 76% > 4 Monaco Playboy 63p 24% > 1 Gallant Whisper 0p 0% | 1 Gallant Whisper 1/2F > 6 Caulry Beauty 4/1 > 2 Brandon Carra 2/1 | ❌ | ✅ |
| 20:37 Yarmouth R6 | A5 462m | 4 Droopys Nitebird 109p 30% > 1 Harlequin Brinn 96p 23% > 3 Derrygrath Laura 95p 23% | 5 American Aray 7/2 > 3 Derrygrath Laura 9/2 > 1 Harlequin Brinn 9/4F | ❌ | ❌ |
| 20:38 Cork R4 | A4 480m | 4 Rosstemple Ada 103p 31% > 2 Rallying Wild 102p 31% > 1 My Girl Snip 88p 23% | 1 My Girl Snip 3/1 > 4 Rosstemple Ada 3/1 > 5 Clasheen Direct 3/1 | ❌ | ✅ |
| 20:38 Nottingham R8 | A7 500m | 4 Overtaker 121p 49% > 5 Swift Kendall 114p 43% > 3 Burrows Conquer 32p 8% | 3 Burrows Conquer 4/1 > 5 Swift Kendall 11/4 > 4 Overtaker 7/4F | ❌ | ✅ |
| 20:40 Sheffield R6 | HP 500m | 5 Coleridgekingdom 64p 39% > 3 Glenhead Grace 63p 38% > 2 Priceless Juliet 37p 23% | 1 Terrys Maverick 3/1 > 2 Priceless Juliet 9/4F > 3 Glenhead Grace 5/2 | ❌ | ❌ |
| 20:40 Waterford R5 | A1 480m | 3 Comical Dubh 111p 24% > 4 Rastafari Rafa 106p 21% > 2 Daring Oreo 95p 17% | 4 Rastafari Rafa 7/2 > 6 Mystical Ranger 4/1 > 5 Rains Trev 10/1 | ❌ | ✅ |
| 20:42 Romford R19 | A4 400m | 3 Phoenix Izzy 112p 26% > 1 Crossfield Jazz 100p 21% > 2 Paradise Clover 97p 20% | 4 Hollywood Samba 10/3 > 6 Four Votes 6/1 > 1 Crossfield Jazz 7/1 | ❌ | ❌ |
| 20:43 Star Pelaw R11 | OR 435m | 3 Dairyland Champ 136p 73% > 1 Droopys Tutu 58p 16% > 6 Lagile October 42p 11% | 5 Bloos Miss Macy 7/2 > 6 Lagile October 6/4F > 1 Droopys Tutu 25/1 | ❌ | ❌ |
| 20:45 Lifford R5 | A2 480m | 2 Dilly Mac Best 119p 28% > 4 On The Wire 116p 26% > 5 Hawkfield Fury 84p 14% | 4 On The Wire 28.75 > 1 Double Drop 3½ 28.99 > 6 Lotus Regie 5¼ 29.36 | ❌ | ✅ |
| 20:46 Hove R9 | A9 500m | 6 Harley Quinn 112p 34% > 5 Drive On Annie 107p 31% > 4 Yougo First 75p 16% | 1 Crohane Pearl 10/1 > 3 Spot On Bodge It 15/8 > 4 Yougo First 13/8F | ❌ | ❌ |
| 20:46 Tralee R5 | A7 480m | 2 Toremore Jet 40p 100% > 1 Samba Major 0p 0% > 3 Muingwee Garry 0p 0% | 4 Inside Draw 4/5F > 5 Oak May 3/1 > 6 Slippy Dave 2/1 | ❌ | ❌ |
| 20:48 Shelbourne Park R4 | OR 480m | 3 Highview Slot 84p 21% > 6 Ballymac Gwennie 81p 20% > 2 Berry On Faya 78p 19% | 1 Droopys Crispy 11/8F > 3 Highview Slot 8/1 > 4 Droopys Honor 11/2 | ❌ | ❌ |
| 20:50 Central Park R11 | OR 491m | 2 Bowes Hill Bocko 126p 49% > 6 Tullig Wildcat 91p 24% > 1 Mount Juliet 80p 19% | 6 Tullig Wildcat 4/5F > 1 Mount Juliet 9/4 > 2 Bowes Hill Bocko 9/2 | ❌ | ✅ |
| 20:50 Dundalk R5 | A3 480m | 6 Biddy Lane Lad 126p 32% > 3 Drumlough Flyer 113p 24% > 4 Ravenswood Boss 95p 17% | 6 Biddy Lane Lad 28.84 > 5 Portrush Donal 1 28.91 > 3 Drumlough Flyer ½ 28.94 | ✅ | ✅ |
| 20:50 Mullingar R5 | S6 366m | 4 Mias Pixie 146p 43% > 6 Father Murphy 120p 26% > 5 Cranley Barney 94p 15% | 4 Mias Pixie 2/5F > 6 Father Murphy 7/4 > 5 Cranley Barney 4/1 | ✅ | ✅ |
| 20:51 Limerick R5 | A2 480m | 4 Doubtful Miami 126p 32% > 6 Tally Ho Mac 112p 24% > 3 Private Lola 86p 14% | 3 Private Lola 2/1J > 6 Tally Ho Mac 2/1J > 1 Rallying Solo 5/1 | ❌ | ✅ |
| 20:54 Monmore R21 | OR3 684m | 4 Vhagar 19p 17% > 5 Saqqara 18p 17% > 6 Newinn Cloud 17p 17% | 4 Vhagar 2/9F > 3 Newinn Jolie 10/1 > 6 Newinn Cloud 22/1 | ✅ | ✅ |
| 20:55 Cork R5 | OR 302m | 1 Hi Mac 36p 67% > 5 Petulance 0p 33% > 2 Priceless Ron 0p 0% | 2 Priceless Ron 3/1 > 3 Sleek Ernie 6/1 > 1 Hi Mac 3/1 | ❌ | ✅ |
| 20:55 Sheffield R7 | A3 500m | 3 Execute 117p 31% > 5 Blanch Bull 115p 29% > 4 Mr Handsome 84p 16% | 3 Execute 6/4F > 6 Pass The Buck 3/1 > 5 Blanch Bull 7/2 | ✅ | ✅ |
| 20:55 Waterford R6 | OR 668m | 2 Burnchurch Elle 106p 29% > 4 On Stage Shirley 95p 23% > 3 Purmac Bethanna 94p 23% | 2 Burnchurch Elle 1/2F > 5 Says The One 5/1 > 6 Elsies Melody 6/1 | ✅ | ✅ |
| 20:56 Yarmouth R7 | OR 462m | 1 King Stewart 26p 100% > 2 Whitewood Gigi 0p 0% > 3 Notworthitbob 0p 0% | 1 King Stewart 10/11F > 3 Notworthitbob 12/1 > 4 Decoy Devil 9/2 | ✅ | ✅ |
| 20:58 Nottingham R9 | A4 500m | 4 Worra Diamond 106p 25% > 6 Man In Black 89p 18% > 2 Saleen Barry 89p 18% | 4 Worra Diamond 6/4 > 2 Saleen Barry 11/8F > 1 Princes Legacy 9/2 | ✅ | ✅ |
| 21:00 Lifford R6 | S2 297m | 2 Saimer Mist 120p 30% > 5 Fridays Alice 116p 28% > 4 Darraghs Dreamer 104p 22% | 4 Darraghs Dreamer 17.91 > 5 Fridays Alice 6½ 18.36 > 1 Ardagh Madrid 12 19.20 | ❌ | ✅ |
| 21:00 Thurles R9 | A4 521m | 3 Princess Molly 49p 30% > 1 Supersonic Tess 14p 15% > 4 Bandit Maggie 10p 14% | 4 Bandit Maggie 31.72 > 3 Princess Molly ½ 31.75 > 1 Supersonic Tess 1 31.82 | ❌ | ✅ |
| 21:01 Star Pelaw R12 | OR 435m | 1 Badger Trippet 120p 50% > 5 Rubber Ducky 80p 22% > 3 Dairyland Davy 57p 14% | 3 Dairyland Davy 2/1 > 5 Rubber Ducky 5/1 > 1 Badger Trippet 13/8F | ❌ | ✅ |
| 21:01 Tralee R6 | ON2 480m | 3 Hype Reaction 124p 28% > 4 Millridge Ciri 118p 25% > 5 Ardrahan Tilly 116p 24% | 3 Hype Reaction 4/5F > 4 Millridge Ciri 5/1 > 5 Ardrahan Tilly 5/2 | ✅ | ✅ |
| 21:02 Romford R20 | A2 400m | 2 Jeopardy Jedi 116p 33% > 4 Highway Bullet 105p 26% > 5 Ardera Actor 91p 20% | 2 Jeopardy Jedi 4/1 > 1 Urry Up Topaz 15/8F > 3 Tip Top Celt 3/1 | ✅ | ✅ |
| 21:05 Dundalk R6 | S2 366m | 2 Peckhams Finest 140p 37% > 3 Hearsay 117p 23% > 6 China Bluey 108p 19% | 4 Kilcarn Scobie 21.47 > 2 Peckhams Finest 3¾ 21.73 > 5 Cullmac Roney ½ 21.77 | ❌ | ❌ |
| 21:06 Hove R10 | OR 695m | 1 Heregoesloubielu 131p 87% > 2 Westwind Ace 35p 13% > 3 Cushie Maisie 0p 0% | 3 Cushie Maisie 7/1 > 1 Heregoesloubielu 4/11F > 4 Legacy 80/1 | ❌ | ✅ |
| 21:06 Shelbourne Park R5 | OR 480m | 1 Fahrenheit Jess 139p 45% > 3 Connemara Lady 94p 18% > 4 Town Kitten 84p 15% | 1 Fahrenheit Jess 1/5F > 2 Tubber Ace 15/2 > 3 Connemara Lady 13/2 | ✅ | ✅ |
| 21:08 Limerick R6 | A2 503m | 2 Coolemount Shine 95p 40% > 6 Snuggie Tasha 63p 21% > 5 Rallyingairfield 48p 15% | 2 Coolemount Shine 4/1 > 6 Snuggie Tasha 2/1J > 3 Montore Kit 2/1J | ✅ | ✅ |
| 21:10 Central Park R12 | OR 664m | 1 Princess Matilda 136p 51% > 2 Good Destiny 113p 32% > 6 Bubbly Evie 53p 10% | 6 Bubbly Evie 1/2F > 1 Princess Matilda 9/4 > 4 Newinn Aero 16/1 | ❌ | ✅ |
| 21:10 Sheffield R8 | A5 500m | 5 Teasys Pet 116p 32% > 3 Bonnies Luna 98p 23% > 1 Miller Ned 98p 22% | 3 Bonnies Luna 11/4 > 4 Drombeg Kia 5/1 > 2 Millroad Dynamo 5/2 | ❌ | ✅ |
| 21:10 Waterford R7 | A3 480m | 3 Rosegarland Mist 124p 28% > 4 Barnahask Bruce 119p 26% > 5 Slaneyside Alan 113p 23% | 3 Rosegarland Mist 4/6F > 5 Slaneyside Alan 4/1 > 4 Barnahask Bruce 4/1 | ✅ | ✅ |
| 21:12 Cork R6 | A3 526m | 1 Crossfield Ewen 71p 29% > 4 Rosstemple Abby 60p 24% > 6 Shesthebusiness 46p 18% | 3 Hucklebuck Hero 5/2 > 1 Crossfield Ewen 7/4 > 2 Rovers Rapid 6/4F | ❌ | ❌ |
| 21:14 Monmore R22 | OR 480m | 1 Early Tiger 112p 26% > 5 Ballymac Odin 101p 21% > 3 Speedy Teddy Mac 92p 17% | 1 Early Tiger 2/1 > 2 Adelinesfirstdog 5/4F > 6 Dubliners Flyer 17/2 | ✅ | ✅ |
| 21:14 Yarmouth R8 | OR 462m | 4 Cartoonist 79p 41% > 5 King Mendes 51p 24% > 1 Droopys Trade 20p 13% | 5 King Mendes 7/4 > 3 Zari Aki 13/2 > 4 Cartoonist 7/2 | ❌ | ✅ |
| 21:15 Lifford R7 | S4 297m | 6 Rebel Star 150p 43% > 5 Prince Of Cool 130p 28% > 3 Rossmore Dazz 75p 10% | 6 Rebel Star 17.49 > 5 Prince Of Cool 3¾ 17.75 > 4 Rubys Lad hd 17.76 | ✅ | ✅ |
| 21:15 Thurles R10 | A2 480m | 1 Cabra Katara 123p 30% > 4 Holiday Molly 114p 25% > 5 Whizzing Johnny 89p 15% | 5 Whizzing Johnny 28.76 > 4 Holiday Molly 2 28.90 > 2 Whizzing Daisy 2½ 29.07 | ❌ | ✅ |
| 21:16 Tralee R7 | S4 297m | 2 Coill Bhui Daisy 116p 37% > 6 Labana Ciss 112p 34% > 1 Lallys Bridge 78p 18% | 4 Starson Echo 5/4 > 3 Maglass Wild 3/1 > 5 Melodys Josie EvsF | ❌ | ❌ |
| 21:18 Nottingham R10 | B3 480m | 4 Vair Sweet Gem 126p 41% > 5 Centenarys Leo 103p 26% > 2 Ruths Lass 103p 26% | 3 Charcoal 6/4F > 2 Ruths Lass 11/4 > 1 Westfield Forno 9/2 | ❌ | ❌ |
| 21:18 Star Pelaw R13 | A6 435m | 5 Fenay Lane 140p 87% > 3 Kilbarry Limit 47p 13% > 1 Ballyquin Ginny 0p 0% | 1 Ballyquin Ginny 8/1 > 5 Fenay Lane 1/5F > 3 Kilbarry Limit 8/1 | ❌ | ✅ |
| 21:20 Dundalk R7 | A2 480m | 3 Kilcarn Chloe 113p 25% > 1 New Caledonia 102p 20% > 5 Drumnafern Balor 100p 19% | 3 Kilcarn Chloe 28.73 > 2 O Lad 1½ 28.83 > 1 New Caledonia 2¼ 28.99 | ✅ | ✅ |
| 21:20 Mullingar R7 | A6 549m | 3 Gallant Comet 136p 37% > 1 Fahy Shop 111p 23% > 2 Slippy Crystal 101p 18% | 3 Gallant Comet 1/3F > 4 Stopandsearch 3/1 > 2 Slippy Crystal 2/1 | ✅ | ✅ |
| 21:22 Romford R21 | A6 400m | 1 Easy Flossy 111p 31% > 2 Bee Inmy Bonnet 106p 28% > 5 Droopys Chef 85p 18% | 5 Droopys Chef 9/4 > 3 Gothic Apache 9/1 > 4 Hams Twin Turbo 7/1 | ❌ | ✅ |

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
- 19:18 Nottingham: previsto 4 Worra Cuddle (128p, perfil Irregular) · venceu 2 Mongys Tiger · "led first, middle to rails"
- 19:26 Hove: previsto 3 Blanca Bullet (152p, perfil Irregular) · venceu 5 Burrows Fizz · "middle, badly baulked first, led third"
- 19:30 Central Park: previsto 1 Coppice Dakota (123p, perfil Irregular) · venceu 2 Gothic Abbess · "quick away, rails to middle, always led"
- 19:30 Thurles: previsto 3 Cabra Kim (112p, perfil Trombador) · venceu 6 Encanto · ""
- 19:35 Waterford: previsto 1 Bogger Phoebe (0p, perfil Sem dados) · venceu 4 Hollywell Swift · "always handy, led near line"
- 19:38 Nottingham: previsto 4 Hardy Bucko (135p, perfil Limpo) · venceu 2 Judes Law · "crowded and stumbled and led first"
- 19:40 Sheffield: previsto 3 Dromrich Penny (132p, perfil Limpo) · venceu 1 Ronpauls Lass · ""
- 19:45 Thurles: previsto 6 Oh There Joy (112p, perfil Irregular) · venceu 4 Gealltanas Alex · ""
- 19:46 Tralee: previsto 3 Oh No Bonnie (44p, perfil Irregular) · venceu 4 West Milford · "early pace, stayed well"
- 19:50 Dundalk: previsto 4 Hallies Ozark (123p, perfil Irregular) · venceu 2 Gizmo Rocky · ""
- 19:51 Star Pelaw: previsto 5 Wanganui Wanda (103p, perfil Limpo) · venceu 3 Triple Upgrade · ""
- 19:54 Monmore: previsto 6 Whisky Hunter (135p, perfil Irregular) · venceu 4 Cashin Nell · "early pace, rails, forced to check first, led third"
- 19:55 Sheffield: previsto 3 Superb Morning (150p, perfil Limpo) · venceu 1 Swift Mega · "early pace, led from first and drew clear"
- 19:58 Nottingham: previsto 4 Jet Gunner (131p, perfil Limpo) · venceu 2 Platinumsunshine · "early pace, always led, rails to middle"
- 19:59 Yarmouth: previsto 5 Hunsdon Major (143p, perfil Limpo) · venceu 4 Laugh Alot · "middle, always led"
- 20:00 Lifford: previsto 2 Train Magic (108p, perfil Irregular) · venceu 3 Neon Storm · ""
- 20:00 Thurles: previsto 3 Carneys Firmino (114p, perfil Limpo) · venceu 5 Rathfalla Swift · ""
- 20:01 Tralee: previsto 5 Ballyverry Fly (135p, perfil Irregular) · venceu 2 Imported · ""
- 20:05 Dundalk: previsto 6 Country Hunter (104p, perfil Limpo) · venceu 1 Swift Zachery · ""
- 20:05 Mullingar: previsto 1 Micklem Nando (0p, perfil Sem dados) · venceu 3 Flutter Fairy · "evenly away, led third"
- 20:06 Hove: previsto 4 Burrows Charm (122p, perfil Irregular) · venceu 1 Avarua Zlatan · "early pace, rails to middle, led run up"
- 20:08 Cork: previsto 5 Sportsmans Dice (145p, perfil Irregular) · venceu 3 Clongeel Galaxy · "led second, drew clear"
- 20:09 Star Pelaw: previsto 2 Here Comes Bob (6p, perfil Irregular) · venceu 1 Rapido Benny · "rails, bumped start and first, led near line"
- 20:15 Lifford: previsto 6 Do It Bluff (108p, perfil Limpo) · venceu 4 Mallogs Wallen · ""
- 20:17 Yarmouth: previsto 5 Emers Honeybee (126p, perfil Limpo) · venceu 3 Infortherun · "middle to rails, led second"
- 20:18 Nottingham: previsto 5 Silverwing (100p, perfil Limpo) · venceu 2 Slipalong Mai · "led run-in, rails to middle"
- 20:20 Mullingar: previsto 4 Some Bassett (121p, perfil Irregular) · venceu 3 Gallant Oscar · "evenly away, ran on"
- 20:25 Sheffield: previsto 1 Good Hermes (0p, perfil Sem dados) · venceu 4 Fabulous Ellen · "middle, crowded half, led run-in"
- 20:26 Star Pelaw: previsto 2 Dower Skippy (126p, perfil Limpo) · venceu 5 Untold Flare · "wide, always handy, led third"
- 20:30 Central Park: previsto 3 Donishall Sam (87p, perfil Irregular) · venceu 2 Headford Dane · "quick away, rails to middle, always led"
- 20:30 Thurles: previsto 3 Cabra Keiser (128p, perfil Limpo) · venceu 6 Mumbai Pickle · ""
- 20:31 Thurles: previsto 2 Gortkelly Ely (22p, perfil Irregular) · venceu 4 Ballysloe Max · ""
- 20:33 Limerick: previsto 2 Right Lively (107p, perfil Limpo) · venceu 6 Knoppogue Carrie · "quick away, always led"
- 20:35 Mullingar: previsto 3 Jurys Out (122p, perfil Irregular) · venceu 1 Gallant Whisper · "led run-up, drew clear"
- 20:37 Yarmouth: previsto 4 Droopys Nitebird (109p, perfil Limpo) · venceu 5 American Aray · "middle to wide, crowded quarter, strong finish"
- 20:40 Sheffield: previsto 5 Coleridgekingdom (64p, perfil Irregular) · venceu 1 Terrys Maverick · ""
- 20:40 Waterford: previsto 3 Comical Dubh (111p, perfil Limpo) · venceu 4 Rastafari Rafa · "led fourth, finished well"
- 20:42 Romford: previsto 3 Phoenix Izzy (112p, perfil Irregular) · venceu 4 Hollywood Samba · "quick away, middle to wide, always led"
- 20:43 Star Pelaw: previsto 3 Dairyland Champ (136p, perfil Irregular) · venceu 5 Bloos Miss Macy · "quick away, wide, soon clear"
- 20:45 Lifford: previsto 2 Dilly Mac Best (119p, perfil Limpo) · venceu 4 On The Wire · ""
- 20:46 Hove: previsto 6 Harley Quinn (112p, perfil Limpo) · venceu 1 Crohane Pearl · "quick away, rails to middle, led to third, came again fourth"
- 20:46 Tralee: previsto 2 Toremore Jet (40p, perfil Irregular) · venceu 4 Inside Draw · ""
- 20:51 Limerick: previsto 4 Doubtful Miami (126p, perfil Irregular) · venceu 3 Private Lola · "fast away, drew clear"
- 21:00 Lifford: previsto 2 Saimer Mist (120p, perfil Irregular) · venceu 4 Darraghs Dreamer · ""
- 21:10 Sheffield: previsto 5 Teasys Pet (116p, perfil Limpo) · venceu 3 Bonnies Luna · ""
- 21:15 Thurles: previsto 1 Cabra Katara (123p, perfil Limpo) · venceu 5 Whizzing Johnny · ""
- 21:16 Tralee: previsto 2 Coill Bhui Daisy (116p, perfil Irregular) · venceu 4 Starson Echo · ""
- 21:18 Nottingham: previsto 4 Vair Sweet Gem (126p, perfil Irregular) · venceu 3 Charcoal · "early pace, soon led, middle to rails"
- 21:22 Romford: previsto 1 Easy Flossy (111p, perfil Trombador) · venceu 5 Droopys Chef · "quick away, wide, always led"
