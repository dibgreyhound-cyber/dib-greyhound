# Relatório do dia 2026-12-20 — modelo novo-1s
Corridas analisadas: 114 · com resultado: 114 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **27/114 (24%)**
- Vencedor real estava no nosso top 3: **74/114 (65%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.89 de 3**
- Chance média que demos ao vencedor real: 20.8% (ao acaso seria ~17%) · log-loss 2.045 · Brier 0.906 (por corrida)
- Posição prevista do vencedor real: 1º: 27 · 2º: 26 · 3º: 21 · 4º: 18 · 5º: 13 · 6º: 9

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 108
- Favorito do mercado venceu: **35/108 (32%)** · nosso 1º venceu: **25/108 (23%)**
- Concordamos com o favorito em 52 corridas: venceu 14 (27%)
- Discordamos em 56: nosso 1º venceu 11 (20%) · o favorito venceu 21 (38%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-23.3** (-22%) · favorito **+1.5** (+1%) · só nas discordâncias **-0.8**
- Log-loss no vencedor (menor = melhor): modelo 2.089 · mercado 1.568
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 47 | 8.8% | 4 | 9% |
| 10–15% | 125 | 12.7% | 17 | 14% |
| 15–20% | 152 | 17.3% | 30 | 20% |
| 20–30% | 177 | 24.1% | 34 | 19% |
| 30–100% | 62 | 40.2% | 19 | 31% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 50.33 | 44.13 | +6.20 | 48.35 | 39.10 |
| mspt | 17.85 | 17.01 | +0.84 | 17.53 | 16.39 |
| catpt | 11.52 | 10.93 | +0.59 | 11.20 | 10.61 |
| brtpt | 3.60 | 3.45 | +0.14 | 3.63 | 3.24 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 60 | 10 (17%) | 35 (58%) |
| Irregular | 37 | 14 (38%) | 28 (76%) |
| Trombador | 17 | 3 (18%) | 9 (53%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 81 | 35 | 0 | 70% |
| Pontos + Tempo concordam | 62 | 29 | 0 | 68% |
| Todos | 81 | 35 | 0 | 70% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 23 | 13 | 0 |
| 8 | 46 | 12 | 0 |
| 7 | 12 | 10 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:11 Valley | Padrão | 3 Ashway Molly | 4 Hawkfield Feral | 72% | 7 | 1º | 4º | ✅ acertou |
| 10:11 Valley | Padrão | 5 Gizmo Cashout | 4 Hawkfield Feral | 71% | 7 | 5º | 4º | ❌ errou |
| 10:11 Valley | Padrão | 1 Affleck Henbit | 4 Hawkfield Feral | 71% | 8 | 3º | 4º | ✅ acertou |
| 10:57 Valley | Padrão | 2 Heres Tommy | 6 Ashway Joe | 74% | 7 | 2º | 3º | ✅ acertou |
| 10:57 Valley | Padrão | 2 Heres Tommy | 3 Mossend Bute | 69% | 9 | 2º | 5º | ✅ acertou |
| 10:57 Valley | Padrão | 5 Crokers Pat | 6 Ashway Joe | 68% | 7 | 6º | 3º | ❌ errou |
| 11:04 Doncaster | Padrão | 6 Transfer Girl | 1 Aghaburren Milly | 69% | 7 | 1º | 3º | ✅ acertou |
| 11:13 Valley | Padrão | 4 Comer Sue | 6 Vixons Lionheart | 69% | 9 | 2º | 5º | ✅ acertou |
| 11:13 Valley | Padrão | 4 Comer Sue | 5 Affleck Salsabil | 68% | 8 | 2º | 4º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 5 Sansonnet | 2 Loftusroad Hoops | 69% | 7 | 6º | 3º | ❌ errou |
| 11:18 Yarmouth | Padrão | 6 Nova Boots | 2 Loftusroad Hoops | 68% | 8 | 1º | 3º | ✅ acertou |
| 11:18 Yarmouth | Padrão | 3 Bingo Jean | 2 Loftusroad Hoops | 68% | 8 | 4º | 3º | ❌ errou |
| 11:27 Sunderland | Padrão | 3 Burkos Wicked | 4 Watermill Mya | 69% | 7 | 1º | 5º | ✅ acertou |
| 11:27 Sunderland | Padrão | 5 Kanturk Got It | 4 Watermill Mya | 66% | 7 | 4º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 4 Ruffian Kimber | 2 Hasty Sam | 70% | 9 | 4º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 1 Redbrick Iceman | 2 Hasty Sam | 70% | 9 | 3º | 5º | ✅ acertou |
| 11:45 Valley | Padrão | 4 Trump World | 5 Kearneys Image | 70% | 8 | 2º | 5º | ✅ acertou |
| 11:45 Valley | Padrão | 4 Trump World | 1 Ashway Granite | 68% | 8 | 2º | 4º | ✅ acertou |
| 11:52 Yarmouth | Padrão | 1 Cockneys Mufasa | 3 Monroe Daisy | 69% | 9 | 5º | 4º | ❌ errou |
| 11:52 Yarmouth | Padrão | 1 Cockneys Mufasa | 4 Good Pearl | 67% | 9 | 5º | 2º | ❌ errou |
| 12:01 Sunderland | Padrão | 2 Drimeen Blue | 6 Sleepy Bale | 71% | 8 | 1º | 6º | ✅ acertou |
| 12:09 Yarmouth | Padrão | 4 Roro Coco | 2 Farneys Mabel | 71% | 9 | 1º | 5º | ✅ acertou |
| 12:18 Sunderland | Padrão | 2 Untold Floki | 6 Cyclers Deran | 67% | 8 | 2º | 6º | ✅ acertou |
| 12:29 Doncaster | Padrão | 4 Private Soul | 6 Cockneys Gunner | 69% | 9 | 2º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 1 Finnery Julie | 5 Rein Back | 71% | 8 | 3º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 6 False Witness | 5 Rein Back | 71% | 9 | 5º | 4º | ❌ errou |
| 12:34 Sunderland | Padrão | 1 Finnery Julie | 3 Boozed Trouble | 69% | 7 | 3º | 2º | ❌ errou |
| 12:34 Sunderland | Padrão | 2 Kildonogue Derek | 5 Rein Back | 68% | 7 | 1º | 4º | ✅ acertou |
| 12:34 Sunderland | Padrão | 4 Aughabeg Glory | 5 Rein Back | 67% | 9 | 6º | 4º | ❌ errou |
| 12:34 Sunderland | Padrão | 3 Boozed Trouble | 5 Rein Back | 66% | 8 | 2º | 4º | ✅ acertou |
| 12:42 Yarmouth | Padrão | 1 Oh So Lucy | 6 Crover Hill | 83% | 8 | 3º | 6º | ✅ acertou |
| 12:42 Yarmouth | Padrão | 5 Harlequin Xena | 3 Nanna Jean | 75% | 8 | 2º | 1º | ❌ errou |
| 12:42 Yarmouth | Padrão | 1 Oh So Lucy | 3 Nanna Jean | 73% | 8 | 3º | 1º | ❌ errou |
| 13:03 Doncaster | Padrão | 4 Send For You | 3 Tommys Light | 71% | 9 | 4º | 5º | ✅ acertou |
| 13:03 Doncaster | Padrão | 2 Donishall Emily | 3 Tommys Light | 71% | 8 | 2º | 5º | ✅ acertou |
| 13:03 Doncaster | Padrão | 5 Galloway Gracie | 3 Tommys Light | 69% | 7 | 3º | 5º | ✅ acertou |
| 13:08 Sunderland | Padrão | 3 Vegas Good Night | 5 Hollyhill Beauty | 72% | 8 | 1º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 1 Wishful Nancy | 5 Hollyhill Beauty | 68% | 8 | 2º | 3º | ✅ acertou |
| 13:08 Sunderland | Padrão | 4 Kildonogue Bucks | 5 Hollyhill Beauty | 64% | 7 | 4º | 3º | ❌ errou |
| 13:59 Sunderland | Padrão | 2 Glideaway Ellie | 3 My Solitude | 65% | 8 | 1º | 2º | ✅ acertou |
| 14:07 Yarmouth | Padrão | 1 Somersham Wolf | 3 Murrow Catatumbo | 71% | 7 | 4º | 2º | ❌ errou |
| 14:14 Sunderland | Padrão | 2 Lukes Stellar | 6 Swift Verified | 69% | 8 | 5º | 2º | ❌ errou |
| 14:23 Hove | Padrão | 1 Amazing Force | 4 Kilkenny Kyteler | 71% | 9 | 4º | 2º | ❌ errou |
| 14:23 Hove | Padrão | 1 Amazing Force | 6 Droopys Bafta | 67% | 9 | 4º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 5 Dinner Billycat | 4 Kilkenny Kyteler | 66% | 8 | 3º | 2º | ❌ errou |
| 14:26 Lifford | Padrão | 6 Puckane Novel | 3 Swanson Friday | 73% | 8 | 5º | 6º | ✅ acertou |
| 14:44 Lifford | Padrão | 3 Gortatlea Jack | 2 Chancer Jim | 66% | 9 | 4º | 6º | ✅ acertou |
| 14:44 Lifford | Padrão | 6 Fridays Verve | 5 Ballycowen Izzy | 65% | 8 | 3º | 2º | ❌ errou |
| 14:44 Lifford | Padrão | 6 Fridays Verve | 4 Hawkfield Google | 64% | 9 | 3º | 5º | ✅ acertou |
| 15:01 Hove | Padrão | 4 Chisem Dodger | 3 Farout Cian | 72% | 8 | 5º | 4º | ❌ errou |
| 15:01 Hove | Padrão | 6 Airlie Coogee | 3 Farout Cian | 70% | 8 | 3º | 4º | ✅ acertou |
| 15:13 Towcester | Padrão | 2 Jungles Ace | 1 Boherash Jani | 67% | 8 | 2º | 5º | ✅ acertou |
| 15:13 Towcester | Padrão | 2 Jungles Ace | 5 Kranky Paddy | 67% | 9 | 2º | 3º | ✅ acertou |
| 15:19 Hove | Padrão | 6 Suppress Success | 3 Goddessaphrodite | 67% | 8 | 3º | 6º | ✅ acertou |
| 15:19 Hove | Padrão | 1 Punkrock Hotshot | 3 Goddessaphrodite | 67% | 8 | 2º | 6º | ✅ acertou |
| 15:19 Hove | Padrão | 4 Monbeg Mystery | 3 Goddessaphrodite | 66% | 7 | 5º | 6º | ✅ acertou |
| 15:22 Lifford | Padrão | 3 Monroe Max | 1 Elicit Danger | 70% | 9 | 3º | 6º | ✅ acertou |
| 15:22 Lifford | Padrão | 5 Leannes Time | 1 Elicit Danger | 70% | 9 | 5º | 6º | ✅ acertou |
| 15:41 Lifford | Padrão | 2 Kandoo Kid | 5 Hera Daisy | 71% | 8 | 6º | 5º | ❌ errou |
| 15:41 Lifford | Padrão | 1 Porthall Hannah | 5 Hera Daisy | 71% | 8 | 2º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 6 Mineola Man From | 5 Hera Daisy | 69% | 8 | 1º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 2 Kandoo Kid | 4 Gentle Regina | 69% | 7 | 6º | 3º | ❌ errou |
| 15:41 Lifford | Padrão | 1 Porthall Hannah | 4 Gentle Regina | 69% | 7 | 2º | 3º | ✅ acertou |
| 15:41 Lifford | Padrão | 3 Run On Bean | 5 Hera Daisy | 69% | 8 | 4º | 5º | ✅ acertou |
| 15:41 Lifford | Padrão | 6 Mineola Man From | 4 Gentle Regina | 68% | 7 | 1º | 3º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 1 Hackney Toast | 72% | 9 | 2º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 4 Romeo Tomcat | 70% | 8 | 2º | 1º | ❌ errou |
| 16:09 Towcester | Padrão | 3 Romantic Bingo | 1 Hackney Toast | 68% | 9 | 3º | 5º | ✅ acertou |
| 16:09 Towcester | Padrão | 2 Jacktavern Zeus | 3 Romantic Bingo | 67% | 8 | 2º | 3º | ✅ acertou |
| 16:16 Hove | Padrão | 3 Southafrikka | 6 Mr Dreamaker | 74% | 9 | 6º | 5º | ❌ errou |
| 16:16 Hove | Padrão | 3 Southafrikka | 1 Punkrock Misspea | 73% | 9 | 6º | 4º | ❌ errou |
| 16:18 Lifford | Padrão | 5 Autumn Darcy | 4 Sniper Messi | 70% | 8 | 4º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 2 Hollywell Toffee | 4 Sniper Messi | 70% | 8 | 2º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 1 Aghaburren Emily | 4 Sniper Messi | 70% | 8 | 3º | 5º | ✅ acertou |
| 16:18 Lifford | Padrão | 3 Porthall Boatman | 4 Sniper Messi | 68% | 8 | 1º | 5º | ✅ acertou |
| 16:22 Sheffield | Padrão | 2 King Nilsson | 5 Made To Measure | 69% | 9 | 1º | 3º | ✅ acertou |
| 16:37 Lifford | Padrão | 4 Baddabong | 2 Borna Wisp | 75% | 8 | 1º | 4º | ✅ acertou |
| 16:37 Lifford | Padrão | 6 Gamble Frank | 2 Borna Wisp | 74% | 8 | 3º | 4º | ✅ acertou |
| 16:37 Lifford | Padrão | 3 Duarigle Millie | 2 Borna Wisp | 73% | 9 | 5º | 4º | ❌ errou |
| 16:37 Lifford | Padrão | 5 Lotus Molly | 2 Borna Wisp | 68% | 7 | 6º | 4º | ❌ errou |
| 16:56 Lifford | Padrão | 2 De Bonds Bend | 4 Finnside Diamond | 71% | 8 | 1º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 1 Cullmac Treasa | 4 Finnside Diamond | 69% | 8 | 2º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 3 Kuma Yalla | 4 Finnside Diamond | 68% | 8 | 3º | 5º | ✅ acertou |
| 16:56 Lifford | Padrão | 6 Swift Calm | 4 Finnside Diamond | 68% | 8 | 4º | 5º | ✅ acertou |
| 16:59 Sheffield | Padrão | 2 Betgoodwin Tutts | 6 Droopys Cardi | 78% | 8 | 2º | 6º | ✅ acertou |
| 17:06 Towcester | Padrão | 1 Trumpers Derek | 6 Fifis Lad | 69% | 8 | 1º | 4º | ✅ acertou |
| 17:31 Hove | Padrão | 3 Alanas Eske | 6 Amys Onthe Run | 70% | 8 | 1º | 5º | ✅ acertou |
| 17:31 Hove | Padrão | 2 Ballydarley Jack | 6 Amys Onthe Run | 66% | 8 | 3º | 5º | ✅ acertou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 1 Mrs Jean | 79% | 8 | 2º | 1º | ❌ errou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 4 Fridays Fort | 76% | 8 | 2º | 4º | ✅ acertou |
| 17:46 Lifford | Padrão | 3 Tinks Lad | 1 Mrs Jean | 75% | 8 | 6º | 1º | ❌ errou |
| 17:46 Lifford | Padrão | 5 Tippenyaki | 2 Larkintheevening | 72% | 9 | 2º | 5º | ✅ acertou |
| 18:08 Kinsley | Padrão | 1 Chamberlain Jet | 4 Danesrath Finn | 71% | 9 | 2º | 6º | ✅ acertou |
| 18:08 Kinsley | Padrão | 3 Hazelgrove Petra | 4 Danesrath Finn | 69% | 8 | 5º | 6º | ✅ acertou |
| 18:08 Kinsley | Padrão | 6 Swift Lambada | 4 Danesrath Finn | 65% | 8 | 4º | 6º | ✅ acertou |
| 18:11 Clonmel | Padrão | 6 Princess Kady | 5 Gerpatsgolightly | 69% | 9 | 3º | 1º | ❌ errou |
| 18:26 Kinsley | Padrão | 1 Mohican Yoshi | 6 Swift Vienna | 73% | 9 | 4º | 3º | ❌ errou |
| 18:26 Kinsley | Padrão | 2 Shady Della | 6 Swift Vienna | 71% | 8 | 2º | 3º | ✅ acertou |
| 18:26 Kinsley | Padrão | 1 Mohican Yoshi | 5 Clay Twister | 69% | 9 | 4º | 5º | ✅ acertou |
| 18:26 Kinsley | Padrão | 2 Shady Della | 5 Clay Twister | 67% | 8 | 2º | 5º | ✅ acertou |
| 18:26 Kinsley | Padrão | 3 Swift Charlotte | 6 Swift Vienna | 66% | 9 | 1º | 3º | ✅ acertou |
| 18:29 Clonmel | Padrão | 4 Cuteen Light | 6 Pats Favourite | 69% | 7 | 4º | 1º | ❌ errou |
| 18:42 Kinsley | Padrão | 6 Bells Meadow | 3 Meenagh Medina | 67% | 7 | 3º | 5º | ✅ acertou |
| 18:42 Kinsley | Padrão | 6 Bells Meadow | 2 Elite Lizzie | 65% | 7 | 3º | 4º | ✅ acertou |
| 19:33 Kinsley | Padrão | 4 Alno Rose | 3 Sporting Chicpea | 69% | 9 | 2º | 3º | ✅ acertou |
| 19:33 Kinsley | Padrão | 6 Backscratcher | 3 Sporting Chicpea | 64% | 8 | 5º | 3º | ❌ errou |
| 20:16 Clonmel | Padrão | 1 Kerryroad Jessie | 4 Pops Sophie | 69% | 8 | 1º | 4º | ✅ acertou |
| 20:16 Clonmel | Padrão | 6 Foxrock Sandy | 2 Marlfield Stach | 68% | 9 | 6º | 3º | ❌ errou |
| 20:16 Clonmel | Padrão | 1 Kerryroad Jessie | 2 Marlfield Stach | 68% | 9 | 1º | 3º | ✅ acertou |
| 20:16 Clonmel | Padrão | 5 Highview Magical | 4 Pops Sophie | 68% | 8 | 2º | 4º | ✅ acertou |
| 20:16 Clonmel | Padrão | 5 Highview Magical | 2 Marlfield Stach | 67% | 9 | 2º | 3º | ✅ acertou |
| 20:34 Clonmel | Padrão | 6 Minor Bale | 4 Ivy Ace | 68% | 7 | 2º | 1º | ❌ errou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 4 Samrose Crash | 68% | 9 | 3º | 1º | ❌ errou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 5 Slaneyside Badge | 68% | 8 | 3º | 4º | ✅ acertou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 3 Chamberlain Sean | 64% | 8 | 3º | 6º | ✅ acertou |
| 20:52 Clonmel | Padrão | 6 Marlfield Kiki | 2 Maughera Honey | 64% | 9 | 3º | 5º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 67/114

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Clonmel | 10 | 1 (10%) | 4 (40%) |
| Doncaster | 11 | 2 (18%) | 9 (82%) |
| Hove | 12 | 3 (25%) | 8 (67%) |
| Kinsley | 11 | 1 (9%) | 4 (36%) |
| Lifford | 11 | 2 (18%) | 7 (64%) |
| Sheffield | 12 | 4 (33%) | 8 (67%) |
| Sunderland | 11 | 5 (45%) | 8 (73%) |
| Towcester | 12 | 3 (25%) | 9 (75%) |
| Valley | 12 | 4 (33%) | 9 (75%) |
| Yarmouth | 12 | 2 (17%) | 8 (67%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 7 | 2 (29%) | 5 (71%) |
| 261 | 3 | 2 (67%) | 3 (100%) |
| 268 | 5 | 1 (20%) | 3 (60%) |
| 270 | 2 | 0 (0%) | 1 (50%) |
| 275 | 5 | 1 (20%) | 4 (80%) |
| 280 | 1 | 1 (100%) | 1 (100%) |
| 285 | 2 | 1 (50%) | 2 (100%) |
| 450 | 12 | 3 (25%) | 9 (75%) |
| 460 | 8 | 3 (38%) | 5 (62%) |
| 462 | 18 | 2 (11%) | 9 (50%) |
| 480 | 21 | 3 (14%) | 11 (52%) |
| 483 | 2 | 1 (50%) | 1 (50%) |
| 500 | 26 | 6 (23%) | 19 (73%) |
| 660 | 1 | 0 (0%) | 0 (0%) |
| 712 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 406 (0%)
  - médio: 0 de 137 (0%)
  - alto: 0 de 13 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:11 Valley R1 | A5 460m | 3 Ashway Molly 126p 31% > 5 Gizmo Cashout 118p 27% > 1 Affleck Henbit 106p 23% | 3 Ashway Molly 5/4 > 2 Hawkfield Elvis 6/1 > 1 Affleck Henbit 5/1 | ✅ | ✅ |
| 10:26 Valley R2 | D4 260m | 5 Vixons Nala 131p 42% > 1 Report The Story 100p 27% > 2 Evening Blues 86p 22% | 5 Vixons Nala 2/1 > 3 Different Pace 20/1 > 1 Report The Story 10/3 | ✅ | ✅ |
| 10:32 Doncaster R1 | B1 450m | 2 Abigails Marina 118p 28% > 3 Ballymac Ivanna 104p 23% > 4 Daleroad Dasher 97p 21% | 3 Ballymac Ivanna 3/1 > 4 Daleroad Dasher 4/1 > 5 Miller Spirit 3/1 | ❌ | ✅ |
| 10:41 Valley R3 | D4 260m | 2 Tickets Holly 118p 29% > 6 Hawkfield Hoffa 105p 24% > 3 Rogue Lightning 97p 21% | 5 Gavins Cake 5/4F > 1 Winaway Sweetie 14/1 > 3 Rogue Lightning 9/2 | ❌ | ❌ |
| 10:48 Doncaster R2 | A1 483m | 3 Cockneys Sal 132p 28% > 4 Canageo 111p 21% > 5 Killduff Sasha 99p 17% | 6 Gotacrushonyou 5/4F > 1 Fast And Fierce 7/2 > 4 Canageo 2/1 | ❌ | ❌ |
| 10:57 Valley R4 | A4 460m | 2 Heres Tommy 136p 37% > 3 Mossend Bute 91p 20% > 5 Crokers Pat 90p 19% | 4 Gwyn Luka 8/13F > 2 Heres Tommy 3/1 > 6 Ashway Joe 14/1 | ❌ | ❌ |
| 11:01 Yarmouth R1 | A5 462m | 2 My Kneecap 103p 25% > 4 Bright Layla 88p 21% > 3 Billy And Bob 87p 20% | 6 Value Added 11/4 > 4 Bright Layla 2/1 > 3 Billy And Bob 9/2 | ❌ | ❌ |
| 11:04 Doncaster R3 | A2 483m | 6 Transfer Girl 132p 39% > 5 Cockneys Tyson 106p 27% > 3 Cockney Donaghey 75p 17% | 6 Transfer Girl 4/5F > 3 Cockney Donaghey 9/4 > 1 Aghaburren Milly 7/2 | ✅ | ✅ |
| 11:09 Sunderland R1 | A9 450m | 2 Balmoral Hollie 108p 29% > 1 Zesty Blueberry 88p 22% > 3 Notorious Nell 78p 19% | 3 Notorious Nell 7/4J > 2 Balmoral Hollie 3/1 > 5 Kelseys Velma 4/1 | ❌ | ✅ |
| 11:13 Valley R5 | D3 260m | 4 Comer Sue 115p 28% > 3 Evies Choice 108p 25% > 2 Shunters Peace 83p 17% | 3 Evies Choice 9/4 > 4 Comer Sue 2/1F > 2 Shunters Peace 3/1 | ❌ | ✅ |
| 11:18 Yarmouth R2 | A7 462m | 1 Galinism 100p 21% > 5 Sansonnet 94p 20% > 6 Nova Boots 91p 19% | 6 Nova Boots 15/2 > 1 Galinism 4/1 > 2 Loftusroad Hoops 14/1 | ❌ | ✅ |
| 11:21 Doncaster R4 | B4 450m | 1 Redbrick Rose 136p 36% > 4 Away With Ya 113p 26% > 3 Listen Rosie 84p 17% | 3 Listen Rosie 2/1 > 1 Redbrick Rose 9/4 > 5 Easy Amber 5/1 | ❌ | ✅ |
| 11:27 Sunderland R2 | A3 450m | 3 Burkos Wicked 118p 29% > 5 Kanturk Got It 115p 28% > 4 Watermill Mya 72p 15% | 3 Burkos Wicked 11/8F > 2 Pookies Luxor 3/1 > 1 Tassie Trump 6/1 | ✅ | ✅ |
| 11:29 Valley R6 | OR 260m | 4 Gizmo Mysterious 91p 25% > 3 First Sight 84p 22% > 5 Swift Kimberely 79p 21% | 4 Gizmo Mysterious 11/10F > 5 Swift Kimberely 7/4 > 3 First Sight 11/2 | ✅ | ✅ |
| 11:34 Yarmouth R3 | A7 462m | 1 Derrygrath Freya 96p 21% > 6 Lady Wright 86p 18% > 3 Rosie Be Quick 85p 18% | 4 Lady Szarbo 10/11F > 6 Lady Wright 11/2 > 2 Murrow Khatani 7/2 | ❌ | ❌ |
| 11:38 Doncaster R5 | B2 450m | 1 Redbrick Iceman 112p 26% > 6 Grouchos Queen 108p 24% > 4 Ruffian Kimber 103p 23% | 6 Grouchos Queen 13/8J > 3 Ferryforth Axel 8/1 > 1 Redbrick Iceman 13/8J | ❌ | ✅ |
| 11:43 Sunderland R3 | D1 261m | 2 Swift Oriel 118p 28% > 1 Diamond Noelle 100p 21% > 6 Play On Words 96p 20% | 6 Play On Words 3/1 > 4 Tullymurry Shine 9/2 > 1 Diamond Noelle 5/2 | ❌ | ✅ |
| 11:45 Valley R7 | A5 460m | 4 Trump World 116p 28% > 2 Odds And Nods 113p 27% > 3 A Touch Of Class 85p 18% | 2 Odds And Nods 3/1 > 4 Trump World 13/8F > 3 A Touch Of Class 9/2 | ❌ | ✅ |
| 11:52 Yarmouth R4 | A5 462m | 1 Cockneys Mufasa 111p 27% > 5 Cryptography 100p 23% > 2 Ballyregan Donna 90p 20% | 5 Cryptography 5/4F > 4 Good Pearl 7/2 > 2 Ballyregan Donna 11/4 | ❌ | ✅ |
| 11:54 Doncaster R6 | B2 450m | 3 Run In Water 102p 23% > 6 Ketchup On Me 95p 21% > 4 Delightful Molly 94p 20% | 6 Ketchup On Me 5/1 > 2 Have You Heard 11/4 > 4 Delightful Molly 4/1 | ❌ | ✅ |
| 12:01 Sunderland R4 | D3 261m | 2 Drimeen Blue 133p 34% > 1 Manor Wife 110p 24% > 3 Aremanwhy 87p 17% | 2 Drimeen Blue 7/2 > 5 Swift Valve 11/2 > 4 Kilara Sabrina 3/1 | ✅ | ✅ |
| 12:04 Valley R8 | OR 260m | 3 Seven Brent 128p 56% > 5 Thirty Seconds 84p 30% > 4 Crokers Lola 28p 14% | 6 Knockmant Zee 10/3 > 2 Hawkfield Magic 12/1 > 3 Seven Brent 6/4F | ❌ | ❌ |
| 12:09 Yarmouth R5 | A2 462m | 4 Roro Coco 142p 38% > 3 Somersham Lexie 87p 17% > 2 Farneys Mabel 77p 15% | 4 Roro Coco 11/10F > 3 Somersham Lexie 13/2 > 6 Head And Tales 2/1 | ✅ | ✅ |
| 12:12 Doncaster R7 | D3 275m | 4 Duggies Donny 123p 36% > 3 Black River 111p 30% > 6 Mcdara Bob 76p 18% | 3 Black River 4/7F > 4 Duggies Donny 3/1 > 6 Mcdara Bob 11/4 | ❌ | ✅ |
| 12:18 Sunderland R5 | A8 450m | 2 Untold Floki 102p 23% > 5 Debbies Hope 100p 22% > 6 Cyclers Deran 78p 16% | 4 Vegas Mo Chara 11/4 > 2 Untold Floki 5/2J > 1 Devon Dash 5/2J | ❌ | ❌ |
| 12:21 Valley R9 | OR 460m | 5 Roanna Justin 111p 45% > 3 Determined Orla 64p 23% > 2 Clongeel Bono 52p 19% | 2 Clongeel Bono 5/2 > 5 Roanna Justin 11/8F > 6 Gwyn Fearless 2/1 | ❌ | ✅ |
| 12:26 Yarmouth R6 | A3 462m | 2 After Work 120p 25% > 1 Ballinabola Iris 106p 21% > 3 Murrow Nakatomi 96p 18% | 3 Murrow Nakatomi 7/2 > 4 Made Of Stone 7/4F > 1 Ballinabola Iris 9/4 | ❌ | ✅ |
| 12:29 Doncaster R8 | D2 275m | 4 Private Soul 117p 27% > 3 Nothing In Ya 111p 25% > 2 Are You Sure 96p 20% | 2 Are You Sure 14/1 > 4 Private Soul 10/11F > 1 Vixons Cocktail 11/4 | ❌ | ✅ |
| 12:34 Sunderland R6 | A5 450m | 6 False Witness 112p 24% > 2 Kildonogue Derek 100p 20% > 1 Finnery Julie 98p 20% | 2 Kildonogue Derek 2/1F > 3 Boozed Trouble 9/4 > 1 Finnery Julie 6/1 | ❌ | ✅ |
| 12:38 Valley R10 | OR 460m | 3 Sawpit Signature 135p 53% > 1 Droopys Nijinsky 96p 30% > 4 Gortatlea Mac 57p 17% | 3 Sawpit Signature 1/4F > 4 Gortatlea Mac 12/1 > 1 Droopys Nijinsky 3/1 | ✅ | ✅ |
| 12:42 Yarmouth R7 | A9 462m | 5 Harlequin Xena 125p 28% > 2 Swift Airy 112p 24% > 1 Oh So Lucy 100p 20% | 3 Nanna Jean 11/2 > 5 Harlequin Xena 5/6F > 1 Oh So Lucy 7/4 | ❌ | ❌ |
| 12:46 Doncaster R9 | D1 275m | 5 Shackelton Ace 116p 27% > 3 Hollyhill Tiny 115p 27% > 6 Easy Stump 98p 21% | 5 Shackelton Ace 10/11F > 3 Hollyhill Tiny 15/8 > 6 Easy Stump 7/1 | ✅ | ✅ |
| 12:51 Sunderland R7 | A2 450m | 5 Shelikethemother 113p 27% > 3 Kerabellec Delph 95p 21% > 6 Balrobuck Ash 95p 20% | 2 Jessabelle Lizzy 2/1 > 6 Balrobuck Ash 10/1 > 1 Emers Noddy 15/8F | ❌ | ❌ |
| 12:54 Valley R11 | OR 260m | 4 Ballyhealy Zip 119p 53% > 5 Wet Morning 72p 27% > 1 Lucky Luciano 49p 20% | 1 Lucky Luciano 6/1 > 2 Monument Valley 8/1 > 6 Hawkfield Taken 10/1 | ❌ | ✅ |
| 12:59 Yarmouth R8 | A8 462m | 5 Harlequin Essex 109p 28% > 4 Cheery Girl 105p 26% > 1 Trip No Bother 86p 20% | 1 Trip No Bother 8/1 > 3 Harlequin Rose 10/3 > 4 Cheery Girl 9/2 | ❌ | ✅ |
| 13:03 Doncaster R10 | D3 275m | 2 Donishall Emily 118p 27% > 4 Send For You 109p 24% > 5 Galloway Gracie 106p 23% | 6 Easy Who 7/2 > 2 Donishall Emily 10/11F > 5 Galloway Gracie 3/1 | ❌ | ❌ |
| 13:08 Sunderland R8 | A6 450m | 3 Vegas Good Night 136p 35% > 2 Ferndale Bucko 113p 25% > 1 Wishful Nancy 95p 19% | 3 Vegas Good Night 7/4F > 1 Wishful Nancy 11/4 > 5 Hollyhill Beauty 7/2 | ✅ | ✅ |
| 13:12 Valley R12 | OR 260m | 5 Ashway Blastoff 98p 34% > 3 Allowdale Bingo 81p 27% > 2 Crokers Sun 78p 25% | 3 Allowdale Bingo 5/6F > 5 Ashway Blastoff Evs > 6 Darbyshill Bono 14/1 | ❌ | ✅ |
| 13:17 Yarmouth R9 | A8 462m | 4 Murrow Tambora 114p 30% > 3 Oh Vienna 96p 23% > 6 Lemon Missy 86p 20% | 3 Oh Vienna 10/3 > 6 Lemon Missy 4/5F > 2 Alberts Pat 11/2 | ❌ | ✅ |
| 13:19 Doncaster R11 | D2 275m | 3 Hawthorn Speed 108p 25% > 1 Manx Saskia 104p 24% > 4 Cockneys Shiloh 101p 22% | 4 Cockneys Shiloh 5/4F > 1 Manx Saskia 3/1 > 3 Hawthorn Speed 5/2 | ❌ | ✅ |
| 13:26 Sunderland R9 | A4 450m | 6 Fredas Kahlo 124p 27% > 2 Tip Top Flash 106p 21% > 3 Up From Eskragh 93p 18% | 1 Nellys Magoo 4/1 > 3 Up From Eskragh 9/1 > 6 Fredas Kahlo 6/5F | ❌ | ❌ |
| 13:33 Yarmouth R10 | A4 462m | 5 Highview Laura 92p 22% > 6 Shado Mars 90p 21% > 2 Somersham Faith 88p 21% | 3 Sailorshomexocet 13/8F > 6 Shado Mars 4/1 > 5 Highview Laura 11/2 | ❌ | ❌ |
| 13:51 Yarmouth R11 | A6 462m | 5 Dromana Junior 134p 32% > 4 Ardera Dame 83p 15% > 2 Ramblin Wild 82p 15% | 5 Dromana Junior 7/1 > 3 Cansherun 5/1 > 4 Ardera Dame 7/2 | ✅ | ✅ |
| 13:59 Sunderland R11 | A4 450m | 2 Glideaway Ellie 105p 22% > 6 Kilara Viva 94p 19% > 3 My Solitude 85p 17% | 2 Glideaway Ellie 8/1 > 3 My Solitude 2/1J > 6 Kilara Viva 11/4 | ✅ | ✅ |
| 14:07 Yarmouth R12 | A3 462m | 1 Somersham Wolf 134p 31% > 4 Morning Delight 82p 15% > 3 Murrow Catatumbo 82p 15% | 4 Morning Delight 9/4 > 3 Murrow Catatumbo 15/2 > 6 Digby Girl 7/1 | ❌ | ✅ |
| 14:14 Sunderland R12 | D2 261m | 1 Essex Jewel 123p 30% > 4 Marinas Ivory 96p 20% > 2 Lukes Stellar 95p 20% | 1 Essex Jewel 3/1 > 6 Swift Verified 9/4 > 4 Marinas Ivory 7/4F | ✅ | ✅ |
| 14:23 Hove R1 | A4 500m | 1 Amazing Force 126p 28% > 6 Droopys Bafta 97p 19% > 2 Clairkeith Penny 80p 15% | 6 Droopys Bafta 6/1 > 4 Kilkenny Kyteler 11/2 > 5 Dinner Billycat 7/2 | ❌ | ✅ |
| 14:26 Lifford R1 | A7 480m | 6 Puckane Novel 135p 32% > 4 Rains Bridie 120p 26% > 5 Past Tense 79p 14% | 5 Past Tense 4/1 > 4 Rains Bridie 6/4F > 1 Cloonaghmore 11/2 | ❌ | ✅ |
| 14:29 Sheffield R1 | IV 500m | 3 Glenvale Sean 98p 36% > 4 Robbiethepostie 77p 27% > 2 Letter Magic 40p 16% | 3 Glenvale Sean 7/2 > 6 Toddys Panther 9/2 > 1 Ballymac Mitch 1/2F | ✅ | ✅ |
| 14:36 Towcester R1 | OR 460m | 2 Sub Station 122p 40% > 1 Podcasting 89p 25% > 4 Passau 87p 24% | 5 Rahyvira Cross 8/1 > 1 Podcasting 8/11F > 4 Passau 4/1 | ❌ | ❌ |
| 14:41 Hove R2 | A2 500m | 5 Bu Han Tag 131p 38% > 1 Straight Shot 103p 26% > 3 Brideside Belle 102p 25% | 2 Here We Are 9/4J > 1 Straight Shot 9/4J > 3 Brideside Belle 5/2 | ❌ | ❌ |
| 14:44 Lifford R2 | A7 480m | 6 Fridays Verve 100p 22% > 1 Prancing Gemini 94p 20% > 4 Hawkfield Google 80p 16% | 1 Prancing Gemini 9/2 > 5 Ballycowen Izzy 7/2 > 6 Fridays Verve 15/8F | ❌ | ✅ |
| 14:48 Sheffield R2 | IV 500m | 2 Thats Mikeys 136p 82% > 4 Carrabbas 30p 18% > 1 Clan Na Gael 0p 0% | 3 Romeo Arran 6/4F > 5 Zenith Sunrise 13/2 > 6 Letter Dubh 28/1 | ❌ | ❌ |
| 14:54 Towcester R2 | OR 500m | 4 Four Assassins 128p 65% > 1 Badmintonpanther 54p 23% > 2 Homestead Ceile 13p 13% | 1 Badmintonpanther 11/8F > 4 Four Assassins 2/1 > 3 Wentworth Derek 13/8 | ❌ | ✅ |
| 15:01 Hove R3 | A10 500m | 4 Chisem Dodger 114p 32% > 6 Airlie Coogee 102p 27% > 5 Sly Ash 70p 17% | 5 Sly Ash 5/1 > 1 We Are Leeds 9/4 > 6 Airlie Coogee 5/2 | ❌ | ✅ |
| 15:07 Sheffield R3 | IV 500m | 4 Thurlesbeg Lexy 136p 87% > 6 Aero Noduff 5p 13% > 1 Ballymac Kind 0p 0% | 4 Thurlesbeg Lexy 4/6F > 1 Ballymac Kind 6/4 > 6 Aero Noduff 5/1 | ✅ | ✅ |
| 15:13 Towcester R3 | A5 500m | 2 Jungles Ace 114p 29% > 3 Ottawa Girl 94p 21% > 1 Boherash Jani 79p 17% | 3 Ottawa Girl 9/4 > 2 Jungles Ace EvsF > 5 Kranky Paddy 10/3 | ❌ | ✅ |
| 15:19 Hove R4 | D4 285m | 2 Okie Cokie 132p 34% > 6 Suppress Success 92p 20% > 1 Punkrock Hotshot 90p 19% | 2 Okie Cokie 7/4F > 1 Punkrock Hotshot 11/4 > 6 Suppress Success 9/1 | ✅ | ✅ |
| 15:22 Lifford R3 | A5 480m | 2 Ravenswood Kelly 130p 30% > 3 Monroe Max 109p 22% > 5 Leannes Time 89p 16% | 2 Ravenswood Kelly 5/2 > 4 Is Mise Connie 5/1 > 3 Monroe Max (Res) 5/2 | ✅ | ✅ |
| 15:26 Sheffield R4 | IV 280m | 3 Trewmunt Slippy 121p 54% > 1 Kanturk Ace 75p 28% > 4 Rozys Wild 44p 18% | 3 Trewmunt Slippy EvsJ > 1 Kanturk Ace EvsJ > 4 Rozys Wild 17/2 | ✅ | ✅ |
| 15:32 Towcester R4 | OR 500m | 1 Rushmoor Hazel 147p 48% > 3 Alright Precious 100p 25% > 4 Chaise Lorraine 74p 17% | 3 Alright Precious 11/8 > 4 Chaise Lorraine 6/1 > 1 Rushmoor Hazel 11/10F | ❌ | ✅ |
| 15:38 Hove R5 | A3 500m | 3 Gingers Paddy 120p 29% > 5 Seomra Hachi 108p 25% > 2 Silverhill Woody 91p 19% | 1 Droopys String 3/1 > 4 Animal Kingdom 7/2 > 6 Jacktavern Boom 9/4F | ❌ | ❌ |
| 15:41 Lifford R4 | A4 480m | 2 Kandoo Kid 102p 21% > 1 Porthall Hannah 101p 20% > 3 Run On Bean 97p 19% | 6 Mineola Man From 5/2 > 1 Porthall Hannah 3/1 > 4 Gentle Regina 13/2 | ❌ | ❌ |
| 15:44 Sheffield R5 | IV 500m | 2 Musical Prince 106p 66% > 1 Novak Dogovic 60p 34% > 3 Betgoodwin Bob 0p 0% | 3 Betgoodwin Bob 8/13F > 6 Droopys Bluberry 10/3 > 1 Novak Dogovic 7/1 | ❌ | ✅ |
| 15:51 Towcester R5 | D4 270m | 3 Vinegarhill Bell 115p 34% > 6 Antigua Burn 98p 27% > 4 Pavilion Luveen 79p 21% | 2 Dunbolg Luna 3/1 > 4 Pavilion Luveen 7/1 > 1 Rallying Jack 4/1 | ❌ | ❌ |
| 15:57 Hove R6 | A5 500m | 2 Mertonaby Toby 108p 26% > 5 We Try Again 102p 24% > 1 Yougo Jessie 91p 21% | 2 Mertonaby Toby 11/4 > 5 We Try Again 11/2 > 3 Work Her Head 5/6F | ✅ | ✅ |
| 15:59 Lifford R5 | A3 480m | 2 Do It Sal 116p 24% > 6 Pharis Peak 108p 22% > 5 Harrys Pip 98p 19% | 6 Pharis Peak 2/1 > 5 Harrys Pip 5/1 > 4 Heavenly Lass 5/1 | ❌ | ✅ |
| 16:03 Sheffield R6 | OR3 500m | 4 Fortanach Jen 142p 33% > 3 Shirehill Mona 102p 19% > 5 Attack Attack 94p 17% | 3 Shirehill Mona 17/2 > 4 Fortanach Jen 1/4F > 6 Fortanach Jim 10/1 | ❌ | ✅ |
| 16:09 Towcester R6 | OR 500m | 2 Jacktavern Zeus 114p 29% > 3 Romantic Bingo 98p 23% > 4 Romeo Tomcat 84p 19% | 4 Romeo Tomcat EvsF > 2 Jacktavern Zeus 5/2 > 3 Romantic Bingo 4/1 | ❌ | ✅ |
| 16:16 Hove R7 | A6 500m | 3 Southafrikka 115p 24% > 2 Irrelevent 109p 22% > 4 Bling Bling Mhi 108p 22% | 2 Irrelevent 11/4J > 5 Courty Ash 5/1 > 4 Bling Bling Mhi 3/1 | ❌ | ✅ |
| 16:18 Lifford R6 | A4 480m | 5 Autumn Darcy 129p 31% > 2 Hollywell Toffee 109p 24% > 1 Aghaburren Emily 102p 21% | 3 Porthall Boatman 3/1 > 2 Hollywell Toffee 13/8F > 1 Aghaburren Emily 5/2 | ❌ | ❌ |
| 16:22 Sheffield R7 | OR1 500m | 1 Romeo Empire 139p 31% > 2 King Nilsson 105p 19% > 6 Romeo Dutch 91p 15% | 2 King Nilsson 11/4 > 4 King Aaron 10/3 > 5 Made To Measure 18/1 | ❌ | ✅ |
| 16:28 Towcester R7 | B4 460m | 3 The Pickpocket 147p 39% > 6 Hitthelids Paulo 110p 23% > 1 Hitthelids Mateo 98p 19% | 3 The Pickpocket 5/4F > 2 Club Micky 5/1 > 1 Hitthelids Mateo 3/1 | ✅ | ✅ |
| 16:34 Hove R8 | D3 285m | 4 Hypershock 123p 35% > 3 Pocket Darcey 113p 31% > 6 Flyers Geezer 82p 20% | 3 Pocket Darcey 9/4 > 4 Hypershock 6/5F > 6 Flyers Geezer 8/1 | ❌ | ✅ |
| 16:37 Lifford R7 | A3 480m | 1 Coonagh Halfway 115p 23% > 4 Baddabong 113p 22% > 6 Gamble Frank 97p 18% | 4 Baddabong 3/1 > 1 Coonagh Halfway 9/4F > 6 Gamble Frank 5/2 | ❌ | ✅ |
| 16:41 Sheffield R8 | IV 500m | 6 Fabulous Rosario 80p 37% > 3 Sandwood Mia 74p 33% > 2 Aero Boris 66p 30% | 4 Romeo Hanyu 11/8 > 6 Fabulous Rosario 7/1 > 3 Sandwood Mia EvsF | ❌ | ❌ |
| 16:47 Towcester R8 | OR 500m | 2 Tre Cool 108p 26% > 1 Jazzy Design 96p 22% > 3 Zappa 80p 18% | 1 Jazzy Design 11/4 > 2 Tre Cool 2/1 > 4 Shado Pluto 9/2 | ❌ | ✅ |
| 16:53 Hove R9 | A3 500m | 4 Millionairess 121p 30% > 6 Droopys Harem 102p 23% > 5 Burrows Sonic 85p 18% | 3 Close To You 11/4C > 4 Millionairess 11/4C > 6 Droopys Harem 11/4C | ❌ | ❌ |
| 16:56 Lifford R8 | A4 480m | 2 De Bonds Bend 116p 25% > 6 Swift Calm 95p 19% > 3 Kuma Yalla 89p 17% | 2 De Bonds Bend 9/4J > 1 Cullmac Treasa 9/4J > 3 Kuma Yalla 3/1 | ✅ | ✅ |
| 16:59 Sheffield R9 | IV 660m | 2 Betgoodwin Tutts 134p 59% > 1 Droopys Punch 82p 29% > 6 Droopys Cardi 24p 12% | 4 Malcolm Bosh 9/2 > 2 Betgoodwin Tutts EvsF > 1 Droopys Punch 6/4 | ❌ | ❌ |
| 17:06 Towcester R9 | A7 500m | 1 Trumpers Derek 130p 42% > 5 Fierceness 93p 25% > 6 Fifis Lad 82p 21% | 1 Trumpers Derek 4/6F > 3 Gurtnacrehy Noah 3/1 > 5 Fierceness 11/4 | ✅ | ✅ |
| 17:12 Hove R10 | A8 500m | 6 Chisem Izzie 101p 26% > 3 Boogie Bullet 95p 24% > 4 Leslies King 76p 18% | 4 Leslies King 11/4F > 1 Chisem Naynay 3/1 > 5 Ashwood Shelby 3/1 | ❌ | ✅ |
| 17:14 Lifford R9 | A5 480m | 4 Highview Lucas 123p 39% > 6 Lotus Sparkler 90p 25% > 1 Dodos Mate 71p 19% | 1 Dodos Mate 7/4 > 6 Lotus Sparkler 7/4 > 4 Highview Lucas 6/5F | ❌ | ✅ |
| 17:18 Sheffield R10 | OR3 500m | 3 Grouchos Gregor 49p 37% > 2 Southwind Storm 22p 25% > 4 Droopys Gabby 0p 19% | 3 Grouchos Gregor 4/9F > 2 Southwind Storm 5/2 > 1 Slick Sabre 14/1 | ✅ | ✅ |
| 17:24 Towcester R10 | D3 270m | 4 Drews Fantasy 124p 37% > 2 Ballybeg Bocko 103p 27% > 3 Jimmy The Master 80p 20% | 3 Jimmy The Master 11/8F > 4 Drews Fantasy 11/4 > 1 Maglass Rambler 10/3 | ❌ | ✅ |
| 17:29 Lifford R10 | A6 480m | 2 Sniper Ava 115p 25% > 6 Swift Knox 91p 18% > 3 Sally Mai 91p 18% | 1 Drumnafern Eriu 7/2 > 3 Sally Mai 7/4F > 2 Sniper Ava 4/1 | ❌ | ❌ |
| 17:31 Hove R11 | A4 500m | 3 Alanas Eske 130p 29% > 4 Hypnodisc 102p 19% > 2 Ballydarley Jack 97p 18% | 3 Alanas Eske 17/2 > 4 Hypnodisc 7/4 > 2 Ballydarley Jack 13/8F | ✅ | ✅ |
| 17:37 Sheffield R11 | OR3 500m | 6 Romeo Cobra 56p 48% > 4 The Other Chief 22p 30% > 2 Radical Poet 0p 22% | 4 The Other Chief 7/4 > 1 Fortanach John 11/10F > 6 Romeo Cobra 13/2 | ❌ | ✅ |
| 17:43 Towcester R11 | S2 712m | 6 Givemethemoney 154p 61% > 1 Betweenthesticks 94p 26% > 3 Remember Betty 47p 13% | 6 Givemethemoney 6/5F > 1 Betweenthesticks 9/4 > 3 Remember Betty 13/8 | ✅ | ✅ |
| 17:46 Lifford R11 | A7 480m | 5 Tippenyaki 124p 28% > 6 Lotus Frank 110p 23% > 3 Tinks Lad 91p 18% | 1 Mrs Jean 9/2 > 5 Tippenyaki 15/8F > 6 Lotus Frank 100/30 | ❌ | ❌ |
| 17:49 Hove R12 | A6 500m | 3 Speedy Sadie 100p 22% > 6 Mustang Maverick 93p 20% > 1 Chisem John 88p 18% | 2 Inzane Sasha 17/2 > 6 Mustang Maverick 15/8 > 1 Chisem John 4/1 | ❌ | ❌ |
| 17:56 Sheffield R12 | IV 500m | 5 Fabulous Regard 86p 57% > 6 Aero Storm 30p 26% > 2 Witton Gucci 0p 17% | 4 Romeo Liberty 15/8 > 2 Witton Gucci 7/2 > 1 Romeo Sicario 4/5F | ❌ | ❌ |
| 18:02 Towcester R12 | B2 460m | 4 Baran Tombstone 120p 34% > 2 Limerick Quaid 116p 32% > 1 Hansford Hero 72p 17% | 3 The Rising Sun 7/2 > 2 Limerick Quaid 13/8J > 4 Baran Tombstone 6/1 | ❌ | ❌ |
| 18:08 Kinsley R1 | D5 268m | 1 Chamberlain Jet 114p 25% > 3 Hazelgrove Petra 100p 20% > 5 Diamond Cool 83p 16% | 5 Diamond Cool 13/8F > 1 Chamberlain Jet 4/1 > 2 Tommys Desire 11/4 | ❌ | ✅ |
| 18:11 Clonmel R1 | A6 480m | 6 Princess Kady 121p 26% > 1 Popular Miley 100p 19% > 5 Gerpatsgolightly 81p 15% | 5 Gerpatsgolightly 7/2 > 3 Please Glas 7/2 > 6 Princess Kady 9/4J | ❌ | ✅ |
| 18:26 Kinsley R2 | A8 462m | 2 Shady Della 118p 28% > 1 Mohican Yoshi 109p 24% > 5 Clay Twister 72p 14% | 3 Swift Charlotte 10/3 > 2 Shady Della 5/2 > 6 Swift Vienna 6/1 | ❌ | ❌ |
| 18:29 Clonmel R2 | A3 480m | 5 Dakota Ace 124p 27% > 3 Soft Mint 100p 19% > 4 Cuteen Light 98p 18% | 6 Pats Favourite 8/1 > 2 Minor Paolo 11/4 > 5 Dakota Ace 5/2J | ❌ | ❌ |
| 18:42 Kinsley R3 | A7 462m | 5 Swift Paulina 120p 28% > 6 Bells Meadow 94p 19% > 1 Blueview Sugger 87p 17% | 4 Mid Tipp Scar 5/2 > 5 Swift Paulina 13/8F > 6 Bells Meadow 11/2 | ❌ | ❌ |
| 18:46 Clonmel R3 | A4 480m | 2 Gerpats Jackpot 129p 27% > 4 Chamberlain Lily 124p 25% > 5 Raceway Marly 96p 17% | 6 Sparks Pepsi 5/1 > 5 Raceway Marly 15/2 > 1 Stephens Ghost 100/30 | ❌ | ❌ |
| 19:04 Clonmel R4 | A1 480m | 2 Kerryroad Pa 106p 20% > 1 Marlfield Tommy 97p 18% > 3 Freeway April 97p 18% | 2 Kerryroad Pa 9/4 > 3 Freeway April 3/1 > 1 Marlfield Tommy 2/1F | ✅ | ✅ |
| 19:16 Kinsley R5 | D3 268m | 1 Hollywell Gypsy 134p 33% > 6 Monbeg Shark 117p 26% > 5 De Girl Annie 96p 19% | 5 De Girl Annie 5/1 > 1 Hollywell Gypsy 13/8F > 2 Pro Cooper 7/2 | ❌ | ✅ |
| 19:24 Clonmel R5 | A2 480m | 4 Rathdown Lucy 115p 23% > 6 Cloheena Tommy 92p 17% > 2 Cuteen View 92p 17% | 5 Minor Queen 28.87 > 1 Over The Glen 4½ 29.18 > 2 Cuteen View 3½ 29.43 | ❌ | ❌ |
| 19:33 Kinsley R6 | A8 462m | 4 Alno Rose 127p 42% > 6 Backscratcher 80p 22% > 3 Sporting Chicpea 68p 18% | 1 Hazelgrove Sara 7/2 > 4 Alno Rose 11/8F > 3 Sporting Chicpea 11/4 | ❌ | ❌ |
| 19:42 Clonmel R6 | A4 480m | 4 Sparks Lucky 126p 31% > 5 Aces Young 110p 25% > 6 Lady Lough 102p 22% | 1 Slaneyside Bosco 4/1 > 2 Emers Chrissy 3/1C > 4 Sparks Lucky 11/2 | ❌ | ❌ |
| 19:49 Kinsley R7 | D4 268m | 6 Crystal Buck 132p 42% > 5 Laylas Friend 93p 24% > 2 Caddells Pride 80p 20% | 1 Chosen Lady 11/2 > 5 Laylas Friend 5/1 > 3 Catunda Mila 3/1 | ❌ | ❌ |
| 19:58 Clonmel R7 | A1 480m | 2 Miss Jelly Beans 118p 24% > 6 Vivaro Ceyian 106p 20% > 4 Minor Pest 94p 17% | 4 Minor Pest 4/1 > 1 Foxrock Donna 11/4 > 5 Clondoty Joe 7/2 | ❌ | ✅ |
| 20:07 Kinsley R8 | A7 462m | 2 Grouchos Gift 119p 39% > 1 Millroad Fifi 94p 27% > 5 Deecee Alpha 74p 20% | 6 Crystal Aurora 10/1 > 1 Millroad Fifi 2/1F > 4 Killieford Rapid 14/1 | ❌ | ❌ |
| 20:16 Clonmel R8 | A2 480m | 6 Foxrock Sandy 129p 26% > 1 Kerryroad Jessie 114p 21% > 5 Highview Magical 114p 21% | 1 Kerryroad Jessie 5/2 > 5 Highview Magical 3/1 > 2 Marlfield Stach 9/2 | ❌ | ✅ |
| 20:24 Kinsley R9 | D3 268m | 6 Swift Paddle 124p 31% > 4 Deacon Hope 98p 21% > 5 Accumulate 97p 21% | 1 Markstreet Barry 11/4 > 2 Highview Arrow 10/3 > 4 Deacon Hope 3/1 | ❌ | ❌ |
| 20:34 Clonmel R9 | A2 480m | 2 Kerryroad Fancy 139p 31% > 6 Minor Bale 110p 21% > 5 Maughera Biddy 91p 16% | 4 Ivy Ace 100/30 > 6 Minor Bale 7/2 > 3 Chamberlain Fred 6/1 | ❌ | ❌ |
| 20:41 Kinsley R10 | A6 462m | 3 Zebedee Vienna 113p 29% > 4 Hazelgrove Raven 97p 23% > 5 Fridays Finn 70p 16% | 2 Carra Em 5/1 > 4 Hazelgrove Raven 13/8F > 5 Fridays Finn 11/2 | ❌ | ❌ |
| 20:52 Clonmel R10 | A3 480m | 6 Marlfield Kiki 118p 24% > 2 Maughera Honey 110p 22% > 3 Chamberlain Sean 102p 20% | 4 Samrose Crash 100/30 > 1 Mylane Peppy 8/1 > 6 Marlfield Kiki 6/4F | ❌ | ❌ |
| 20:59 Kinsley R11 | D5 268m | 4 White Sun 131p 29% > 6 Gazes Boby 118p 24% > 2 Dromana Milo 90p 16% | 4 White Sun 10/11F > 6 Gazes Boby 4/1 > 3 Listen Nelly 10/3 | ✅ | ✅ |
| 21:16 Kinsley R12 | A7 462m | 4 Hazelgrove Vixen 119p 27% > 5 Hazelgrove Siren 119p 26% > 6 Darbys Bud 85p 16% | 5 Hazelgrove Siren 15/8F > 2 Eagles Magic 15/2 > 6 Darbys Bud 9/2 | ❌ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Doncaster: previsto 2 Abigails Marina (118p, perfil Limpo) · venceu 3 Ballymac Ivanna · "middle, early pace, second throughout to led near line"
- 10:41 Valley: previsto 2 Tickets Holly (118p, perfil Limpo) · venceu 5 Gavins Cake · ""
- 10:48 Doncaster: previsto 3 Cockneys Sal (132p, perfil Limpo) · venceu 6 Gotacrushonyou · "wide, middle, early pace, always led, held on"
- 11:01 Yarmouth: previsto 2 My Kneecap (103p, perfil Limpo) · venceu 6 Value Added · "swerved start, wide, led run-up"
- 11:34 Yarmouth: previsto 1 Derrygrath Freya (96p, perfil Irregular) · venceu 4 Lady Szarbo · "middle, always led"
- 11:43 Sunderland: previsto 2 Swift Oriel (118p, perfil Irregular) · venceu 6 Play On Words · ""
- 11:52 Yarmouth: previsto 1 Cockneys Mufasa (111p, perfil Trombador) · venceu 5 Cryptography · "middle to wide, led run-in"
- 11:54 Doncaster: previsto 3 Run In Water (102p, perfil Limpo) · venceu 6 Ketchup On Me · "wide, early pace, led quarter to third and near line"
- 12:26 Yarmouth: previsto 2 After Work (120p, perfil Irregular) · venceu 3 Murrow Nakatomi · "quick away, middle, led third"
- 12:34 Sunderland: previsto 6 False Witness (112p, perfil Limpo) · venceu 2 Kildonogue Derek · "early pace, rails to middle, crowded third, led run-in"
- 12:51 Sunderland: previsto 5 Shelikethemother (113p, perfil Trombador) · venceu 2 Jessabelle Lizzy · "rails to middle, crowded first, led second, stayed"
- 12:54 Valley: previsto 4 Ballyhealy Zip (119p, perfil Irregular) · venceu 1 Lucky Luciano · ""
- 12:59 Yarmouth: previsto 5 Harlequin Essex (109p, perfil Limpo) · venceu 1 Trip No Bother · "rails to middle, led first"
- 13:17 Yarmouth: previsto 4 Murrow Tambora (114p, perfil Trombador) · venceu 3 Oh Vienna · "middle, led near line"
- 14:07 Yarmouth: previsto 1 Somersham Wolf (134p, perfil Limpo) · venceu 4 Morning Delight · "middle, led second"
- 14:23 Hove: previsto 1 Amazing Force (126p, perfil Limpo) · venceu 6 Droopys Bafta · "wide, led second"
- 14:26 Lifford: previsto 6 Puckane Novel (135p, perfil Limpo) · venceu 5 Past Tense · "early pace, led first"
- 14:36 Towcester: previsto 2 Sub Station (122p, perfil Irregular) · venceu 5 Rahyvira Cross · "middle, early pace, second from quarter to led half"
- 14:41 Hove: previsto 5 Bu Han Tag (131p, perfil Limpo) · venceu 2 Here We Are · "early pace, middle to rails, led first"
- 14:48 Sheffield: previsto 2 Thats Mikeys (136p, perfil Trombador) · venceu 3 Romeo Arran · "crowded and led quarter"
- 15:01 Hove: previsto 4 Chisem Dodger (114p, perfil Trombador) · venceu 5 Sly Ash · "baulked first, middle, led near line"
- 15:38 Hove: previsto 3 Gingers Paddy (120p, perfil Trombador) · venceu 1 Droopys String · "quick away, rails to middle, always led"
- 15:41 Lifford: previsto 2 Kandoo Kid (102p, perfil Limpo) · venceu 6 Mineola Man From · "led third, drew clear"
- 15:44 Sheffield: previsto 2 Musical Prince (106p, perfil Irregular) · venceu 3 Betgoodwin Bob · "led from third"
- 15:51 Towcester: previsto 3 Vinegarhill Bell (115p, perfil Irregular) · venceu 2 Dunbolg Luna · ""
- 15:59 Lifford: previsto 2 Do It Sal (116p, perfil Limpo) · venceu 6 Pharis Peak · "early pace, always led"
- 16:16 Hove: previsto 3 Southafrikka (115p, perfil Trombador) · venceu 2 Irrelevent · "early pace, rails to middle, led first"
- 16:18 Lifford: previsto 5 Autumn Darcy (129p, perfil Limpo) · venceu 3 Porthall Boatman · "came again, led near line"
- 16:22 Sheffield: previsto 1 Romeo Empire (139p, perfil Irregular) · venceu 2 King Nilsson · "crowded and led second"
- 17:12 Hove: previsto 6 Chisem Izzie (101p, perfil Limpo) · venceu 4 Leslies King · "crowded wide first, middle to wide, led three quarters"
- 17:49 Hove: previsto 3 Speedy Sadie (100p, perfil Trombador) · venceu 2 Inzane Sasha · "rails to middle, led near line"
- 17:56 Sheffield: previsto 5 Fabulous Regard (86p, perfil Irregular) · venceu 4 Romeo Liberty · "very quick away, soon clear"
- 18:46 Clonmel: previsto 2 Gerpats Jackpot (129p, perfil Limpo) · venceu 6 Sparks Pepsi · "early pace, drew clear"
- 19:24 Clonmel: previsto 4 Rathdown Lucy (115p, perfil Limpo) · venceu 5 Minor Queen · "quick away, always led"
- 19:49 Kinsley: previsto 6 Crystal Buck (132p, perfil Limpo) · venceu 1 Chosen Lady · ""
- 19:58 Clonmel: previsto 2 Miss Jelly Beans (118p, perfil Limpo) · venceu 4 Minor Pest · "slow away, strong finish"
- 20:07 Kinsley: previsto 2 Grouchos Gift (119p, perfil Limpo) · venceu 6 Crystal Aurora · "quick away, always led"
- 20:16 Clonmel: previsto 6 Foxrock Sandy (129p, perfil Limpo) · venceu 1 Kerryroad Jessie · "quick away, led first"
- 20:24 Kinsley: previsto 6 Swift Paddle (124p, perfil Limpo) · venceu 1 Markstreet Barry · ""
- 20:34 Clonmel: previsto 2 Kerryroad Fancy (139p, perfil Limpo) · venceu 4 Ivy Ace · "slow away, led near line"
- 20:41 Kinsley: previsto 3 Zebedee Vienna (113p, perfil Limpo) · venceu 2 Carra Em · "led from half"
- 21:16 Kinsley: previsto 4 Hazelgrove Vixen (119p, perfil Limpo) · venceu 5 Hazelgrove Siren · "forced to check third, finished well"
