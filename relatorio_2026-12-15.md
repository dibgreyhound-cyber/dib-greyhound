# Relatório do dia 2026-12-15 — modelo novo-1i
Corridas analisadas: 37 · com resultado: 37 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **11/37 (30%)**
- Vencedor real estava no nosso top 3: **20/37 (54%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.65 de 3**
- Chance média que demos ao vencedor real: 20.2% (ao acaso seria ~17%) · log-loss 1.849 · Brier 0.842 (por corrida)
- Posição prevista do vencedor real: 1º: 11 · 2º: 5 · 3º: 4 · 4º: 7 · 5º: 9 · 6º: 1

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 23
- Favorito do mercado venceu: **12/23 (52%)** · nosso 1º venceu: **6/23 (26%)**
- Concordamos com o favorito em 8 corridas: venceu 4 (50%)
- Discordamos em 15: nosso 1º venceu 2 (13%) · o favorito venceu 8 (53%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-4.3** (-19%) · favorito **+4.5** (+20%) · só nas discordâncias **-7.0**
- Log-loss no vencedor (menor = melhor): modelo 1.911 · mercado 1.472
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 45 | 7.3% | 4 | 9% |
| 10–15% | 54 | 12.5% | 11 | 20% |
| 15–20% | 37 | 17.8% | 5 | 14% |
| 20–30% | 51 | 24.3% | 7 | 14% |
| 30–100% | 23 | 34.6% | 9 | 39% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 56.88 | 49.41 | +7.47 | 52.39 | 46.29 |
| mspt | 18.18 | 17.65 | +0.52 | 18.57 | 16.69 |
| brtpt | 1.73 | 1.80 | -0.07 | 1.86 | 1.75 |
| catpt | 11.36 | 11.88 | -0.52 | 12.10 | 11.65 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Limpo | 25 | 9 (36%) | 17 (68%) |
| Trombador | 10 | 1 (10%) | 6 (60%) |
| Irregular | 2 | 1 (50%) | 2 (100%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 32 | 18 | 1 | 64% |
| Pontos + Tempo concordam | 26 | 16 | 0 | 62% |
| Todos | 32 | 18 | 1 | 64% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 25 | 15 | 0 |
| 10 | 7 | 3 | 1 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 11:09 Newcastle | Padrão | 3 Santas Hurricane | 5 Lightfoot Lass | 81% | 9 | 5º | 3º | ❌ errou |
| 11:09 Newcastle | Padrão | 6 Alnwick River | 5 Lightfoot Lass | 80% | 9 | 1º | 3º | ✅ acertou |
| 11:09 Newcastle | Padrão | 3 Santas Hurricane | 1 Whitehills Magic | 67% | 10 | 5º | 2º | ❌ errou |
| 11:18 Sheffield | Padrão | 2 Chiltern Dreams | 6 Catunda Sniper | 83% | 9 | 1º | 5º | ✅ acertou |
| 11:34 Sheffield | Padrão | 1 Desconhecido | 4 Desconhecido | 79% | 9 | 2º | 4º | ✅ acertou |
| 11:34 Sheffield | Padrão | 3 Desconhecido | 5 Desconhecido | 69% | 9 | 1º | 5º | ✅ acertou |
| 11:34 Sheffield | Padrão | 1 Desconhecido | 6 Desconhecido | 56% | 10 | 2º | 6º | ✅ acertou |
| 11:43 Newcastle | Padrão | 6 Drombeg Nova | 5 Southwind Joy | 67% | 9 | 4º | 1º | ❌ errou |
| 11:43 Newcastle | Padrão | 3 A Bit Of Trudy | 5 Southwind Joy | 66% | 9 | 6º | 1º | ❌ errou |
| 11:45 Tralee | Padrão | 3 Steeple Rd Rhys | 2 Marlon Brandog | 55% | 9 | 2º | fora top3 | ✅ acertou |
| 12:09 Sheffield | Padrão | 5 Desconhecido | 4 Desconhecido | 70% | 9 | 3º | 6º | ✅ acertou |
| 12:09 Sheffield | Padrão | 6 Desconhecido | 1 Desconhecido | 69% | 9 | 4º | 2º | ❌ errou |
| 12:09 Sheffield | Padrão | 2 Desconhecido | 4 Desconhecido | 63% | 9 | 1º | 6º | ✅ acertou |
| 12:09 Sheffield | Padrão | 6 Desconhecido | 4 Desconhecido | 51% | 9 | 4º | 6º | ✅ acertou |
| 12:18 Newcastle | Padrão | 6 Desconhecido | 2 Desconhecido | 85% | 10 | 4º | 1º | ❌ errou |
| 12:18 Newcastle | Padrão | 5 Desconhecido | 2 Desconhecido | 79% | 9 | 2º | 1º | ❌ errou |
| 12:18 Newcastle | Padrão | 3 Desconhecido | 2 Desconhecido | 75% | 10 | 5º | 1º | ❌ errou |
| 12:26 Sheffield | Padrão | 3 Frantic Friday | 4 Conlig Boy | 62% | 9 | 2º | 4º | ✅ acertou |
| 12:26 Sheffield | Padrão | 5 Timeless Truth | 4 Conlig Boy | 55% | 9 | 3º | 4º | ✅ acertou |
| 12:42 Sheffield | Padrão | 4 Desconhecido | 2 Desconhecido | 85% | 9 | 1º | 2º | ✅ acertou |
| 12:42 Sheffield | Padrão | 6 Desconhecido | 2 Desconhecido | 77% | 9 | 3º | 2º | ❌ errou |
| 12:51 Newcastle | Padrão | 3 Desconhecido | 6 Desconhecido | 58% | 9 | 5º | 1º | ❌ errou |
| 12:59 Sheffield | Padrão | 6 Muldona Diamond | 1 Drumdoit Rosie | 81% | 9 | 2º | 4º | ✅ acertou |
| 13:12 Tralee | Padrão | 3 Outer Banks | 1 Riverfield Best | 84% | 9 | 1º | fora top3 | ✅ acertou |
| 13:12 Tralee | Padrão | 3 Outer Banks | 4 Jasons Hope | 65% | 9 | 1º | 2º | ✅ acertou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 2 Desconhecido | 79% | 9 | 2º | 3º | ✅ acertou |
| 13:17 Sheffield | Padrão | 3 Desconhecido | 2 Desconhecido | 71% | 9 | 4º | 3º | ❌ errou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 3 Desconhecido | 61% | 9 | 2º | 4º | ✅ acertou |
| 13:17 Sheffield | Padrão | 6 Desconhecido | 2 Desconhecido | 58% | 9 | 5º | 3º | ❌ errou |
| 13:17 Sheffield | Padrão | 1 Desconhecido | 5 Desconhecido | 58% | 9 | 2º | 1º | ❌ errou |
| 13:26 Newcastle | Padrão | 1 Desconhecido | 4 Desconhecido | 56% | 9 | 1º | 4º | ✅ acertou |
| 13:29 Tralee | Padrão | 6 Flashing Inferno | 4 Dark Princess | 79% | 10 | fora top3 | fora top3 | — |
| 13:49 Valley | Padrão | 1 Desconhecido | 2 Desconhecido | 84% | 10 | 2º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 3 Desconhecido | 2 Desconhecido | 82% | 10 | 1º | 4º | ✅ acertou |
| 13:49 Valley | Padrão | 4 Desconhecido | 2 Desconhecido | 64% | 10 | 3º | 4º | ✅ acertou |
| 13:51 Sheffield | Padrão | 1 Catunda Sydney | 6 Easy Next One | 60% | 9 | 2º | fora top3 | ✅ acertou |
| 13:59 Newcastle | Padrão | 3 Blackhouse Bolt | 6 Swift Hairy | 68% | 9 | 4º | 2º | ❌ errou |
| 13:59 Newcastle | Padrão | 5 Wraysbury Artist | 6 Swift Hairy | 50% | 9 | 5º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 6 Tri Bella | 4 Ballyhealy Zip | 82% | 9 | 5º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 4 Ballyhealy Zip | 82% | 10 | 1º | 2º | ✅ acertou |
| 14:08 Valley | Padrão | 1 Crokers Sun | 4 Ballyhealy Zip | 81% | 9 | 3º | 2º | ❌ errou |
| 14:08 Valley | Padrão | 2 Random Vicky | 3 Hawkfield Jackie | 81% | 9 | 4º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 6 Tri Bella | 3 Hawkfield Jackie | 72% | 9 | 5º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 3 Hawkfield Jackie | 72% | 9 | 1º | 6º | ✅ acertou |
| 14:08 Valley | Padrão | 5 Swift Kimberely | 1 Crokers Sun | 51% | 9 | 1º | 3º | ✅ acertou |
| 14:14 Newcastle | Padrão | 6 Crokers Mimi | 3 Stormy Vegas | 75% | 9 | 1º | 6º | ✅ acertou |
| 14:14 Newcastle | Padrão | 6 Crokers Mimi | 2 Blackhouse Silly | 73% | 10 | 1º | 4º | ✅ acertou |
| 14:14 Newcastle | Padrão | 5 Five Alley Macy | 3 Stormy Vegas | 61% | 9 | 3º | 6º | ✅ acertou |
| 14:23 Romford | Padrão | 3 Jan Jan | 1 Bloos Mr Maguire | 75% | 9 | 2º | 1º | ❌ errou |
| 14:26 Valley | Padrão | 4 Hawkfield Elvis | 2 Ashway Granite | 68% | 10 | 1º | 2º | ✅ acertou |
| 14:26 Valley | Padrão | 4 Hawkfield Elvis | 1 Da Pickpocket | 59% | 9 | 1º | fora top3 | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 15/37

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Monmore | 1 | 0 (0%) | 0 (0%) |
| Newcastle | 9 | 3 (33%) | 5 (56%) |
| Romford | 1 | 0 (0%) | 0 (0%) |
| Sheffield | 12 | 3 (25%) | 7 (58%) |
| Tralee | 11 | 4 (36%) | 5 (45%) |
| Valley | 3 | 1 (33%) | 3 (100%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 260 | 2 | 0 (0%) | 2 (100%) |
| 264 | 1 | 0 (0%) | 0 (0%) |
| 280 | 4 | 1 (25%) | 3 (75%) |
| 400 | 1 | 0 (0%) | 0 (0%) |
| 460 | 1 | 1 (100%) | 1 (100%) |
| 480 | 20 | 7 (35%) | 10 (50%) |
| 500 | 8 | 2 (25%) | 4 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 101 (0%)
  - médio: 0 de 62 (0%)
  - alto: 0 de 6 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 11:01 Sheffield R1 | A7 500m | 6 Desconhecido 100p 25% > 1 Desconhecido 96p 23% > 5 Desconhecido 86p 19% | 3 Coleridge Waves 3/1 > 1 Slippy Shane 5/2 > 4 Cloondarone Luna 4/1 | ❌ | ❌ |
| 11:09 Newcastle R1 | A4 480m | 3 Santas Hurricane 110p 28% > 6 Alnwick River 106p 26% > 4 Alnwick Hawk 104p 25% | 6 Alnwick River 7/4F > 1 Whitehills Magic 9/2 > 5 Lightfoot Lass (Res) 9/2 | ❌ | ✅ |
| 11:13 Tralee R1 | A6 480m | 4 Desconhecido 118p 32% > 1 Desconhecido 101p 22% > 3 Desconhecido 84p 16% | 4 Maglass Ranger 6/5F > 5 Stayaway Jack 3/1 > 1 Gentle Winnie 10/1 | ✅ | ✅ |
| 11:18 Sheffield R2 | D4 280m | 1 Battstreet Rebel 130p 32% > 2 Chiltern Dreams 122p 27% > 5 Nathans Jet 112p 22% | 2 Chiltern Dreams 9/2 > 1 Battstreet Rebel 6/5F > 3 Thee Quiet Man 7/1 | ❌ | ✅ |
| 11:29 Tralee R2 | A7 480m | 6 Desconhecido 93p 22% > 4 Desconhecido 92p 21% > 1 Desconhecido 85p 19% | 5 Glenvale Zach 9/4 > 2 Feohanagh Fiona 5/2 > 6 Millridge Mick 4/1 | ❌ | ❌ |
| 11:34 Sheffield R3 | A2 500m | 1 Desconhecido 123p 31% > 6 Desconhecido 111p 24% > 2 Desconhecido 99p 19% | 3 Proud Trend 11/2 > 1 Thats Mikeys 2/1 > 2 Constant Coco 11/2 | ❌ | ❌ |
| 11:43 Newcastle R3 | A7 480m | 2 Alnwick Orbit 116p 34% > 6 Drombeg Nova 95p 23% > 3 A Bit Of Trudy 94p 22% | 5 Southwind Joy EvsF > 2 Alnwick Orbit 15/8 > 1 Whitehills Ted 10/1 | ❌ | ❌ |
| 11:45 Tralee R3 | A3 480m | 4 Tanvalley Black 135p 36% > 1 Rosstemple Orio 115p 24% > 6 Carmac Leo 85p 13% | 4 Tanvalley Black 5/2 > 3 Steeple Rd Rhys 4/1 > 6 Carmac Leo 7/2 | ✅ | ✅ |
| 11:52 Sheffield R4 | D3 280m | 6 Desconhecido 120p 32% > 2 Desconhecido 94p 19% > 5 Desconhecido 81p 15% | 5 Rathronan Ida 8/1 > 6 Queen Farrah 10/11F > 1 Freedom Layla 10/1 | ❌ | ✅ |
| 12:04 Tralee R4 | A2 480m | 3 Savage Girl 127p 32% > 4 Shronedraugh Jim 99p 18% > 5 Bowies Choice 97p 17% | 2 Killahan Colin 4/1 > 1 Loher Tiger 5/1 > 6 Millridge Lily 9/2 | ❌ | ❌ |
| 12:09 Sheffield R5 | A4 500m | 5 Desconhecido 120p 36% > 2 Desconhecido 104p 26% > 6 Desconhecido 79p 16% | 2 Another Syd 11/10F > 1 Legsintheair 4/1 > 5 Feora Cora 5/1 | ❌ | ✅ |
| 12:18 Newcastle R5 | A6 480m | 6 Desconhecido 117p 30% > 4 Desconhecido 100p 22% > 5 Desconhecido 95p 20% | 2 Billys Baker 9/1 > 5 Vote For Amber 4/1 > 1 Fabulous Sakura 9/4F | ❌ | ❌ |
| 12:21 Tralee R5 | A4 480m | 2 Desconhecido 112p 27% > 5 Desconhecido 103p 23% > 4 Desconhecido 91p 18% | 4 Glory Dan 11/4 > 5 Hanover Hellboy 11/4 > 1 Fagans Wildcat 7/1 | ❌ | ✅ |
| 12:26 Sheffield R6 | A6 500m | 3 Frantic Friday 112p 37% > 5 Timeless Truth 99p 28% > 4 Conlig Boy 88p 23% | 1 Easy Bucks 4/6F > 3 Frantic Friday 4/1 > 5 Timeless Truth 16/1 | ❌ | ❌ |
| 12:38 Tralee R6 | A5 480m | 5 Desconhecido 99p 23% > 6 Desconhecido 98p 22% > 1 Desconhecido 94p 21% | 5 Muingwee Jenny 5/2 > 2 Torn Apart 11/2 > 1 Carmac Prince 15/8F | ✅ | ✅ |
| 12:42 Sheffield R7 | A5 500m | 4 Desconhecido 128p 49% > 6 Desconhecido 102p 29% > 1 Desconhecido 65p 14% | 4 Pennys Oya 8/11F > 2 Chiltern Truffle 13/2 > 6 Swift Step 4/1 | ✅ | ✅ |
| 12:51 Newcastle R7 | A6 480m | 4 Desconhecido 107p 28% > 3 Desconhecido 94p 22% > 6 Desconhecido 78p 15% | 6 Swift Enjoy 5/1 > 4 Five Alley Luna 9/4 > 1 Swift Frills 6/5F | ❌ | ✅ |
| 12:54 Tralee R7 | A1 480m | 5 Desconhecido 113p 26% > 3 Desconhecido 112p 25% > 6 Desconhecido 90p 16% | 1 Gleneffy Mary 7/2 > 2 Steeple Rd Una 10/3 > 6 Millridge Sam 11/4 | ❌ | ❌ |
| 12:59 Sheffield R8 | D2 280m | 6 Muldona Diamond 130p 39% > 4 Drumdoit Bono 103p 23% > 2 Gwladys Queen 101p 22% | 3 Colliers Bucholz 2/1 > 6 Muldona Diamond 7/4F > 4 Drumdoit Bono 7/2 | ❌ | ❌ |
| 13:08 Newcastle R8 | A8 480m | 4 Desconhecido 101p 26% > 6 Desconhecido 99p 25% > 1 Desconhecido 93p 22% | 4 Alnwick Legend 13/8F > 3 Bushfire Jack 7/1 > 5 Solway Bluebell 5/2 | ✅ | ✅ |
| 13:12 Tralee R8 | A5 480m | 3 Outer Banks 131p 34% > 2 Loher Mabey 111p 23% > 4 Jasons Hope 100p 18% | 3 Outer Banks 5/2 > 4 Jasons Hope 4/1 > 2 Loher Mabey 5/2 | ✅ | ✅ |
| 13:17 Sheffield R9 | A6 500m | 1 Desconhecido 118p 32% > 5 Desconhecido 101p 23% > 3 Desconhecido 96p 20% | 5 Easy Mix 2/1F > 1 Text Roisin 5/2 > 2 Petite Pippa 9/2 | ❌ | ✅ |
| 13:26 Newcastle R9 | A5 480m | 6 Desconhecido 96p 23% > 5 Desconhecido 90p 20% > 3 Desconhecido 84p 18% | 1 Wraysbury Orchid 9/4 > 3 Canny Smiler 8/1 > 2 Jacktavern Jax 7/2 | ❌ | ❌ |
| 13:29 Tralee R9 | A4 480m | 6 Flashing Inferno 112p 27% > 1 Headleys Harry 96p 20% > 5 Steeple Rd Hope 87p 17% | 2 Oak Choice 9/2 > 5 Steeple Rd Hope 2/1 > 3 Labana Jet 9/2 | ❌ | ❌ |
| 13:33 Sheffield R10 | D3 280m | 4 Killeacle Heidi 139p 38% > 5 Vegas Maggie 114p 23% > 1 Speck Of Light 78p 11% | 4 Killeacle Heidi 5/2J > 3 Inca Willow 5/2J > 1 Speck Of Light 13/2 | ✅ | ✅ |
| 13:42 Newcastle R10 | A5 480m | 5 Desconhecido 129p 38% > 2 Desconhecido 80p 14% > 6 Desconhecido 77p 14% | 3 Freedom Kestrel 11/10F > 1 Private Express 11/1 > 2 Dawncourt Storm 10/3 | ❌ | ❌ |
| 13:47 Tralee R10 | A3 480m | 6 Woman In Love 119p 30% > 5 Hellroad My One 96p 19% > 2 Maglass Lady 88p 16% | 1 Quiet Consort 4/1 > 3 Toremore Fortune 11/2 > 2 Maglass Lady 4/1 | ❌ | ❌ |
| 13:49 Valley R1 | D6 260m | 1 Desconhecido 119p 35% > 3 Desconhecido 112p 31% > 5 Desconhecido 75p 15% | 3 Hawkfield Ellie 8/13F > 1 Indian Night 3/1 > 4 Coolree Blue 2/1 | ❌ | ✅ |
| 13:51 Sheffield R11 | A3 500m | 1 Catunda Sydney 123p 30% > 6 Easy Next One 104p 20% > 4 Avongate Flare 103p 20% | 5 A Fine Time 7/1 > 1 Catunda Sydney 11/8F > 4 Avongate Flare 11/4 | ❌ | ❌ |
| 13:59 Newcastle R11 | A9 480m | 1 Coppice Cochise 96p 23% > 3 Blackhouse Bolt 94p 23% > 2 Puckane Light 78p 17% | 1 Coppice Cochise 5/2 > 6 Swift Hairy 11/1 > 2 Puckane Light 7/2 | ✅ | ✅ |
| 14:03 Tralee R11 | A5 480m | 6 Stayaway Meryl 125p 33% > 5 Millridge Athena 109p 24% > 1 Courancove Moll 78p 13% | 3 Slanan Dream 4/1 > 1 Courancove Moll 9/2 > 2 Abbey Violet 10/1 | ❌ | ❌ |
| 14:07 Sheffield R12 | A3 500m | 1 Ballymac Lulamba 119p 32% > 5 Avongate Gloss 110p 27% > 2 Coleridge Jet 93p 19% | 1 Ballymac Lulamba 15/8F > 3 Tullymurry Sioux 9/4 > 2 Coleridge Jet 3/1 | ✅ | ✅ |
| 14:08 Valley R2 | D2 260m | 2 Random Vicky 129p 31% > 6 Tri Bella 106p 20% > 5 Swift Kimberely 105p 19% | 5 Swift Kimberely 8/15F > 4 Ballyhealy Zip 20/1 > 1 Crokers Sun 7/1 | ❌ | ✅ |
| 14:14 Newcastle R12 | A7 480m | 6 Crokers Mimi 122p 35% > 5 Five Alley Macy 91p 19% > 1 Howtimeflys 80p 15% | 6 Crokers Mimi 7/2 > 1 Howtimeflys 10/3 > 5 Five Alley Macy 9/4F | ✅ | ✅ |
| 14:23 Romford R1 | A5 400m | 3 Jan Jan 104p 26% > 4 Ballymac Agatha 90p 20% > 2 Dellser Clara 89p 19% | 1 Bloos Mr Maguire 11/1 > 3 Jan Jan 4/1 > 4 Ballymac Agatha 6/4F | ❌ | ❌ |
| 14:26 Valley R3 | A5 460m | 4 Hawkfield Elvis 125p 37% > 1 Da Pickpocket 108p 26% > 2 Ashway Granite 87p 17% | 4 Hawkfield Elvis 2/1 > 2 Ashway Granite 9/2 | ✅ | ✅ |
| 14:31 Monmore R1 | D2 264m | 4 Desconhecido 105p 29% > 2 Desconhecido 96p 24% > 3 Desconhecido 89p 21% | 1 Blu Bert 4/1 > 2 No Step Back 11/10F > 4 Mactwins 5/1 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 11:01 Sheffield: previsto 6 Desconhecido (100p, perfil Limpo) · venceu 3 Coleridge Waves · "crowded run-up and second, led from three-quarters"
- 11:09 Newcastle: previsto 3 Santas Hurricane (110p, perfil Trombador) · venceu 6 Alnwick River · "slow away, wide, led near line"
- 12:04 Tralee: previsto 3 Savage Girl (127p, perfil Trombador) · venceu 2 Killahan Colin · ""
- 12:18 Newcastle: previsto 6 Desconhecido (117p, perfil Limpo) · venceu 2 Billys Baker · "early pace, led quarter"
- 12:21 Tralee: previsto 2 Desconhecido (112p, perfil Trombador) · venceu 4 Glory Dan · ""
- 12:54 Tralee: previsto 5 Desconhecido (113p, perfil Limpo) · venceu 1 Gleneffy Mary · ""
- 13:26 Newcastle: previsto 6 Desconhecido (96p, perfil Limpo) · venceu 1 Wraysbury Orchid · "quick away, rails, always led"
- 13:29 Tralee: previsto 6 Flashing Inferno (112p, perfil Limpo) · venceu 2 Oak Choice · ""
- 13:42 Newcastle: previsto 5 Desconhecido (129p, perfil Limpo) · venceu 3 Freedom Kestrel · "crowded quarter, led run-in"
- 13:47 Tralee: previsto 6 Woman In Love (119p, perfil Limpo) · venceu 1 Quiet Consort · ""
- 14:03 Tralee: previsto 6 Stayaway Meryl (125p, perfil Trombador) · venceu 3 Slanan Dream · ""
- 14:08 Valley: previsto 2 Random Vicky (129p, perfil Limpo) · venceu 5 Swift Kimberely · ""
