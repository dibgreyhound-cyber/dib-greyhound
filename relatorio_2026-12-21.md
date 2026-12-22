# Relatório do dia 2026-12-21 — modelo novo-1s
Corridas analisadas: 145 · com resultado: 145 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **39/145 (27%)**
- Vencedor real estava no nosso top 3: **94/145 (65%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.77 de 3**
- Chance média que demos ao vencedor real: 20.2% (ao acaso seria ~17%) · log-loss 1.890 · Brier 0.887 (por corrida)
- Posição prevista do vencedor real: 1º: 39 · 2º: 30 · 3º: 25 · 4º: 30 · 5º: 12 · 6º: 9

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 142
- Favorito do mercado venceu: **48/142 (34%)** · nosso 1º venceu: **38/142 (27%)**
- Concordamos com o favorito em 40 corridas: venceu 17 (42%)
- Discordamos em 102: nosso 1º venceu 21 (21%) · o favorito venceu 31 (30%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-6.3** (-4%) · favorito **+2.9** (+2%) · só nas discordâncias **-10.1**
- Log-loss no vencedor (menor = melhor): modelo 1.900 · mercado 1.613
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 51 | 8.6% | 2 | 4% |
| 10–15% | 190 | 12.8% | 23 | 12% |
| 15–20% | 220 | 17.3% | 39 | 18% |
| 20–30% | 251 | 24.2% | 59 | 24% |
| 30–100% | 47 | 37.0% | 14 | 30% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 53.90 | 47.47 | +6.44 | 49.83 | 44.68 |
| mspt | 19.14 | 17.88 | +1.25 | 18.16 | 17.56 |
| brtpt | 3.71 | 3.59 | +0.11 | 3.63 | 3.55 |
| catpt | 12.23 | 12.12 | +0.11 | 12.05 | 12.20 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 52 | 12 (23%) | 30 (58%) |
| Limpo | 69 | 21 (30%) | 40 (58%) |
| Trombador | 24 | 6 (25%) | 15 (62%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 152 | 80 | 0 | 66% |
| Pontos + Tempo concordam | 125 | 52 | 0 | 71% |
| Todos | 152 | 80 | 0 | 66% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 64 | 35 | 0 |
| 7 | 66 | 31 | 0 |
| 6 | 22 | 14 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | Padrão | 2 Saltees Luna | 6 Minnies Oaleg | 69% | 8 | 6º | 3º | ❌ errou |
| 11:04 Harlow | Padrão | 1 Cofam Girl | 3 Chelms Vickie | 66% | 8 | 3º | 1º | ❌ errou |
| 11:09 Romford | Padrão | 5 Keefill Darwin | 3 Whizzy Nocashout | 71% | 7 | 5º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 5 Keefill Darwin | 1 Haverhill Matt | 68% | 7 | 5º | 4º | ❌ errou |
| 11:09 Romford | Padrão | 2 Dots Petra | 3 Whizzy Nocashout | 67% | 7 | 6º | 3º | ❌ errou |
| 11:09 Romford | Padrão | 2 Dots Petra | 1 Haverhill Matt | 64% | 7 | 6º | 4º | ❌ errou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 6 Inniskeen Ella | 81% | 7 | 3º | 6º | ✅ acertou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 5 Seri Star | 77% | 7 | 3º | 5º | ✅ acertou |
| 11:13 Youghal | Padrão | 3 Lyras Promise | 6 Inniskeen Ella | 74% | 8 | 4º | 6º | ✅ acertou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 4 Slaneyside Croi | 73% | 8 | 3º | 1º | ❌ errou |
| 11:13 Youghal | Padrão | 1 Band Of Velvet | 3 Lyras Promise | 71% | 7 | 3º | 4º | ✅ acertou |
| 11:13 Youghal | Padrão | 3 Lyras Promise | 5 Seri Star | 70% | 7 | 4º | 5º | ✅ acertou |
| 11:21 Harlow | Padrão | 4 Pro Flo | 6 Tommys Clan | 67% | 7 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 1 Pantone Alley | 5 Moaning Dolly | 73% | 7 | 2º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 4 Young Song | 5 Moaning Dolly | 72% | 7 | 3º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 3 Bedrock Pearl | 5 Moaning Dolly | 72% | 7 | 4º | 6º | ✅ acertou |
| 11:27 Romford | Padrão | 1 Pantone Alley | 2 Tuna No Crust | 67% | 7 | 2º | 5º | ✅ acertou |
| 11:27 Romford | Padrão | 4 Young Song | 2 Tuna No Crust | 67% | 8 | 3º | 5º | ✅ acertou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 2 Shanbally Gem | 69% | 7 | 1º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 1 Hold The Door | 68% | 8 | 1º | 2º | ✅ acertou |
| 11:29 Youghal | Padrão | 5 Its Paddys Wish | 2 Shanbally Gem | 67% | 7 | 4º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 6 Slaneyside Jen | 2 Shanbally Gem | 66% | 7 | 3º | 6º | ✅ acertou |
| 11:29 Youghal | Padrão | 5 Its Paddys Wish | 1 Hold The Door | 66% | 7 | 4º | 2º | ❌ errou |
| 11:29 Youghal | Padrão | 4 Hangover Girl | 6 Slaneyside Jen | 65% | 7 | 1º | 3º | ✅ acertou |
| 11:34 Dunstall Park | Padrão | 3 Camp Robin | 1 Mohican Cookie | 67% | 6 | 1º | 3º | ✅ acertou |
| 11:38 Harlow | Padrão | 2 Ballinulty Jess | 6 Ballinabola Vol | 66% | 7 | 1º | 3º | ✅ acertou |
| 11:45 Youghal | Padrão | 3 Ballydorgan Val | 1 Whitty Rose | 75% | 8 | 5º | 4º | ❌ errou |
| 11:45 Youghal | Padrão | 6 Corrin Danny | 1 Whitty Rose | 70% | 7 | 3º | 4º | ✅ acertou |
| 11:45 Youghal | Padrão | 5 Dower Maddie | 1 Whitty Rose | 69% | 8 | 2º | 4º | ✅ acertou |
| 11:45 Youghal | Padrão | 4 Carefree Daisy | 1 Whitty Rose | 69% | 7 | 6º | 4º | ❌ errou |
| 11:52 Dunstall Park | Padrão | 5 Moulton Gracie | 6 Anchor Banken | 71% | 7 | 1º | 3º | ✅ acertou |
| 11:52 Dunstall Park | Padrão | 4 Tonagha Conway | 6 Anchor Banken | 70% | 7 | 5º | 3º | ❌ errou |
| 11:52 Dunstall Park | Padrão | 1 Buda Tom | 6 Anchor Banken | 70% | 7 | 4º | 3º | ❌ errou |
| 12:04 Youghal | Padrão | 4 Slaneyside Winx | 3 Trixs Delight | 69% | 8 | 3º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 3 Foxrock Alfie | 69% | 7 | 1º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 6 Donnybrook | 68% | 7 | 1º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 1 Tally Ho Rogue | 5 Coolruss Izzy | 68% | 8 | 1º | 6º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 3 Foxrock Alfie | 67% | 8 | 2º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 6 Donnybrook | 66% | 8 | 2º | 5º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Marys Glen | 5 Coolruss Izzy | 66% | 8 | 2º | 6º | ✅ acertou |
| 12:18 Romford | Padrão | 2 Didier Dogba | 3 Getaway Jay Jay | 69% | 8 | 3º | 2º | ❌ errou |
| 12:18 Romford | Padrão | 1 Siennasbabyangel | 3 Getaway Jay Jay | 69% | 8 | 4º | 2º | ❌ errou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 4 Burgess Bonnie | 72% | 7 | 6º | 4º | ❌ errou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 1 Slaneyside Luna | 70% | 6 | 6º | 5º | ❌ errou |
| 12:21 Youghal | Padrão | 5 Shlowdown King | 4 Burgess Bonnie | 68% | 7 | 3º | 4º | ✅ acertou |
| 12:21 Youghal | Padrão | 3 Ballydorgan Ruby | 6 Renata | 66% | 6 | 6º | 1º | ❌ errou |
| 12:21 Youghal | Padrão | 2 Garryvoe Bullet | 4 Burgess Bonnie | 66% | 6 | 2º | 4º | ✅ acertou |
| 12:34 Romford | Padrão | 1 Aero Sasha | 4 Ashwood Links | 68% | 7 | 2º | 5º | ✅ acertou |
| 12:38 Youghal | Padrão | 3 Jovial Jason | 1 Canvas Holly | 68% | 7 | 1º | 2º | ✅ acertou |
| 12:38 Youghal | Padrão | 2 Black Deise | 1 Canvas Holly | 65% | 8 | 4º | 2º | ❌ errou |
| 12:38 Youghal | Padrão | 6 Dukes Ronnie | 1 Canvas Holly | 65% | 7 | 6º | 2º | ❌ errou |
| 12:46 Harlow | Padrão | 2 Moaning Simone | 4 Barrington Chap | 71% | 6 | 4º | 1º | ❌ errou |
| 12:46 Harlow | Padrão | 1 Hollywell Orchid | 4 Barrington Chap | 69% | 6 | 3º | 1º | ❌ errou |
| 12:51 Romford | Padrão | 3 Toneitdown | 6 Catunda Nemo | 67% | 6 | 2º | 3º | ✅ acertou |
| 12:51 Romford | Padrão | 4 Sparkling Millie | 6 Catunda Nemo | 67% | 7 | 6º | 3º | ❌ errou |
| 12:51 Romford | Padrão | 1 Toems Jess | 6 Catunda Nemo | 67% | 7 | 5º | 3º | ❌ errou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 2 Newtown Minnie | 69% | 8 | 1º | 6º | ✅ acertou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 5 Knockglass Anton | 69% | 8 | 1º | 4º | ✅ acertou |
| 12:54 Youghal | Padrão | 1 Bartlemy Patsy | 3 Dower Dasher | 67% | 8 | 1º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 2 Bacon Hotpot | 5 Mob Moretti | 78% | 7 | 2º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 3 Kinielty Rosie | 5 Mob Moretti | 75% | 6 | 1º | 5º | ✅ acertou |
| 13:08 Romford | Padrão | 1 College Twain | 5 Mob Moretti | 75% | 6 | 4º | 5º | ✅ acertou |
| 13:12 Youghal | Padrão | 1 Joyces Mustang | 2 Lyreen Tommo | 70% | 7 | 6º | 3º | ❌ errou |
| 13:12 Youghal | Padrão | 5 Knockglass Sonic | 2 Lyreen Tommo | 68% | 8 | 2º | 3º | ✅ acertou |
| 13:12 Youghal | Padrão | 3 Watch Out Holly | 2 Lyreen Tommo | 65% | 7 | 5º | 3º | ❌ errou |
| 13:17 Dunstall Park | Padrão | 5 Roseville Rex | 3 Eagles Ebz | 70% | 8 | 1º | 2º | ✅ acertou |
| 13:17 Dunstall Park | Padrão | 4 Last Dance Hoffa | 3 Eagles Ebz | 69% | 7 | 3º | 2º | ❌ errou |
| 13:29 Youghal | Padrão | 6 Corrin Dorothy | 2 Slaneyside Noir | 68% | 8 | 5º | 2º | ❌ errou |
| 13:33 Dunstall Park | Padrão | 4 Barnagrane Dream | 6 Daring Smurf | 78% | 8 | 4º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 3 Blazeaway Tee | 6 Daring Smurf | 77% | 8 | 2º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 1 Flyhigh Birdseye | 6 Daring Smurf | 75% | 8 | 3º | 5º | ✅ acertou |
| 13:33 Dunstall Park | Padrão | 5 Kellsboro Cilla | 6 Daring Smurf | 74% | 8 | 1º | 5º | ✅ acertou |
| 13:47 Youghal | Padrão | 4 Bitter Bryan | 3 Carefree Swift | 76% | 7 | 1º | 4º | ✅ acertou |
| 13:47 Youghal | Padrão | 2 Brisbane Boys | 3 Carefree Swift | 70% | 6 | 6º | 4º | ❌ errou |
| 13:47 Youghal | Padrão | 4 Bitter Bryan | 2 Brisbane Boys | 69% | 8 | 1º | 6º | ✅ acertou |
| 13:47 Youghal | Padrão | 6 Sirius Beau | 3 Carefree Swift | 69% | 6 | 2º | 4º | ✅ acertou |
| 13:47 Youghal | Padrão | 5 Lucky Heather | 3 Carefree Swift | 68% | 6 | 5º | 4º | ❌ errou |
| 13:51 Dunstall Park | Padrão | 3 Bombay Tilda | 6 Midget Lee | 68% | 8 | 6º | 2º | ❌ errou |
| 13:59 Romford | Padrão | 2 Bensourboy | 3 Cofam Sylvia Sue | 68% | 7 | 2º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 6 Blue Shine | 3 Cofam Sylvia Sue | 66% | 7 | 1º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 1 Minnie Majestic | 3 Cofam Sylvia Sue | 66% | 7 | 4º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 5 Tromora Lake | 3 Cofam Sylvia Sue | 66% | 6 | 3º | 6º | ✅ acertou |
| 13:59 Romford | Padrão | 4 Fire Knot | 3 Cofam Sylvia Sue | 63% | 6 | 5º | 6º | ✅ acertou |
| 14:07 Dunstall Park | Padrão | 6 Porthall Island | 3 Unknown Larry | 68% | 8 | 1º | 5º | ✅ acertou |
| 14:11 Harlow | Padrão | 6 Edermine Bucks | 5 Ferndale Ha Ha | 68% | 8 | 4º | 6º | ✅ acertou |
| 14:14 Romford | Padrão | 2 Miami Yeats | 1 Zenith Ottoman | 67% | 8 | 6º | 1º | ❌ errou |
| 14:14 Romford | Padrão | 2 Miami Yeats | 5 Tommys Amber | 65% | 8 | 6º | 3º | ❌ errou |
| 14:48 Sunderland | Padrão | 5 Bathams Panther | 6 Untold Kaspa | 70% | 7 | 1º | 2º | ✅ acertou |
| 14:48 Sunderland | Padrão | 1 Crokers Derek | 6 Untold Kaspa | 69% | 7 | 4º | 2º | ❌ errou |
| 14:48 Sunderland | Padrão | 5 Bathams Panther | 2 Zesty Lime | 68% | 7 | 1º | 5º | ✅ acertou |
| 14:54 Central Park | Padrão | 2 Glenrock Cash | 5 Jaguar Enable | 67% | 7 | 2º | 4º | ✅ acertou |
| 14:54 Central Park | Padrão | 6 Insane Investa | 5 Jaguar Enable | 66% | 7 | 1º | 4º | ✅ acertou |
| 14:54 Central Park | Padrão | 3 Hollyoak Siobhan | 5 Jaguar Enable | 66% | 8 | 5º | 4º | ❌ errou |
| 14:54 Central Park | Padrão | 2 Glenrock Cash | 4 Savana Georgia | 65% | 8 | 2º | 3º | ✅ acertou |
| 14:54 Central Park | Padrão | 3 Hollyoak Siobhan | 4 Savana Georgia | 63% | 8 | 5º | 3º | ❌ errou |
| 14:54 Central Park | Padrão | 6 Insane Investa | 4 Savana Georgia | 63% | 8 | 1º | 3º | ✅ acertou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 1 Heaven Reversed | 72% | 6 | 1º | 2º | ✅ acertou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 6 Bealtaine | 70% | 7 | 1º | 3º | ✅ acertou |
| 15:01 Monmore | Padrão | 4 Swift Zappy | 1 Heaven Reversed | 69% | 6 | 5º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 2 Aero Evie | 68% | 7 | 1º | 4º | ✅ acertou |
| 15:01 Monmore | Padrão | 3 Yankee Tipp | 1 Heaven Reversed | 67% | 6 | 6º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 3 Yankee Tipp | 67% | 8 | 1º | 6º | ✅ acertou |
| 15:01 Monmore | Padrão | 2 Aero Evie | 1 Heaven Reversed | 67% | 7 | 4º | 2º | ❌ errou |
| 15:01 Monmore | Padrão | 5 Peace O Mind | 4 Swift Zappy | 66% | 7 | 1º | 5º | ✅ acertou |
| 15:03 Doncaster | Padrão | 6 Up North | 3 Club Dream | 71% | 8 | 4º | 1º | ❌ errou |
| 15:03 Doncaster | Padrão | 1 Razldazl Ella | 3 Club Dream | 69% | 8 | 5º | 1º | ❌ errou |
| 15:07 Sunderland | Padrão | 5 Sarahs Hope | 3 Ballyquin Izzy | 66% | 6 | 4º | 1º | ❌ errou |
| 15:07 Sunderland | Padrão | 5 Sarahs Hope | 6 Eviesteel Hope | 65% | 6 | 4º | 3º | ❌ errou |
| 15:13 Central Park | Padrão | 4 Emjay Flyer | 5 Rocket Rose | 70% | 7 | 2º | 6º | ✅ acertou |
| 15:13 Central Park | Padrão | 2 Swift Vacation | 5 Rocket Rose | 69% | 7 | 1º | 6º | ✅ acertou |
| 15:13 Central Park | Padrão | 3 Yassoo Gee One | 5 Rocket Rose | 67% | 7 | 4º | 6º | ✅ acertou |
| 15:22 Doncaster | Padrão | 1 Tommys Dolly | 2 Grouchos Davy | 68% | 8 | 4º | 3º | ❌ errou |
| 15:26 Sunderland | Padrão | 5 Rising Delight | 2 Charge It | 66% | 7 | 5º | 1º | ❌ errou |
| 15:32 Central Park | Padrão | 2 Beach Bonzo | 5 Bowes Hill News | 72% | 7 | 1º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 1 Ballydoyle Boo | 5 Bowes Hill News | 71% | 8 | 5º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 3 Mole Or Toad | 5 Bowes Hill News | 69% | 6 | 2º | 6º | ✅ acertou |
| 15:32 Central Park | Padrão | 4 Ivy Hill Ariel | 5 Bowes Hill News | 69% | 7 | 3º | 6º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 2 Kilara Marine | 70% | 7 | 5º | 3º | ❌ errou |
| 15:44 Sunderland | Padrão | 4 Mallogs Gracie | 2 Kilara Marine | 70% | 8 | 1º | 3º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 3 Dromulton Dream | 70% | 8 | 5º | 2º | ❌ errou |
| 15:44 Sunderland | Padrão | 4 Mallogs Gracie | 3 Dromulton Dream | 69% | 7 | 1º | 2º | ✅ acertou |
| 15:44 Sunderland | Padrão | 5 Millroad Max | 6 Missing Toe | 68% | 8 | 5º | 6º | ✅ acertou |
| 15:44 Sunderland | Padrão | 1 Ballinulty Sue | 2 Kilara Marine | 68% | 8 | 4º | 3º | ❌ errou |
| 15:51 Central Park | Padrão | 1 Innfield Speed | 4 Cronody Hendrika | 71% | 8 | 2º | 6º | ✅ acertou |
| 15:51 Central Park | Padrão | 1 Innfield Speed | 3 Insane Ace | 70% | 6 | 2º | 5º | ✅ acertou |
| 15:59 Doncaster | Padrão | 4 Donishall Free | 1 Duggies Dance | 67% | 8 | 3º | 2º | ❌ errou |
| 16:09 Central Park | Padrão | 1 Swervetheissue | 6 Always Harlow | 70% | 8 | 3º | 6º | ✅ acertou |
| 16:09 Central Park | Padrão | 3 Imokilly Cassie | 6 Always Harlow | 69% | 8 | 1º | 6º | ✅ acertou |
| 16:09 Central Park | Padrão | 2 Robinsons Clan | 6 Always Harlow | 69% | 6 | 2º | 6º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 6 Solo | 68% | 8 | 2º | 4º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 1 Midian Lass | 68% | 8 | 2º | 3º | ✅ acertou |
| 16:18 Doncaster | Padrão | 4 Maeda | 2 Mahomes | 65% | 8 | 2º | 5º | ✅ acertou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 5 Oakfield Lass | 66% | 8 | 3º | 2º | ❌ errou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 2 Kanturk Bella | 66% | 8 | 3º | 4º | ✅ acertou |
| 16:37 Doncaster | Padrão | 1 Magical Boss | 4 Soapy Bubbles | 66% | 6 | 3º | 5º | ✅ acertou |
| 16:41 Sunderland | Padrão | 4 Balmoral Ada | 3 Cantcallhimaero | 73% | 6 | 5º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 6 Linton Reginald | 3 Cantcallhimaero | 72% | 8 | 2º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 5 Watermill Aurora | 3 Cantcallhimaero | 72% | 6 | 4º | 6º | ✅ acertou |
| 16:41 Sunderland | Padrão | 4 Balmoral Ada | 2 Pickoftheparish | 68% | 7 | 5º | 1º | ❌ errou |
| 16:41 Sunderland | Padrão | 6 Linton Reginald | 2 Pickoftheparish | 67% | 7 | 2º | 1º | ❌ errou |
| 16:41 Sunderland | Padrão | 5 Watermill Aurora | 2 Pickoftheparish | 67% | 7 | 4º | 1º | ❌ errou |
| 16:56 Doncaster | Padrão | 6 Redbrick Daisy | 3 Keady Storm | 73% | 8 | 3º | 5º | ✅ acertou |
| 16:56 Doncaster | Padrão | 6 Redbrick Daisy | 2 Ballinderry Luna | 71% | 8 | 3º | 1º | ❌ errou |
| 16:56 Doncaster | Padrão | 4 Busy Cailin | 3 Keady Storm | 70% | 8 | 4º | 5º | ✅ acertou |
| 16:56 Doncaster | Padrão | 5 Redbrick Beckham | 3 Keady Storm | 68% | 8 | 2º | 5º | ✅ acertou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 2 Las Vegas | 73% | 6 | 3º | 4º | ✅ acertou |
| 16:59 Sunderland | Padrão | 5 Mid Tipp Fran | 2 Las Vegas | 71% | 7 | 1º | 4º | ✅ acertou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 4 Sooty View | 71% | 8 | 3º | 2º | ❌ errou |
| 16:59 Sunderland | Padrão | 3 Blackwonderboss | 6 Slanestown Bear | 70% | 7 | 3º | 5º | ✅ acertou |
| 16:59 Sunderland | Padrão | 6 Slanestown Bear | 2 Las Vegas | 66% | 6 | 5º | 4º | ❌ errou |
| 17:14 Doncaster | Padrão | 6 Redbrick Nuke | 4 Millhouse Ian | 70% | 7 | 5º | 4º | ❌ errou |
| 17:18 Sunderland | Padrão | 3 Autumn Athlete | 2 Balmoral Michael | 68% | 7 | 4º | 3º | ❌ errou |
| 17:18 Sunderland | Padrão | 4 Barnfield Muffin | 1 Matts Thunder | 66% | 8 | 6º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 6 Watermill Wendy | 1 Matts Thunder | 66% | 8 | 5º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 3 Autumn Athlete | 1 Matts Thunder | 65% | 8 | 4º | 2º | ❌ errou |
| 17:18 Sunderland | Padrão | 5 Halo Stephen | 1 Matts Thunder | 63% | 8 | 1º | 2º | ✅ acertou |
| 17:24 Central Park | Padrão | 3 Rylane Lady | 4 Bucks Queen | 72% | 8 | 4º | 5º | ✅ acertou |
| 17:24 Central Park | Padrão | 3 Rylane Lady | 6 Hollyoak Talia | 71% | 7 | 4º | 2º | ❌ errou |
| 17:37 Sunderland | Padrão | 1 Westforth Swift | 6 Take A Risk | 66% | 7 | 2º | 5º | ✅ acertou |
| 17:46 Doncaster | Padrão | 3 Ivy Hill Stella | 2 Droopys Halley | 67% | 8 | 2º | 1º | ❌ errou |
| 17:49 Monmore | Padrão | 4 Yama Witch | 2 Ballinaglerablue | 69% | 8 | 1º | 2º | ✅ acertou |
| 18:11 Harlow | Padrão | 3 Aughermon Pat | 2 Plenty Of Trend | 73% | 8 | 4º | 3º | ❌ errou |
| 18:11 Harlow | Padrão | 3 Aughermon Pat | 6 Hi Tonto | 66% | 7 | 4º | 5º | ✅ acertou |
| 18:37 Nottingham | Padrão | 1 Hinault Mcrow | 2 Adamant Storm | 71% | 7 | 2º | 4º | ✅ acertou |
| 18:37 Nottingham | Padrão | 6 Honeyhill Lottie | 2 Adamant Storm | 69% | 7 | 3º | 4º | ✅ acertou |
| 18:48 Yarmouth | Padrão | 5 Savana Mist | 1 Gudhandfreebie | 71% | 8 | 1º | 5º | ✅ acertou |
| 18:53 Nottingham | Padrão | 6 Honeyhill Olivia | 2 Rosie Jackell | 70% | 6 | 6º | 2º | ❌ errou |
| 18:53 Nottingham | Padrão | 5 Honeygar Bessy | 2 Rosie Jackell | 70% | 7 | 3º | 2º | ❌ errou |
| 18:53 Nottingham | Padrão | 4 Mid Tipp Maggie | 2 Rosie Jackell | 66% | 7 | 4º | 2º | ❌ errou |
| 19:06 Yarmouth | Padrão | 3 Backing It Up | 1 Camden Oreo | 68% | 8 | 3º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 4 Mustang Miamar | 2 Blue Robin | 74% | 7 | 1º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 4 Mustang Miamar | 6 Beaming Duke | 73% | 6 | 1º | 3º | ✅ acertou |
| 19:16 Towcester | Padrão | 3 Hitthelids Kiley | 2 Blue Robin | 72% | 8 | 2º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 3 Hitthelids Kiley | 6 Beaming Duke | 71% | 7 | 2º | 3º | ✅ acertou |
| 19:16 Towcester | Padrão | 5 Hitthelids Bono | 2 Blue Robin | 71% | 7 | 4º | 5º | ✅ acertou |
| 19:16 Towcester | Padrão | 5 Hitthelids Bono | 6 Beaming Duke | 71% | 6 | 4º | 3º | ❌ errou |
| 19:22 Yarmouth | Padrão | 4 Saleen Dubh | 6 Aero Swordsmith | 69% | 8 | 1º | 6º | ✅ acertou |
| 19:24 Harlow | Padrão | 5 Kilbride Duchess | 6 The Other Rafa | 68% | 7 | 1º | 4º | ✅ acertou |
| 19:42 Harlow | Padrão | 1 Luscious Linda | 6 Old Fort Mickmac | 73% | 8 | 3º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 2 Howsyerday Dolly | 6 Old Fort Mickmac | 69% | 8 | 4º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 4 Savana Marylou | 6 Old Fort Mickmac | 67% | 7 | 1º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 5 Savana Polly | 6 Old Fort Mickmac | 67% | 7 | 5º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 3 Toker Havana | 6 Old Fort Mickmac | 66% | 8 | 2º | 6º | ✅ acertou |
| 19:42 Harlow | Padrão | 2 Howsyerday Dolly | 5 Savana Polly | 66% | 8 | 4º | 5º | ✅ acertou |
| 19:44 Nottingham | Padrão | 5 Nunos Nugget | 3 Salacres Seren | 70% | 7 | 1º | 3º | ✅ acertou |
| 19:49 Towcester | Padrão | 5 Toems Model | 1 Hitthelids Stevo | 72% | 7 | 2º | 4º | ✅ acertou |
| 19:56 Yarmouth | Padrão | 3 Venom Storm | 5 Mallogs Freddie | 68% | 8 | 3º | 5º | ✅ acertou |
| 19:56 Yarmouth | Padrão | 4 Easy Liberty | 5 Mallogs Freddie | 66% | 8 | 2º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 1 Jumbos Mia | 6 Townsend Cindy | 71% | 7 | 3º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 3 Ballybreen Zeta | 6 Townsend Cindy | 70% | 8 | 1º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 5 Tis The Time | 6 Townsend Cindy | 70% | 7 | 2º | 5º | ✅ acertou |
| 19:58 Harlow | Padrão | 2 Dunbolg Sarah | 6 Townsend Cindy | 67% | 7 | 4º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 1 Da Fox | 6 Trapstyle Sneezy | 67% | 8 | 6º | 5º | ❌ errou |
| 20:07 Towcester | Padrão | 2 Makeit Lauren | 6 Trapstyle Sneezy | 66% | 8 | 4º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 1 Da Fox | 3 Burrow Hyundi | 66% | 8 | 6º | 3º | ❌ errou |
| 20:07 Towcester | Padrão | 5 Choices Jean | 6 Trapstyle Sneezy | 65% | 8 | 2º | 5º | ✅ acertou |
| 20:07 Towcester | Padrão | 3 Burrow Hyundi | 6 Trapstyle Sneezy | 64% | 8 | 3º | 5º | ✅ acertou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 6 Azzas Angel | 69% | 6 | 4º | 5º | ✅ acertou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 3 Savana Robbie | 69% | 6 | 4º | 2º | ❌ errou |
| 20:13 Yarmouth | Padrão | 2 Tigermilk | 1 Cape Bridge | 67% | 8 | 4º | 3º | ❌ errou |
| 20:16 Harlow | Padrão | 1 Keeppullin Smurf | 3 Yo Dolly | 73% | 8 | 3º | 4º | ✅ acertou |
| 20:16 Harlow | Padrão | 2 Aero Callie | 3 Yo Dolly | 69% | 8 | 5º | 4º | ❌ errou |
| 20:24 Towcester | Padrão | 2 Barnagrane Kid | 4 Monaghan Prince | 70% | 8 | 1º | 4º | ✅ acertou |
| 20:24 Towcester | Padrão | 2 Barnagrane Kid | 1 Great Time | 69% | 7 | 1º | 2º | ✅ acertou |
| 20:24 Towcester | Padrão | 3 Choices Mile | 4 Monaghan Prince | 68% | 8 | 3º | 4º | ✅ acertou |
| 20:24 Towcester | Padrão | 3 Choices Mile | 1 Great Time | 68% | 7 | 3º | 2º | ❌ errou |
| 20:31 Yarmouth | Padrão | 5 Swift Engine | 6 Solid Luna | 69% | 6 | 4º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 1 Razldazl Minty | 6 Solid Luna | 67% | 6 | 3º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 2 Glory Diamond | 6 Solid Luna | 67% | 6 | 2º | 6º | ✅ acertou |
| 20:31 Yarmouth | Padrão | 3 Savana Clowns | 6 Solid Luna | 65% | 6 | 1º | 6º | ✅ acertou |
| 20:34 Harlow | Padrão | 1 Derry Rebel | 6 Kims Diamond | 75% | 8 | 3º | 4º | ✅ acertou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 6 Kims Diamond | 71% | 7 | 2º | 4º | ✅ acertou |
| 20:34 Harlow | Padrão | 1 Derry Rebel | 5 Shortwood Ally | 69% | 8 | 3º | 5º | ✅ acertou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 4 Yo Hunter | 68% | 8 | 2º | 1º | ❌ errou |
| 20:34 Harlow | Padrão | 3 Burgess Doireann | 5 Shortwood Ally | 66% | 7 | 2º | 5º | ✅ acertou |
| 20:47 Yarmouth | Padrão | 1 Harlequin Eugene | 5 Silver Thread | 70% | 7 | 6º | 5º | ❌ errou |
| 20:47 Yarmouth | Padrão | 4 Dark Rum Chaser | 5 Silver Thread | 69% | 7 | 1º | 5º | ✅ acertou |
| 20:47 Yarmouth | Padrão | 1 Harlequin Eugene | 3 Good Queen | 64% | 7 | 6º | 4º | ❌ errou |
| 20:52 Harlow | Padrão | 2 Townsend Abby | 6 Keepers Notgrove | 65% | 7 | 5º | 4º | ❌ errou |
| 20:52 Harlow | Padrão | 3 Badminton Beach | 6 Keepers Notgrove | 65% | 7 | 2º | 4º | ✅ acertou |
| 20:54 Nottingham | Padrão | 2 Avarua Lake | 6 Shalefield Cunha | 72% | 7 | 2º | 5º | ✅ acertou |
| 20:54 Nottingham | Padrão | 3 The Other Tank | 6 Shalefield Cunha | 71% | 7 | 1º | 5º | ✅ acertou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 3 Mustang Mania | 74% | 8 | 2º | 3º | ✅ acertou |
| 20:59 Towcester | Padrão | 2 Cappa Gracie | 3 Mustang Mania | 72% | 8 | 1º | 3º | ✅ acertou |
| 20:59 Towcester | Padrão | 5 Turners Sky | 3 Mustang Mania | 69% | 8 | 4º | 3º | ❌ errou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 5 Turners Sky | 68% | 8 | 2º | 4º | ✅ acertou |
| 20:59 Towcester | Padrão | 6 Camp Charlie | 4 Ballyclearyflash | 66% | 8 | 2º | 5º | ✅ acertou |
| 20:59 Towcester | Padrão | 2 Cappa Gracie | 5 Turners Sky | 65% | 7 | 1º | 4º | ✅ acertou |
| 21:23 Yarmouth | Padrão | 1 In My Life | 3 Hunsdon Jimmy | 66% | 7 | 3º | 5º | ✅ acertou |
| 21:26 Harlow | Padrão | 2 Savana Empress | 3 Hollywood Athena | 73% | 8 | 4º | 3º | ❌ errou |
| 21:26 Harlow | Padrão | 2 Savana Empress | 6 Bisto Rio | 69% | 8 | 4º | 1º | ❌ errou |
| 21:46 Nottingham | Padrão | 6 Advantage Rule | 4 Deelish Kobe | 68% | 7 | 4º | 5º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 64/145

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 12 | 4 (33%) | 7 (58%) |
| Doncaster | 13 | 2 (15%) | 6 (46%) |
| Dunstall Park | 12 | 5 (42%) | 9 (75%) |
| Harlow | 26 | 5 (19%) | 16 (62%) |
| Monmore | 12 | 3 (25%) | 4 (33%) |
| Nottingham | 11 | 3 (27%) | 8 (73%) |
| Romford | 12 | 2 (17%) | 7 (58%) |
| Sunderland | 12 | 3 (25%) | 8 (67%) |
| Towcester | 12 | 5 (42%) | 10 (83%) |
| Yarmouth | 12 | 2 (17%) | 10 (83%) |
| Youghal | 11 | 5 (45%) | 9 (82%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 15 | 4 (27%) | 11 (73%) |
| 261 | 2 | 0 (0%) | 1 (50%) |
| 264 | 5 | 1 (20%) | 2 (40%) |
| 270 | 10 | 6 (60%) | 8 (80%) |
| 275 | 7 | 0 (0%) | 4 (57%) |
| 277 | 7 | 2 (29%) | 5 (71%) |
| 297 | 1 | 1 (100%) | 1 (100%) |
| 305 | 4 | 2 (50%) | 4 (100%) |
| 400 | 11 | 2 (18%) | 7 (64%) |
| 415 | 11 | 1 (9%) | 5 (45%) |
| 450 | 15 | 5 (33%) | 9 (60%) |
| 460 | 4 | 2 (50%) | 4 (100%) |
| 462 | 10 | 1 (10%) | 8 (80%) |
| 480 | 26 | 8 (31%) | 15 (58%) |
| 483 | 1 | 0 (0%) | 0 (0%) |
| 491 | 7 | 3 (43%) | 4 (57%) |
| 500 | 8 | 1 (12%) | 6 (75%) |
| 575 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 502 (0%)
  - médio: 0 de 223 (0%)
  - alto: 0 de 31 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | D5 238m | 5 Brindle Bomber 144p 39% > 2 Saltees Luna 102p 21% > 4 Alfies Jet 89p 18% | 4 Alfies Jet 9/4 > 3 Fenview Hazel 11/4 > 6 Minnies Oaleg 2/1F | ❌ | ✅ |
| 10:48 Harlow R2 | D5 238m | 1 Fenview Ladygrey 99p 21% > 5 Bolt Chiefwisdom 96p 19% > 4 Minnies Volga 86p 17% | 5 Bolt Chiefwisdom 16/1 > 2 Oakgrove Dandy 9/2 > 3 Catunda Cash 7/2 | ❌ | ✅ |
| 11:00 Youghal R1 | A7 480m | 2 Glenfinn Wild 44p 100% > 1 Hollyhill Phia 0p 0% > 3 Lagile Bolger 0p 0% | 5 Canvas Mojo 30.43 > 1 Hollyhill Phia 4 30.71 > 6 Canvas Mist 1 30.78 | ❌ | ❌ |
| 11:01 Dunstall Park R1 | A7 480m | 4 Tori Black 116p 37% > 5 Rapido Beat 84p 23% > 3 Brosna Pine 84p 23% | 4 Tori Black 11/4 > 5 Rapido Beat 13/8F > 3 Brosna Pine 4/1 | ✅ | ✅ |
| 11:04 Harlow R3 | A7 415m | 2 Moaning Digger 96p 24% > 1 Cofam Girl 94p 23% > 4 Catunda Harrison 86p 21% | 3 Chelms Vickie 7/1 > 4 Catunda Harrison 4/1 > 1 Cofam Girl 4/1 | ❌ | ❌ |
| 11:09 Romford R1 | A8 400m | 5 Keefill Darwin 117p 28% > 4 Gaytime Aldo 93p 20% > 2 Dots Petra 76p 16% | 6 Orange Ryan 2/1J > 4 Gaytime Aldo 7/2 > 3 Whizzy Nocashout 9/1 | ❌ | ❌ |
| 11:13 Youghal R2 | A7 480m | 1 Band Of Velvet 142p 35% > 3 Lyras Promise 108p 21% > 4 Slaneyside Croi 76p 13% | 4 Slaneyside Croi 7/2 > 2 Charlies Oliver 3/1 > 1 Band Of Velvet 4/6F | ❌ | ✅ |
| 11:18 Dunstall Park R2 | D3 270m | 6 Shuffle The Deck 109p 25% > 5 Ballygur Holly 104p 23% > 2 Blazeaway Jorge 92p 20% | 6 Shuffle The Deck 10/3 > 5 Ballygur Holly 9/2 > 3 Klassical Rog 9/4J | ✅ | ✅ |
| 11:21 Harlow R4 | D4 238m | 4 Pro Flo 111p 23% > 3 Moaning Louise 102p 20% > 5 Swift Opel 89p 17% | 5 Swift Opel 5/6F > 3 Moaning Louise 10/3 > 4 Pro Flo 5/1 | ❌ | ✅ |
| 11:27 Romford R2 | A12 400m | 3 Bedrock Pearl 94p 22% > 4 Young Song 92p 21% > 1 Pantone Alley 79p 18% | 6 Rising Chimes 11/4 > 1 Pantone Alley 7/2 > 4 Young Song 11/8F | ❌ | ❌ |
| 11:29 Youghal R3 | A3 480m | 4 Hangover Girl 112p 23% > 6 Slaneyside Jen 109p 21% > 5 Its Paddys Wish 107p 21% | 4 Hangover Girl 4/1 > 1 Hold The Door 4/1 > 6 Slaneyside Jen 13/8F | ✅ | ✅ |
| 11:34 Dunstall Park R3 | A6 480m | 4 Springfield Ella 117p 30% > 3 Camp Robin 93p 21% > 2 Keplar Danzig 84p 18% | 3 Camp Robin 9/2 > 5 Mystical King 17/2 > 1 Mohican Cookie 10/3 | ❌ | ✅ |
| 11:38 Harlow R5 | A6 415m | 4 Moaning Gamble 109p 28% > 2 Ballinulty Jess 97p 23% > 3 Paradise Liberty 85p 20% | 2 Ballinulty Jess 15/8J > 4 Moaning Gamble 2/1 > 6 Ballinabola Vol 15/8J | ❌ | ✅ |
| 11:43 Romford R3 | A1 400m | 2 Undergroundnicky 124p 35% > 5 Stormy Pat 111p 29% > 1 Lavan Jet 88p 21% | 5 Stormy Pat 9/4 > 3 Bacon Surprise 15/2 > 6 Corbally Hill 11/8F | ❌ | ✅ |
| 11:45 Youghal R4 | A5 480m | 3 Ballydorgan Val 122p 26% > 2 Jovial Lucy 107p 21% > 6 Corrin Danny 92p 17% | 2 Jovial Lucy 5/1 > 5 Dower Maddie 100/30 > 6 Corrin Danny 6/1 | ❌ | ✅ |
| 11:52 Dunstall Park R4 | D4 270m | 5 Moulton Gracie 120p 35% > 1 Buda Tom 102p 27% > 4 Tonagha Conway 95p 24% | 5 Moulton Gracie 4/1 > 3 Swift Zena 6/1 > 6 Anchor Banken 11/2 | ✅ | ✅ |
| 11:54 Harlow R6 | D5 238m | 1 Salems Gladiator 104p 31% > 6 Likely Lads 96p 27% > 4 Rathbally Bolger 87p 24% | 1 Salems Gladiator 15/8 > 2 Gothic Lucretia 2/1 > 4 Rathbally Bolger 12/1 | ✅ | ✅ |
| 12:01 Romford R4 | A2 400m | 5 Not Now Alan 93p 18% > 2 Milton Ariel 93p 18% > 1 Lightfoot Jamie 91p 17% | 1 Lightfoot Jamie 13/2 > 4 Zenith Legend 7/1 > 6 Romantic Romeo 10/3 | ❌ | ✅ |
| 12:04 Youghal R5 | A1 480m | 1 Slaneyside Rian 121p 26% > 4 Slaneyside Winx 98p 18% > 2 Hollyhill Luca 90p 17% | 1 Slaneyside Rian 3/1F > 6 Wagga Carr On 8/1 > 4 Slaneyside Winx 4/1 | ✅ | ✅ |
| 12:09 Dunstall Park R5 | A7 480m | 2 Coolbeg Jocksir 104p 22% > 5 Regent Sky 95p 19% > 3 Shanmoyle Ann 94p 19% | 2 Coolbeg Jocksir 6/4F > 1 Flyhigh Sophie 3/1 > 3 Shanmoyle Ann 7/2 | ✅ | ✅ |
| 12:12 Harlow R7 | A7 415m | 1 Tally Ho Rogue 106p 24% > 2 Marys Glen 86p 18% > 4 Mallogs Reba 80p 16% | 1 Tally Ho Rogue 2/1J > 2 Marys Glen 5/1 > 4 Mallogs Reba 2/1J | ✅ | ✅ |
| 12:18 Romford R5 | A5 400m | 2 Didier Dogba 129p 34% > 1 Siennasbabyangel 107p 25% > 4 Deelish Lenny 78p 16% | 4 Deelish Lenny 11/8F > 3 Getaway Jay Jay 4/1 > 2 Didier Dogba 5/2 | ❌ | ✅ |
| 12:21 Youghal R6 | A4 480m | 3 Ballydorgan Ruby 134p 31% > 6 Renata 107p 21% > 1 Slaneyside Luna 80p 14% | 6 Renata 4/1 > 2 Garryvoe Bullet 7/2 > 5 Shlowdown King 3/1 | ❌ | ✅ |
| 12:26 Dunstall Park R6 | D3 270m | 3 Breakaway Grace 118p 28% > 5 Cross Keys Vixon 105p 24% > 6 Society Paddy 93p 20% | 3 Breakaway Grace 11/4F > 5 Cross Keys Vixon 5/1 > 1 Babbaloola 10/3 | ✅ | ✅ |
| 12:29 Harlow R8 | D3 238m | 6 Moaning Mojito 152p 48% > 2 Headford Cooper 107p 25% > 3 Moaning Saliba 79p 17% | 2 Headford Cooper 4/1 > 3 Moaning Saliba 9/4 > 6 Moaning Mojito 7/2 | ❌ | ✅ |
| 12:34 Romford R6 | A9 400m | 3 Snoozing Bow 120p 33% > 1 Aero Sasha 99p 24% > 6 Andys Dream 68p 16% | 3 Snoozing Bow 4/5F > 1 Aero Sasha 7/4 > 2 Eddies Star 17/2 | ✅ | ✅ |
| 12:38 Youghal R7 | A6 480m | 3 Jovial Jason 126p 30% > 6 Dukes Ronnie 91p 18% > 2 Black Deise 78p 15% | 3 Jovial Jason 3/1 > 1 Canvas Holly 9/4J > 4 Gucci Paddy 5/1 | ✅ | ✅ |
| 12:42 Dunstall Park R7 | A5 480m | 2 Moulton Melanie 109p 32% > 3 Camp Seanie 108p 31% > 6 Bundoran 77p 20% | 4 Woolleys Wonder 11/4 > 2 Moulton Melanie 6/1 > 1 Porthall Finn 6/5F | ❌ | ❌ |
| 12:46 Harlow R9 | A5 415m | 6 Running Slim 129p 40% > 2 Moaning Simone 103p 28% > 1 Hollywell Orchid 88p 22% | 4 Barrington Chap 5/1 > 6 Running Slim 13/8F > 1 Hollywell Orchid 5/2 | ❌ | ❌ |
| 12:51 Romford R7 | A11 400m | 3 Toneitdown 96p 22% > 5 Crafty San Siro 80p 18% > 4 Sparkling Millie 78p 17% | 2 Fastlane Pam 7/1 > 3 Toneitdown EvsF > 6 Catunda Nemo 10/1 | ❌ | ❌ |
| 12:54 Youghal R8 | A4 480m | 1 Bartlemy Patsy 108p 23% > 6 Mary Jo 94p 19% > 4 Farout Duke 87p 17% | 1 Bartlemy Patsy 11/2 > 6 Mary Jo 5/2 > 4 Farout Duke 2/1F | ✅ | ✅ |
| 12:59 Dunstall Park R8 | D4 270m | 2 Deecee Dusty 113p 28% > 4 Hollyhill Ger 94p 21% > 6 Brosna Dave 92p 20% | 4 Hollyhill Ger 4/1 > 6 Brosna Dave 9/4 > 1 Flyhigh Sienna 14/1 | ❌ | ✅ |
| 13:03 Harlow R10 | D5 238m | 6 Raytown Diogo 116p 25% > 2 Highview Guid 92p 18% > 4 Jumbos Toffee 87p 17% | 6 Raytown Diogo 7/4F > 1 Muinteoir Jane 5/2 > 4 Jumbos Toffee 8/1 | ✅ | ✅ |
| 13:08 Romford R8 | A5 400m | 2 Bacon Hotpot 116p 28% > 3 Kinielty Rosie 114p 28% > 4 Ballymac Agatha 86p 19% | 3 Kinielty Rosie 2/1F > 2 Bacon Hotpot 3/1 > 4 Ballymac Agatha 9/4 | ❌ | ✅ |
| 13:12 Youghal R9 | A5 480m | 1 Joyces Mustang 125p 28% > 5 Knockglass Sonic 103p 21% > 6 Lady Bing 81p 15% | 6 Lady Bing 100/30 > 5 Knockglass Sonic 9/2 > 2 Lyreen Tommo 5/1 | ❌ | ✅ |
| 13:17 Dunstall Park R9 | A4 480m | 2 Pharis Roxy 110p 26% > 5 Roseville Rex 108p 25% > 4 Last Dance Hoffa 101p 22% | 5 Roseville Rex EvsF > 3 Eagles Ebz 6/1 > 4 Last Dance Hoffa 9/2 | ❌ | ✅ |
| 13:19 Harlow R11 | A7 415m | 5 Classic Turbo 92p 22% > 1 Fenview Tammy 92p 22% > 4 Spring Thing 85p 20% | 6 Valley Rockstar 6/4F > 5 Classic Turbo 8/1 > 2 Moaning Martini 9/2 | ❌ | ❌ |
| 13:26 Romford R9 | A11 400m | 1 Tip Top Katie 102p 27% > 2 Luminous Flyer 92p 23% > 5 Gosport Girl 88p 22% | 6 Bernies Wishes 15/8F > 2 Luminous Flyer 10/3 > 5 Gosport Girl 17/2 | ❌ | ❌ |
| 13:29 Youghal R10 | A3 480m | 6 Corrin Dorothy 118p 29% > 1 Slaneyside Ella 94p 21% > 5 Salvator 94p 20% | 3 Ballydorgan Echo 9/2 > 2 Slaneyside Noir 11/4 > 1 Slaneyside Ella 5/2 | ❌ | ❌ |
| 13:33 Dunstall Park R10 | A8 480m | 4 Barnagrane Dream 109p 28% > 1 Flyhigh Birdseye 99p 24% > 3 Blazeaway Tee 96p 23% | 5 Kellsboro Cilla 9/4 > 3 Blazeaway Tee 11/2 > 1 Flyhigh Birdseye 7/4F | ❌ | ❌ |
| 13:37 Harlow R12 | D4 238m | 1 Lye In Wait 99p 20% > 6 Tanvalley Robin 94p 19% > 2 Black Len 88p 18% | 5 Doggy Parton 3/1 > 6 Tanvalley Robin 9/2 > 2 Black Len 10/3 | ❌ | ❌ |
| 13:42 Romford R10 | A3 400m | 6 Headford Srange 116p 25% > 5 Constantly 104p 21% > 2 Jeopardy Andy 81p 15% | 2 Jeopardy Andy 9/2 > 3 Finbarrs Laugh 5/1 > 4 Westwood Gem 14/1 | ❌ | ✅ |
| 13:47 Youghal R11 | S7 297m | 4 Bitter Bryan 140p 35% > 6 Sirius Beau 88p 17% > 2 Brisbane Boys 88p 17% | 4 Bitter Bryan 1/5F > 6 Sirius Beau 13/2 > 1 Whitty Rambo 10/1 | ✅ | ✅ |
| 13:51 Dunstall Park R11 | A3 480m | 3 Bombay Tilda 114p 28% > 4 Southwind Ned 93p 20% > 2 Sporting Mate 88p 19% | 1 Final Opal 9/2 > 6 Midget Lee 3/1 > 2 Sporting Mate 7/4F | ❌ | ❌ |
| 13:54 Harlow R13 | A7 415m | 3 Ballybrennan Joe 103p 22% > 6 Salems Mickey 103p 22% > 5 My Boy Tennessee 89p 18% | 4 Da Danna 11/4 > 3 Ballybrennan Joe 11/4 > 1 Antalya 3/1 | ❌ | ❌ |
| 13:59 Romford R11 | A9 400m | 6 Blue Shine 89p 20% > 5 Tromora Lake 88p 20% > 2 Bensourboy 84p 19% | 6 Blue Shine 10/3 > 2 Bensourboy 7/2 > 5 Tromora Lake 8/1 | ✅ | ✅ |
| 14:07 Dunstall Park R12 | A5 480m | 2 Taffy Sarrug 113p 25% > 6 Porthall Island 105p 22% > 5 Cross Keys Gift 87p 17% | 6 Porthall Island 15/8 > 5 Cross Keys Gift 11/2 > 2 Taffy Sarrug 13/2 | ❌ | ✅ |
| 14:11 Harlow R14 | D5 238m | 6 Edermine Bucks 118p 26% > 4 Besties Boy 108p 22% > 5 Ferndale Ha Ha 84p 16% | 1 Edgeofseventeen 5/1 > 3 Essjay Ceearejay 10/3 > 4 Besties Boy 7/1 | ❌ | ❌ |
| 14:14 Romford R12 | S2 575m | 6 Lavan Minstrelle 122p 29% > 2 Miami Yeats 111p 24% > 5 Tommys Amber 102p 22% | 1 Zenith Ottoman 10/3 > 4 Drombeg Dusty 9/2 > 5 Tommys Amber 10/1 | ❌ | ❌ |
| 14:23 Monmore R1 | A8 480m | 6 El Barno Blitz 111p 26% > 5 Winterfield Rosa 80p 17% > 4 Yama Turkey 80p 17% | 2 Lodge Lucy 13/2 > 6 El Barno Blitz 3/1 > 5 Winterfield Rosa 15/2 | ❌ | ❌ |
| 14:26 Doncaster R1 | B3 450m | 1 Cricket Bank 122p 31% > 3 Redbrick Beyonce 98p 22% > 2 Donishall Vicki 90p 19% | 4 Mustang Marykate 4/1 > 2 Donishall Vicki 13/8F > 1 Cricket Bank 5/2 | ❌ | ❌ |
| 14:29 Sunderland R1 | A3 450m | 4 Real Action 117p 28% > 2 Zari Socks 108p 25% > 6 Roanna Chance 90p 19% | 2 Zari Socks 3/1 > 5 Rosie Get Up 11/8F > 1 Ashwood Chanel 9/1 | ❌ | ✅ |
| 14:36 Central Park R1 | D2 277m | 6 Speedy Bas 136p 30% > 4 Hollyoak Stormzy 101p 19% > 2 Mustang Melody 83p 14% | 6 Speedy Bas 7/4F > 1 Bawnfune Belle 5/1 > 2 Mustang Melody 11/4 | ✅ | ✅ |
| 14:41 Monmore R2 | D4 264m | 5 Flyhigh Bel Air 113p 27% > 6 Whisky Insta 109p 26% > 2 Whisky N Coke 89p 19% | 4 Dellser Milo 11/1 > 2 Whisky N Coke 6/5F > 6 Whisky Insta 6/1 | ❌ | ❌ |
| 14:44 Doncaster R2 | D2 275m | 5 Natural Clover 119p 23% > 6 Hollyhill Mojo 115p 22% > 1 Easy Kite 113p 21% | 1 Easy Kite 5/2 > 2 Qwerty 9/4 > 3 Hasty Sheila 3/1 | ❌ | ✅ |
| 14:48 Sunderland R2 | A7 450m | 5 Bathams Panther 109p 24% > 3 Linton Lucy 99p 21% > 1 Crokers Derek 89p 18% | 5 Bathams Panther 9/4F > 6 Untold Kaspa 10/3 > 4 Chiltern Lily 5/2 | ✅ | ✅ |
| 14:54 Central Park R2 | A4 491m | 2 Glenrock Cash 102p 24% > 3 Hollyoak Siobhan 97p 22% > 6 Insane Investa 88p 19% | 6 Insane Investa 11/4 > 2 Glenrock Cash 5/4F > 4 Savana Georgia 20/1 | ❌ | ✅ |
| 15:01 Monmore R3 | A7 480m | 5 Peace O Mind 116p 27% > 4 Swift Zappy 101p 21% > 3 Yankee Tipp 80p 16% | 5 Peace O Mind 7/4F > 1 Heaven Reversed 7/2 > 6 Bealtaine 6/1 | ✅ | ✅ |
| 15:03 Doncaster R3 | D4 275m | 6 Up North 128p 34% > 1 Razldazl Ella 98p 22% > 4 Tommys Ruth 88p 19% | 3 Club Dream 14/1 > 4 Tommys Ruth 5/2 > 2 Knockmant Rex 6/1 | ❌ | ❌ |
| 15:07 Sunderland R3 | A5 450m | 5 Sarahs Hope 118p 29% > 6 Eviesteel Hope 96p 21% > 3 Ballyquin Izzy 95p 21% | 3 Ballyquin Izzy 9/4 > 1 Black Rikke 6/1 > 6 Eviesteel Hope 7/2 | ❌ | ✅ |
| 15:13 Central Park R3 | D1 277m | 4 Emjay Flyer 111p 21% > 2 Swift Vacation 106p 20% > 1 Seefin Daisy 101p 19% | 2 Swift Vacation 3/1 > 4 Emjay Flyer 10/1 > 6 King Iggy 5/2 | ❌ | ✅ |
| 15:19 Monmore R4 | D3 264m | 4 Aero Walsh 140p 36% > 3 Tally Ho Hill 109p 23% > 6 Bridge Of Dreams 83p 16% | 5 Swift Iceland 7/2 > 6 Bridge Of Dreams 15/8F > 4 Aero Walsh 3/1 | ❌ | ❌ |
| 15:22 Doncaster R4 | D2 275m | 1 Tommys Dolly 114p 26% > 3 Hollyhill Blake 109p 24% > 4 Avongate Queen 104p 23% | 3 Hollyhill Blake 11/8F > 5 Donishall Diva 11/4 > 2 Grouchos Davy 9/2 | ❌ | ✅ |
| 15:26 Sunderland R4 | D4 261m | 6 Comeonyouares 120p 29% > 5 Rising Delight 97p 21% > 1 Swing Ashly 95p 21% | 2 Charge It 15/8 > 1 Swing Ashly 7/2 > 4 Flyaway Thunder 11/8F | ❌ | ❌ |
| 15:32 Central Park R4 | A1 491m | 2 Beach Bonzo 114p 23% > 3 Mole Or Toad 99p 18% > 1 Ballydoyle Boo 97p 18% | 2 Beach Bonzo 11/4 > 3 Mole Or Toad 9/2 > 4 Ivy Hill Ariel 3/1 | ✅ | ✅ |
| 15:38 Monmore R5 | A7 480m | 6 Angleseyparadise 105p 27% > 2 Sporting Inca 99p 25% > 3 Remorseful Day 70p 16% | 4 Hello Katie 5/1 > 3 Remorseful Day 6/4F > 1 Moorstown Brae 5/2 | ❌ | ❌ |
| 15:41 Doncaster R5 | D4 275m | 6 Jazza Belle 118p 34% > 4 Savana Trike 107p 29% > 5 Cockneys Cosma 105p 28% | 4 Savana Trike 5/1 > 3 Redbrick Winnie 5/6F > 1 Dunnanelly Exit 6/1 | ❌ | ✅ |
| 15:44 Sunderland R5 | A7 450m | 4 Mallogs Gracie 112p 25% > 5 Millroad Max 111p 25% > 1 Ballinulty Sue 76p 15% | 4 Mallogs Gracie 9/4 > 3 Dromulton Dream 8/1 > 2 Kilara Marine 5/1 | ✅ | ✅ |
| 15:51 Central Park R5 | D3 277m | 1 Innfield Speed 116p 24% > 2 Hollyoak Echo 100p 19% > 6 Lilywhite Sparks 98p 19% | 5 Earls Jury 4/5F > 1 Innfield Speed 9/2 > 6 Lilywhite Sparks 4/1 | ❌ | ❌ |
| 15:57 Monmore R6 | D4 264m | 6 Like Lightning 126p 26% > 3 Vixons Vanilla 124p 25% > 4 Magical Be Happy 87p 15% | 6 Like Lightning 7/2 > 3 Vixons Vanilla 11/4 > 2 Newinn Sally 11/2 | ✅ | ✅ |
| 15:59 Doncaster R6 | D2 275m | 4 Donishall Free 109p 30% > 5 Caher Rosie 108p 29% > 6 Snowfall 97p 25% | 3 Doubtful Tommy 7/1 > 1 Duggies Dance 7/1 > 4 Donishall Free EvsF | ❌ | ❌ |
| 16:03 Sunderland R6 | A3 450m | 1 Kilara Accord 108p 26% > 2 Linton Ralph 95p 21% > 3 Millies Wood 94p 21% | 4 Hollyhill Milly 3/1 > 1 Kilara Accord 2/1 > 3 Millies Wood 15/8F | ❌ | ❌ |
| 16:09 Central Park R6 | A3 491m | 3 Imokilly Cassie 108p 21% > 2 Robinsons Clan 107p 21% > 1 Swervetheissue 98p 18% | 3 Imokilly Cassie 15/8 > 2 Robinsons Clan 6/4F > 1 Swervetheissue 11/2 | ✅ | ✅ |
| 16:16 Monmore R7 | D3 264m | 5 Tullymurry Floss 118p 28% > 4 Without Delay 109p 25% > 6 Titanium Annie 103p 23% | 6 Titanium Annie 10/3 > 1 Winterfield Nina 14/1 > 2 Glavin Wild 9/2 | ❌ | ✅ |
| 16:18 Doncaster R7 | D4 275m | 4 Maeda 125p 32% > 2 Mahomes 102p 23% > 1 Midian Lass 78p 17% | 5 Baran Brady 5/2 > 4 Maeda 11/8F > 1 Midian Lass 7/1 | ❌ | ❌ |
| 16:22 Sunderland R7 | A8 450m | 6 Freeway Sky 98p 21% > 1 Swift Neutral 92p 20% > 2 Usain Mary 91p 19% | 2 Usain Mary 5/1 > 6 Freeway Sky 13/2 > 3 Linton Diva 7/2 | ❌ | ✅ |
| 16:28 Central Park R7 | D3 277m | 5 Broadway Mist 127p 27% > 1 Eire Marko 118p 24% > 6 Beach Spot 92p 16% | 1 Eire Marko 4/1 > 2 Insane Marshall 4/1 > 4 Stophers Pumpkin 7/2 | ❌ | ✅ |
| 16:34 Monmore R8 | A6 480m | 4 Priceless Buzz 131p 30% > 3 Magical Sean 108p 22% > 2 Dapper Danica 74p 14% | 1 Son Of Odin 4/1 > 3 Magical Sean 11/8F > 5 Dogforallpockets 10/3 | ❌ | ❌ |
| 16:37 Doncaster R8 | B2 450m | 6 Keady Cashout 118p 28% > 1 Magical Boss 109p 25% > 2 Kanturk Bella 81p 16% | 6 Keady Cashout 4/1 > 5 Oakfield Lass 5/1 > 1 Magical Boss 7/4 | ✅ | ✅ |
| 16:41 Sunderland R8 | A6 450m | 4 Balmoral Ada 123p 27% > 6 Linton Reginald 107p 22% > 5 Watermill Aurora 103p 20% | 2 Pickoftheparish 10/3 > 6 Linton Reginald 5/2 > 1 Whyaye King Kai 10/3 | ❌ | ❌ |
| 16:47 Central Park R8 | A5 491m | 3 Ferryforth Bluey 115p 32% > 1 Hollyoak Ronald 114p 32% > 6 Melodys Admiral 79p 20% | 4 The Other Coco 9/4 > 5 Queen Athena 7/2 > 1 Hollyoak Ronald 7/4F | ❌ | ❌ |
| 16:53 Monmore R9 | A5 480m | 5 Droopys Melon 122p 27% > 3 Croaghill Macy 101p 20% > 4 Aero Immoral 78p 14% | 6 Definitely Gone 9/1 > 3 Croaghill Macy 9/4F > 4 Aero Immoral 4/1 | ❌ | ❌ |
| 16:56 Doncaster R9 | B2 450m | 6 Redbrick Daisy 134p 34% > 4 Busy Cailin 113p 25% > 5 Redbrick Beckham 93p 19% | 2 Ballinderry Luna 7/2 > 5 Redbrick Beckham 11/4 > 6 Redbrick Daisy 4/7F | ❌ | ❌ |
| 16:59 Sunderland R9 | D3 261m | 3 Blackwonderboss 127p 32% > 5 Mid Tipp Fran 107p 24% > 6 Slanestown Bear 86p 18% | 5 Mid Tipp Fran 11/2 > 4 Sooty View 11/4 > 3 Blackwonderboss 10/3 | ❌ | ✅ |
| 17:06 Central Park R9 | D4 277m | 4 Eire Jeff 110p 22% > 6 Hollyoak Dally 109p 22% > 2 Woodys Womble 105p 21% | 5 Difficult Choice 2/1J > 4 Eire Jeff 7/2 > 3 Midian Connie 5/1 | ❌ | ❌ |
| 17:12 Monmore R10 | D2 264m | 4 Bogger Rapid 145p 34% > 6 Aero Whisper 98p 17% > 1 Slippy Syd 92p 16% | 3 Spots Of Money 2/1F > 6 Aero Whisper 5/2 > 5 Winterfield Bear 22/1 | ❌ | ❌ |
| 17:14 Doncaster R10 | B3 450m | 6 Redbrick Nuke 116p 26% > 1 Good Berry 113p 25% > 3 Knockdrum Crypto 99p 21% | 2 Gethoffame 8/1 > 3 Knockdrum Crypto 2/1 > 1 Good Berry 7/2 | ❌ | ❌ |
| 17:18 Sunderland R10 | A9 450m | 4 Barnfield Muffin 101p 23% > 6 Watermill Wendy 99p 22% > 3 Autumn Athlete 88p 19% | 5 Halo Stephen 5/1 > 1 Matts Thunder 11/4 > 2 Balmoral Michael 15/2 | ❌ | ❌ |
| 17:24 Central Park R10 | A2 491m | 5 Speedy Uso 119p 24% > 3 Rylane Lady 116p 23% > 1 Rallying Lucy 92p 17% | 5 Speedy Uso 15/8F > 6 Hollyoak Talia 11/4 > 1 Rallying Lucy 11/2 | ✅ | ✅ |
| 17:29 Doncaster R11 | B5 450m | 6 Swift Homer 110p 33% > 2 Flosses Mcqueen 91p 25% > 5 Hawkfield King 85p 23% | 6 Swift Homer 15/8 > 2 Flosses Mcqueen 9/2 > 4 Burnpark Margo 8/1 | ✅ | ✅ |
| 17:31 Monmore R11 | A5 480m | 4 Cashin Trigger 106p 25% > 1 Dromtrasna Lass 100p 23% > 2 Wilma Rudolph 85p 19% | 3 Droopys Fusion 11/8F > 5 Newinn Magico 11/4 > 1 Dromtrasna Lass 5/1 | ❌ | ❌ |
| 17:37 Sunderland R11 | A9 450m | 3 Easy Caoimhe 98p 26% > 2 Pomba Christine 92p 24% > 1 Westforth Swift 84p 21% | 2 Pomba Christine 1/2F > 1 Westforth Swift 11/2 > 3 Easy Caoimhe 9/2 | ❌ | ✅ |
| 17:43 Central Park R11 | A1 491m | 1 Burgess Sailor 109p 21% > 5 Earls Jester 103p 19% > 3 Snowdon Mel 100p 18% | 4 Swift Ellis 13/8F > 3 Snowdon Mel 11/4 > 2 Catch My Girl 10/3 | ❌ | ❌ |
| 17:46 Doncaster R12 | A1 483m | 3 Ivy Hill Stella 114p 26% > 6 Walks The Talk 108p 23% > 1 Azeman 101p 21% | 2 Droopys Halley 8/1 > 3 Ivy Hill Stella 5/4 > 1 Azeman 7/1 | ❌ | ❌ |
| 17:49 Monmore R12 | A5 480m | 4 Yama Witch 118p 29% > 1 Zenith Quincy 105p 24% > 6 Ivy Hill Viper 96p 21% | 4 Yama Witch 11/2 > 2 Ballinaglerablue 10/3 > 1 Zenith Quincy 5/2 | ✅ | ✅ |
| 17:56 Sunderland R12 | A8 450m | 5 Happenedwas 116p 32% > 4 Westforth Lynett 77p 18% > 6 Shalefield Azure 74p 18% | 5 Happenedwas 4/1 > 4 Westforth Lynett 10/3 > 6 Shalefield Azure 9/2 | ✅ | ✅ |
| 17:59 Doncaster R13 | D3 275m | 3 Grouchos Holly 120p 29% > 1 Tasmanian Devil 119p 28% > 4 Easy Find 79p 16% | 4 Easy Find 11/2 > 6 Keefill Iris 7/2 > 1 Tasmanian Devil 13/8 | ❌ | ✅ |
| 18:02 Central Park R12 | A3 491m | 6 Chloes Lexie 128p 72% > 3 Deelish Annie 62p 28% > 1 Lostrigg Jaycee 0p 0% | 2 De Lollipop 6/4F > 5 Peroni Sarah 9/1 > 1 Lostrigg Jaycee 2/1 | ❌ | ❌ |
| 18:08 Towcester R1 | D2 270m | 2 Swift Flourish 132p 33% > 4 Trapstyle Spud 110p 24% > 3 Johnie Oh 80p 16% | 2 Swift Flourish 15/8 > 4 Trapstyle Spud 13/8F > 1 Dromtrasna Swift 6/1 | ✅ | ✅ |
| 18:11 Harlow R15 | A7 415m | 3 Aughermon Pat 120p 31% > 6 Hi Tonto 112p 28% > 1 Yo Jonny 80p 18% | 4 Buzzinger 1/2F > 1 Yo Jonny 11/2 > 2 Plenty Of Trend 20/1 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A1 462m | 3 Charlie Loves Me 139p 31% > 4 Whyaye Lass 98p 17% > 1 Outdoor Cracker 87p 15% | 4 Whyaye Lass 9/4 > 5 Clonroosk Dan 7/2 > 2 Lottie Blue 17/2 | ❌ | ✅ |
| 18:26 Towcester R2 | D4 270m | 3 Makeit Dimple 115p 25% > 5 Hiya Carneiro 92p 18% > 1 Orcas Icon 90p 18% | 6 Essex Abbie 6/1 > 1 Orcas Icon 11/4 > 3 Makeit Dimple 5/2F | ❌ | ❌ |
| 18:29 Harlow R16 | D5 238m | 6 Skidrow Maria 118p 30% > 2 Yo Savana 97p 22% > 3 My Bella Rose 92p 20% | 6 Skidrow Maria 5/6F > 3 My Bella Rose 9/4 > 1 Kilgarran Rub 8/1 | ✅ | ✅ |
| 18:31 Yarmouth R2 | A3 462m | 4 Bankrobber 100p 20% > 5 Essjay Lola 94p 18% > 1 Naphill 84p 16% | 1 Naphill 16/1 > 3 Wake Up Boo 10/3 > 2 Harlequin Gambit 10/3 | ❌ | ✅ |
| 18:37 Nottingham R1 | A4 500m | 1 Hinault Mcrow 138p 31% > 6 Honeyhill Lottie 106p 20% > 3 Point Break 81p 14% | 3 Point Break 7/1 > 1 Hinault Mcrow 11/4 > 6 Honeyhill Lottie 3/1 | ❌ | ✅ |
| 18:42 Towcester R3 | B4 460m | 3 Swift Rally 113p 33% > 4 Vinies Pet 99p 27% > 1 Ballyquinsheldon 91p 24% | 4 Vinies Pet 6/4F > 2 El Prez Elsie 6/1 > 6 Deerland Flyer 2/1 | ❌ | ✅ |
| 18:46 Harlow R17 | A7 415m | 6 Yo Rons Wrecker 110p 29% > 4 Rathmeehan Judi 101p 25% > 1 Harriestown Kate 80p 19% | 4 Rathmeehan Judi 6/4F > 1 Harriestown Kate 4/1 > 6 Yo Rons Wrecker 5/2 | ❌ | ✅ |
| 18:48 Yarmouth R3 | D4 277m | 5 Savana Mist 133p 40% > 3 Savana Magique 104p 27% > 6 Savana Tango 77p 18% | 5 Savana Mist 2/1 > 3 Savana Magique 9/2 > 4 Ebbs Delight 13/8F | ✅ | ✅ |
| 18:53 Nottingham R2 | A2 500m | 6 Honeyhill Olivia 114p 23% > 3 Kuma Sapphire 109p 21% > 5 Honeygar Bessy 108p 21% | 3 Kuma Sapphire 4/5F > 2 Rosie Jackell 11/1 > 5 Honeygar Bessy 9/2 | ❌ | ✅ |
| 18:59 Towcester R4 | D5 270m | 3 Glenvale Jake 123p 28% > 2 Junior Flores 100p 20% > 4 Makeit Joy 99p 20% | 3 Glenvale Jake 3/1 > 6 Vivlinles 9/2 > 4 Makeit Joy 13/8F | ✅ | ✅ |
| 19:04 Harlow R18 | D4 238m | 4 Brandywell King 110p 27% > 2 Savana Ohmy Jo 92p 21% > 6 Plaza Bruno 91p 20% | 4 Brandywell King 8/1 > 6 Plaza Bruno 4/5F > 1 Rathmeehan Honey 4/1 | ✅ | ✅ |
| 19:06 Yarmouth R4 | A2 462m | 2 Table Talk 116p 26% > 5 Fastnet Freeze 112p 25% > 4 Deelish Jack 107p 23% | 5 Fastnet Freeze 11/4 > 2 Table Talk 15/2 > 3 Backing It Up EvsF | ❌ | ✅ |
| 19:11 Nottingham R3 | A3 500m | 2 Corleones Lady 124p 30% > 4 Churchill Queen 123p 30% > 3 Skeard Noah 79p 16% | 1 Milos Delivery 11/2 > 4 Churchill Queen 13/8F > 3 Skeard Noah 10/3 | ❌ | ❌ |
| 19:16 Towcester R5 | B5 460m | 4 Mustang Miamar 120p 30% > 5 Hitthelids Bono 111p 26% > 3 Hitthelids Kiley 103p 23% | 4 Mustang Miamar 11/10F > 3 Hitthelids Kiley 15/8 > 6 Beaming Duke 8/1 | ✅ | ✅ |
| 19:22 Yarmouth R5 | A5 462m | 3 Blue Robbie 108p 23% > 4 Saleen Dubh 104p 22% > 2 Bruis Vapour 95p 19% | 4 Saleen Dubh 6/1 > 3 Blue Robbie 11/4 > 1 Cherry Pie 13/2 | ❌ | ✅ |
| 19:24 Harlow R19 | A7 415m | 2 Glenadda Lily 104p 26% > 5 Kilbride Duchess 102p 26% > 3 Forest Mark 86p 20% | 5 Kilbride Duchess 4/6F > 2 Glenadda Lily 3/1 > 3 Forest Mark 7/1 | ❌ | ✅ |
| 19:27 Nottingham R4 | D2 305m | 4 Viva Elvette 122p 29% > 3 Timesarechanging 119p 28% > 2 Tetra Revenge 90p 18% | 3 Timesarechanging 15/8F > 5 Churchill King 16/1 > 4 Viva Elvette 9/4 | ❌ | ✅ |
| 19:33 Towcester R6 | B4 460m | 5 Bambis Miss 137p 44% > 4 Ballycleary Sass 103p 27% > 1 Pauls Opinion 61p 15% | 4 Ballycleary Sass 5/2 > 5 Bambis Miss 11/10F > 1 Pauls Opinion 9/4 | ❌ | ✅ |
| 19:39 Yarmouth R6 | A7 462m | 2 Brownsdon Lexi 92p 23% > 6 Browns Bruce 86p 21% > 3 Make Sail 82p 20% | 3 Make Sail 9/1 > 1 Followdelite 13/2 > 5 Swift Livia 11/4 | ❌ | ✅ |
| 19:42 Harlow R20 | D5 238m | 1 Luscious Linda 112p 24% > 2 Howsyerday Dolly 98p 20% > 5 Savana Polly 87p 17% | 4 Savana Marylou 8/1 > 3 Toker Havana 5/6F > 1 Luscious Linda 15/8 | ❌ | ❌ |
| 19:44 Nottingham R5 | OR 305m | 5 Nunos Nugget 152p 43% > 3 Salacres Seren 96p 19% > 1 Newinn Souly 85p 17% | 5 Nunos Nugget 5/2 > 1 Newinn Souly 4/9F > 3 Salacres Seren 7/1 | ✅ | ✅ |
| 19:49 Towcester R7 | A7 500m | 6 Moredramakirstie 127p 39% > 5 Toems Model 120p 35% > 3 Rockstar Reggie 64p 16% | 3 Rockstar Reggie 13/8 > 5 Toems Model 6/4F > 6 Moredramakirstie 4/1 | ❌ | ✅ |
| 19:56 Yarmouth R7 | A2 462m | 3 Venom Storm 120p 29% > 1 Westway Buzz 96p 21% > 4 Easy Liberty 89p 19% | 1 Westway Buzz 7/2 > 4 Easy Liberty 6/5F > 3 Venom Storm 6/4 | ❌ | ✅ |
| 19:58 Harlow R21 | A7 415m | 1 Jumbos Mia 112p 28% > 5 Tis The Time 103p 25% > 3 Ballybreen Zeta 93p 21% | 3 Ballybreen Zeta 10/11F > 5 Tis The Time 4/1 > 1 Jumbos Mia 2/1 | ❌ | ✅ |
| 20:01 Nottingham R6 | OR3 500m | 5 Skeard Daisy May 132p 31% > 2 Bogger Bob 130p 30% > 3 Mitches Yorkie 101p 20% | 3 Mitches Yorkie 11/4 > 1 Carmac Cash 5/2 > 2 Bogger Bob 9/4F | ❌ | ✅ |
| 20:07 Towcester R8 | D5 270m | 2 Makeit Lauren 98p 23% > 1 Da Fox 93p 22% > 5 Choices Jean 86p 20% | 4 Hiya Salah 3/1 > 5 Choices Jean 4/1 > 3 Burrow Hyundi 10/3 | ❌ | ❌ |
| 20:13 Yarmouth R8 | A4 462m | 2 Tigermilk 119p 29% > 1 Cape Bridge 96p 21% > 4 Essjay Violetta 82p 17% | 4 Essjay Violetta 7/2 > 3 Savana Robbie 9/2 > 1 Cape Bridge 9/2 | ❌ | ✅ |
| 20:16 Harlow R22 | D4 238m | 1 Keeppullin Smurf 118p 29% > 6 Alohas Comet 110p 26% > 4 Macrompian Maid 87p 18% | 6 Alohas Comet 11/8F > 4 Macrompian Maid 5/1 > 1 Keeppullin Smurf 6/4 | ❌ | ✅ |
| 20:24 Towcester R9 | B5 460m | 2 Barnagrane Kid 116p 36% > 3 Choices Mile 98p 27% > 1 Great Time 76p 20% | 2 Barnagrane Kid 11/8F > 1 Great Time 10/3 > 3 Choices Mile 13/8 | ✅ | ✅ |
| 20:31 Yarmouth R9 | A6 462m | 5 Swift Engine 107p 22% > 2 Glory Diamond 105p 22% > 1 Razldazl Minty 95p 19% | 3 Savana Clowns 11/4 > 2 Glory Diamond 5/2F > 1 Razldazl Minty 5/1 | ❌ | ❌ |
| 20:34 Harlow R23 | D5 238m | 1 Derry Rebel 112p 28% > 3 Burgess Doireann 105p 25% > 5 Shortwood Ally 84p 19% | 4 Yo Hunter 5/4F > 3 Burgess Doireann 13/8 > 1 Derry Rebel 2/1 | ❌ | ❌ |
| 20:36 Nottingham R8 | OR 305m | 2 Blackstone Ten 52p 47% > 4 Common Moon 23p 31% > 6 Magical Eloise 0p 22% | 6 Magical Eloise 5/4F > 1 Salacres Machine 15/2 > 3 Yankee Leader 3/1 | ❌ | ✅ |
| 20:41 Towcester R10 | D3 270m | 3 Devon Sunset 130p 30% > 6 Coolmeen Jack 88p 16% > 5 Amka Bandit 86p 16% | 6 Coolmeen Jack 11/8F > 3 Devon Sunset 10/3 > 1 Clongour Duo 9/2 | ❌ | ✅ |
| 20:47 Yarmouth R10 | A9 462m | 1 Harlequin Eugene 97p 22% > 3 Good Queen 90p 20% > 2 Homesick Blues 88p 19% | 4 Dark Rum Chaser 9/4 > 6 Hunsdon Beauty 6/5F > 2 Homesick Blues 18/1 | ❌ | ❌ |
| 20:52 Harlow R24 | A7 415m | 3 Badminton Beach 97p 29% > 2 Townsend Abby 95p 28% > 6 Keepers Notgrove 90p 26% | 4 Hollywood Jive 6/4F > 3 Badminton Beach 7/2 > 1 Small But Speedy 16/1 | ❌ | ❌ |
| 20:54 Nottingham R9 | OR1 305m | 3 The Other Tank 130p 26% > 2 Avarua Lake 123p 24% > 5 Scooby Diamond 95p 16% | 3 The Other Tank 11/10F > 2 Avarua Lake 13/8 > 1 Vialli 11/2 | ✅ | ✅ |
| 20:59 Towcester R11 | A7 500m | 6 Camp Charlie 114p 30% > 4 Ballyclearyflash 92p 22% > 2 Cappa Gracie 91p 21% | 2 Cappa Gracie 9/4 > 6 Camp Charlie 6/4F > 3 Mustang Mania 20/1 | ❌ | ✅ |
| 21:04 Yarmouth R11 | D3 277m | 6 Rumour Has It 110p 26% > 4 Blackrose Susan 100p 22% > 5 Oscar 99p 22% | 5 Oscar 11/8F > 6 Rumour Has It 13/8 > 1 Lady Mist 10/1 | ❌ | ✅ |
| 21:09 Harlow R25 | D5 238m | 1 Nolas Bigfoot 114p 27% > 3 Savana Heaven 107p 25% > 4 Tyford Spot 102p 23% | 4 Tyford Spot 11/4 > 3 Savana Heaven 4/9F > 6 Bentley 20/1 | ❌ | ✅ |
| 21:11 Nottingham R10 | OR3 500m | 5 Bluejig Polly 123p 26% > 1 Busta Cherry 110p 22% > 6 Yellow Steeple 97p 18% | 2 Lynnia Queen 28/1 > 5 Bluejig Polly 11/4 > 6 Yellow Steeple 11/4 | ❌ | ❌ |
| 21:16 Towcester R12 | D4 270m | 4 Brinkleys Lila 138p 36% > 5 Rockstar Zoey 114p 25% > 2 Dreamin Madge 93p 19% | 4 Brinkleys Lila 13/8F > 2 Dreamin Madge 7/2 > 1 Freyas Tiger 5/1 | ✅ | ✅ |
| 21:23 Yarmouth R12 | A3 462m | 5 Bookseller 113p 23% > 1 In My Life 106p 21% > 6 Saleen Ace 91p 17% | 5 Bookseller 9/4F > 2 Fen Nannas Pride 5/1 > 1 In My Life 4/1 | ✅ | ✅ |
| 21:26 Harlow R26 | D5 238m | 2 Savana Empress 127p 33% > 4 Jumbos Meadow 110p 26% > 6 Bisto Rio 81p 17% | 6 Bisto Rio 13/8 > 1 Aim Two Please 11/8F > 3 Hollywood Athena 7/1 | ❌ | ✅ |
| 21:28 Nottingham R11 | OR 480m | 6 Salacres Nando 104p 22% > 2 Clonkeen Terry 101p 21% > 4 Glenvale Tommy 90p 18% | 1 Ballyboss Abi 6/5F > 4 Glenvale Tommy 11/4 > 3 Outdoor Leaf 13/2 | ❌ | ❌ |
| 21:46 Nottingham R12 | OR 500m | 2 Newinn Jolly 149p 41% > 6 Advantage Rule 96p 19% > 1 Wakawaka Eh Eh 89p 18% | 2 Newinn Jolly 1/4F > 5 Lisnakill Donnie (Res) 14/1 > 1 Wakawaka Eh Eh 9/2 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Harlow: previsto 5 Brindle Bomber (144p, perfil Irregular) · venceu 4 Alfies Jet · ""
- 10:48 Harlow: previsto 1 Fenview Ladygrey (99p, perfil Limpo) · venceu 5 Bolt Chiefwisdom · ""
- 11:00 Youghal: previsto 2 Glenfinn Wild (44p, perfil Irregular) · venceu 5 Canvas Mojo · ""
- 11:04 Harlow: previsto 2 Moaning Digger (96p, perfil Trombador) · venceu 3 Chelms Vickie · "forced to check run up, led second, middle"
- 11:09 Romford: previsto 5 Keefill Darwin (117p, perfil Irregular) · venceu 6 Orange Ryan · "quick away, wide, always led"
- 11:27 Romford: previsto 3 Bedrock Pearl (94p, perfil Trombador) · venceu 6 Rising Chimes · "quick away, wide, led third"
- 11:34 Dunstall Park: previsto 4 Springfield Ella (117p, perfil Irregular) · venceu 3 Camp Robin · "middle, crowded first, finished well"
- 11:43 Romford: previsto 2 Undergroundnicky (124p, perfil Irregular) · venceu 5 Stormy Pat · "quick away, wide, bumped first, always led"
- 11:45 Youghal: previsto 3 Ballydorgan Val (122p, perfil Limpo) · venceu 2 Jovial Lucy · "led second, drew clear"
- 12:01 Romford: previsto 5 Not Now Alan (93p, perfil Irregular) · venceu 1 Lightfoot Jamie · "quick away, rails, always led"
- 12:21 Youghal: previsto 3 Ballydorgan Ruby (134p, perfil Limpo) · venceu 6 Renata · "quick away, led first"
- 12:59 Dunstall Park: previsto 2 Deecee Dusty (113p, perfil Limpo) · venceu 4 Hollyhill Ger · ""
- 13:12 Youghal: previsto 1 Joyces Mustang (125p, perfil Limpo) · venceu 6 Lady Bing · "quick away, always led"
- 13:17 Dunstall Park: previsto 2 Pharis Roxy (110p, perfil Irregular) · venceu 5 Roseville Rex · "slow away, middle to wide, led fourth, ran on"
- 13:26 Romford: previsto 1 Tip Top Katie (102p, perfil Limpo) · venceu 6 Bernies Wishes · "quick away, wide, always led"
- 13:29 Youghal: previsto 6 Corrin Dorothy (118p, perfil Limpo) · venceu 3 Ballydorgan Echo · "led half, drew clear"
- 13:33 Dunstall Park: previsto 4 Barnagrane Dream (109p, perfil Trombador) · venceu 5 Kellsboro Cilla · "early pace, wide, soon led to first, came again second"
- 13:37 Harlow: previsto 1 Lye In Wait (99p, perfil Irregular) · venceu 5 Doggy Parton · ""
- 13:42 Romford: previsto 6 Headford Srange (116p, perfil Limpo) · venceu 2 Jeopardy Andy · "early pace, rails, led second, held on"
- 13:51 Dunstall Park: previsto 3 Bombay Tilda (114p, perfil Limpo) · venceu 1 Final Opal · "early pace, rails, always led"
- 14:11 Harlow: previsto 6 Edermine Bucks (118p, perfil Limpo) · venceu 1 Edgeofseventeen · ""
- 14:14 Romford: previsto 6 Lavan Minstrelle (122p, perfil Irregular) · venceu 1 Zenith Ottoman · ""
- 14:29 Sunderland: previsto 4 Real Action (117p, perfil Limpo) · venceu 2 Zari Socks · "early pace, rails to middle, led second"
- 14:41 Monmore: previsto 5 Flyhigh Bel Air (113p, perfil Irregular) · venceu 4 Dellser Milo · ""
- 14:44 Doncaster: previsto 5 Natural Clover (119p, perfil Limpo) · venceu 1 Easy Kite · ""
- 15:03 Doncaster: previsto 6 Up North (128p, perfil Limpo) · venceu 3 Club Dream · ""
- 15:07 Sunderland: previsto 5 Sarahs Hope (118p, perfil Irregular) · venceu 3 Ballyquin Izzy · "early pace, middle, soon led"
- 15:22 Doncaster: previsto 1 Tommys Dolly (114p, perfil Limpo) · venceu 3 Hollyhill Blake · ""
- 15:26 Sunderland: previsto 6 Comeonyouares (120p, perfil Limpo) · venceu 2 Charge It · ""
- 15:38 Monmore: previsto 6 Angleseyparadise (105p, perfil Irregular) · venceu 4 Hello Katie · "slow away, crowded first, led near line"
- 15:41 Doncaster: previsto 6 Jazza Belle (118p, perfil Limpo) · venceu 4 Savana Trike · ""
- 16:16 Monmore: previsto 5 Tullymurry Floss (118p, perfil Limpo) · venceu 6 Titanium Annie · ""
- 16:28 Central Park: previsto 5 Broadway Mist (127p, perfil Limpo) · venceu 1 Eire Marko · ""
- 16:34 Monmore: previsto 4 Priceless Buzz (131p, perfil Irregular) · venceu 1 Son Of Odin · "early pace, rails, led run-in"
- 16:41 Sunderland: previsto 4 Balmoral Ada (123p, perfil Limpo) · venceu 2 Pickoftheparish · "quick away, rails to middle, always led"
- 16:47 Central Park: previsto 3 Ferryforth Bluey (115p, perfil Trombador) · venceu 4 The Other Coco · "middle, very quick away, always led, drew clear"
- 16:53 Monmore: previsto 5 Droopys Melon (122p, perfil Limpo) · venceu 6 Definitely Gone · "quick away, wide, ran on well"
- 17:12 Monmore: previsto 4 Bogger Rapid (145p, perfil Irregular) · venceu 3 Spots Of Money · ""
- 17:14 Doncaster: previsto 6 Redbrick Nuke (116p, perfil Limpo) · venceu 2 Gethoffame · "middle to rails, early pace, soon led, held on"
- 17:18 Sunderland: previsto 4 Barnfield Muffin (101p, perfil Limpo) · venceu 5 Halo Stephen · "wide, led third"
- 17:31 Monmore: previsto 4 Cashin Trigger (106p, perfil Irregular) · venceu 3 Droopys Fusion · "middle, led third, ran on"
- 17:43 Central Park: previsto 1 Burgess Sailor (109p, perfil Trombador) · venceu 4 Swift Ellis · "middle, quick away, always led"
- 17:59 Doncaster: previsto 3 Grouchos Holly (120p, perfil Limpo) · venceu 4 Easy Find · ""
- 18:02 Central Park: previsto 6 Chloes Lexie (128p, perfil Limpo) · venceu 2 De Lollipop · "rails, slow away, led fourth"
- 18:11 Harlow: previsto 3 Aughermon Pat (120p, perfil Trombador) · venceu 4 Buzzinger · "quick away, always led, middle"
- 18:14 Yarmouth: previsto 3 Charlie Loves Me (139p, perfil Irregular) · venceu 4 Whyaye Lass · "swerved start, middle, led run-up"
- 18:31 Yarmouth: previsto 4 Bankrobber (100p, perfil Irregular) · venceu 1 Naphill · "quick away, rails, led run-in"
- 18:42 Towcester: previsto 3 Swift Rally (113p, perfil Limpo) · venceu 4 Vinies Pet · "middle, early pace, led first"
- 18:53 Nottingham: previsto 6 Honeyhill Olivia (114p, perfil Limpo) · venceu 3 Kuma Sapphire · "led third, rails to middle"
- 19:11 Nottingham: previsto 2 Corleones Lady (124p, perfil Irregular) · venceu 1 Milos Delivery · "led near line, rails"
- 19:39 Yarmouth: previsto 2 Brownsdon Lexi (92p, perfil Trombador) · venceu 3 Make Sail · "middle, very wide quarter, led run-in"
- 20:01 Nottingham: previsto 5 Skeard Daisy May (132p, perfil Irregular) · venceu 3 Mitches Yorkie · "early pace, always led, rails to middle"
- 20:07 Towcester: previsto 2 Makeit Lauren (98p, perfil Limpo) · venceu 4 Hiya Salah · ""
- 20:13 Yarmouth: previsto 2 Tigermilk (119p, perfil Trombador) · venceu 4 Essjay Violetta · "middle, led run-up"
- 20:31 Yarmouth: previsto 5 Swift Engine (107p, perfil Limpo) · venceu 3 Savana Clowns · "rails to middle, crowded first, rails run-in, strong finish, stayed on"
- 20:36 Nottingham: previsto 2 Blackstone Ten (52p, perfil Irregular) · venceu 6 Magical Eloise · ""
- 20:47 Yarmouth: previsto 1 Harlequin Eugene (97p, perfil Irregular) · venceu 4 Dark Rum Chaser · "middle, bumped start, challenged third to led fourth"
- 21:09 Harlow: previsto 1 Nolas Bigfoot (114p, perfil Limpo) · venceu 4 Tyford Spot · ""
- 21:26 Harlow: previsto 2 Savana Empress (127p, perfil Trombador) · venceu 6 Bisto Rio · ""
- 21:28 Nottingham: previsto 6 Salacres Nando (104p, perfil Irregular) · venceu 1 Ballyboss Abi · "early pace, always led, rails"
