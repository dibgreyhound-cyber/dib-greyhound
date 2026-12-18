# Relatório do dia 2026-12-18 — modelo novo-1j
Corridas analisadas: 125 · com resultado: 125 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **30/125 (24%)**
- Vencedor real estava no nosso top 3: **76/125 (61%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.83 de 3**
- Chance média que demos ao vencedor real: 18.9% (ao acaso seria ~17%) · log-loss 2.338 · Brier 0.993 (por corrida)
- Posição prevista do vencedor real: 1º: 30 · 2º: 20 · 3º: 26 · 4º: 19 · 5º: 21 · 6º: 9

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 114
- Favorito do mercado venceu: **37/114 (32%)** · nosso 1º venceu: **29/114 (25%)**
- Concordamos com o favorito em 46 corridas: venceu 17 (37%)
- Discordamos em 68: nosso 1º venceu 12 (18%) · o favorito venceu 20 (29%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **+35.7** (+31%) · favorito **+81.8** (+72%) · só nas discordâncias **-11.0**
- Log-loss no vencedor (menor = melhor): modelo 2.359 · mercado 1.607
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 99 | 7.9% | 15 | 15% |
| 10–15% | 145 | 12.4% | 23 | 16% |
| 15–20% | 120 | 17.5% | 20 | 17% |
| 20–30% | 132 | 24.4% | 26 | 20% |
| 30–100% | 108 | 40.7% | 25 | 23% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 46.80 | 44.82 | +1.98 | 47.91 | 40.98 |
| brtpt | 3.56 | 3.49 | +0.07 | 3.64 | 3.32 |
| catpt | 11.96 | 12.02 | -0.06 | 12.07 | 11.96 |
| mspt | 16.92 | 17.33 | -0.41 | 17.31 | 17.37 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 52 | 11 (21%) | 38 (73%) |
| Trombador | 17 | 3 (18%) | 11 (65%) |
| Limpo | 54 | 14 (26%) | 30 (56%) |
| Sem dados | 2 | 2 (100%) | 2 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 106 | 61 | 3 | 63% |
| Pontos + Tempo concordam | 64 | 30 | 2 | 68% |
| Todos | 106 | 61 | 3 | 63% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 83 | 45 | 2 |
| 10 | 23 | 16 | 1 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:48 Harlow | Padrão | 2 Rathmeehan Suzy | 5 Kiskillo | 74% | 9 | 1º | 6º | ✅ acertou |
| 10:48 Harlow | Padrão | 1 Sunnyside Ellie | 5 Kiskillo | 64% | 9 | 4º | 6º | ✅ acertou |
| 10:48 Harlow | Padrão | 4 Edanmount Lady | 5 Kiskillo | 61% | 10 | 2º | 6º | ✅ acertou |
| 11:09 Central Park | Padrão | 4 Pearces Bluebell | 5 Havana Skater | 74% | 9 | 5º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 3 Scary Moll Dolls | 5 Havana Skater | 64% | 9 | 4º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 2 Always Bright | 5 Havana Skater | 61% | 9 | 6º | 1º | ❌ errou |
| 11:09 Central Park | Padrão | 4 Pearces Bluebell | 6 Pearces Turbo | 61% | 9 | 5º | 3º | ❌ errou |
| 11:09 Central Park | Padrão | 1 Scilly Paris | 5 Havana Skater | 51% | 9 | 2º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 6 Revilo Grace | 2 Downgraded | 81% | 9 | 5º | 2º | ❌ errou |
| 11:13 Mullingar | Padrão | 1 Exiles Bucko | 2 Downgraded | 76% | 9 | 3º | 2º | ❌ errou |
| 11:13 Mullingar | Padrão | 3 Killeshil Hazel | 5 Crunchie | 76% | 10 | 4º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 6 Revilo Grace | 5 Crunchie | 75% | 9 | 5º | 1º | ❌ errou |
| 11:13 Mullingar | Padrão | 1 Exiles Bucko | 5 Crunchie | 69% | 10 | 3º | 1º | ❌ errou |
| 11:21 Harlow | Padrão | 3 Market | 6 Hey Hurricane | 71% | 9 | 5º | 3º | ❌ errou |
| 11:21 Harlow | Padrão | 5 Boreen Pearl | 6 Hey Hurricane | 68% | 10 | 4º | 3º | ❌ errou |
| 11:21 Harlow | Padrão | 1 Makeit Sway | 6 Hey Hurricane | 64% | 10 | 1º | 3º | ✅ acertou |
| 11:21 Harlow | Padrão | 2 Old Bed Forrest | 6 Hey Hurricane | 60% | 10 | 2º | 3º | ✅ acertou |
| 11:38 Harlow | Padrão | 5 Ballintine Ten | 4 Cofam Princess | 73% | 9 | 4º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 3 Tiermana Sally | 4 Cofam Princess | 72% | 9 | 3º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 3 Tiermana Sally | 6 Salems Margarita | 64% | 9 | 3º | 1º | ❌ errou |
| 11:43 Central Park | Padrão | 1 Hollyhill Shari | 3 Reagrove Boyo | 74% | 9 | 2º | 4º | ✅ acertou |
| 11:43 Central Park | Padrão | 1 Hollyhill Shari | 6 Pluckanes Bell | 67% | 10 | 2º | 6º | ✅ acertou |
| 11:43 Central Park | Padrão | 4 Ballinabola Lara | 6 Pluckanes Bell | 61% | 9 | 5º | 6º | ✅ acertou |
| 11:43 Central Park | Padrão | 2 Barnfield Bonbon | 3 Reagrove Boyo | 57% | 9 | 3º | 4º | ✅ acertou |
| 11:52 Hove | Padrão | 2 Jacktavern Mojo | 4 Droopys Runaway | 56% | 9 | 3º | 5º | ✅ acertou |
| 11:54 Harlow | Padrão | 3 Sloyans Ace | 5 Castlehill Jet | 78% | 9 | 5º | 4º | ❌ errou |
| 12:04 Mullingar | Padrão | 5 Tonight Only | 3 Hold It Daisy | 67% | 9 | 5º | 6º | ✅ acertou |
| 12:04 Mullingar | Padrão | 6 Lahinch Toby | 2 Killeshil Oak | 65% | 10 | 1º | 3º | ✅ acertou |
| 12:04 Mullingar | Padrão | 1 Trapper Shadow | 3 Hold It Daisy | 58% | 9 | 4º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Day Tripper | 5 Foxrock Bell | 75% | 9 | 1º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Be The Key | 4 Maddox Rose | 68% | 10 | 2º | 3º | ✅ acertou |
| 12:12 Harlow | Padrão | 3 Salems Moonshine | 4 Maddox Rose | 67% | 9 | 6º | 3º | ❌ errou |
| 12:12 Harlow | Padrão | 6 Ardnasool Hulk | 5 Foxrock Bell | 66% | 10 | 4º | 5º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 2 Run Amie | 82% | 9 | 1º | 4º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 5 Marinas Bubble | 79% | 10 | 1º | 2º | ✅ acertou |
| 12:18 Central Park | Padrão | 3 Snodland Sniper | 1 Renaes Girl | 76% | 9 | 1º | 5º | ✅ acertou |
| 12:21 Mullingar | Padrão | 3 Lahinch Molly | 6 Knockmant Twirl | 79% | 10 | 3º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 6 Knockmant Twirl | 73% | 9 | 5º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 1 Balthasar | 71% | 9 | 5º | 4º | ❌ errou |
| 12:21 Mullingar | Padrão | 3 Lahinch Molly | 2 Saimer Skyline | 71% | 9 | 3º | 2º | ❌ errou |
| 12:21 Mullingar | Padrão | 4 Lilly Hopper | 2 Saimer Skyline | 63% | 9 | 5º | 2º | ❌ errou |
| 12:21 Mullingar | Padrão | 2 Saimer Skyline | 6 Knockmant Twirl | 61% | 10 | 2º | 6º | ✅ acertou |
| 12:21 Mullingar | Padrão | 1 Balthasar | 6 Knockmant Twirl | 53% | 10 | 4º | 6º | ✅ acertou |
| 12:34 Central Park | Padrão | 1 Abbodabbo Emma | 6 Beach Party | 53% | 9 | 3º | 2º | ❌ errou |
| 12:38 Mullingar | Padrão | 3 Clodcar Lilly | 6 Road West | 71% | 9 | 1º | 5º | ✅ acertou |
| 12:46 Harlow | Padrão | 3 Bambina | 1 Battle Grace | 59% | 9 | 3º | 4º | ✅ acertou |
| 12:51 Central Park | Padrão | 4 Anglesey West | 1 Ravestock Buck | 79% | 9 | 2º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Bumble Brie | 1 Ravestock Buck | 77% | 9 | 3º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 3 Snowdon Clyde | 1 Ravestock Buck | 71% | 9 | 5º | 6º | ✅ acertou |
| 12:51 Central Park | Padrão | 2 Bumble Brie | 6 Eire Force Two | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 6 Trapper Suzie | 82% | 9 | 1º | 3º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 3 Ballyfore Blonde | 80% | 9 | 1º | 4º | ✅ acertou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 5 Tabasco | 75% | 9 | 1º | 6º | ✅ acertou |
| 12:54 Mullingar | Padrão | 2 Scary Journey | 6 Trapper Suzie | 70% | 9 | 2º | 3º | ✅ acertou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 6 Trapper Suzie | 68% | 9 | 5º | 3º | ❌ errou |
| 12:54 Mullingar | Padrão | 1 Pretty Babe | 2 Scary Journey | 66% | 9 | 1º | 2º | ✅ acertou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 3 Ballyfore Blonde | 65% | 9 | 5º | 4º | ❌ errou |
| 12:54 Mullingar | Padrão | 4 Hotshot Shadow | 5 Tabasco | 59% | 10 | 5º | 6º | ✅ acertou |
| 12:59 Hove | Padrão | 3 Droopys Delux | 1 Sheer Haze | 80% | 10 | 4º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 2 Yougo Freddie | 1 Sheer Haze | 78% | 10 | 2º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 5 Westwood Ted | 1 Sheer Haze | 69% | 9 | 3º | 1º | ❌ errou |
| 12:59 Hove | Padrão | 6 Droopys Invasion | 1 Sheer Haze | 67% | 9 | 5º | 1º | ❌ errou |
| 13:08 Central Park | Padrão | 1 Swift Paxton | 2 Super Cooper | 78% | 9 | 1º | 3º | ✅ acertou |
| 13:08 Central Park | Padrão | 6 Roaming Polly | 5 Harlequin Missy | 62% | 10 | 2º | 4º | ✅ acertou |
| 13:17 Hove | Padrão | 5 Jacktavern Lab | 2 Swift Zane | 73% | 9 | 4º | 2º | ❌ errou |
| 13:19 Harlow | Padrão | 4 Jamaica Smiles | 3 Fridays Ariana | 80% | 10 | 5º | 4º | ❌ errou |
| 13:19 Harlow | Padrão | 5 Foxrock Cupatae | 3 Fridays Ariana | 60% | 10 | 3º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 4 Jamaica Smiles | 6 Rapido Aria | 55% | 9 | 5º | 2º | ❌ errou |
| 13:26 Central Park | Padrão | 3 Deelish Millie | 6 Barnora Alexa | 65% | 9 | 2º | 5º | ✅ acertou |
| 13:37 Harlow | Padrão | 4 Lemon Beaufort | 1 Battle Ariya | 68% | 9 | 5º | 1º | ❌ errou |
| 13:42 Central Park | Padrão | 4 Beach Time | 5 Speedy Simone | 78% | 9 | 3º | 5º | ✅ acertou |
| 13:54 Harlow | Padrão | 3 Ballybrennan Tim | 6 Scroggy Moe | 63% | 9 | 1º | 3º | ✅ acertou |
| 13:54 Harlow | Padrão | 1 Faces And Places | 6 Scroggy Moe | 50% | 9 | 2º | 3º | ✅ acertou |
| 14:14 Central Park | Padrão | 6 Aghaburren Pete | 2 Beach Weather | 80% | 9 | 2º | 5º | ✅ acertou |
| 14:14 Central Park | Padrão | 4 Russmur Dancer | 2 Beach Weather | 76% | 9 | 3º | 5º | ✅ acertou |
| 14:14 Central Park | Padrão | 4 Russmur Dancer | 5 Silver Trumpet | 60% | 9 | 3º | 6º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Bossy Bullet | 3 Cavan For Sam | 81% | 9 | 2º | 5º | ✅ acertou |
| 14:23 Towcester | Padrão | 6 Bossy Bullet | 2 Topper Shea | 74% | 9 | 2º | 6º | ✅ acertou |
| 14:29 Kinsley | Padrão | 1 Westfield Wispa | 4 Cactus Closedown | 88% | 9 | 3º | 6º | ✅ acertou |
| 14:29 Kinsley | Padrão | 1 Westfield Wispa | 2 Catunda Nova | 57% | 10 | 3º | 2º | ❌ errou |
| 14:36 Newcastle | Padrão | 6 Blackhouse Flock | 5 Lump On Col | 77% | 9 | 1º | 3º | ✅ acertou |
| 14:36 Newcastle | Padrão | 1 Tyne Tees Richie | 5 Lump On Col | 65% | 9 | 2º | 3º | ✅ acertou |
| 14:36 Newcastle | Padrão | 6 Blackhouse Flock | 1 Tyne Tees Richie | 65% | 9 | 1º | 2º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 1 Hi Tyson | 3 Releaseyawiggle | 81% | 10 | 2º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 4 Vale Spot | 3 Releaseyawiggle | 63% | 9 | 1º | 4º | ✅ acertou |
| 14:44 Star Pelaw | Padrão | 1 Hi Tyson | 5 Phantasma | 59% | 9 | 2º | 5º | ✅ acertou |
| 14:48 Kinsley | Padrão | 5 Individual Man | 1 Flyers Lemon | 62% | 9 | 3º | 1º | ❌ errou |
| 14:48 Kinsley | Padrão | 2 Ballymac Frisby | 1 Flyers Lemon | 56% | 9 | 2º | 1º | ❌ errou |
| 15:07 Kinsley | Padrão | 5 Swift Perry | 4 Westfield Ramfis | 69% | 10 | 3º | 5º | ✅ acertou |
| 15:26 Kinsley | Padrão | 4 Grantstown Road | 2 Crystal Ray | 73% | 9 | 2º | 3º | ✅ acertou |
| 15:26 Kinsley | Padrão | 4 Grantstown Road | 5 Ramblin Frosty | 68% | 9 | 2º | 5º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 6 Holmleigh Gill | 83% | 9 | 1º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 4 My Brindle Diva | 78% | 9 | 1º | 6º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 3 Trapstyle Dubois | 76% | 9 | 3º | 5º | ✅ acertou |
| 15:38 Towcester | Padrão | 5 Magical Pippa | 2 Ollys Jill | 75% | 10 | 1º | 2º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 6 Holmleigh Gill | 71% | 9 | 3º | 4º | ✅ acertou |
| 15:38 Towcester | Padrão | 1 Lady Wivasparkle | 2 Ollys Jill | 59% | 9 | 3º | 2º | ❌ errou |
| 15:44 Kinsley | Padrão | 5 Private Kevin | 4 Jella | 66% | 9 | 3º | 4º | ✅ acertou |
| 15:44 Kinsley | Padrão | 6 Bellmore Ozzy | 4 Jella | 64% | 9 | 2º | 4º | ✅ acertou |
| 15:44 Kinsley | Padrão | 2 Deecee Gracie | 4 Jella | 56% | 9 | 5º | 4º | ❌ errou |
| 15:59 Star Pelaw | Padrão | 1 Millroad Rain | 6 Get Thumper | 71% | 9 | 3º | 2º | ❌ errou |
| 15:59 Star Pelaw | Padrão | 5 Keefill Digger | 6 Get Thumper | 54% | 9 | 1º | 2º | ✅ acertou |
| 16:03 Kinsley | Padrão | 1 Grumpy Adagio | 2 Crystal Henry | 80% | 9 | 2º | 4º | ✅ acertou |
| 16:16 Towcester | Padrão | 4 Amka Patch | 2 Newline Codi | 69% | 9 | 2º | 3º | ✅ acertou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 1 Westforth Sammy | 77% | 9 | 5º | 2º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 4 Inclement Dancer | 71% | 9 | 5º | 1º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 5 Quivers View | 3 Coolavannydelboy | 69% | 10 | 5º | 4º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 6 Bitzer Maloney | 4 Inclement Dancer | 66% | 9 | 3º | 1º | ❌ errou |
| 16:18 Star Pelaw | Padrão | 6 Bitzer Maloney | 3 Coolavannydelboy | 63% | 9 | 3º | 4º | ✅ acertou |
| 16:22 Kinsley | Padrão | 1 Zebedee Paphos | 5 Twisted Logic | 70% | 9 | 1º | 3º | ✅ acertou |
| 16:34 Towcester | Padrão | 6 Ballymac Andre | 4 Ya Rite | 69% | 10 | 4º | 2º | ❌ errou |
| 16:34 Towcester | Padrão | 3 Miss Money Mad | 4 Ya Rite | 53% | 10 | 6º | 2º | ❌ errou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 1 Inclement Shadow | 68% | 9 | 3º | 2º | ❌ errou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 2 Links Ginola | 66% | 9 | 3º | 5º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 4 Mirandas Best | 1 Inclement Shadow | 65% | 9 | 1º | 2º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 4 Mirandas Best | 2 Links Ginola | 63% | 9 | 1º | 5º | ✅ acertou |
| 16:37 Star Pelaw | Padrão | 6 Spy Master | 4 Mirandas Best | 53% | 9 | 3º | 1º | ❌ errou |
| 16:41 Kinsley | Padrão | 4 Conlig Annie | 2 Hollywell Spice | 79% | 9 | 1º | 2º | ✅ acertou |
| 16:41 Kinsley | Padrão | 4 Conlig Annie | 3 Killieford Alpha | 75% | 9 | 1º | 4º | ✅ acertou |
| 16:59 Kinsley | Padrão | 4 Toems Diva | 2 Treanmanagh Ruby | 66% | 9 | 1º | 5º | ✅ acertou |
| 16:59 Kinsley | Padrão | 5 Glenvale Dave | 2 Treanmanagh Ruby | 59% | 10 | 3º | 5º | ✅ acertou |
| 16:59 Kinsley | Padrão | 6 Speedy Killeavy | 3 Swift Loch | 52% | 9 | 4º | 6º | ✅ acertou |
| 17:06 Newcastle | Padrão | 4 Fabulous Leona | 6 Indelible Mark | 73% | 9 | 1º | 3º | ✅ acertou |
| 17:12 Towcester | Padrão | 2 Mustang Razor | 1 Trapstyle Happy | 74% | 10 | 4º | 3º | ❌ errou |
| 17:18 Kinsley | Padrão | 4 Norristown May | 5 Ventry Oracle | 81% | 9 | 3º | 2º | ❌ errou |
| 17:18 Kinsley | Padrão | 4 Norristown May | 3 Critical Katie | 68% | 10 | 3º | 4º | ✅ acertou |
| 17:24 Newcastle | Padrão | 5 Emmas Teddy | 4 Solway Charm | 77% | 9 | 3º | 2º | ❌ errou |
| 17:24 Newcastle | Padrão | 6 Droopys Lakota | 4 Solway Charm | 77% | 10 | 5º | 2º | ❌ errou |
| 17:31 Towcester | Padrão | 3 Savana Perama | 1 Moolah | 78% | 9 | 2º | 3º | ✅ acertou |
| 17:31 Towcester | Padrão | 3 Savana Perama | 5 Freeway Dotty | 62% | 9 | 2º | 4º | ✅ acertou |
| 17:31 Towcester | Padrão | 2 Ballymac Nats | 5 Freeway Dotty | 60% | 9 | 5º | 4º | ❌ errou |
| 17:43 Newcastle | Padrão | 6 Annadown Alice | 1 Dunelm Le Fee | 83% | 9 | fora top3 | 2º | ❌ errou |
| 17:43 Newcastle | Padrão | 3 Droopys Getin | 1 Dunelm Le Fee | 70% | 9 | 3º | 2º | ❌ errou |
| 17:49 Towcester | Padrão | 3 Unknown Alpha | 1 Netherton Lad | 63% | 9 | 3º | 4º | ✅ acertou |
| 18:02 Newcastle | Padrão | 6 Drombeg Olive | 5 Solway Pearl | 63% | 9 | 4º | 1º | ❌ errou |
| 18:08 Dunstall Park | Padrão | 4 Darbys Harlie | 1 Skin Fade | 65% | 9 | 5º | 1º | ❌ errou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 6 Savana Grandad | 79% | 9 | 1º | 4º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 4 Jura Go Bucko | 76% | 9 | 1º | 5º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Yo Bertie | 2 Rockmount Moe | 68% | 9 | 1º | 2º | ✅ acertou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 1 Sandlash Sunrise | 84% | 10 | 2º | 4º | ✅ acertou |
| 18:18 Sheffield | Padrão | 4 Rossa Zinnia | 1 Sandlash Sunrise | 78% | 9 | 5º | 4º | ❌ errou |
| 18:18 Sheffield | Padrão | 2 Harton Nipper | 1 Sandlash Sunrise | 70% | 9 | 3º | 4º | ✅ acertou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 5 Economicalreason | 62% | 10 | 2º | 1º | ❌ errou |
| 18:18 Sheffield | Padrão | 3 Doubtful Diamond | 4 Rossa Zinnia | 61% | 9 | 2º | 5º | ✅ acertou |
| 18:33 Romford | Padrão | 5 Pitchestoriches | 2 Velvet Kaela | 68% | 9 | 1º | 2º | ✅ acertou |
| 18:43 Sunderland | Padrão | 3 Ambers Hope | 6 Colrose Lady | 68% | 10 | 4º | 1º | ❌ errou |
| 18:43 Sunderland | Padrão | 3 Ambers Hope | 2 Seefin Bobby | 63% | 9 | 4º | 6º | ✅ acertou |
| 18:43 Sunderland | Padrão | 5 Rossa Bella | 2 Seefin Bobby | 62% | 9 | 2º | 6º | ✅ acertou |
| 18:48 Dunstall Park | Padrão | 4 Children Say | 3 Kelseys Angel | 68% | 9 | 3º | 5º | ✅ acertou |
| 18:48 Dunstall Park | Padrão | 4 Children Say | 1 Moyar Ivy | 59% | 9 | 3º | 2º | ❌ errou |
| 18:53 Romford | Padrão | 2 Jays Bruno | 5 Remember Ronnie | 77% | 9 | 6º | 1º | ❌ errou |
| 18:58 Sheffield | Padrão | 4 Cavies Orla | 6 Crystal Jet | 74% | 9 | 3º | 4º | ✅ acertou |
| 19:04 Harlow | Padrão | 1 Jura Yala Enki | 4 Luminous Cutie | 63% | 10 | 1º | 5º | ✅ acertou |
| 19:24 Harlow | Padrão | 1 Kender | 3 Savana Catapilla | 72% | 10 | 3º | 2º | ❌ errou |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 6 Ballybacon Hero | 83% | 10 | fora top3 | fora top3 | — |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 5 Thomasins Cross | 79% | 9 | fora top3 | fora top3 | — |
| 19:31 Clonmel | Padrão | 3 Cuteen Harry | 1 Tullovin Bucko | 78% | 10 | fora top3 | 1º | ❌ errou |
| 19:31 Clonmel | Padrão | 4 Raceway Holly | 6 Ballybacon Hero | 66% | 10 | 2º | fora top3 | ✅ acertou |
| 19:31 Clonmel | Padrão | 1 Tullovin Bucko | 6 Ballybacon Hero | 59% | 9 | 1º | fora top3 | ✅ acertou |
| 19:31 Clonmel | Padrão | 5 Thomasins Cross | 6 Ballybacon Hero | 57% | 9 | fora top3 | fora top3 | — |
| 19:38 Sheffield | Padrão | 2 Oglala Ondo | 1 Keady Corky | 85% | 9 | 2º | 4º | ✅ acertou |
| 19:42 Shelbourne Park | Padrão | 5 Rios Miracle | 2 Devalera | 76% | 9 | 1º | 4º | ✅ acertou |
| 19:42 Shelbourne Park | Padrão | 4 Fercullen Ryan | 1 Old Cairo | 72% | 9 | 5º | 3º | ❌ errou |
| 19:43 Sunderland | Padrão | 5 Endova Chance | 6 Bangersandsmash | 73% | 9 | 1º | 2º | ✅ acertou |
| 19:51 Clonmel | Padrão | 4 Samrose Express | 2 Minor Cashout | 69% | 10 | 3º | 4º | ✅ acertou |
| 19:51 Clonmel | Padrão | 4 Samrose Express | 5 Glenbervie Chubs | 66% | 9 | 3º | 1º | ❌ errou |
| 19:58 Galway | Padrão | 1 Heathlawn Cash | 6 Megans Return | 80% | 9 | 3º | 5º | ✅ acertou |
| 19:58 Galway | Padrão | 1 Heathlawn Cash | 3 Let Them Talk | 79% | 9 | 3º | 6º | ✅ acertou |
| 19:58 Sheffield | Padrão | 3 Ridgedale Mazza | 1 Mistley Memory | 64% | 9 | 2º | 4º | ✅ acertou |
| 19:58 Sheffield | Padrão | 3 Ridgedale Mazza | 6 Colrose Flyer | 58% | 9 | 2º | 6º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 56/125

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 6 (50%) | 8 (67%) |
| Clonmel | 2 | 0 (0%) | 1 (50%) |
| Dunstall Park | 6 | 1 (17%) | 4 (67%) |
| Galway | 1 | 0 (0%) | 0 (0%) |
| Harlow | 21 | 5 (24%) | 15 (71%) |
| Hove | 12 | 1 (8%) | 6 (50%) |
| Kilkenny | 2 | 1 (50%) | 2 (100%) |
| Kinsley | 12 | 4 (33%) | 8 (67%) |
| Lifford | 2 | 1 (50%) | 1 (50%) |
| Limerick | 2 | 0 (0%) | 1 (50%) |
| Mullingar | 8 | 3 (38%) | 5 (62%) |
| Newcastle | 9 | 3 (33%) | 5 (56%) |
| Romford | 5 | 1 (20%) | 4 (80%) |
| Sheffield | 5 | 0 (0%) | 3 (60%) |
| Shelbourne Park | 1 | 0 (0%) | 1 (100%) |
| Star Pelaw | 7 | 2 (29%) | 4 (57%) |
| Sunderland | 4 | 1 (25%) | 3 (75%) |
| Towcester | 12 | 1 (8%) | 4 (33%) |
| Tralee | 1 | 0 (0%) | 1 (100%) |
| Waterford | 1 | 0 (0%) | 0 (0%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 225 | 1 | 0 (0%) | 1 (100%) |
| 238 | 12 | 3 (25%) | 10 (83%) |
| 245 | 3 | 0 (0%) | 1 (33%) |
| 268 | 5 | 0 (0%) | 2 (40%) |
| 270 | 9 | 2 (22%) | 5 (56%) |
| 277 | 5 | 2 (40%) | 3 (60%) |
| 280 | 2 | 0 (0%) | 0 (0%) |
| 285 | 2 | 0 (0%) | 1 (50%) |
| 297 | 1 | 0 (0%) | 0 (0%) |
| 400 | 3 | 0 (0%) | 2 (67%) |
| 415 | 9 | 2 (22%) | 5 (56%) |
| 435 | 4 | 2 (50%) | 3 (75%) |
| 450 | 4 | 1 (25%) | 3 (75%) |
| 460 | 4 | 0 (0%) | 0 (0%) |
| 462 | 7 | 4 (57%) | 6 (86%) |
| 480 | 30 | 8 (27%) | 18 (60%) |
| 491 | 7 | 4 (57%) | 5 (71%) |
| 500 | 15 | 0 (0%) | 9 (60%) |
| 575 | 1 | 1 (100%) | 1 (100%) |
| 695 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 397 (0%)
  - médio: 0 de 165 (0%)
  - alto: 0 de 20 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | A7 415m | 1 Skidrow Jake 90p 20% > 4 My Fancy Ways 89p 20% > 2 Havana Belle 88p 19% | 6 Double Errill 3/1 > 2 Havana Belle 4/5F > 1 Skidrow Jake 11/2 | ❌ | ❌ |
| 10:48 Harlow R2 | D5 238m | 2 Rathmeehan Suzy 114p 32% > 6 Jamaica Luna 93p 21% > 1 Sunnyside Ellie 89p 19% | 2 Rathmeehan Suzy 11/2 > 4 Edanmount Lady 9/4 > 6 Jamaica Luna 7/1 | ✅ | ✅ |
| 11:01 Hove R1 | A9 500m | 5 Punkrockrhapsody 121p 40% > 4 Droopys Givitago 88p 21% > 6 Sharp Surprise 78p 17% | 2 Courancove Cat 11/4 > 1 Clairekeith Kiki 5/2 > 4 Droopys Givitago 5/4F | ❌ | ❌ |
| 11:04 Harlow R3 | A7 415m | 6 Skidrow Strongbo 97p 31% > 3 Browns Barbie 90p 27% > 5 Me Bundee 82p 23% | 5 Me Bundee 11/10F > 6 Skidrow Strongbo 6/1 > 1 Blue Gemstone 2/1 | ❌ | ✅ |
| 11:09 Central Park R1 | D3 277m | 4 Pearces Bluebell 117p 28% > 6 Pearces Turbo 96p 19% > 3 Scary Moll Dolls 94p 18% | 5 Havana Skater 11/2 > 1 Scilly Paris 17/2 > 6 Pearces Turbo 13/2 | ❌ | ❌ |
| 11:13 Mullingar R1 | A6 480m | 4 Drumdoit Amad 116p 27% > 3 Killeshil Hazel 107p 23% > 6 Revilo Grace 105p 22% | 5 Crunchie 9/2 > 2 Downgraded 10/1 > 1 Exiles Bucko 5/4F | ❌ | ❌ |
| 11:18 Hove R2 | A8 500m | 6 Coppice Gemini 96p 26% > 4 Stefans Bomb 90p 23% > 2 Draconian Times 89p 23% | 2 Draconian Times 3/1 > 5 Feelin Luckypunk 9/4F > 6 Coppice Gemini 11/4 | ❌ | ✅ |
| 11:21 Harlow R4 | D5 238m | 3 Market 105p 28% > 5 Boreen Pearl 97p 24% > 1 Makeit Sway 89p 20% | 1 Makeit Sway 6/4 > 2 Old Bed Forrest 11/4 > 6 Hey Hurricane 11/8F | ❌ | ✅ |
| 11:27 Central Park R2 | A3 491m | 1 Burgess Sophia 131p 41% > 5 Swift Quail 128p 39% > 3 Hollyoak Pablo 77p 14% | 1 Burgess Sophia EvsF > 4 Beach Trip 3/1 > 5 Swift Quail 13/2 | ✅ | ✅ |
| 11:29 Mullingar R2 | A1 480m | 5 Pat The Doc 134p 32% > 6 Phoenix Lana 132p 31% > 2 Once Sober 91p 14% | 2 Once Sober 7/4 > 5 Pat The Doc 6/5F > 6 Phoenix Lana 9/4 | ❌ | ✅ |
| 11:34 Hove R3 | A2 500m | 5 Pour Decisions 122p 33% > 1 Yougo Jazz 100p 22% > 2 Bless Ya Heart 86p 16% | 4 Chain Of Hope 11/2 > 3 Droopys Playgirl 9/4 > 5 Pour Decisions 7/2 | ❌ | ❌ |
| 11:38 Harlow R5 | A7 415m | 5 Ballintine Ten 102p 28% > 3 Tiermana Sally 100p 26% > 1 Salems Disaronno 88p 21% | 6 Salems Margarita 4/1 > 1 Salems Disaronno EvsF > 3 Tiermana Sally 2/1 | ❌ | ❌ |
| 11:43 Central Park R3 | D2 277m | 1 Hollyhill Shari 114p 26% > 5 Cyclers Storm 104p 21% > 4 Ballinabola Lara 100p 19% | 5 Cyclers Storm 15/2 > 1 Hollyhill Shari 9/4J > 2 Barnfield Bonbon 7/2 | ❌ | ✅ |
| 11:45 Mullingar R3 | A5 480m | 1 Moyvoughly Shine 108p 25% > 4 Phoenix Angel 98p 20% > 5 Umblievable Like 87p 17% | 5 Umblievable Like 7/2 > 4 Phoenix Angel 13/8F > 6 Keanos Magic 7/1 | ❌ | ✅ |
| 11:52 Hove R4 | A1 500m | 2 Jacktavern Mojo 119p 29% > 6 Studley Dudley 112p 25% > 4 Droopys Runaway 106p 23% | 1 Dashing Millie 4/1 > 3 Unlock The Ace 9/2 > 2 Jacktavern Mojo 15/8 | ❌ | ❌ |
| 11:54 Harlow R6 | D3 238m | 3 Sloyans Ace 118p 33% > 6 Minnies Vika 97p 22% > 1 More Firepower 91p 19% | 6 Minnies Vika 5/1 > 2 Rains Bono 9/4 > 1 More Firepower 9/2 | ❌ | ✅ |
| 12:01 Central Park R4 | A1 491m | 5 Jumpstart Sarah 126p 31% > 4 Cold Blow Lane 104p 20% > 1 Devonshire Lady 100p 18% | 5 Jumpstart Sarah 9/2 > 6 Swift What 3/1 > 1 Devonshire Lady 11/4J | ✅ | ✅ |
| 12:04 Mullingar R4 | A4 480m | 6 Lahinch Toby 113p 27% > 4 Lightfoot Vine 96p 19% > 5 Tonight Only 91p 18% | 6 Lahinch Toby 7/4F > 4 Lightfoot Vine 3/1 > 2 Killeshil Oak 7/2 | ✅ | ✅ |
| 12:09 Hove R5 | A7 500m | 4 Mad Mouse 117p 36% > 6 Rifle Bullet 93p 23% > 1 Ballyhimikin Pat 75p 16% | 1 Ballyhimikin Pat 5/2 > 3 Chisem Mike 10/3 > 6 Rifle Bullet 4/1 | ❌ | ✅ |
| 12:12 Harlow R7 | A7 415m | 2 Day Tripper 115p 30% > 6 Ardnasool Hulk 95p 20% > 1 Be The Key 83p 16% | 2 Day Tripper 11/4 > 1 Be The Key 11/2 > 4 Maddox Rose 11/2 | ✅ | ✅ |
| 12:18 Central Park R5 | D5 277m | 3 Snodland Sniper 142p 49% > 1 Renaes Girl 84p 15% > 5 Marinas Bubble 76p 13% | 3 Snodland Sniper 2/9F > 5 Marinas Bubble 16/1 > 6 Closed Route 11/2 | ✅ | ✅ |
| 12:21 Mullingar R5 | A4 480m | 3 Lahinch Molly 130p 34% > 4 Lilly Hopper 114p 25% > 2 Saimer Skyline 87p 14% | 5 Cloneden Shadow 3/1 > 2 Saimer Skyline 6/1 > 3 Lahinch Molly 6/4F | ❌ | ❌ |
| 12:26 Hove R6 | A5 500m | 3 Third Generation 125p 37% > 6 Ballybob Curtis 109p 27% > 2 Millers Sapphire 88p 17% | 1 Never Let Go 9/4 > 2 Millers Sapphire 3/1 > 3 Third Generation 11/4 | ❌ | ❌ |
| 12:29 Harlow R8 | D5 238m | 6 Royston Rubble 123p 38% > 4 Crying Jonesy 101p 24% > 5 Spooky Candy 77p 15% | 4 Crying Jonesy EvsF > 3 Traptoline Elena 4/1 > 1 Campside Nelly 7/2 | ❌ | ✅ |
| 12:34 Central Park R6 | A5 491m | 3 Montana Faithful 117p 41% > 1 Abbodabbo Emma 89p 23% > 6 Beach Party 84p 21% | 3 Montana Faithful 4/5F > 6 Beach Party 9/2 > 1 Abbodabbo Emma 2/1 | ✅ | ✅ |
| 12:38 Mullingar R6 | A6 480m | 3 Clodcar Lilly 109p 30% > 5 Getup Me Moosh 100p 25% > 4 Ardbally Queen 99p 24% | 3 Clodcar Lilly 13/8F > 2 Kuma Harley 15/2 > 5 Getup Me Moosh 5/2 | ✅ | ✅ |
| 12:42 Hove R7 | D4 285m | 6 Kates Honey 134p 48% > 5 Signet Cooper 104p 26% > 1 Selker Bay Belle 84p 18% | 3 Dunquin Rambler 11/4 > 6 Kates Honey EvsF > 5 Signet Cooper 4/1 | ❌ | ❌ |
| 12:46 Harlow R9 | D5 238m | 6 Yahoo Anna 128p 39% > 5 Clasheen Runaway 116p 30% > 3 Bambina 69p 12% | 6 Yahoo Anna EvsF > 5 Clasheen Runaway 7/4 > 3 Bambina 9/2 | ✅ | ✅ |
| 12:51 Central Park R7 | D1 277m | 5 Earls Rosie 129p 32% > 4 Anglesey West 104p 19% > 2 Bumble Brie 99p 17% | 5 Earls Rosie 9/2 > 4 Anglesey West 9/2 > 2 Bumble Brie 6/5F | ✅ | ✅ |
| 12:54 Mullingar R7 | A2 480m | 1 Pretty Babe 130p 36% > 2 Scary Journey 97p 19% > 4 Hotshot Shadow 92p 17% | 1 Pretty Babe 11/8F > 2 Scary Journey 5/1 > 6 Trapper Suzie 7/2 | ✅ | ✅ |
| 12:59 Hove R8 | A1 500m | 3 Droopys Delux 120p 31% > 2 Yougo Freddie 115p 28% > 5 Westwood Ted 91p 17% | 1 Sheer Haze 5/2 > 2 Yougo Freddie 7/2 > 5 Westwood Ted 11/4 | ❌ | ❌ |
| 13:03 Harlow R10 | A6 415m | 6 For Noreen 121p 37% > 1 Old Fort Oak 97p 23% > 4 Cofam Spurs 85p 18% | 2 Nipper 7/2 > 6 For Noreen 7/4J > 4 Cofam Spurs 7/2 | ❌ | ❌ |
| 13:08 Central Park R8 | A3 491m | 1 Swift Paxton 125p 35% > 6 Roaming Polly 116p 29% > 5 Harlequin Missy 91p 17% | 1 Swift Paxton 6/5F > 6 Roaming Polly 9/4 > 2 Super Cooper 3/1 | ✅ | ✅ |
| 13:12 Mullingar R8 | A7 480m | 1 Apache Robin 119p 33% > 3 Hennos Scamp 98p 21% > 5 Theos Star 84p 16% | 4 Killeshil Birch 9/2 > 1 Apache Robin 7/4 > 3 Hennos Scamp 5/1 | ❌ | ❌ |
| 13:17 Hove R9 | A3 500m | 6 Public Warning 135p 43% > 5 Jacktavern Lab 103p 22% > 1 Romeo Havok 82p 15% | 1 Romeo Havok 4/1 > 2 Swift Zane 6/1 > 4 Killeacle Kobe 7/2 | ❌ | ✅ |
| 13:19 Harlow R11 | D4 238m | 4 Jamaica Smiles 132p 38% > 6 Rapido Aria 122p 31% > 5 Foxrock Cupatae 82p 14% | 1 Essex Rosie 5/2 > 6 Rapido Aria 11/4 > 5 Foxrock Cupatae 7/2 | ❌ | ❌ |
| 13:26 Central Park R9 | D4 277m | 3 Deelish Millie 126p 38% > 6 Barnora Alexa 94p 20% > 1 Light Blossom 89p 18% | 2 Hollyoak Poppet 9/2 > 3 Deelish Millie 15/8 > 1 Light Blossom 5/1 | ❌ | ❌ |
| 13:33 Hove R10 | A10 500m | 4 Punk Rock Puff 116p 44% > 2 Melbury Tyr 98p 31% > 1 Kerrs Titan 58p 14% | 2 Melbury Tyr 6/4 > 5 Crude Dude 5/1 > 4 Punk Rock Puff 5/4F | ❌ | ✅ |
| 13:37 Harlow R12 | D5 238m | 5 Mulrankin Hill 108p 28% > 3 Wastehouse Kris 103p 25% > 4 Lemon Beaufort 101p 24% | 1 Battle Ariya 5/1 > 2 Hes Always Right 8/1 > 3 Wastehouse Kris 8/1 | ❌ | ❌ |
| 13:42 Central Park R10 | A1 491m | 6 Droopys Samara 119p 28% > 1 Millbank Rocco 118p 27% > 4 Beach Time 114p 25% | 1 Millbank Rocco 9/4 > 3 Cronody Versa 9/2 > 4 Beach Time 13/2 | ❌ | ✅ |
| 13:51 Hove R11 | D1 285m | 6 Montalto Star 125p 35% > 5 Elite Liberty 101p 22% > 4 Barley Mo 84p 15% | 4 Barley Mo 9/2 > 1 Move Over Eva 10/11F > 2 Why So Blue 10/1 | ❌ | ✅ |
| 13:54 Harlow R13 | A7 415m | 3 Ballybrennan Tim 119p 36% > 1 Faces And Places 94p 22% > 6 Scroggy Moe 93p 21% | 3 Ballybrennan Tim 11/2 > 1 Faces And Places 10/3 > 6 Scroggy Moe 7/2 | ✅ | ✅ |
| 13:59 Central Park R11 | A2 491m | 1 Beach Bar 134p 42% > 6 Woodys Wonder 128p 37% > 3 Hollyoak Bailey 80p 14% | 5 Beach Body 10/1 > 2 Drumdoit Dorgu 5/2 > 1 Beach Bar 3/1 | ❌ | ❌ |
| 14:07 Hove R12 | S2 695m | 1 Burrows Dilemma 0p 0% > 2 Candolim Getaway 0p 0% > 4 Azura Skye 0p 0% | 1 Burrows Dilemma 5/1 > 2 Candolim Getaway 13/8 > 4 Azura Skye 8/1 | ✅ | ✅ |
| 14:11 Harlow R14 | D5 238m | 5 Edermine Magic 114p 33% > 3 Cree Lullaby 99p 24% > 2 Mud Dog 75p 15% | 3 Cree Lullaby 7/1 > 5 Edermine Magic 7/2 > 6 Cofam Tiger 15/8 | ❌ | ✅ |
| 14:14 Central Park R12 | A4 491m | 6 Aghaburren Pete 108p 24% > 3 Pearces Willow 107p 23% > 4 Russmur Dancer 97p 19% | 1 Beach Bum 2/1 > 6 Aghaburren Pete 6/5F > 4 Russmur Dancer 9/2 | ❌ | ❌ |
| 14:23 Towcester R1 | B4 460m | 6 Bossy Bullet 139p 45% > 5 Amka Bruce 97p 19% > 2 Topper Shea 86p 16% | 4 Mustang Mitoma 4/11F > 6 Bossy Bullet 4/1 > 5 Amka Bruce 10/1 | ❌ | ❌ |
| 14:26 Star Pelaw R1 | A4 435m | 3 Cornforth Mist 120p 35% > 4 Rios July 106p 26% > 5 Donishall Aaron 89p 19% | 3 Cornforth Mist 11/10F > 2 Brindle Diva 5/2 > 6 Grouchos Benn 20/1 | ✅ | ✅ |
| 14:29 Kinsley R1 | D4 268m | 1 Westfield Wispa 137p 46% > 2 Catunda Nova 123p 35% > 5 Backdrop 70p 12% | 6 Rackethall Angel 9/2 > 2 Catunda Nova 7/4F > 1 Westfield Wispa 9/4 | ❌ | ❌ |
| 14:36 Newcastle R1 | A4 480m | 6 Blackhouse Flock 121p 31% > 1 Tyne Tees Richie 91p 17% > 3 Lethal Jack 90p 17% | 6 Blackhouse Flock 10/3 > 1 Tyne Tees Richie 13/2 > 5 Lump On Col 9/1 | ✅ | ✅ |
| 14:41 Towcester R2 | D3 270m | 6 Frankton Poppy 126p 33% > 1 Snaffi Star 122p 31% > 2 Monroe Bess 100p 20% | 4 Makeit Razldazl 4/1 > 3 Amka Jax 11/2 > 6 Frankton Poppy 9/4F | ❌ | ❌ |
| 14:44 Star Pelaw R2 | D3 245m | 1 Hi Tyson 124p 36% > 5 Phantasma 106p 24% > 6 Luminous Busty 89p 18% | 4 Vale Spot 6/5 > 1 Hi Tyson 10/11F > 6 Luminous Busty 11/2 | ❌ | ❌ |
| 14:48 Kinsley R2 | A6 462m | 4 Ballintuber Eve 122p 39% > 3 Snazzy Roadwheel 85p 19% > 5 Individual Man 82p 18% | 1 Flyers Lemon 2/1F > 2 Ballymac Frisby 10/3 > 5 Individual Man 11/2 | ❌ | ❌ |
| 15:01 Towcester R3 | A7 500m | 2 Speedy Painter 115p 40% > 5 Mums Image 92p 25% > 3 Melbury Galaxy 83p 21% | 4 Frankton Dan 8/11F > 5 Mums Image 9/4 > 1 Aunty Flo 11/1 | ❌ | ❌ |
| 15:07 Kinsley R3 | D5 268m | 1 Hazelgrove Flash 126p 31% > 2 Makeit Baroness 123p 30% > 5 Swift Perry 89p 15% | 6 Queen Babs 5/1 > 1 Hazelgrove Flash 11/8F > 5 Swift Perry 13/2 | ❌ | ❌ |
| 15:13 Newcastle R3 | A2 480m | 4 Wipe The Slate 134p 48% > 5 Zenith Mikmacker 96p 22% > 1 Hardwick Teddy 80p 16% | 2 Blackhouse Lewi 5/2 > 6 Drive On Flint 11/2 > 1 Hardwick Teddy 15/2 | ❌ | ❌ |
| 15:19 Towcester R4 | A6 500m | 6 Arrigle Blue 114p 31% > 3 Longcroft Prince 102p 25% > 1 Trapstylebashful 99p 23% | 3 Longcroft Prince 5/6F > 4 Easy Links 4/1 > 6 Arrigle Blue 11/2 | ❌ | ✅ |
| 15:22 Star Pelaw R4 | A2 435m | 3 Cornforth Hero 152p 53% > 6 Trimmer Thunder 87p 15% > 2 Brassneck Usyk 78p 12% | 4 Donishall Ajay 15/8 > 3 Cornforth Hero EvsF > 2 Brassneck Usyk 12/1 | ❌ | ❌ |
| 15:26 Kinsley R4 | A3 462m | 1 Deecee Smile 120p 33% > 4 Grantstown Road 116p 31% > 5 Ramblin Frosty 79p 15% | 1 Deecee Smile 2/1 > 4 Grantstown Road 6/4F > 2 Crystal Ray 12/1 | ✅ | ✅ |
| 15:38 Towcester R5 | D5 270m | 5 Magical Pippa 138p 41% > 1 Lady Wivasparkle 102p 20% > 2 Ollys Jill 83p 14% | 5 Magical Pippa 4/9F > 2 Ollys Jill 9/1 > 1 Lady Wivasparkle 10/3 | ✅ | ✅ |
| 15:41 Star Pelaw R5 | A2 435m | 1 Freedom Pro Am 134p 40% > 3 Affane Fox 101p 21% > 5 Laylas Legend 98p 19% | 1 Freedom Pro Am 15/8 > 6 Toonrlee 10/1 > 4 Francisco Bay 7/1 | ✅ | ✅ |
| 15:44 Kinsley R5 | D2 268m | 5 Private Kevin 114p 24% > 6 Bellmore Ozzy 110p 23% > 3 Brumbys Best 100p 19% | 3 Brumbys Best 7/2 > 6 Bellmore Ozzy 5/2 > 5 Private Kevin 6/1 | ❌ | ✅ |
| 15:51 Newcastle R5 | A6 480m | 3 Geordie Gordon 113p 33% > 4 Texas Queen 94p 23% > 5 Blackhouse Peggy 81p 17% | 2 Chips Ahoy 3/1 > 4 Texas Queen 9/4C > 5 Blackhouse Peggy 9/4C | ❌ | ❌ |
| 15:57 Towcester R6 | B5 460m | 4 Darraghs Dream 137p 39% > 6 Pullinamixer 100p 19% > 2 Savana Limani 90p 15% | 1 Jackies Hero 5/1 > 6 Pullinamixer 7/2 > 4 Darraghs Dream 11/8F | ❌ | ❌ |
| 15:59 Star Pelaw R6 | D2 245m | 1 Millroad Rain 126p 53% > 5 Keefill Digger 89p 25% > 6 Get Thumper 81p 21% | 5 Keefill Digger 4/1 > 6 Get Thumper 15/8 > 1 Millroad Rain 4/1 | ❌ | ✅ |
| 16:03 Kinsley R6 | A6 462m | 1 Grumpy Adagio 117p 39% > 4 Mingdrum Focus 113p 36% > 5 Deecee Phoenix 71p 16% | 5 Deecee Phoenix 4/7F > 1 Grumpy Adagio 4/1 > 4 Mingdrum Focus 9/4 | ❌ | ✅ |
| 16:09 Newcastle R6 | A3 480m | 3 Highview Disco 120p 30% > 1 Tinnock Sheba 94p 18% > 5 Crooks Nottofar 86p 15% | 3 Highview Disco 15/8F > 1 Tinnock Sheba 13/2 > 2 Fabulous Show 7/2 | ✅ | ✅ |
| 16:16 Towcester R7 | D2 270m | 4 Amka Patch 129p 56% > 2 Newline Codi 88p 25% > 5 Trapstyle Dopey 75p 19% | 3 Calypso Blaze 6/5F > 4 Amka Patch 9/2 > 2 Newline Codi 2/1 | ❌ | ❌ |
| 16:18 Star Pelaw R7 | D1 245m | 5 Quivers View 125p 34% > 6 Bitzer Maloney 113p 27% > 3 Coolavannydelboy 86p 16% | 4 Inclement Dancer 7/1 > 1 Westforth Sammy 7/1 > 6 Bitzer Maloney 13/8 | ❌ | ❌ |
| 16:22 Kinsley R7 | A5 462m | 1 Zebedee Paphos 115p 33% > 6 Revilo Eagle 95p 22% > 4 Lightfoot Rosa 91p 21% | 1 Zebedee Paphos 11/10F > 3 Russian Doctor 3/1 > 5 Twisted Logic 4/1 | ✅ | ✅ |
| 16:28 Newcastle R7 | A5 480m | 2 Solway Luna 120p 43% > 1 Thetimetoshine 91p 24% > 4 Blackhousereggie 86p 22% | 3 Annies Wildcat 9/2 > 4 Blackhousereggie 9/2 > 1 Thetimetoshine 5/1 | ❌ | ❌ |
| 16:34 Towcester R8 | B3 460m | 6 Ballymac Andre 129p 33% > 5 Dairyland Jimmy 104p 20% > 3 Miss Money Mad 94p 17% | 1 Trapstyle Bluey 4/1 > 4 Ya Rite 9/2 > 2 Ballymac Nuna 2/1F | ❌ | ❌ |
| 16:37 Star Pelaw R8 | A3 435m | 6 Spy Master 121p 33% > 4 Mirandas Best 114p 29% > 2 Links Ginola 88p 17% | 4 Mirandas Best EvsF > 1 Inclement Shadow 3/1 > 6 Spy Master 9/4 | ❌ | ✅ |
| 16:41 Kinsley R8 | A4 462m | 4 Conlig Annie 133p 43% > 1 Grovenor Lynx 91p 19% > 3 Killieford Alpha 79p 15% | 4 Conlig Annie 9/4F > 2 Hollywell Spice 4/1 > 1 Grovenor Lynx 3/1 | ✅ | ✅ |
| 16:53 Towcester R9 | B1 460m | 1 Skilled Prince 114p 29% > 2 Highview Conor 93p 19% > 5 Mustang Fashion 92p 19% | 6 Cragbrien Fire 6/1 > 3 Parkview Jack 9/4 > 1 Skilled Prince 7/2 | ❌ | ❌ |
| 16:59 Kinsley R9 | D3 268m | 1 Coastal Fever 117p 28% > 4 Toems Diva 106p 23% > 5 Glenvale Dave 91p 17% | 4 Toems Diva 9/4J > 1 Coastal Fever 9/4J > 5 Glenvale Dave 9/2 | ❌ | ✅ |
| 17:06 Newcastle R9 | A3 480m | 4 Fabulous Leona 114p 29% > 1 Howay Ramsey 114p 29% > 3 Amigan Nina 100p 22% | 4 Fabulous Leona 9/2 > 2 Coonough Danny 10/3 > 6 Indelible Mark 11/2 | ✅ | ✅ |
| 17:12 Towcester R10 | D1 270m | 2 Mustang Razor 114p 29% > 6 Miami Mission 101p 22% > 4 Strawberry Moon 101p 22% | 3 Greencroft Jenga 13/2 > 4 Strawberry Moon 2/1 > 1 Trapstyle Happy 10/3 | ❌ | ❌ |
| 17:18 Kinsley R10 | A4 462m | 4 Norristown May 131p 42% > 3 Critical Katie 93p 20% > 1 Ballymac Dalton 83p 16% | 1 Ballymac Dalton 9/4 > 5 Ventry Oracle 10/1 > 4 Norristown May 5/4F | ❌ | ✅ |
| 17:24 Newcastle R10 | A8 480m | 5 Emmas Teddy 117p 35% > 6 Droopys Lakota 116p 34% > 3 Kittys Nibbles 70p 13% | 3 Kittys Nibbles 5/1 > 4 Solway Charm 5/2 > 5 Emmas Teddy EvsF | ❌ | ✅ |
| 17:31 Towcester R11 | A5 500m | 3 Savana Perama 110p 29% > 2 Ballymac Nats 106p 27% > 4 Sonic Blitzen 88p 19% | 4 Sonic Blitzen 3/1 > 3 Savana Perama 7/2 > 1 Moolah 14/1 | ❌ | ✅ |
| 17:37 Kinsley R11 | D3 268m | 2 Grumpy Florence 112p 29% > 6 Lynnway Again 108p 27% > 1 Disengage 85p 17% | 5 Hazelgrove Pearl 8/11F > 4 Romantic Ben 12/1 > 1 Disengage 9/2 | ❌ | ❌ |
| 17:43 Newcastle R11 | A3 480m | 6 Annadown Alice 133p 47% > 3 Droopys Getin 97p 23% > 4 Fabulous Kimiko 91p 20% | 5 Hillhead Duke 13/2 > 1 Dunelm Le Fee 4/1 > 3 Droopys Getin EvsF | ❌ | ❌ |
| 17:49 Towcester R12 | D5 270m | 4 Greencroft Style 111p 26% > 6 Dark Lady 103p 22% > 2 Jimmyintheboot 90p 17% | 2 Jimmyintheboot 11/10F > 6 Dark Lady 6/1 > 3 Unknown Alpha 4/1 | ❌ | ✅ |
| 17:56 Kinsley R12 | A5 462m | 5 Crystal Xena 116p 41% > 1 Glenbrookdiamond 89p 24% > 3 Lantern Bright 79p 20% | 5 Crystal Xena 2/1F > 3 Lantern Bright 4/1 > 1 Glenbrookdiamond 5/2 | ✅ | ✅ |
| 18:02 Newcastle R12 | A5 480m | 6 Drombeg Olive 125p 33% > 5 Solway Pearl 98p 20% > 3 Highview Edge 85p 15% | 5 Solway Pearl 3/1 > 3 Highview Edge 5/2F > 1 Whitehills Moses 13/2 | ❌ | ✅ |
| 18:08 Dunstall Park R1 | A3 480m | 4 Darbys Harlie 127p 39% > 1 Skin Fade 96p 21% > 3 Beaming Ayra 87p 18% | 1 Skin Fade 11/2 > 6 Seomra Ophelia 11/10F > 2 Deelish Chase 9/1 | ❌ | ✅ |
| 18:11 Harlow R15 | D4 238m | 3 Yo Bertie 133p 43% > 2 Rockmount Moe 96p 20% > 4 Jura Go Bucko 76p 14% | 3 Yo Bertie 11/10F > 2 Rockmount Moe 9/2 > 1 Townsend Tonya 7/1 | ✅ | ✅ |
| 18:18 Sheffield R1 | A3 500m | 3 Doubtful Diamond 125p 35% > 4 Rossa Zinnia 103p 22% > 5 Economicalreason 100p 21% | 5 Economicalreason 11/2 > 3 Doubtful Diamond 9/4F > 2 Harton Nipper 5/2 | ❌ | ✅ |
| 18:23 Sunderland R1 | A3 450m | 6 Shanmoyle Mary 115p 31% > 5 Timmys Diva 101p 23% > 1 Skeard Betty 97p 22% | 1 Skeard Betty 2/1J > 5 Timmys Diva 7/1 > 3 Bethlehems Star 3/1 | ❌ | ✅ |
| 18:28 Dunstall Park R2 | D1 270m | 6 Noels Wizard 132p 32% > 2 Miss Milo 118p 24% > 3 Elsies Champ 105p 19% | 2 Miss Milo 11/2 > 4 Millbank Burner 4/1 > 3 Elsies Champ 17/2 | ❌ | ✅ |
| 18:29 Harlow R16 | A7 415m | 3 Doreens Poppy 108p 31% > 5 Townsend Margo 98p 26% > 1 Yo Twilight 84p 19% | 1 Yo Twilight 5/1 > 3 Doreens Poppy 10/11F > 2 Savana Max 12/1 | ❌ | ✅ |
| 18:33 Romford R1 | A6 400m | 3 Twizzle 110p 29% > 5 Pitchestoriches 96p 22% > 6 Milltown Kim 75p 15% | 5 Pitchestoriches 11/4F > 2 Velvet Kaela 9/1 > 3 Twizzle 9/2 | ❌ | ✅ |
| 18:38 Sheffield R2 | D4 280m | 1 Wellfield Kismet 144p 69% > 5 Ballycowen Mara 80p 19% > 2 Giddyup Fly 54p 12% | 6 Onlyfoolsnhorses 7/4F > 2 Giddyup Fly 11/2 > 3 Easy Opalite 2/1 | ❌ | ❌ |
| 18:43 Sunderland R2 | A5 450m | 3 Ambers Hope 98p 22% > 1 Bawn Dawn 97p 21% > 5 Rossa Bella 94p 20% | 6 Colrose Lady 5/1 > 5 Rossa Bella 7/2 > 4 Strike It Hannah 6/1 | ❌ | ❌ |
| 18:46 Harlow R17 | D5 238m | 3 Savana Monica 126p 39% > 4 Britbull Mafia 86p 18% > 1 Jumbos Cairo 84p 17% | 1 Jumbos Cairo 4/1 > 3 Savana Monica 4/1 > 5 Hawthorn Grange 11/8F | ❌ | ✅ |
| 18:48 Dunstall Park R3 | D4 270m | 2 Longrange Comet 122p 35% > 4 Children Say 103p 24% > 1 Moyar Ivy 85p 17% | 2 Longrange Comet 11/4 > 1 Moyar Ivy 13/8J > 4 Children Say 13/8J | ✅ | ✅ |
| 18:53 Romford R2 | A4 400m | 2 Jays Bruno 123p 32% > 6 Blazeaway Blue 111p 25% > 1 Bubbly Fury 91p 17% | 5 Remember Ronnie 9/2 > 6 Blazeaway Blue 6/1 > 1 Bubbly Fury 3/1 | ❌ | ❌ |
| 18:58 Sheffield R3 | A6 500m | 4 Cavies Orla 113p 26% > 2 Catunda Trixie 105p 22% > 3 Beaming Lasair 99p 20% | 3 Beaming Lasair 8/13F > 2 Catunda Trixie 13/2 > 4 Cavies Orla 6/1 | ❌ | ✅ |
| 19:03 Sunderland R3 | A1 450m | 2 Strike It Odette 128p 40% > 5 Knockduff Auz 110p 28% > 6 Torpedo Gone 101p 23% | 6 Torpedo Gone 9/4 > 3 Shinjim Magic 13/2 > 2 Strike It Odette 10/11F | ❌ | ✅ |
| 19:04 Harlow R18 | A6 415m | 2 Islas Prince 133p 41% > 3 Spade Work 101p 22% > 1 Jura Yala Enki 97p 20% | 1 Jura Yala Enki 11/10F > 2 Islas Prince 7/2 > 6 Carrigoon Kali 9/4 | ❌ | ✅ |
| 19:08 Dunstall Park R4 | D2 270m | 3 Stanthemann 125p 33% > 1 Mohican Mia 120p 30% > 2 Goulane Vegas 98p 19% | 4 Ashtons Deako 6/4F > 1 Mohican Mia 9/2 > 2 Goulane Vegas 11/2 | ❌ | ❌ |
| 19:13 Romford R3 | OR 400m | 5 Kinstons Angel 152p 95% > 2 Slippy Bernard 5p 5% > 3 Hollywood Bullet 0p 0% | 3 Hollywood Bullet 3/1 > 2 Slippy Bernard 8/11F > 5 Kinstons Angel 2/1 | ❌ | ✅ |
| 19:24 Harlow R19 | D4 238m | 5 Green Giants 131p 46% > 1 Kender 102p 26% > 6 Drumdoit Mainoo 84p 18% | 6 Drumdoit Mainoo 13/8J > 3 Savana Catapilla 13/8J > 1 Kender 11/4 | ❌ | ✅ |
| 19:28 Dunstall Park R5 | D3 270m | 5 Amys Star 102p 21% > 3 Blazeaway Drip 95p 19% > 6 Shockwave Salina 94p 18% | 3 Blazeaway Drip 3/1 > 1 Jackos Dog 9/2 > 6 Shockwave Salina 13/2 | ❌ | ✅ |
| 19:30 Kilkenny R1 | A8 480m | 5 Lemon Saffie 145p 89% > 3 Eyup Andy 40p 11% > 1 Knocknadoguefly 0p 0% | 3 Eyup Andy 30.43 > 2 Bull Run Boy 1 30.50 > 4 Roscomroe Dusty 3 30.71 | ❌ | ✅ |
| 19:31 Clonmel R1 | A6 480m | 3 Cuteen Harry 133p 40% > 4 Raceway Holly 86p 16% > 2 Sparks Jinx 81p 14% | 1 Tullovin Bucko 7/2 > 4 Raceway Holly 7/2 > 2 Sparks Jinx 4/1 | ❌ | ❌ |
| 19:33 Romford R4 | OR 575m | 4 Lava Ace 131p 87% > 3 Lansdowne Vinny 35p 13% > 1 Jeopardy Diva 0p 0% | 4 Lava Ace 11/4 > 6 Rapido Rosin 11/10F > 3 Lansdowne Vinny 13/2 | ✅ | ✅ |
| 19:38 Sheffield R5 | D3 280m | 2 Oglala Ondo 152p 50% > 4 Catunda Missy 119p 26% > 1 Keady Corky 66p 9% | 5 Ardnasool North 7/1 > 2 Oglala Ondo EvsF > 4 Catunda Missy 11/4 | ❌ | ❌ |
| 19:39 Limerick R1 | A7 480m | 4 Money Spider 123p 46% > 1 Astro Belle 110p 35% > 2 Lingrawn Julie 53p 11% | 5 Bright Travis (Res) 30.02 > 6 Coss Malaga 2 30.16 > 1 Astro Belle 9 30.79 | ❌ | ❌ |
| 19:42 Harlow R20 | A7 415m | 5 Bouncy Jet 118p 39% > 4 Tullycanna Sadie 100p 27% > 6 Leathems Bingo 100p 27% | 3 Swift Legacy 7/2 > 1 Noreason Storm 8/11F > 6 Leathems Bingo 4/1 | ❌ | ❌ |
| 19:42 Shelbourne Park R1 | A1 480m | 4 Fercullen Ryan 118p 30% > 5 Rios Miracle 112p 26% > 6 Foulkscourt Cody 108p 24% | 5 Rios Miracle 4/1 > 3 Ballyhooly Bruno 3/1 > 1 Old Cairo 4/1 | ❌ | ✅ |
| 19:43 Sunderland R5 | A6 450m | 5 Endova Chance 117p 30% > 1 Balmoral Lucy 99p 21% > 2 Rios Mags 94p 19% | 5 Endova Chance 6/5F > 6 Bangersandsmash 11/1 > 1 Balmoral Lucy 7/4 | ✅ | ✅ |
| 19:45 Lifford R1 | ON2 480m | 1 Frankie Blue 0p 0% > 2 Halo Dolly 0p 0% > 3 Lotus Rosie 0p 0% | 1 Frankie Blue 29.27 > 6 Colarhouse Marcy 8 29.83 > 4 Elys Rose 3½ 30.07 | ✅ | ✅ |
| 19:46 Tralee R1 | A3 480m | 2 Saleen Brid 140p 38% > 6 Memphis Star 114p 23% > 1 Hadtobe Mal 86p 13% | 6 Memphis Star 9/4F > 1 Hadtobe Mal 11/4 > 2 Saleen Brid 11/4 | ❌ | ✅ |
| 19:48 Dunstall Park R6 | A1 480m | 3 Wicky Rodge 120p 33% > 5 Bower Linda 93p 19% > 4 Turnon Thekettle 87p 17% | 2 Senahel Scorpion 9/4 > 5 Bower Linda 17/2 > 3 Wicky Rodge 3/1 | ❌ | ❌ |
| 19:51 Clonmel R2 | A5 480m | 4 Samrose Express 117p 34% > 3 Breakaway Snooks 85p 17% > 5 Glenbervie Chubs 83p 17% | 5 Glenbervie Chubs 9/2 > 1 Chamberlain Ruby 9/4 > 4 Samrose Express 13/8F | ❌ | ✅ |
| 19:52 Waterford R2 | S1 297m | 2 Terrific Tayto 114p 53% > 5 Inniskeen Denis 80p 27% > 6 Leahs Signet 40p 12% | 4 Rockmount Arnaud (Res) 4/1 > 1 Rains Phia 4/1 > 2 Terrific Tayto 3/1 | ❌ | ❌ |
| 19:53 Romford R5 | OR 225m | 6 Razldazl Layla 0p 100% > 1 Deelish Flight 0p 0% > 2 Chiltern Queen 0p 0% | 2 Chiltern Queen 7/4F > 1 Deelish Flight 5/2 > 6 Razldazl Layla 15/8 | ❌ | ✅ |
| 19:56 Kilkenny R3 | A6 480m | 4 Vics Ed 140p 44% > 5 Woolies Express 119p 29% > 3 Wilderness Loki 69p 11% | 4 Vics Ed 29.25 > 2 Fox Hall 2½ 29.42 > 3 Wilderness Loki ¾ 29.48 | ✅ | ✅ |
| 19:57 Limerick R2 | A7 480m | 5 Tyrap Jeff 114p 54% > 1 Asiam Wild 72p 24% > 4 Tromora Harry 70p 22% | 4 Tromora Harry 29.97 > 2 Bettyville Pam 1½ 30.07 > 1 Asiam Wild 3 30.28 | ❌ | ✅ |
| 19:58 Galway R1 | A7 480m | 1 Heathlawn Cash 134p 66% > 3 Let Them Talk 67p 17% > 6 Megans Return 65p 17% | 2 Scheffler 3/1 > 5 Astro Missile 2/1 > 1 Heathlawn Cash EvsF | ❌ | ❌ |
| 19:58 Harlow R21 | D5 238m | 5 Jimbo Junior 130p 48% > 2 Savanalittlelegs 94p 23% > 6 Headford Oisin 83p 18% | 2 Savanalittlelegs 10/11F > 5 Jimbo Junior 2/1 > 1 Piercestown Post 9/2 | ❌ | ✅ |
| 19:58 Sheffield R6 | A7 500m | 4 Jolly Busy Lizzy 144p 46% > 2 Castlehill Gift 86p 14% > 3 Ridgedale Mazza 81p 13% | 2 Castlehill Gift 15/8F > 3 Ridgedale Mazza 4/1 > 5 Crystal Keke 4/1 | ❌ | ✅ |
| 20:00 Lifford R2 | A9 480m | 4 Lotus Fara 102p 73% > 6 Lotus Lexie 53p 27% > 1 Clear Water Dan 0p 0% | 2 Beetroot John 3/1 > 1 Clear Water Dan 4/1 > 3 Elles Besties 3/1 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 11:01 Hove: previsto 5 Punkrockrhapsody (121p, perfil Limpo) · venceu 2 Courancove Cat · "middle to rails, ran on"
- 11:09 Central Park: previsto 4 Pearces Bluebell (117p, perfil Limpo) · venceu 5 Havana Skater · ""
- 11:13 Mullingar: previsto 4 Drumdoit Amad (116p, perfil Limpo) · venceu 5 Crunchie · "fast away, led third"
- 11:21 Harlow: previsto 3 Market (105p, perfil Trombador) · venceu 1 Makeit Sway · ""
- 11:38 Harlow: previsto 5 Ballintine Ten (102p, perfil Limpo) · venceu 6 Salems Margarita · "quick away, always led, wide"
- 11:45 Mullingar: previsto 1 Moyvoughly Shine (108p, perfil Limpo) · venceu 5 Umblievable Like · "disputed lead, stayed well"
- 11:54 Harlow: previsto 3 Sloyans Ace (118p, perfil Limpo) · venceu 6 Minnies Vika · ""
- 12:09 Hove: previsto 4 Mad Mouse (117p, perfil Trombador) · venceu 1 Ballyhimikin Pat · "rails, middle half, led fourth"
- 12:29 Harlow: previsto 6 Royston Rubble (123p, perfil Irregular) · venceu 4 Crying Jonesy · ""
- 12:59 Hove: previsto 3 Droopys Delux (120p, perfil Irregular) · venceu 1 Sheer Haze · ""
- 13:17 Hove: previsto 6 Public Warning (135p, perfil Limpo) · venceu 1 Romeo Havok · "rails to middle, led fourth"
- 13:19 Harlow: previsto 4 Jamaica Smiles (132p, perfil Irregular) · venceu 1 Essex Rosie · ""
- 13:37 Harlow: previsto 5 Mulrankin Hill (108p, perfil Limpo) · venceu 1 Battle Ariya · ""
- 13:42 Central Park: previsto 6 Droopys Samara (119p, perfil Irregular) · venceu 1 Millbank Rocco · "rails to middle, crowded first, led near line"
- 13:51 Hove: previsto 6 Montalto Star (125p, perfil Irregular) · venceu 4 Barley Mo · ""
- 14:48 Kinsley: previsto 4 Ballintuber Eve (122p, perfil Irregular) · venceu 1 Flyers Lemon · "quick away, always led"
- 15:01 Towcester: previsto 2 Speedy Painter (115p, perfil Limpo) · venceu 4 Frankton Dan · "middle, missed break, early pace, led first"
- 15:13 Newcastle: previsto 4 Wipe The Slate (134p, perfil Trombador) · venceu 2 Blackhouse Lewi · "rails, crowded first, led fourth"
- 15:51 Newcastle: previsto 3 Geordie Gordon (113p, perfil Trombador) · venceu 2 Chips Ahoy · "soon led ="
- 16:18 Star Pelaw: previsto 5 Quivers View (125p, perfil Limpo) · venceu 4 Inclement Dancer · ""
- 16:28 Newcastle: previsto 2 Solway Luna (120p, perfil Limpo) · venceu 3 Annies Wildcat · "slow away, badly bumped and led first"
- 16:34 Towcester: previsto 6 Ballymac Andre (129p, perfil Limpo) · venceu 1 Trapstyle Bluey · "rails, early pace, led first"
- 17:12 Towcester: previsto 2 Mustang Razor (114p, perfil Limpo) · venceu 3 Greencroft Jenga · ""
- 17:37 Kinsley: previsto 2 Grumpy Florence (112p, perfil Limpo) · venceu 5 Hazelgrove Pearl · ""
- 17:43 Newcastle: previsto 6 Annadown Alice (133p, perfil Limpo) · venceu 5 Hillhead Duke · "slow away, led run-in"
- 17:49 Towcester: previsto 4 Greencroft Style (111p, perfil Limpo) · venceu 2 Jimmyintheboot · ""
- 18:02 Newcastle: previsto 6 Drombeg Olive (125p, perfil Limpo) · venceu 5 Solway Pearl · "crowded second, led run-in"
- 18:08 Dunstall Park: previsto 4 Darbys Harlie (127p, perfil Limpo) · venceu 1 Skin Fade · "early pace, rails, crowded first, always led"
- 18:23 Sunderland: previsto 6 Shanmoyle Mary (115p, perfil Limpo) · venceu 1 Skeard Betty · "slow away, rails to middle, led near line"
- 18:28 Dunstall Park: previsto 6 Noels Wizard (132p, perfil Limpo) · venceu 2 Miss Milo · ""
- 18:38 Sheffield: previsto 1 Wellfield Kismet (144p, perfil Irregular) · venceu 6 Onlyfoolsnhorses · ""
- 18:43 Sunderland: previsto 3 Ambers Hope (98p, perfil Limpo) · venceu 6 Colrose Lady · "quick away, wide, always led"
- 18:53 Romford: previsto 2 Jays Bruno (123p, perfil Trombador) · venceu 5 Remember Ronnie · "quick away, wide, always led"
- 19:08 Dunstall Park: previsto 3 Stanthemann (125p, perfil Irregular) · venceu 4 Ashtons Deako · ""
- 19:24 Harlow: previsto 5 Green Giants (131p, perfil Limpo) · venceu 6 Drumdoit Mainoo · ""
- 19:28 Dunstall Park: previsto 5 Amys Star (102p, perfil Limpo) · venceu 3 Blazeaway Drip · ""
- 19:30 Kilkenny: previsto 5 Lemon Saffie (145p, perfil Irregular) · venceu 3 Eyup Andy · ""
- 19:31 Clonmel: previsto 3 Cuteen Harry (133p, perfil Limpo) · venceu 1 Tullovin Bucko · ""
- 19:39 Limerick: previsto 4 Money Spider (123p, perfil Irregular) · venceu 5 Bright Travis (Res) · ""
- 19:42 Harlow: previsto 5 Bouncy Jet (118p, perfil Trombador) · venceu 3 Swift Legacy · "very slow away, crowded third, led near line"
- 19:42 Shelbourne Park: previsto 4 Fercullen Ryan (118p, perfil Irregular) · venceu 5 Rios Miracle · "early pace, always led"
- 19:57 Limerick: previsto 5 Tyrap Jeff (114p, perfil Irregular) · venceu 4 Tromora Harry · ""
- 19:58 Sheffield: previsto 4 Jolly Busy Lizzy (144p, perfil Irregular) · venceu 2 Castlehill Gift · "early pace, soon led"
- 20:00 Lifford: previsto 4 Lotus Fara (102p, perfil Irregular) · venceu 2 Beetroot John · "early pace, always led"
