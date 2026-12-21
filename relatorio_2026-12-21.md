# Relatório do dia 2026-12-21 — modelo novo-1s
Corridas analisadas: 84 · com resultado: 84 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **23/84 (27%)**
- Vencedor real estava no nosso top 3: **52/84 (62%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.69 de 3**
- Chance média que demos ao vencedor real: 19.2% (ao acaso seria ~17%) · log-loss 2.002 · Brier 0.890 (por corrida)
- Posição prevista do vencedor real: 1º: 23 · 2º: 17 · 3º: 12 · 4º: 16 · 5º: 10 · 6º: 6

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 84
- Favorito do mercado venceu: **21/84 (25%)** · nosso 1º venceu: **23/84 (27%)**
- Concordamos com o favorito em 27 corridas: venceu 10 (37%)
- Discordamos em 57: nosso 1º venceu 13 (23%) · o favorito venceu 11 (19%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-1.1** (-1%) · favorito **-1.2** (-1%) · só nas discordâncias **-1.8**
- Log-loss no vencedor (menor = melhor): modelo 2.002 · mercado 1.680
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 31 | 8.5% | 2 | 6% |
| 10–15% | 117 | 13.0% | 14 | 12% |
| 15–20% | 128 | 17.3% | 21 | 16% |
| 20–30% | 144 | 24.0% | 35 | 24% |
| 30–100% | 26 | 36.6% | 6 | 23% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 52.10 | 47.58 | +4.51 | 49.22 | 45.72 |
| mspt | 19.32 | 17.75 | +1.57 | 18.06 | 17.40 |
| catpt | 11.65 | 11.68 | -0.03 | 11.60 | 11.77 |
| brtpt | 3.52 | 3.56 | -0.04 | 3.59 | 3.54 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 27 | 6 (22%) | 14 (52%) |
| Limpo | 45 | 13 (29%) | 25 (56%) |
| Trombador | 12 | 4 (33%) | 8 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 95 | 55 | 0 | 63% |
| Pontos + Tempo concordam | 81 | 34 | 0 | 70% |
| Todos | 95 | 55 | 0 | 63% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 8 | 38 | 22 | 0 |
| 7 | 41 | 22 | 0 |
| 6 | 16 | 11 | 0 |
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

Corridas com resultado e sem nenhum AvB aprovado: 35/84

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Central Park | 8 | 3 (38%) | 6 (75%) |
| Doncaster | 9 | 1 (11%) | 4 (44%) |
| Dunstall Park | 12 | 5 (42%) | 9 (75%) |
| Harlow | 14 | 3 (21%) | 8 (57%) |
| Monmore | 9 | 2 (22%) | 3 (33%) |
| Romford | 12 | 2 (17%) | 7 (58%) |
| Sunderland | 9 | 2 (22%) | 6 (67%) |
| Youghal | 11 | 5 (45%) | 9 (82%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 8 | 2 (25%) | 6 (75%) |
| 261 | 2 | 0 (0%) | 1 (50%) |
| 264 | 4 | 1 (25%) | 2 (50%) |
| 270 | 4 | 3 (75%) | 4 (100%) |
| 275 | 6 | 0 (0%) | 3 (50%) |
| 277 | 4 | 1 (25%) | 3 (75%) |
| 297 | 1 | 1 (100%) | 1 (100%) |
| 400 | 11 | 2 (18%) | 7 (64%) |
| 415 | 6 | 1 (17%) | 2 (33%) |
| 450 | 10 | 3 (30%) | 6 (60%) |
| 480 | 23 | 7 (30%) | 14 (61%) |
| 491 | 4 | 2 (50%) | 3 (75%) |
| 575 | 1 | 0 (0%) | 0 (0%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 299 (0%)
  - médio: 0 de 132 (0%)
  - alto: 0 de 14 (0%)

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
