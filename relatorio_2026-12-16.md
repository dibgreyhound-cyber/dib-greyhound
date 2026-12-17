# Relatório do dia 2026-12-16 — modelo novo-1j
Corridas analisadas: 121 · com resultado: 121 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **39/121 (32%)**
- Vencedor real estava no nosso top 3: **90/121 (74%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.79 de 3**
- Chance média que demos ao vencedor real: 21.7% (ao acaso seria ~17%) · log-loss 1.908 · Brier 0.865 (por corrida)
- Posição prevista do vencedor real: 1º: 39 · 2º: 27 · 3º: 24 · 4º: 11 · 5º: 9 · 6º: 11

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 119
- Favorito do mercado venceu: **59/119 (50%)** · nosso 1º venceu: **39/119 (33%)**
- Concordamos com o favorito em 42 corridas: venceu 27 (64%)
- Discordamos em 77: nosso 1º venceu 12 (16%) · o favorito venceu 32 (42%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-4.0** (-3%) · favorito **+19.7** (+17%) · só nas discordâncias **-23.7**
- Log-loss no vencedor (menor = melhor): modelo 1.912 · mercado 1.490
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 84 | 7.7% | 8 | 10% |
| 10–15% | 151 | 12.4% | 18 | 12% |
| 15–20% | 148 | 17.3% | 23 | 16% |
| 20–30% | 144 | 24.2% | 35 | 24% |
| 30–100% | 94 | 36.6% | 29 | 31% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 54.94 | 46.43 | +8.50 | 49.39 | 42.95 |
| mspt | 18.60 | 17.65 | +0.94 | 17.85 | 17.42 |
| catpt | 11.68 | 11.03 | +0.64 | 11.37 | 10.64 |
| brtpt | 3.93 | 3.56 | +0.37 | 3.68 | 3.43 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 63 | 18 (29%) | 40 (63%) |
| Irregular | 40 | 15 (38%) | 30 (75%) |
| Trombador | 17 | 5 (29%) | 10 (59%) |
| Sem dados | 1 | 1 (100%) | 1 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 127 | 77 | 0 | 62% |
| Pontos + Tempo concordam | 75 | 42 | 0 | 64% |
| Todos | 127 | 77 | 0 | 62% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 91 | 55 | 0 |
| 10 | 36 | 22 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:32 Harlow | Padrão | 2 Gothic Lucretia | 3 Salems Sambuca | 68% | 9 | 2º | 4º | ✅ acertou |
| 10:32 Harlow | Padrão | 2 Gothic Lucretia | 1 Harriestown Kate | 66% | 10 | 2º | 1º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 6 One Lulu | 83% | 9 | 5º | 2º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 5 Abigails Magpie | 74% | 9 | 5º | 4º | ❌ errou |
| 10:57 Kilkenny | Padrão | 4 Kiltegan Shiv | 3 Chiltern Emmie | 71% | 9 | 5º | 1º | ❌ errou |
| 10:57 Kilkenny | Padrão | 5 Abigails Magpie | 6 One Lulu | 63% | 9 | 4º | 2º | ❌ errou |
| 11:03 Monmore | Padrão | 4 Aero Deploy | 3 Southwood Jake | 66% | 9 | 6º | 5º | ❌ errou |
| 11:13 Kilkenny | Padrão | 6 Florican Bucko | 5 Sum It Up | 75% | 9 | 4º | 5º | ✅ acertou |
| 11:13 Kilkenny | Padrão | 4 Kevinsfort Gun | 5 Sum It Up | 65% | 10 | 3º | 5º | ✅ acertou |
| 11:14 Kinsley | Padrão | 2 Hazelgrove Sara | 4 Ballymac Beau | 73% | 9 | 6º | 5º | ❌ errou |
| 11:19 Monmore | Padrão | 2 Longacres Senna | 5 Aero Sonny | 72% | 9 | 1º | 5º | ✅ acertou |
| 11:21 Harlow | Padrão | 5 Catunda Alex | 6 Westfield Aida | 61% | 10 | 1º | 4º | ✅ acertou |
| 11:21 Harlow | Padrão | 3 Fagans Flame | 6 Westfield Aida | 59% | 10 | 3º | 4º | ✅ acertou |
| 11:30 Kinsley | Padrão | 1 Jennywins | 2 Highview Arrow | 81% | 10 | 3º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 5 Romantic River | 2 Highview Arrow | 76% | 10 | 4º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 3 Hazelgrove Dawn | 2 Highview Arrow | 68% | 10 | 2º | 1º | ❌ errou |
| 11:30 Kinsley | Padrão | 4 Swift Often | 2 Highview Arrow | 60% | 10 | 5º | 1º | ❌ errou |
| 11:36 Monmore | Padrão | 1 Dashgrove Posh | 5 Roulette | 62% | 9 | 2º | 5º | ✅ acertou |
| 11:38 Harlow | Padrão | 2 Moaning Simone | 3 Fortunate Rose | 67% | 9 | 1º | 3º | ✅ acertou |
| 11:41 Nottingham | Padrão | 5 Rathcoole Reds | 4 Broomfleet Flyer | 74% | 9 | 2º | 4º | ✅ acertou |
| 11:41 Nottingham | Padrão | 5 Rathcoole Reds | 3 Hollywell Flint | 60% | 9 | 2º | 5º | ✅ acertou |
| 11:46 Kinsley | Padrão | 2 Grovenor Bigsox | 6 De Girl Annie | 81% | 9 | 3º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 4 First Dates | 6 Betrayl | 67% | 9 | 3º | 2º | ❌ errou |
| 11:54 Harlow | Padrão | 6 Olwinn Jackson | 4 Oak Grove Thor | 79% | 10 | 2º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 2 Soldeu | 4 Oak Grove Thor | 74% | 9 | 3º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 5 Likely Lads | 4 Oak Grove Thor | 72% | 9 | 4º | 6º | ✅ acertou |
| 11:54 Harlow | Padrão | 3 Salems Sangria | 4 Oak Grove Thor | 65% | 10 | 1º | 6º | ✅ acertou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 1 Scuba Stevie | 73% | 9 | 2º | 1º | ❌ errou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 4 Highview Roots | 64% | 9 | 2º | 4º | ✅ acertou |
| 12:03 Kinsley | Padrão | 2 Hazelgrove Dusk | 6 Sporting Buchan | 56% | 9 | 2º | 5º | ✅ acertou |
| 12:04 Kilkenny | Padrão | 1 Hillroad Melia | 2 Chiltern Jasmine | 83% | 9 | 1º | 3º | ✅ acertou |
| 12:09 Monmore | Padrão | 1 Aero Bluebell | 6 Noduff Delta | 81% | 9 | 2º | 4º | ✅ acertou |
| 12:12 Harlow | Padrão | 2 Maxgrove Diamond | 1 Rathmeehan Honey | 71% | 9 | 5º | 2º | ❌ errou |
| 12:12 Harlow | Padrão | 2 Maxgrove Diamond | 5 Doggy Parton | 57% | 10 | 5º | 4º | ❌ errou |
| 12:20 Kinsley | Padrão | 4 Swift Charlotte | 5 Bens Nellie | 65% | 10 | 1º | 4º | ✅ acertou |
| 12:20 Kinsley | Padrão | 6 Swift Lambada | 5 Bens Nellie | 58% | 9 | 5º | 4º | ❌ errou |
| 12:21 Kilkenny | Padrão | 6 Ring Bridget | 2 Abigails Alfie | 80% | 9 | 1º | 3º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 3 Kits Choice | 2 Abigails Alfie | 70% | 9 | 2º | 3º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 5 Comer Margo | 1 Larkins Freya | 69% | 9 | 4º | 5º | ✅ acertou |
| 12:21 Kilkenny | Padrão | 5 Comer Margo | 2 Abigails Alfie | 60% | 10 | 4º | 3º | ❌ errou |
| 12:26 Monmore | Padrão | 4 Sheerans Boy | 1 Catunda Apollo | 73% | 9 | 1º | 5º | ✅ acertou |
| 12:29 Harlow | Padrão | 3 Ravestock Nancy | 6 Tis The Time | 74% | 10 | 1º | 5º | ✅ acertou |
| 12:29 Harlow | Padrão | 3 Ravestock Nancy | 4 Mallogs Reba | 74% | 10 | 1º | 3º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 5 Feed Me Cadburys | 2 Hillroad Bandit | 64% | 10 | 1º | 3º | ✅ acertou |
| 12:38 Kilkenny | Padrão | 3 Kiltegan Lucy | 2 Hillroad Bandit | 62% | 9 | 6º | 3º | ❌ errou |
| 12:46 Harlow | Padrão | 2 Adamant Breeze | 6 Sine Nomine | 71% | 9 | 6º | 4º | ❌ errou |
| 12:46 Harlow | Padrão | 1 Fenview Ladygrey | 6 Sine Nomine | 62% | 9 | 2º | 4º | ✅ acertou |
| 12:46 Harlow | Padrão | 3 Minnies Daria | 6 Sine Nomine | 58% | 9 | 5º | 4º | ❌ errou |
| 12:54 Kilkenny | Padrão | 4 Comer Zero | 2 Feed Me Pickles | 81% | 9 | 3º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 5 Swift Zip | 2 Feed Me Pickles | 76% | 9 | 5º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 3 A Lucky Rover | 2 Feed Me Pickles | 73% | 9 | 1º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 4 Comer Zero | 1 Brostaigh Daisy | 66% | 10 | 3º | 4º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 6 Scotrath Wiseone | 2 Feed Me Pickles | 65% | 9 | 2º | 6º | ✅ acertou |
| 12:54 Kilkenny | Padrão | 5 Swift Zip | 1 Brostaigh Daisy | 59% | 9 | 5º | 4º | ❌ errou |
| 12:54 Kilkenny | Padrão | 3 A Lucky Rover | 1 Brostaigh Daisy | 54% | 10 | 1º | 4º | ✅ acertou |
| 12:59 Monmore | Padrão | 5 Englewood | 4 Cazzers Margo | 75% | 10 | 1º | 3º | ✅ acertou |
| 12:59 Monmore | Padrão | 6 Stackemup Polly | 4 Cazzers Margo | 65% | 9 | 2º | 3º | ✅ acertou |
| 13:03 Harlow | Padrão | 1 Swift Waffle | 6 Smiling Ollie | 59% | 9 | 3º | 2º | ❌ errou |
| 13:06 Nottingham | Padrão | 1 Tromora Jenny | 4 Headford Tara | 60% | 9 | 1º | 5º | ✅ acertou |
| 13:11 Kinsley | Padrão | 6 Step The Beat | 5 Drombeg Dolly | 78% | 9 | 2º | 3º | ✅ acertou |
| 13:11 Kinsley | Padrão | 4 Droopys Willya | 5 Drombeg Dolly | 75% | 9 | 5º | 3º | ❌ errou |
| 13:11 Kinsley | Padrão | 2 Crystal Jess | 5 Drombeg Dolly | 71% | 9 | 1º | 3º | ✅ acertou |
| 13:11 Kinsley | Padrão | 2 Crystal Jess | 3 Cotswold Milady | 60% | 10 | 1º | 4º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 4 Comer June | 3 Deckos Cloe | 69% | 10 | 1º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 2 Giddyup Tess | 3 Deckos Cloe | 66% | 10 | 4º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 5 Ring Bubzy | 3 Deckos Cloe | 65% | 10 | 2º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 1 Charming Prince | 3 Deckos Cloe | 62% | 9 | 3º | 5º | ✅ acertou |
| 13:12 Kilkenny | Padrão | 4 Comer June | 5 Ring Bubzy | 55% | 9 | 1º | 2º | ✅ acertou |
| 13:19 Harlow | Padrão | 4 Moaning Gabriel | 6 Black Chintz | 64% | 9 | 2º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 3 Very Busy | 6 Black Chintz | 54% | 9 | 1º | 4º | ✅ acertou |
| 13:19 Harlow | Padrão | 1 Headford Cooper | 6 Black Chintz | 53% | 10 | 3º | 4º | ✅ acertou |
| 13:26 Kinsley | Padrão | 6 Twoshookmen | 2 Caddells Pride | 73% | 9 | 4º | 5º | ✅ acertou |
| 13:26 Kinsley | Padrão | 1 Markstreet Barry | 2 Caddells Pride | 59% | 9 | 1º | 5º | ✅ acertou |
| 13:26 Kinsley | Padrão | 3 Real Queen | 2 Caddells Pride | 57% | 10 | 6º | 5º | ❌ errou |
| 13:29 Kilkenny | Padrão | 6 Kits Smacker | 3 Ratchies Maddie | 87% | 9 | 1º | 4º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 6 Kits Smacker | 1 Feed Me Malibu | 85% | 10 | 1º | 2º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 5 Kiltegansurprise | 3 Ratchies Maddie | 77% | 9 | 5º | 4º | ❌ errou |
| 13:29 Kilkenny | Padrão | 2 Chiltern Stella | 3 Ratchies Maddie | 73% | 9 | 6º | 4º | ❌ errou |
| 13:29 Kilkenny | Padrão | 2 Chiltern Stella | 1 Feed Me Malibu | 69% | 10 | 6º | 2º | ❌ errou |
| 13:29 Kilkenny | Padrão | 4 Comer Jack | 3 Ratchies Maddie | 69% | 9 | 3º | 4º | ✅ acertou |
| 13:29 Kilkenny | Padrão | 4 Comer Jack | 1 Feed Me Malibu | 65% | 10 | 3º | 2º | ❌ errou |
| 13:31 Monmore | Padrão | 3 Aero Benny | 4 Cashed Irita | 59% | 9 | 3º | 5º | ✅ acertou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 4 Abigails Pal | 68% | 10 | 5º | 1º | ❌ errou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 6 Gerrys The Man | 59% | 10 | 5º | 4º | ❌ errou |
| 13:47 Kilkenny | Padrão | 1 Jackis Knight | 5 Comer Storm | 57% | 9 | 3º | 2º | ❌ errou |
| 13:47 Kilkenny | Padrão | 2 Kevinsfort Cutie | 5 Comer Storm | 55% | 9 | 5º | 2º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 3 Kearneys Image | 85% | 9 | 4º | 2º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 2 Burgess Julie | 80% | 9 | 4º | 5º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 5 Swift Backround | 67% | 9 | 4º | 1º | ❌ errou |
| 13:49 Valley | Padrão | 1 Tra Bhui | 5 Swift Backround | 60% | 9 | 3º | 1º | ❌ errou |
| 13:49 Valley | Padrão | 4 Chadwell Emra | 1 Tra Bhui | 58% | 9 | 4º | 3º | ❌ errou |
| 13:54 Harlow | Padrão | 1 Soggy Runner | 5 Gainstown Sky | 78% | 9 | 2º | 5º | ✅ acertou |
| 13:54 Harlow | Padrão | 4 Rathmeehan Judi | 6 Classic Lisa | 61% | 9 | 4º | 6º | ✅ acertou |
| 13:58 Kinsley | Padrão | 4 Hazelgrove Vixen | 6 Darbys Bud | 75% | 9 | 3º | 4º | ✅ acertou |
| 13:58 Kinsley | Padrão | 1 Carra Em | 6 Darbys Bud | 62% | 9 | 1º | 4º | ✅ acertou |
| 13:58 Kinsley | Padrão | 4 Hazelgrove Vixen | 3 Hazelgrove Siren | 58% | 10 | 3º | 2º | ❌ errou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 4 Ratchies Gamble | 72% | 9 | 4º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 2 Brandons Boy | 67% | 9 | 4º | 5º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 1 Comer Tom | 4 Ratchies Gamble | 61% | 9 | 3º | 6º | ✅ acertou |
| 14:03 Kilkenny | Padrão | 5 Bogger Jumbo | 3 One Dothat | 55% | 9 | 4º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 3 Miss Ball | 6 Battle Taylor | 69% | 9 | 6º | 4º | ❌ errou |
| 14:09 Nottingham | Padrão | 5 Clonlost Deedee | 4 Blae No Play | 86% | 9 | 4º | 2º | ❌ errou |
| 14:09 Nottingham | Padrão | 1 Wolf Goggins | 4 Blae No Play | 75% | 10 | 5º | 2º | ❌ errou |
| 14:09 Nottingham | Padrão | 6 Vigorous Val | 4 Blae No Play | 69% | 10 | 3º | 2º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 2 Rhombus Lass | 84% | 9 | 1º | 3º | ✅ acertou |
| 14:11 Harlow | Padrão | 5 Catunda Cash | 2 Rhombus Lass | 74% | 9 | 5º | 3º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 6 Tobergal View | 72% | 9 | 1º | 4º | ✅ acertou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 4 Kilbarry Balyboy | 70% | 10 | 1º | 6º | ✅ acertou |
| 14:11 Harlow | Padrão | 6 Tobergal View | 2 Rhombus Lass | 68% | 9 | 4º | 3º | ❌ errou |
| 14:11 Harlow | Padrão | 3 Comer Canal | 5 Catunda Cash | 66% | 10 | 1º | 5º | ✅ acertou |
| 14:11 Harlow | Padrão | 5 Catunda Cash | 4 Kilbarry Balyboy | 55% | 9 | 5º | 6º | ✅ acertou |
| 14:14 Kinsley | Padrão | 1 Crystal Ranger | 4 Meenagh Medina | 83% | 9 | 2º | 4º | ✅ acertou |
| 14:14 Kinsley | Padrão | 5 Mid Tipp Scar | 4 Meenagh Medina | 67% | 9 | 5º | 4º | ❌ errou |
| 14:23 Hove | Padrão | 1 Cloud Blue | 6 Punkrock Inuendo | 78% | 9 | 4º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 4 Alright Irene | 6 Punkrock Inuendo | 75% | 9 | 5º | 1º | ❌ errou |
| 14:23 Hove | Padrão | 5 Window Rattler | 6 Punkrock Inuendo | 65% | 9 | 3º | 1º | ❌ errou |
| 14:26 Valley | Padrão | 5 Vixons Nala | 3 Dees Lad | 76% | 9 | 2º | 5º | ✅ acertou |
| 14:29 Newcastle | Padrão | 5 Interest Free | 6 Alnwick Wildcat | 61% | 10 | 5º | 3º | ❌ errou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 6 Alnwick Wildcat | 59% | 9 | 1º | 3º | ✅ acertou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 1 Mad For Porter | 56% | 9 | 1º | 6º | ✅ acertou |
| 14:29 Newcastle | Padrão | 2 Blackhousehariet | 4 Rowington Ruby | 53% | 10 | 1º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 2 Luminous Dream | 3 Cockneys Charm | 87% | 9 | 3º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 2 Luminous Dream | 6 Tommys Crown | 84% | 9 | 3º | 2º | ❌ errou |
| 14:33 Doncaster | Padrão | 1 Another Phoenix | 3 Cockneys Charm | 76% | 9 | 1º | 4º | ✅ acertou |
| 14:33 Doncaster | Padrão | 1 Another Phoenix | 6 Tommys Crown | 72% | 10 | 1º | 2º | ✅ acertou |
| 14:33 Doncaster | Padrão | 5 Jazza Rooney | 6 Tommys Crown | 70% | 9 | 5º | 2º | ❌ errou |
| 14:41 Hove | Padrão | 4 Mad To Run | 1 Mob De Souza | 80% | 9 | 5º | 3º | ❌ errou |
| 14:44 Valley | Padrão | 3 Trionas Tangle | 1 Sawpit Stanley | 70% | 9 | 4º | 3º | ❌ errou |
| 14:44 Valley | Padrão | 2 Odds And Nods | 1 Sawpit Stanley | 63% | 9 | 2º | 3º | ✅ acertou |
| 14:44 Valley | Padrão | 3 Trionas Tangle | 2 Odds And Nods | 58% | 9 | 4º | 2º | ❌ errou |
| 14:48 Newcastle | Padrão | 6 Crokers Luna | 3 Droopys Renee | 57% | 10 | 4º | 5º | ✅ acertou |
| 14:52 Doncaster | Padrão | 3 Silver Spec | 6 Cockneys Gunner | 73% | 10 | 2º | 5º | ✅ acertou |
| 15:01 Hove | Padrão | 4 Au Revoir | 1 Spot On Tpol | 77% | 9 | 4º | 1º | ❌ errou |
| 15:01 Hove | Padrão | 5 Swift Vest | 1 Spot On Tpol | 76% | 9 | 5º | 1º | ❌ errou |
| 15:01 Hove | Padrão | 5 Swift Vest | 2 Milltown Goldie | 69% | 9 | 5º | 3º | ❌ errou |
| 15:03 Valley | Padrão | 6 Hawkfield Taken | 5 Mohican Carly | 81% | 9 | 1º | 5º | ✅ acertou |
| 15:03 Valley | Padrão | 6 Hawkfield Taken | 3 Tickets Holly | 68% | 9 | 1º | 2º | ✅ acertou |
| 15:07 Newcastle | Padrão | 4 Glengar Amelia | 2 Rushmoor Denny | 73% | 9 | 3º | 5º | ✅ acertou |
| 15:07 Newcastle | Padrão | 3 Fooled Again | 2 Rushmoor Denny | 69% | 9 | 6º | 5º | ❌ errou |
| 15:07 Newcastle | Padrão | 1 Highview Joey | 2 Rushmoor Denny | 65% | 9 | 4º | 5º | ✅ acertou |
| 15:11 Doncaster | Padrão | 6 Easy Stump | 5 Sullane Danny | 61% | 9 | 1º | 2º | ✅ acertou |
| 15:13 Sunderland | Padrão | 6 Kilwest Joss | 4 Marchon Kittymae | 59% | 9 | 3º | 4º | ✅ acertou |
| 15:19 Hove | Padrão | 2 Blackheartedpunk | 4 Rayna | 76% | 9 | 2º | 3º | ✅ acertou |
| 15:22 Valley | Padrão | 2 Rory Bellows | 4 Tenoutof Ten | 75% | 9 | 3º | 4º | ✅ acertou |
| 15:29 Doncaster | Padrão | 4 Ivy Hill Stella | 6 Transfer Girl | 64% | 10 | 1º | 3º | ✅ acertou |
| 15:29 Doncaster | Padrão | 2 Cockneys Sal | 6 Transfer Girl | 60% | 10 | 4º | 3º | ❌ errou |
| 15:32 Sunderland | Padrão | 2 People Watching | 4 Farnahoe Pearl | 60% | 9 | 1º | 5º | ✅ acertou |
| 15:38 Hove | Padrão | 4 Lemon Cliff | 6 Annadown Jacob | 78% | 9 | 4º | 3º | ❌ errou |
| 15:38 Hove | Padrão | 4 Lemon Cliff | 1 Deadly Ruben | 73% | 9 | 4º | 5º | ✅ acertou |
| 15:38 Hove | Padrão | 3 Ambiguous | 1 Deadly Ruben | 54% | 9 | 2º | 5º | ✅ acertou |
| 15:41 Valley | Padrão | 1 Wings Of War | 2 Hawkfield Bailey | 77% | 10 | 4º | 5º | ✅ acertou |
| 15:41 Valley | Padrão | 1 Wings Of War | 4 Evies Choice | 68% | 9 | 4º | 2º | ❌ errou |
| 15:44 Newcastle | Padrão | 3 Mister Dipper | 4 Wraysbury King | 79% | 9 | 5º | 6º | ✅ acertou |
| 15:44 Newcastle | Padrão | 3 Mister Dipper | 2 Onyergostar | 75% | 9 | 5º | 2º | ❌ errou |
| 15:44 Newcastle | Padrão | 6 Texas Ranger | 4 Wraysbury King | 61% | 9 | 3º | 6º | ✅ acertou |
| 15:44 Newcastle | Padrão | 6 Texas Ranger | 2 Onyergostar | 55% | 9 | 3º | 2º | ❌ errou |
| 15:49 Doncaster | Padrão | 2 Have You Heard | 1 Hasty Sam | 66% | 10 | 5º | 3º | ❌ errou |
| 15:59 Valley | Padrão | 6 Constitution | 5 Hawkfield Hugo | 78% | 9 | 1º | 2º | ✅ acertou |
| 15:59 Valley | Padrão | 1 Sawpit Seagull | 5 Hawkfield Hugo | 64% | 9 | 4º | 2º | ❌ errou |
| 16:07 Doncaster | Padrão | 5 Posh Scart | 4 Ballymac Nellie | 71% | 9 | 4º | 5º | ✅ acertou |
| 16:16 Hove | Padrão | 2 Azura Star | 6 Montalto Ranger | 74% | 9 | 5º | 1º | ❌ errou |
| 16:18 Valley | Padrão | 5 Baggios Gizmo | 1 Crokers Anton | 75% | 9 | 1º | 3º | ✅ acertou |
| 16:18 Valley | Padrão | 3 Tiny Dancer | 1 Crokers Anton | 70% | 10 | 4º | 3º | ❌ errou |
| 16:18 Valley | Padrão | 2 Lucky Luciano | 1 Crokers Anton | 70% | 9 | 5º | 3º | ❌ errou |
| 16:18 Valley | Padrão | 2 Lucky Luciano | 4 Loughiney Magic | 69% | 9 | 5º | 2º | ❌ errou |
| 16:18 Valley | Padrão | 4 Loughiney Magic | 1 Crokers Anton | 51% | 9 | 2º | 3º | ✅ acertou |
| 16:22 Newcastle | Padrão | 6 Swift Leon | 4 Garrisons Gunner | 57% | 9 | 1º | 5º | ✅ acertou |
| 16:28 Sunderland | Padrão | 1 Lady Miami | 4 Abbys Hope | 66% | 9 | 1º | 4º | ✅ acertou |
| 16:34 Hove | Padrão | 1 Fauna Rae | 6 Gun Maker | 61% | 10 | 2º | 1º | ❌ errou |
| 16:34 Hove | Padrão | 2 Chisem Mayura | 6 Gun Maker | 53% | 9 | 5º | 1º | ❌ errou |
| 16:47 Sunderland | Padrão | 3 Drish River | 4 Marinas Mendoza | 78% | 10 | 2º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 5 Ruadhans Hope | 4 Marinas Mendoza | 69% | 9 | 3º | 4º | ✅ acertou |
| 16:47 Sunderland | Padrão | 2 Donegal Cashout | 4 Marinas Mendoza | 63% | 9 | 5º | 4º | ❌ errou |
| 16:47 Sunderland | Padrão | 1 Rosstemple Izzy | 4 Marinas Mendoza | 55% | 10 | 6º | 4º | ❌ errou |
| 16:47 Sunderland | Padrão | 2 Donegal Cashout | 6 Gemmas Hope | 55% | 9 | 5º | 1º | ❌ errou |
| 16:53 Hove | Padrão | 4 Jackpot Mpressiv | 2 Yougo Charlie | 76% | 9 | 1º | 4º | ✅ acertou |
| 16:53 Hove | Padrão | 4 Jackpot Mpressiv | 3 Kerrs Sam | 71% | 10 | 1º | 5º | ✅ acertou |
| 16:53 Hove | Padrão | 1 Mertonaby Gigi | 3 Kerrs Sam | 67% | 10 | 2º | 5º | ✅ acertou |
| 16:53 Hove | Padrão | 6 Punkrock Mercury | 3 Kerrs Sam | 54% | 10 | 3º | 5º | ✅ acertou |
| 16:59 Newcastle | Padrão | 4 Highview Evie | 5 Hurry Up Ivy | 67% | 9 | 2º | 4º | ✅ acertou |
| 17:12 Hove | Padrão | 3 Raffs Den | 2 Waste House Cyan | 78% | 10 | 1º | 3º | ✅ acertou |
| 17:12 Hove | Padrão | 3 Raffs Den | 6 Kamikaze Cowgirl | 61% | 9 | 1º | 5º | ✅ acertou |
| 17:34 Harlow | Padrão | 2 Toker Havana | 4 Yo Hunter | 64% | 10 | 1º | 3º | ✅ acertou |
| 17:39 Doncaster | Padrão | 4 Cockneychampagne | 2 Lissan Bro | 68% | 9 | 1º | 4º | ✅ acertou |
| 17:43 Sunderland | Padrão | 2 Harlequin Ada | 3 Canvas Lyra | 69% | 9 | 2º | 6º | ✅ acertou |
| 17:43 Sunderland | Padrão | 4 Neon Extreme | 3 Canvas Lyra | 65% | 9 | 3º | 6º | ✅ acertou |
| 17:43 Sunderland | Padrão | 6 Mikeyknowsbest | 3 Canvas Lyra | 64% | 9 | 4º | 6º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 6 Imonlytwink | 69% | 10 | 2º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 1 Droopys Sense | 6 Imonlytwink | 64% | 9 | 1º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 4 Hello Maggie | 62% | 9 | 2º | 3º | ✅ acertou |
| 17:49 Hove | Padrão | 4 Hello Maggie | 6 Imonlytwink | 57% | 10 | 3º | 4º | ✅ acertou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 1 Droopys Sense | 55% | 9 | 2º | 1º | ❌ errou |
| 17:49 Hove | Padrão | 2 Jackpot Blue | 5 Kamikaze Star | 52% | 9 | 2º | 6º | ✅ acertou |
| 17:51 Harlow | Padrão | 2 Savana Ohmy Jo | 5 Plaza Bruno | 56% | 10 | 3º | 1º | ❌ errou |
| 18:02 Sunderland | Padrão | 4 Whitburnwarriors | 6 Homework Diary | 60% | 9 | 2º | 4º | ✅ acertou |
| 18:21 Mullingar | Padrão | 4 Home Chase | 5 Thanks Da | 77% | 10 | 2º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 6 Phoenix Duke | 5 Thanks Da | 72% | 9 | 1º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 3 Trapper Rose | 5 Thanks Da | 69% | 9 | 3º | 5º | ✅ acertou |
| 18:21 Mullingar | Padrão | 1 Breffni Sheila | 5 Thanks Da | 69% | 9 | 4º | 5º | ✅ acertou |
| 18:26 Romford | Padrão | 5 Gosport Girl | 4 Moaning Dolly | 86% | 9 | 1º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 1 Burgess Sharon | 4 Moaning Dolly | 78% | 9 | 2º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 5 Gosport Girl | 6 Rising Chimes | 75% | 9 | 1º | 3º | ✅ acertou |
| 18:26 Romford | Padrão | 6 Rising Chimes | 4 Moaning Dolly | 67% | 9 | 3º | 6º | ✅ acertou |
| 18:26 Romford | Padrão | 1 Burgess Sharon | 6 Rising Chimes | 63% | 10 | 2º | 3º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 38/121

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 12 | 4 (33%) | 10 (83%) |
| Harlow | 17 | 5 (29%) | 15 (88%) |
| Hove | 12 | 3 (25%) | 8 (67%) |
| Kilkenny | 12 | 4 (33%) | 8 (67%) |
| Kinsley | 12 | 1 (8%) | 6 (50%) |
| Monmore | 12 | 4 (33%) | 9 (75%) |
| Mullingar | 1 | 0 (0%) | 1 (100%) |
| Newcastle | 9 | 4 (44%) | 6 (67%) |
| Nottingham | 12 | 6 (50%) | 9 (75%) |
| Romford | 1 | 1 (100%) | 1 (100%) |
| Sunderland | 11 | 4 (36%) | 9 (82%) |
| Valley | 9 | 3 (33%) | 7 (78%) |
| Yarmouth | 1 | 0 (0%) | 1 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 238 | 10 | 3 (30%) | 9 (90%) |
| 260 | 5 | 2 (40%) | 4 (80%) |
| 261 | 2 | 2 (100%) | 2 (100%) |
| 264 | 5 | 1 (20%) | 3 (60%) |
| 268 | 5 | 0 (0%) | 3 (60%) |
| 275 | 9 | 3 (33%) | 7 (78%) |
| 285 | 2 | 0 (0%) | 2 (100%) |
| 305 | 1 | 1 (100%) | 1 (100%) |
| 400 | 1 | 1 (100%) | 1 (100%) |
| 415 | 7 | 2 (29%) | 6 (86%) |
| 450 | 11 | 2 (18%) | 9 (82%) |
| 460 | 4 | 1 (25%) | 3 (75%) |
| 462 | 8 | 1 (12%) | 4 (50%) |
| 480 | 31 | 11 (35%) | 22 (71%) |
| 483 | 1 | 1 (100%) | 1 (100%) |
| 500 | 18 | 7 (39%) | 12 (67%) |
| 680 | 1 | 1 (100%) | 1 (100%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 388 (0%)
  - médio: 0 de 213 (0%)
  - alto: 0 de 18 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 10:32 Harlow R1 | A7 415m | 6 Front Boo 108p 31% > 2 Gothic Lucretia 105p 29% > 1 Harriestown Kate 72p 15% | 1 Harriestown Kate 10/1 > 2 Gothic Lucretia 3/1 > 6 Front Boo 9/4F | ❌ | ✅ |
| 10:48 Harlow R2 | D5 238m | 3 Moaning Ross 124p 39% > 2 Brosna Star 96p 22% > 5 Dynamic Logan 83p 17% | 3 Moaning Ross 5/6F > 4 Oppo 6/1 > 5 Dynamic Logan 7/1 | ✅ | ✅ |
| 10:57 Kilkenny R1 | A7 480m | 4 Kiltegan Shiv 117p 31% > 1 Larkins Spice 102p 23% > 2 Scotrath Star 83p 16% | 3 Chiltern Emmie 4/1 > 6 One Lulu 4/1 > 2 Scotrath Star 13/2 | ❌ | ❌ |
| 11:03 Monmore R1 | A8 480m | 1 Seven Stars 99p 24% > 4 Aero Deploy 88p 20% > 5 Tiree 86p 19% | 1 Seven Stars 11/8F > 6 Kurious George 5/2 > 5 Tiree 5/1 | ✅ | ✅ |
| 11:04 Harlow R3 | A7 415m | 2 Burkos Destiny 99p 27% > 1 Cofam Girl 90p 23% > 4 Catunda Harrison 85p 20% | 1 Cofam Girl 3/1 > 4 Catunda Harrison 3/1 > 6 Ravestock Mason 11/4J | ❌ | ✅ |
| 11:09 Nottingham R1 | B2 480m | 4 Ballinabola Mona 147p 48% > 1 Braceys Boy 144p 45% > 6 Leelad 49p 7% | 5 Salacres Nando 6/5F > 1 Braceys Boy 2/1 > 3 Spagbol 8/1 | ❌ | ❌ |
| 11:13 Kilkenny R2 | A7 480m | 6 Florican Bucko 116p 32% > 4 Kevinsfort Gun 92p 20% > 1 Quattro Molly 80p 15% | 1 Quattro Molly 11/4 > 3 Scotrath Bleu 5/1 > 4 Kevinsfort Gun 3/1 | ❌ | ✅ |
| 11:14 Kinsley R1 | D4 268m | 2 Hazelgrove Sara 128p 33% > 5 Laylas Friend 126p 31% > 4 Ballymac Beau 78p 12% | 6 Russanda Macho 4/1 > 1 Tommys Clodagh 7/1 > 5 Laylas Friend 7/1 | ❌ | ❌ |
| 11:19 Monmore R2 | D4 264m | 3 Monument Valley 126p 31% > 2 Longacres Senna 105p 20% > 4 Elderberry Misty 101p 19% | 2 Longacres Senna 5/6F > 1 Alien Brat 4/1 > 3 Monument Valley 2/1 | ❌ | ✅ |
| 11:21 Harlow R4 | D5 238m | 5 Catunda Alex 112p 26% > 3 Fagans Flame 108p 24% > 6 Westfield Aida 89p 16% | 5 Catunda Alex 4/1 > 2 Oak Grove Freya 11/8F > 3 Fagans Flame 3/1 | ✅ | ✅ |
| 11:25 Nottingham R2 | A8 500m | 2 Westfield Sioux 102p 28% > 5 Basic Instinct 97p 25% > 3 Olwinn Ginge 88p 21% | 1 Drumshanbo Maizy 4/1 > 4 Moyvoughly Jelly 10/1 > 2 Westfield Sioux 7/2 | ❌ | ❌ |
| 11:29 Kilkenny R3 | A4 480m | 3 Kilkenny Sam 114p 28% > 2 One Beenie 99p 21% > 5 Abigails Max 96p 19% | 1 Cushie Storm 7/1 > 2 One Beenie 7/4 > 6 Max Treasure 7/2 | ❌ | ❌ |
| 11:30 Kinsley R2 | A5 462m | 1 Jennywins 122p 36% > 5 Romantic River 107p 26% > 3 Hazelgrove Dawn 86p 17% | 2 Highview Arrow 7/1 > 3 Hazelgrove Dawn 13/8J > 1 Jennywins 4/1 | ❌ | ❌ |
| 11:36 Monmore R3 | A10 480m | 2 Whisky Time 115p 39% > 4 Sugar Request 78p 19% > 1 Dashgrove Posh 75p 17% | 3 Dellser Milo 25/1 > 1 Dashgrove Posh 4/5F > 4 Sugar Request 10/3 | ❌ | ❌ |
| 11:38 Harlow R5 | A6 415m | 2 Moaning Simone 130p 42% > 3 Fortunate Rose 95p 21% > 4 Moaning Gamble 91p 19% | 2 Moaning Simone 5/4F > 1 Fenview Tammy 7/1 > 3 Fortunate Rose 10/3 | ✅ | ✅ |
| 11:41 Nottingham R3 | A1 500m | 2 Skyfall Mini 114p 28% > 5 Rathcoole Reds 109p 25% > 1 Flying Desire 100p 21% | 2 Skyfall Mini 15/8 > 5 Rathcoole Reds 7/4F > 1 Flying Desire 10/3 | ✅ | ✅ |
| 11:45 Kilkenny R4 | A5 480m | 4 Giddyup Joe 118p 30% > 6 Rays Choice 110p 25% > 2 Feed Me Cupcakes 86p 16% | 1 Ratchies Geoff 7/2 > 4 Giddyup Joe 9/2 > 6 Rays Choice 13/8F | ❌ | ❌ |
| 11:46 Kinsley R3 | D3 268m | 2 Grovenor Bigsox 135p 35% > 4 Deacon Hope 106p 20% > 3 King Crosby 105p 20% | 6 De Girl Annie 4/1 > 3 King Crosby 4/1 > 2 Grovenor Bigsox 9/4F | ❌ | ❌ |
| 11:52 Monmore R4 | A10 480m | 5 Chilledout Chick 129p 42% > 1 Ballymac Babe 111p 30% > 4 First Dates 77p 15% | 1 Ballymac Babe 5/4F > 6 Betrayl 14/1 > 4 First Dates 7/4 | ❌ | ✅ |
| 11:54 Harlow R6 | D5 238m | 6 Olwinn Jackson 114p 32% > 2 Soldeu 99p 24% > 5 Likely Lads 93p 21% | 3 Salems Sangria 5/4F > 6 Olwinn Jackson 7/2 > 2 Soldeu 7/2 | ❌ | ❌ |
| 11:58 Nottingham R4 | B5 480m | 2 Tetra Revenge 111p 33% > 6 Bredinthe Purple 110p 33% > 4 Ayup Chewie 79p 18% | 4 Ayup Chewie 11/8F > 1 Antigua Lumiere 2/1 > 2 Tetra Revenge 5/2 | ❌ | ✅ |
| 12:03 Kinsley R4 | A4 462m | 2 Hazelgrove Dusk 108p 30% > 6 Sporting Buchan 97p 24% > 5 Julies Treat 85p 19% | 1 Scuba Stevie 3/1 > 2 Hazelgrove Dusk 9/4F > 5 Julies Treat 6/1 | ❌ | ❌ |
| 12:04 Kilkenny R5 | A5 480m | 1 Hillroad Melia 130p 36% > 6 Scotchrath Diva 118p 28% > 4 Ballygur Nelly 75p 12% | 1 Hillroad Melia 2/1F > 3 Ballydan Grange 9/2 > 2 Chiltern Jasmine 4/1 | ✅ | ✅ |
| 12:09 Monmore R5 | A7 480m | 1 Aero Bluebell 124p 41% > 2 Cosmic Mia 94p 22% > 3 Flying Calvn 75p 15% | 2 Cosmic Mia EvsF > 1 Aero Bluebell 7/2 > 3 Flying Calvn 9/1 | ❌ | ✅ |
| 12:12 Harlow R7 | D4 238m | 2 Maxgrove Diamond 112p 30% > 4 Manic Monday 100p 23% > 5 Doggy Parton 99p 23% | 4 Manic Monday 2/1J > 1 Rathmeehan Honey 7/1 > 3 Moaning Taylor 5/1 | ❌ | ✅ |
| 12:14 Nottingham R5 | A3 500m | 5 Honeyhill Olivia 132p 41% > 3 Ravinella 92p 18% > 6 Roanna Ash 92p 18% | 5 Honeyhill Olivia 7/4F > 1 Fortanach Elsie 5/1 > 2 Deelish Dixie 9/4 | ✅ | ✅ |
| 12:20 Kinsley R5 | D5 268m | 1 A Lucky Tom 101p 26% > 4 Swift Charlotte 94p 23% > 3 Hazelgrove Petra 92p 22% | 4 Swift Charlotte 7/2 > 3 Hazelgrove Petra 2/1F > 2 Tommys Desire 4/1 | ❌ | ✅ |
| 12:21 Kilkenny R6 | A7 480m | 6 Ring Bridget 127p 37% > 3 Kits Choice 101p 22% > 5 Comer Margo 79p 14% | 6 Ring Bridget 7/4F > 3 Kits Choice 2/1 > 2 Abigails Alfie 6/1 | ✅ | ✅ |
| 12:26 Monmore R6 | D4 264m | 6 Spring Dancer 118p 31% > 4 Sheerans Boy 108p 26% > 5 Thirty Seconds 98p 21% | 4 Sheerans Boy 6/4J > 6 Spring Dancer 9/4 > 3 Elderberry Pepsi 20/1 | ❌ | ✅ |
| 12:29 Harlow R8 | A7 415m | 3 Ravestock Nancy 126p 43% > 4 Mallogs Reba 74p 15% > 6 Tis The Time 73p 15% | 3 Ravestock Nancy 5/1 > 1 Tally Ho Rogue 15/8 > 4 Mallogs Reba 7/4F | ✅ | ✅ |
| 12:31 Nottingham R6 | A7 500m | 4 Juicy Fruity 114p 34% > 1 Soap Box Gilly 106p 29% > 6 Salacres Madame 75p 16% | 5 Yoguartpotjohn 7/2 > 2 Dashing Dart 10/1 > 3 Burrows Knight 11/2 | ❌ | ❌ |
| 12:37 Kinsley R6 | A6 462m | 4 Unknown Daisy 119p 36% > 2 Zebedee Vienna 99p 24% > 5 Fridays Finn 79p 16% | 4 Unknown Daisy 7/2 > 2 Zebedee Vienna 15/8F > 3 Hazelgrove Raven 2/1 | ✅ | ✅ |
| 12:38 Kilkenny R7 | A6 480m | 4 Kilkenny Swift 112p 28% > 5 Feed Me Cadburys 92p 19% > 3 Kiltegan Lucy 87p 17% | 5 Feed Me Cadburys 9/4F > 4 Kilkenny Swift 7/1 > 2 Hillroad Bandit 11/4 | ❌ | ✅ |
| 12:42 Monmore R7 | A10 480m | 6 Yama Sweetie 105p 33% > 3 Bombay Lucky 93p 26% > 1 Deelish Jerry 70p 16% | 6 Yama Sweetie 8/13F > 3 Bombay Lucky 13/2 > 5 Yama Romeo 4/1 | ✅ | ✅ |
| 12:46 Harlow R9 | D5 238m | 2 Adamant Breeze 111p 31% > 1 Fenview Ladygrey 91p 21% > 4 Dashgrove Razzle 86p 18% | 4 Dashgrove Razzle 5/6F > 1 Fenview Ladygrey 5/1 > 5 Divine Rule 7/1 | ❌ | ✅ |
| 12:48 Nottingham R7 | A4 500m | 3 Springwood Frida 104p 24% > 1 Salacres Cath 104p 24% > 2 Elite Max 90p 18% | 2 Elite Max 7/2 > 1 Salacres Cath 9/4F > 5 Platinumsapphire 10/1 | ❌ | ✅ |
| 12:53 Kinsley R7 | D5 268m | 5 White Sun 114p 26% > 4 Mandeville Elsie 110p 24% > 3 Fairyhill Daisy 99p 19% | 4 Mandeville Elsie 7/4 > 5 White Sun 11/4 > 6 Russanda Sox 18/1 | ❌ | ✅ |
| 12:54 Kilkenny R8 | A7 480m | 4 Comer Zero 113p 28% > 5 Swift Zip 98p 21% > 3 A Lucky Rover 89p 18% | 3 A Lucky Rover 11/8F > 6 Scotrath Wiseone 11/2 > 4 Comer Zero 2/1 | ❌ | ✅ |
| 12:59 Monmore R8 | D4 264m | 5 Englewood 132p 41% > 6 Stackemup Polly 106p 25% > 4 Cazzers Margo 76p 14% | 5 Englewood 11/8F > 6 Stackemup Polly 2/1 > 4 Cazzers Margo 9/2 | ✅ | ✅ |
| 13:03 Harlow R10 | A7 415m | 3 Da Danna 101p 28% > 4 Coolruss Izzy 88p 22% > 1 Swift Waffle 82p 20% | 4 Coolruss Izzy 5/1 > 6 Smiling Ollie 9/4 > 1 Swift Waffle 6/1 | ❌ | ✅ |
| 13:06 Nottingham R8 | A2 500m | 1 Tromora Jenny 121p 30% > 4 Headford Tara 101p 20% > 6 Headford Angela 87p 15% | 1 Tromora Jenny 2/1J > 5 Mallogs Miley 7/1 > 2 Beaming Rogaire 2/1J | ✅ | ✅ |
| 13:11 Kinsley R8 | A5 462m | 6 Step The Beat 112p 31% > 4 Droopys Willya 104p 26% > 2 Crystal Jess 92p 21% | 2 Crystal Jess 2/1J > 6 Step The Beat 2/1J > 5 Drombeg Dolly 5/1 | ❌ | ✅ |
| 13:12 Kilkenny R9 | A7 480m | 4 Comer June 92p 21% > 6 Hillroad Coolio 87p 19% > 2 Giddyup Tess 84p 18% | 4 Comer June 9/2 > 5 Ring Bubzy 5/1 > 1 Charming Prince 7/4F | ✅ | ✅ |
| 13:16 Monmore R9 | A9 480m | 5 Darver Spark 117p 38% > 4 Coologue Molly 100p 27% > 1 Stonepark Chick 66p 14% | 1 Stonepark Chick 11/2 > 4 Coologue Molly 3/1J > 6 Final Fernandes 4/1 | ❌ | ✅ |
| 13:19 Harlow R11 | D3 238m | 4 Moaning Gabriel 111p 35% > 3 Very Busy 89p 23% > 1 Headford Cooper 88p 22% | 3 Very Busy 11/2 > 4 Moaning Gabriel EvsF > 1 Headford Cooper 4/1 | ❌ | ✅ |
| 13:21 Nottingham R9 | S1 680m | 1 Ballintubberstar 0p 0% > 2 Jet Stream Jane 0p 0% > 3 Sambar Dream 0p 0% | 1 Ballintubberstar 8/11F > 3 Sambar Dream 9/4 > 5 Bull Run Bird 8/1 | ✅ | ✅ |
| 13:26 Kinsley R9 | D4 268m | 6 Twoshookmen 122p 32% > 1 Markstreet Barry 89p 17% > 3 Real Queen 86p 16% | 1 Markstreet Barry 11/8F > 4 Grumpy Rupert 9/2 > 5 Crystal Buck 14/1 | ❌ | ✅ |
| 13:29 Kilkenny R10 | A7 480m | 6 Kits Smacker 136p 40% > 5 Kiltegansurprise 99p 19% > 2 Chiltern Stella 90p 16% | 6 Kits Smacker 13/8F > 1 Feed Me Malibu 13/2 > 4 Comer Jack 3/1 | ✅ | ✅ |
| 13:31 Monmore R10 | A6 480m | 2 Denton Girl 121p 32% > 5 Downmexicoway 99p 21% > 3 Aero Benny 85p 16% | 2 Denton Girl 9/4F > 6 Jacktavern Coco 9/2 > 3 Aero Benny 5/2 | ✅ | ✅ |
| 13:36 Nottingham R10 | D3 305m | 6 Shortwood Quinn 95p 39% > 4 Sonic Pixie 92p 37% > 2 Harlequin Kobe 51p 16% | 6 Shortwood Quinn 13/8F > 1 Matts Eunice 10/3 > 5 Vair Overlord 9/1 | ✅ | ✅ |
| 13:37 Harlow R12 | D5 238m | 4 Moaning Tini 112p 31% > 6 Tanvalley Robin 106p 27% > 1 Klassical Mia 80p 16% | 6 Tanvalley Robin 7/2 > 2 Moaning Mccoist 10/3 > 5 Battle Matty 7/1 | ❌ | ✅ |
| 13:41 Kinsley R10 | A7 462m | 6 Velvet Vicky 109p 32% > 5 Ferndale Becky 98p 25% > 4 Alno Rose 77p 17% | 1 Millroad Fifi 10/3 > 4 Alno Rose 8/1 > 3 Elite Lizzie 9/4J | ❌ | ❌ |
| 13:46 Monmore R11 | D4 264m | 1 Tromora Finn 115p 25% > 6 Yama Queen 107p 21% > 4 Caseys World 106p 21% | 3 Aero Fuengi 13/8F > 1 Tromora Finn 7/4 > 2 Kilara Jag 14/1 | ❌ | ❌ |
| 13:47 Kilkenny R11 | A6 480m | 1 Jackis Knight 101p 23% > 2 Kevinsfort Cutie 97p 22% > 5 Comer Storm 87p 18% | 4 Abigails Pal 100/30 > 5 Comer Storm 4/1 > 1 Jackis Knight 2/1F | ❌ | ❌ |
| 13:49 Valley R1 | A5 460m | 4 Chadwell Emra 129p 38% > 1 Tra Bhui 112p 27% > 5 Swift Backround 92p 18% | 5 Swift Backround EvsF > 3 Kearneys Image 14/1 > 1 Tra Bhui 11/4 | ❌ | ✅ |
| 13:52 Nottingham R11 | A5 500m | 3 Platinum Honey 116p 35% > 5 Keefill Beth 84p 18% > 2 Freeway Bell 81p 17% | 3 Platinum Honey 2/1J > 1 Inclement Dream 4/1 > 2 Freeway Bell 9/2 | ✅ | ✅ |
| 13:54 Harlow R13 | A7 415m | 4 Rathmeehan Judi 108p 26% > 3 Chelms Vickie 107p 25% > 6 Classic Lisa 86p 17% | 3 Chelms Vickie 13/8F > 1 Soggy Runner 4/1 > 2 Ravenswood Blake 9/4 | ❌ | ✅ |
| 13:58 Kinsley R11 | A7 462m | 4 Hazelgrove Vixen 112p 33% > 3 Hazelgrove Siren 95p 24% > 1 Carra Em 80p 18% | 1 Carra Em 5/2J > 3 Hazelgrove Siren 5/2J > 4 Hazelgrove Vixen 11/4 | ❌ | ✅ |
| 14:03 Kilkenny R12 | A6 480m | 5 Bogger Jumbo 106p 25% > 3 One Dothat 97p 21% > 6 Radical Dapper 84p 16% | 6 Radical Dapper 5/2 > 3 One Dothat 7/4F > 1 Comer Tom 11/4 | ❌ | ✅ |
| 14:04 Monmore R12 | D4 264m | 2 Whisky N Coke 140p 47% > 4 Halo Rigby 90p 17% > 6 Burnpark Amber 81p 14% | 3 Aero Verstappen 11/2 > 2 Whisky N Coke 13/8 > 4 Halo Rigby 5/4F | ❌ | ❌ |
| 14:08 Valley R2 | D6 260m | 3 Miss Ball 110p 37% > 5 Cashback Express 99p 30% > 2 Pearls Oscar 71p 17% | 4 Slid John 5/4F > 2 Pearls Oscar 6/1 > 5 Cashback Express 8/1 | ❌ | ❌ |
| 14:09 Nottingham R12 | A5 500m | 5 Clonlost Deedee 131p 42% > 1 Wolf Goggins 96p 21% > 3 Crack On Sam 80p 15% | 3 Crack On Sam 9/4 > 4 Blae No Play 16/1 > 6 Vigorous Val 11/2 | ❌ | ✅ |
| 14:11 Harlow R14 | D5 238m | 3 Comer Canal 127p 39% > 5 Catunda Cash 94p 21% > 4 Kilbarry Balyboy 84p 17% | 3 Comer Canal 2/1 > 1 Glenadda Lily 6/1 > 2 Rhombus Lass 8/1 | ✅ | ✅ |
| 14:14 Kinsley R12 | A7 462m | 1 Crystal Ranger 127p 42% > 2 Eagles Magic 87p 19% > 5 Mid Tipp Scar 81p 17% | 6 Coola Vega 9/2 > 1 Crystal Ranger 4/1 > 2 Eagles Magic 5/1 | ❌ | ❌ |
| 14:23 Hove R1 | A4 500m | 1 Cloud Blue 113p 27% > 4 Alright Irene 106p 23% > 5 Window Rattler 83p 15% | 6 Punkrock Inuendo 9/2 > 2 Franco Jim 4/1 > 5 Window Rattler 4/1 | ❌ | ❌ |
| 14:26 Valley R3 | D4 260m | 5 Vixons Nala 120p 34% > 2 Miss Eske 105p 25% > 1 Reel Beretta 84p 17% | 2 Miss Eske 11/2 > 5 Vixons Nala 9/4 > 1 Reel Beretta 11/8F | ❌ | ✅ |
| 14:29 Newcastle R1 | A6 480m | 3 Alnwick Nuke 93p 21% > 5 Interest Free 90p 19% > 2 Blackhousehariet 86p 18% | 2 Blackhousehariet 13/8F > 3 Alnwick Nuke 5/2 > 6 Alnwick Wildcat 11/1 | ❌ | ✅ |
| 14:33 Doncaster R1 | D2 275m | 2 Luminous Dream 145p 45% > 1 Another Phoenix 108p 21% > 5 Jazza Rooney 103p 19% | 1 Another Phoenix 7/2 > 6 Tommys Crown 8/1 > 2 Luminous Dream 5/6F | ❌ | ✅ |
| 14:36 Sunderland R1 | A6 450m | 6 Autumn Meadow 126p 43% > 2 Charlies Maddie 119p 38% > 3 Bawn Whisper 70p 14% | 3 Bawn Whisper 3/1 > 2 Charlies Maddie 13/8 > 4 Mustang Poppy 14/1 | ❌ | ✅ |
| 14:41 Hove R2 | A7 500m | 4 Mad To Run 110p 30% > 2 Radical Kylian 99p 24% > 3 Proud Rori 98p 23% | 2 Radical Kylian 11/4 > 6 Ashwood Shelby 13/8F > 1 Mob De Souza 10/1 | ❌ | ✅ |
| 14:44 Valley R4 | A5 460m | 6 Memories Clash 117p 34% > 3 Trionas Tangle 102p 26% > 2 Odds And Nods 86p 19% | 4 Burkos Buster 1/3F > 2 Odds And Nods 7/1 > 1 Sawpit Stanley 6/1 | ❌ | ❌ |
| 14:48 Newcastle R2 | A4 480m | 6 Crokers Luna 108p 25% > 3 Droopys Renee 95p 19% > 5 Dryland Velvet 91p 18% | 4 Shesatorment 9/4 > 5 Dryland Velvet 16/1 > 2 A Bit Of Maur 11/8F | ❌ | ❌ |
| 14:52 Doncaster R2 | D2 275m | 1 Untold Kuna 130p 42% > 3 Silver Spec 121p 36% > 6 Cockneys Gunner 71p 13% | 2 Stonepark James 2/1J > 3 Silver Spec 2/1J > 1 Untold Kuna 7/1 | ❌ | ❌ |
| 15:01 Hove R3 | A5 500m | 3 Seomra Pipp 109p 29% > 4 Au Revoir 104p 26% > 5 Swift Vest 101p 25% | 1 Spot On Tpol 14/1 > 3 Seomra Pipp 9/2 > 2 Milltown Goldie 4/6F | ❌ | ❌ |
| 15:03 Valley R5 | D4 260m | 6 Hawkfield Taken 135p 51% > 3 Tickets Holly 98p 24% > 4 Shelone Nifty 64p 12% | 6 Hawkfield Taken 11/8F > 3 Tickets Holly 6/1 > 2 Ranchers Crybaby 9/4 | ✅ | ✅ |
| 15:07 Newcastle R3 | A3 480m | 6 Moyvane Taylor 131p 35% > 4 Glengar Amelia 102p 20% > 3 Fooled Again 91p 16% | 6 Moyvane Taylor 6/1 > 5 Kuma Abdu 5/1 > 4 Glengar Amelia 6/4F | ✅ | ✅ |
| 15:11 Doncaster R3 | D2 275m | 6 Easy Stump 109p 26% > 4 Crystal Bale 108p 25% > 3 Jazza Lila 96p 20% | 6 Easy Stump 9/2 > 5 Sullane Danny 11/10F > 3 Jazza Lila 3/1 | ✅ | ✅ |
| 15:13 Sunderland R3 | A2 450m | 2 Strike It Ali 109p 27% > 1 Marwood Raven 100p 23% > 6 Kilwest Joss 98p 22% | 2 Strike It Ali 7/4 > 1 Marwood Raven 9/2 > 6 Kilwest Joss 11/8F | ✅ | ✅ |
| 15:19 Hove R4 | D4 285m | 2 Blackheartedpunk 123p 42% > 6 Ardera Sal 107p 31% > 1 Spot On Amethyst 69p 14% | 1 Spot On Amethyst 9/1 > 2 Blackheartedpunk 8/11F > 4 Rayna 5/2 | ❌ | ✅ |
| 15:22 Valley R6 | A3 460m | 2 Rory Bellows 125p 43% > 6 Vanessas Tiger 106p 29% > 4 Tenoutof Ten 71p 15% | 6 Vanessas Tiger 4/5F > 5 Gortatlea Mac 15/8 > 2 Rory Bellows 4/1 | ❌ | ✅ |
| 15:29 Doncaster R4 | A1 483m | 4 Ivy Hill Stella 124p 32% > 2 Cockneys Sal 115p 27% > 6 Transfer Girl 94p 18% | 4 Ivy Hill Stella 5/6F > 3 Ballymac Ivanna 9/2 > 6 Transfer Girl 7/1 | ✅ | ✅ |
| 15:32 Sunderland R4 | A4 450m | 5 Long Lasting 140p 56% > 2 People Watching 80p 17% > 6 Hollyhill Wolfe 77p 16% | 2 People Watching 11/4 > 6 Hollyhill Wolfe 5/2 > 5 Long Lasting 11/4 | ❌ | ✅ |
| 15:38 Hove R5 | A1 500m | 4 Lemon Cliff 131p 39% > 3 Ambiguous 90p 18% > 2 Alien Chieftan 89p 17% | 2 Alien Chieftan EvsF > 3 Ambiguous 9/2 > 6 Annadown Jacob 6/1 | ❌ | ✅ |
| 15:41 Valley R7 | D3 260m | 5 Hawkfield Jazz 128p 36% > 1 Wings Of War 115p 27% > 3 Baggios Bliss 87p 16% | 3 Baggios Bliss 8/13F > 4 Evies Choice 25/1 > 5 Hawkfield Jazz 9/4 | ❌ | ✅ |
| 15:44 Newcastle R5 | A9 480m | 3 Mister Dipper 120p 36% > 6 Texas Ranger 77p 15% > 1 Strictly Motsi 73p 14% | 5 Swift Alma 6/4F > 2 Onyergostar 10/3 > 6 Texas Ranger 11/2 | ❌ | ❌ |
| 15:49 Doncaster R5 | B2 450m | 2 Have You Heard 113p 35% > 3 Ferryforth Axel 108p 31% > 1 Hasty Sam 79p 18% | 3 Ferryforth Axel 4/1 > 4 Millhouse Ian 14/1 > 1 Hasty Sam 5/1 | ❌ | ✅ |
| 15:51 Sunderland R5 | D4 261m | 6 Canya Peggy 121p 34% > 5 Hollyhill Gaby 108p 26% > 2 Kellsboro Jess 95p 20% | 6 Canya Peggy 4/6F > 4 Da Auld Field 13/2 > 1 Master Of War 16/1 | ✅ | ✅ |
| 15:57 Hove R6 | D3 285m | 1 Ghost Mode 120p 50% > 5 Fruity Yip Yip 90p 28% > 2 Riambo Lily 79p 22% | 2 Riambo Lily 7/2 > 1 Ghost Mode 7/4F > 5 Fruity Yip Yip 4/1 | ❌ | ✅ |
| 15:59 Valley R8 | A4 460m | 6 Constitution 130p 36% > 1 Sawpit Seagull 96p 19% > 3 Rollaway Willow 84p 14% | 6 Constitution 7/4F > 5 Hawkfield Hugo 6/1 > 3 Rollaway Willow 9/4 | ✅ | ✅ |
| 16:07 Doncaster R6 | B5 450m | 5 Posh Scart 124p 37% > 6 Hawkfield King 100p 23% > 3 Cockneys Zara 90p 19% | 3 Cockneys Zara 5/2 > 6 Hawkfield King 11/8 > 1 Hawkfield Kopek 6/5F | ❌ | ✅ |
| 16:09 Sunderland R6 | D5 261m | 4 Pomba Pauline 129p 39% > 1 Fruity Dazzler 106p 25% > 2 Kilara Majeste 83p 16% | 4 Pomba Pauline 2/5F > 1 Fruity Dazzler 10/3 > 2 Kilara Majeste 11/2 | ✅ | ✅ |
| 16:16 Hove R7 | A1 500m | 2 Azura Star 120p 33% > 1 Imagine If 95p 20% > 4 Signet Force 91p 19% | 6 Montalto Ranger 11/2 > 4 Signet Force 3/1 > 1 Imagine If 9/4 | ❌ | ❌ |
| 16:18 Valley R9 | D3 260m | 5 Baggios Gizmo 113p 30% > 3 Tiny Dancer 102p 24% > 2 Lucky Luciano 102p 24% | 5 Baggios Gizmo 4/5F > 4 Loughiney Magic 3/1 > 1 Crokers Anton 10/1 | ✅ | ✅ |
| 16:22 Newcastle R7 | A7 480m | 6 Swift Leon 95p 22% > 2 Stormy Mbappe 88p 19% > 3 Crooks Fearghal 83p 17% | 6 Swift Leon 9/4 > 5 Grouchos Sinatra 7/4F > 1 Shorten The Tale 4/1 | ✅ | ✅ |
| 16:26 Doncaster R7 | D3 275m | 3 Theresas Diamond 97p 24% > 5 Easy Find 90p 20% > 4 Sparta Knight 87p 19% | 3 Theresas Diamond 5/6F > 2 Cockneys Elsa 9/2 > 4 Sparta Knight 7/1 | ✅ | ✅ |
| 16:28 Sunderland R7 | A2 450m | 1 Lady Miami 118p 32% > 3 Knockduff Boss 94p 20% > 2 Kippers Puma 92p 19% | 1 Lady Miami 13/8 > 2 Kippers Puma 8/1 > 3 Knockduff Boss 5/4F | ✅ | ✅ |
| 16:34 Hove R8 | A11 500m | 1 Fauna Rae 103p 31% > 3 Killeacle Nicky 87p 22% > 2 Chisem Mayura 85p 22% | 6 Gun Maker 9/4 > 1 Fauna Rae 2/1 > 4 Hazelhill Omen 20/1 | ❌ | ❌ |
| 16:44 Doncaster R8 | D2 275m | 6 Hollyhill Ciara 122p 34% > 1 Corcass Moll 98p 21% > 3 Hasty Sheila 83p 16% | 2 Knockrour Fly 15/8 > 4 Jazza Darcy 5/1 > 6 Hollyhill Ciara 5/4F | ❌ | ❌ |
| 16:47 Sunderland R8 | A6 450m | 3 Drish River 119p 32% > 5 Ruadhans Hope 95p 20% > 2 Donegal Cashout 82p 15% | 6 Gemmas Hope 9/1 > 3 Drish River 10/3 > 5 Ruadhans Hope 3/1 | ❌ | ❌ |
| 16:53 Hove R9 | A3 500m | 4 Jackpot Mpressiv 118p 33% > 1 Mertonaby Gigi 108p 27% > 6 Punkrock Mercury 81p 16% | 4 Jackpot Mpressiv 6/4F > 1 Mertonaby Gigi 9/4 > 6 Punkrock Mercury 5/1 | ✅ | ✅ |
| 16:59 Newcastle R9 | A6 480m | 4 Highview Evie 114p 30% > 5 Hurry Up Ivy 79p 15% > 1 Midtown Romeo 79p 15% | 1 Midtown Romeo 7/1 > 4 Highview Evie 10/3 > 6 Droopys Hanora 8/1 | ❌ | ✅ |
| 17:03 Doncaster R9 | D2 275m | 2 Canya Tick 132p 48% > 1 Maybe Sydney 102p 27% > 5 Natural Clover 82p 18% | 2 Canya Tick 11/10F > 3 Portora Gold 7/1 > 4 Away With Ya 5/1 | ✅ | ✅ |
| 17:06 Sunderland R9 | A3 450m | 4 Kilara Blush 117p 31% > 5 Boom Boom Kenny 116p 30% > 3 Hollyhill Milly 92p 19% | 5 Boom Boom Kenny 7/4F > 2 Linton Ralph 5/1 > 1 Mid Tipp Jacko 6/1 | ❌ | ✅ |
| 17:12 Hove R10 | A3 500m | 3 Raffs Den 132p 40% > 6 Kamikaze Cowgirl 109p 25% > 4 Yougo Finn 73p 13% | 3 Raffs Den 5/4F > 1 Isabellas Bullet 13/8 > 2 Waste House Cyan 10/1 | ✅ | ✅ |
| 17:18 Newcastle R10 | A4 480m | 6 Canny Smokey 116p 28% > 4 Hollywell Candy 106p 23% > 5 Don Pawblo 98p 20% | 6 Canny Smokey 10/3 > 2 Churro 4/1 > 5 Don Pawblo 9/4F | ✅ | ✅ |
| 17:21 Doncaster R10 | D2 275m | 1 Favourite Place 98p 22% > 6 Lily Sixtyeight 97p 22% > 4 Shackelton Ace 90p 19% | 4 Shackelton Ace 6/5F > 2 Nothing In Ya 11/2 > 3 Blackshore 4/1 | ❌ | ✅ |
| 17:24 Sunderland R10 | A4 450m | 2 Hands Off Enda 122p 36% > 1 Thorntree Askim 104p 25% > 4 Sober Ace 84p 17% | 1 Thorntree Askim 5/2C > 3 Liberty Jess 7/2 > 5 Curraghmorekid 5/2C | ❌ | ✅ |
| 17:31 Hove R11 | A4 500m | 3 Wee Miss Badger 117p 31% > 4 Marvellous Mabel 109p 26% > 6 Kerrs Apex 102p 23% | 3 Wee Miss Badger 4/6F > 2 Fabulous Opera 5/1 > 6 Kerrs Apex 3/1 | ✅ | ✅ |
| 17:34 Harlow R15 | D5 238m | 3 Burgess Doireann 110p 30% > 1 Derry Rebel 97p 23% > 2 Toker Havana 86p 19% | 2 Toker Havana 6/5F > 1 Derry Rebel 9/4 > 4 Yo Hunter 6/1 | ❌ | ✅ |
| 17:37 Newcastle R11 | A5 480m | 3 Highview Bella 103p 22% > 4 Alnwick Ava 102p 22% > 1 Howay The Lasses 90p 17% | 3 Highview Bella 11/10F > 5 Romeo Justice 8/1 > 6 Joannes Hope 17/2 | ✅ | ✅ |
| 17:39 Doncaster R11 | D4 275m | 5 Cockneys Cosma 126p 31% > 4 Cockneychampagne 121p 28% > 3 Tommys Handful 92p 16% | 4 Cockneychampagne 4/5F > 3 Tommys Handful 15/8 > 5 Cockneys Cosma 5/2 | ❌ | ✅ |
| 17:43 Sunderland R11 | A7 450m | 2 Harlequin Ada 106p 26% > 4 Neon Extreme 97p 22% > 6 Mikeyknowsbest 94p 20% | 1 Marinas Calgary 17/2 > 2 Harlequin Ada 2/1 > 4 Neon Extreme 13/8F | ❌ | ❌ |
| 17:49 Hove R12 | A2 500m | 2 Jackpot Blue 109p 24% > 5 Kamikaze Star 104p 21% > 1 Droopys Sense 100p 20% | 1 Droopys Sense 7/4 > 2 Jackpot Blue 3/1 > 4 Hello Maggie 13/8F | ❌ | ✅ |
| 17:51 Harlow R16 | D4 238m | 3 Brandywell King 132p 42% > 2 Savana Ohmy Jo 98p 21% > 5 Plaza Bruno 86p 16% | 5 Plaza Bruno 5/1 > 1 Fastlane Lilly 8/1 > 2 Savana Ohmy Jo 9/4 | ❌ | ✅ |
| 17:54 Doncaster R12 | D3 275m | 3 Duggies Donny 121p 32% > 4 Cockneys Shiloh 104p 23% > 2 Tasmanian Devil 102p 22% | 4 Cockneys Shiloh 5/4F > 5 Cockneyalfitness 8/1 > 3 Duggies Donny 9/4 | ❌ | ✅ |
| 17:56 Newcastle R12 | A8 480m | 2 Alnwick Tommy 108p 28% > 4 Howay Neymar 91p 20% > 5 Alnwick Kelly 80p 16% | 3 Johnny Chase 9/4 > 2 Alnwick Tommy 13/2 > 5 Alnwick Kelly 13/2 | ❌ | ❌ |
| 18:02 Sunderland R12 | A5 450m | 4 Whitburnwarriors 107p 36% > 3 Aulton Susie 91p 26% > 6 Homework Diary 87p 24% | 3 Aulton Susie 10/1 > 4 Whitburnwarriors 9/2 > 1 Noirs Rita 6/5F | ❌ | ✅ |
| 18:11 Harlow R17 | A7 415m | 5 Hollywood Jive 109p 48% > 1 Kilgarran Rub 83p 29% > 4 Knockdrinna Java 72p 23% | 6 Yo Rons Wrecker 7/1 > 3 Savana Beth 4/6F > 4 Knockdrinna Java 4/1 | ❌ | ❌ |
| 18:14 Yarmouth R1 | A4 462m | 5 Headford Rose 114p 37% > 4 Essjay Lola 97p 26% > 3 Hi Ricki 83p 20% | 4 Essjay Lola 6/5F > 1 Cape Bridge 13/2 > 2 Bruis Vapour 5/2 | ❌ | ✅ |
| 18:21 Mullingar R1 | A4 480m | 4 Home Chase 112p 26% > 6 Phoenix Duke 99p 20% > 3 Trapper Rose 92p 17% | 6 Phoenix Duke 7/4F > 4 Home Chase 3/1 > 3 Trapper Rose 6/1 | ❌ | ✅ |
| 18:26 Romford R1 | A12 400m | 5 Gosport Girl 116p 35% > 1 Burgess Sharon 89p 20% > 2 Pantone Alley 81p 17% | 5 Gosport Girl 5/4F > 1 Burgess Sharon 3/1 > 6 Rising Chimes (Res) 5/1 | ✅ | ✅ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:57 Kilkenny: previsto 4 Kiltegan Shiv (117p, perfil Trombador) · venceu 3 Chiltern Emmie · "fast away, always led"
- 11:04 Harlow: previsto 2 Burkos Destiny (99p, perfil Limpo) · venceu 1 Cofam Girl · "slow away, crowded second, led near line"
- 11:09 Nottingham: previsto 4 Ballinabola Mona (147p, perfil Irregular) · venceu 5 Salacres Nando · "led half, middle"
- 11:13 Kilkenny: previsto 6 Florican Bucko (116p, perfil Trombador) · venceu 1 Quattro Molly · "always led, clear run"
- 11:14 Kinsley: previsto 2 Hazelgrove Sara (128p, perfil Limpo) · venceu 6 Russanda Macho · ""
- 11:29 Kilkenny: previsto 3 Kilkenny Sam (114p, perfil Limpo) · venceu 1 Cushie Storm · "led second, clear run"
- 11:36 Monmore: previsto 2 Whisky Time (115p, perfil Irregular) · venceu 3 Dellser Milo · "middle, crowded first, led near line"
- 11:52 Monmore: previsto 5 Chilledout Chick (129p, perfil Limpo) · venceu 1 Ballymac Babe · "quick away, rails, always led"
- 12:12 Harlow: previsto 2 Maxgrove Diamond (112p, perfil Limpo) · venceu 4 Manic Monday · ""
- 12:20 Kinsley: previsto 1 A Lucky Tom (101p, perfil Irregular) · venceu 4 Swift Charlotte · ""
- 12:31 Nottingham: previsto 4 Juicy Fruity (114p, perfil Irregular) · venceu 5 Yoguartpotjohn · "crowded first, led fourth"
- 12:46 Harlow: previsto 2 Adamant Breeze (111p, perfil Limpo) · venceu 4 Dashgrove Razzle · ""
- 12:48 Nottingham: previsto 3 Springwood Frida (104p, perfil Limpo) · venceu 2 Elite Max · "led first, crowded run-in"
- 13:03 Harlow: previsto 3 Da Danna (101p, perfil Trombador) · venceu 4 Coolruss Izzy · "always led, wide second, middle"
- 13:16 Monmore: previsto 5 Darver Spark (117p, perfil Limpo) · venceu 1 Stonepark Chick · "early pace, rails, led second, held on"
- 13:26 Kinsley: previsto 6 Twoshookmen (122p, perfil Limpo) · venceu 1 Markstreet Barry · ""
- 13:37 Harlow: previsto 4 Moaning Tini (112p, perfil Limpo) · venceu 6 Tanvalley Robin · ""
- 13:41 Kinsley: previsto 6 Velvet Vicky (109p, perfil Limpo) · venceu 1 Millroad Fifi · "led from third"
- 13:49 Valley: previsto 4 Chadwell Emra (129p, perfil Trombador) · venceu 5 Swift Backround · "quick away, always led, wide"
- 13:54 Harlow: previsto 4 Rathmeehan Judi (108p, perfil Limpo) · venceu 3 Chelms Vickie · "challenged and forced to check fourth, led run-in"
- 14:03 Kilkenny: previsto 5 Bogger Jumbo (106p, perfil Limpo) · venceu 6 Radical Dapper · "always led, clear run"
- 14:08 Valley: previsto 3 Miss Ball (110p, perfil Limpo) · venceu 4 Slid John · ""
- 14:09 Nottingham: previsto 5 Clonlost Deedee (131p, perfil Limpo) · venceu 3 Crack On Sam · "led second, rails to middle"
- 14:23 Hove: previsto 1 Cloud Blue (113p, perfil Irregular) · venceu 6 Punkrock Inuendo · "wide, led run-in"
- 14:36 Sunderland: previsto 6 Autumn Meadow (126p, perfil Limpo) · venceu 3 Bawn Whisper · "middle, bumped first, led near line"
- 14:41 Hove: previsto 4 Mad To Run (110p, perfil Trombador) · venceu 2 Radical Kylian · "rails to middle, crowded first to first"
- 14:44 Valley: previsto 6 Memories Clash (117p, perfil Limpo) · venceu 4 Burkos Buster · "quick away, always led, middle to wide"
- 14:48 Newcastle: previsto 6 Crokers Luna (108p, perfil Limpo) · venceu 4 Shesatorment · "slow away, middle, led run-in"
- 15:38 Hove: previsto 4 Lemon Cliff (131p, perfil Trombador) · venceu 2 Alien Chieftan · "crowded second, challenged and crowded third to three-quarters, led run-in"
- 15:44 Newcastle: previsto 3 Mister Dipper (120p, perfil Irregular) · venceu 5 Swift Alma · "middle to wide, soon led"
- 15:49 Doncaster: previsto 2 Have You Heard (113p, perfil Limpo) · venceu 3 Ferryforth Axel · "middle to rails, challenged til led third"
- 16:07 Doncaster: previsto 5 Posh Scart (124p, perfil Limpo) · venceu 3 Cockneys Zara · "middle, challenged to led first to third, challenged til led fourth"
- 16:16 Hove: previsto 2 Azura Star (120p, perfil Irregular) · venceu 6 Montalto Ranger · "quick away, middle to wide, always led"
- 17:06 Sunderland: previsto 4 Kilara Blush (117p, perfil Irregular) · venceu 5 Boom Boom Kenny · "middle, led first"
- 17:21 Doncaster: previsto 1 Favourite Place (98p, perfil Limpo) · venceu 4 Shackelton Ace · ""
- 17:24 Sunderland: previsto 2 Hands Off Enda (122p, perfil Limpo) · venceu 1 Thorntree Askim · "rails to middle, led run up, bumped first"
- 17:34 Harlow: previsto 3 Burgess Doireann (110p, perfil Trombador) · venceu 2 Toker Havana · ""
- 17:51 Harlow: previsto 3 Brandywell King (132p, perfil Irregular) · venceu 5 Plaza Bruno · ""
- 18:11 Harlow: previsto 5 Hollywood Jive (109p, perfil Irregular) · venceu 6 Yo Rons Wrecker · "early pace, crowded and led run-in, wide"
- 18:14 Yarmouth: previsto 5 Headford Rose (114p, perfil Limpo) · venceu 4 Essjay Lola · "middle to wide, soon led"
