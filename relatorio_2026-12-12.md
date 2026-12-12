# Relatório do dia 2026-12-12 — modelo novo-1i
Corridas analisadas: 21 · com resultado: 21 · sem resultado: 0
(O site só entrega o top 3 de cada corrida; posições 4–6 são desconhecidas. Análise feita só com corridas anteriores ao dia.)

## 1. Vencedor e top 3
- Nosso 1º colocado venceu: **3/21 (14%)**
- Vencedor real estava no nosso top 3: **12/21 (57%)**
- Média de galgos do nosso top 3 que ficaram no top 3 real: **1.90 de 3**
- Chance média que demos ao vencedor real: 17.5% (ao acaso seria ~17%) · log-loss 2.039 · Brier 0.914 (por corrida)
- Posição prevista do vencedor real: 1º: 3 · 2º: 6 · 3º: 3 · 4º: 3 · 5º: 3 · 6º: 3

## 1b. Modelo × mercado (SP, odds de partida)
Corridas com SP completo: 17
- Favorito do mercado venceu: **3/17 (18%)** · nosso 1º venceu: **3/17 (18%)**
- Concordamos com o favorito em 6 corridas: venceu 1 (17%)
- Discordamos em 11: nosso 1º venceu 2 (18%) · o favorito venceu 2 (18%)
- Lucro por 1 unidade apostada em cada corrida, ao SP: nosso 1º **-6.3** (-37%) · favorito **-10.9** (-64%) · só nas discordâncias **-2.7**
- Log-loss no vencedor (menor = melhor): modelo 1.814 · mercado 1.620
- (Amostra pequena engana: só dá para concluir com algumas centenas de corridas.)

## 2. Calibração da chance de vitória (todos os galgos)
| Faixa de chance | Galgos | Chance média prevista | Venceram | Taxa real |
|---|---|---|---|---|
| 0–10% | 20 | 7.9% | 3 | 15% |
| 10–15% | 24 | 12.7% | 4 | 17% |
| 15–20% | 30 | 17.6% | 5 | 17% |
| 20–30% | 21 | 23.7% | 5 | 24% |
| 30–100% | 13 | 39.3% | 3 | 23% |

## 3. Critérios: pontos do vencedor real × média do campo (quanto maior a diferença, mais o critério ajudou)
| Critério | Vencedor | Campo | Diferença | Top 3 real | Fora do top 3 (previstos) |
|---|---|---|---|---|---|
| vel | 46.97 | 45.08 | +1.88 | 50.02 | 39.72 |
| catpt | 12.00 | 10.96 | +1.03 | 11.70 | 10.16 |
| brtpt | 4.14 | 3.30 | +0.85 | 3.71 | 2.84 |
| mspt | 17.26 | 16.49 | +0.77 | 16.43 | 16.55 |
(Diferença perto de 0 ou negativa = critério não separou o vencedor do campo hoje; precisa de muitas corridas para concluir algo.)

## 4. Perfil do nosso 1º colocado
| Perfil | Corridas | Venceu | Top 3 |
|---|---|---|---|
| Irregular | 6 | 0 (0%) | 5 (83%) |
| Sem dados | 1 | 0 (0%) | 1 (100%) |
| Limpo | 11 | 3 (27%) | 8 (73%) |
| Trombador | 3 | 0 (0%) | 2 (67%) |

## 5. AvBs
| Tipo | Acertos | Erros | Indefinidos | Acerto |
|---|---|---|---|---|
| ⭐ Forte | 0 | 0 | 0 | - |
| Padrão | 19 | 3 | 0 | 86% |
| Pontos + Tempo concordam | 16 | 3 | 0 | 84% |
| Todos | 19 | 3 | 0 | 86% |

Por nº de critérios cumpridos:
| Critérios | Acertos | Erros | Indefinidos |
|---|---|---|---|
| 9 | 11 | 3 | 0 |
| 10 | 8 | 0 | 0 |
(Indefinido = os dois galgos ficaram fora do top 3, o site não informa quem ficou à frente.)

| Corrida | Tipo | Vencedor (V) | Desafiante (D) | Chance | Crit. | V real | D real | Resultado |
|---|---|---|---|---|---|---|---|---|
| 10:26 Thurles | Padrão | 1 Dafairatshinrone | 4 Botswana Jewel | 70% | 9 | 1º | 3º | ✅ acertou |
| 10:26 Thurles | Padrão | 1 Dafairatshinrone | 5 Cabra Flash | 66% | 10 | 1º | 6º | ✅ acertou |
| 10:26 Thurles | Padrão | 2 Millsy | 4 Botswana Jewel | 59% | 9 | 5º | 3º | ❌ errou |
| 10:26 Thurles | Padrão | 2 Millsy | 5 Cabra Flash | 54% | 9 | 5º | 6º | ✅ acertou |
| 10:32 Doncaster | Padrão | 4 Busy Cailin | 6 Keefill Bandit | 64% | 10 | 5º | 6º | ✅ acertou |
| 10:32 Doncaster | Padrão | 5 Redbrick Beckham | 6 Keefill Bandit | 52% | 9 | 3º | 6º | ✅ acertou |
| 10:41 Thurles | Padrão | 6 Rathfalla Salah | 1 Tonagha Scally | 77% | 9 | 1º | 6º | ✅ acertou |
| 10:41 Thurles | Padrão | 2 Bull Run Buggy | 1 Tonagha Scally | 73% | 10 | 2º | 6º | ✅ acertou |
| 10:57 Thurles | Padrão | 1 Too Easy | 2 Tonagha Cabra | 85% | 10 | 2º | 3º | ✅ acertou |
| 10:57 Thurles | Padrão | 1 Too Easy | 5 Rosmult Shorty | 80% | 9 | 2º | 5º | ✅ acertou |
| 10:57 Thurles | Padrão | 4 Cabra Rambo | 5 Rosmult Shorty | 71% | 9 | 6º | 5º | ❌ errou |
| 11:34 Monmore | Padrão | 5 Green Road | 6 Winterfield Star | 78% | 9 | 1º | 4º | ✅ acertou |
| 11:34 Monmore | Padrão | 5 Green Road | 2 Dashgrove Posh | 72% | 9 | 1º | 6º | ✅ acertou |
| 11:34 Monmore | Padrão | 5 Green Road | 3 Tickets Bang | 65% | 10 | 1º | 5º | ✅ acertou |
| 11:34 Monmore | Padrão | 1 Blessed Star | 2 Dashgrove Posh | 59% | 9 | 2º | 6º | ✅ acertou |
| 11:38 Doncaster | Padrão | 1 Pulleen Princess | 2 Abigail Surprise | 74% | 10 | 3º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 5 Droopys Podium | 2 Abigail Surprise | 64% | 9 | 1º | 5º | ✅ acertou |
| 11:38 Doncaster | Padrão | 3 Zari Sam | 2 Abigail Surprise | 59% | 10 | 4º | 5º | ✅ acertou |
| 11:43 Romford | Padrão | 3 Bedrock Pearl | 4 Icecool Pestana | 79% | 9 | 2º | 4º | ✅ acertou |
| 11:45 Thurles | Padrão | 3 Cabra Keiser | 2 Cash Out Lad | 76% | 9 | 2º | 1º | ❌ errou |
| 11:52 Monmore | Padrão | 6 Aero Whisper | 5 Soap Box Surfer | 73% | 10 | 1º | 4º | ✅ acertou |
| 11:52 Monmore | Padrão | 6 Aero Whisper | 1 Rosshill Tina | 64% | 9 | 1º | 6º | ✅ acertou |

Corridas com resultado e sem nenhum AvB aprovado: 12/21

## 6a. Por pista
| Pista | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| Doncaster | 6 | 0 (0%) | 3 (50%) |
| Monmore | 4 | 2 (50%) | 4 (100%) |
| Romford | 3 | 0 (0%) | 2 (67%) |
| Thurles | 8 | 1 (12%) | 3 (38%) |

## 6b. Por distância
| Distância | Corridas | 1º previsto venceu | Vencedor no top 3 previsto |
|---|---|---|---|
| 264 | 2 | 0 (0%) | 2 (100%) |
| 275 | 2 | 0 (0%) | 0 (0%) |
| 400 | 3 | 0 (0%) | 2 (67%) |
| 450 | 4 | 0 (0%) | 3 (75%) |
| 480 | 10 | 3 (30%) | 5 (50%) |

## 6c. Leitura da corrida × realidade (largada, trilho, trânsito)
- Risco de trânsito previsto × trânsito real (galgos com Crd/Bmp/Blk/Fcd/Imp etc. no comentário da corrida):
  - baixo: 0 de 76 (0%)
  - médio: 0 de 29 (0%)
  - alto: 0 de 1 (0%)

## 7. Corrida a corrida
| Corrida | Classe/Dist | Previsto (trap nome pts chance) | Real (trap nome SP) | 1º ok | Vencedor no top 3 |
|---|---|---|---|---|---|
| 09:45 Thurles R1 | A6 480m | 3 Bandit Maggie 118p 68% > 2 Gealltanas Alex 79p 32% > 1 Gediminas 0p 0% | 2 Gealltanas Alex - > 4 Brookstown Diva - > 3 Bandit Maggie - | ❌ | ✅ |
| 09:58 Thurles R2 | ON2 480m | 1 Bogger Digger 0p 0% > 2 Liberty Benson 0p 0% > 3 Drish Crescent 0p 0% | 6 Glengar Hercules - > 3 Drish Crescent - > 1 Bogger Digger - | ❌ | ❌ |
| 10:26 Thurles R1 | A7 480m | 1 Dafairatshinrone 123p 33% > 2 Millsy 98p 20% > 5 Cabra Flash 90p 17% | 1 Dafairatshinrone 11/8 > 3 Tonagha Nando 6/1 > 4 Botswana Jewel 11/2 | ✅ | ✅ |
| 10:32 Doncaster R1 | B2 450m | 4 Busy Cailin 120p 27% > 3 Daleroad Dasher 109p 22% > 5 Redbrick Beckham 96p 17% | 3 Daleroad Dasher 9/4 > 1 Cockneys Gals 5/2 > 5 Redbrick Beckham 4/1 | ❌ | ✅ |
| 10:41 Thurles R2 | A4 480m | 4 Anytime Hunter 137p 38% > 6 Rathfalla Salah 104p 20% > 2 Bull Run Buggy 93p 16% | 6 Rathfalla Salah 5/2 > 2 Bull Run Buggy 7/2 > 4 Anytime Hunter - | ❌ | ✅ |
| 10:48 Doncaster R2 | B4 450m | 1 Redbrick Rose 113p 28% > 4 Easy Guy 87p 17% > 3 Thirty Bear 87p 17% | 3 Thirty Bear 5/1 > 4 Easy Guy 15/8 > 2 Comer Penny 4/1 | ❌ | ✅ |
| 10:57 Thurles R3 | A3 480m | 1 Too Easy 141p 40% > 4 Cabra Rambo 119p 25% > 5 Rosmult Shorty 74p 10% | 6 Stephens Bliss 4/1 > 1 Too Easy - > 2 Tonagha Cabra 20/1 | ❌ | ❌ |
| 11:01 Monmore R1 | A9 480m | 2 Seven Stars 94p 23% > 3 Newinn Pauline 89p 20% > 1 Swift Cami 81p 18% | 2 Seven Stars 3/1 > 1 Swift Cami Evs > 3 Newinn Pauline 4/1 | ✅ | ✅ |
| 11:04 Doncaster R3 | D2 275m | 5 Gizmo Puma 106p 26% > 1 Manx Saskia 91p 20% > 2 Donishall Emily 90p 19% | 6 Hollyhill Mojo 7/2 > 1 Manx Saskia 7/2 > 4 Send For You 9/4 | ❌ | ❌ |
| 11:09 Romford R1 | A3 400m | 1 Churchfield King 122p 34% > 6 Kinstons Angel 100p 22% > 5 Yahoo Poppy 93p 19% | 6 Kinstons Angel 7/2 > 1 Churchfield King Evs > 4 Lil Bo Beep 10/3 | ❌ | ✅ |
| 11:13 Thurles R4 | A6 480m | 4 Billys Rocky 124p 35% > 1 Alien River 100p 22% > 3 Tonagha Whiskey 88p 17% | 5 Bull Run Red 5/2 > 2 Anytime Jessie 12/1 > 6 Fizzy Gees 5/1 | ❌ | ❌ |
| 11:18 Monmore R2 | D3 264m | 2 Mash Mad Bridie 140p 54% > 6 Like Lightning 91p 20% > 1 Casino Brody 76p 15% | 1 Casino Brody 5/2 > 3 Marsh Mello 11/4 > 2 Mash Mad Bridie 10/11 | ❌ | ✅ |
| 11:21 Doncaster R4 | D2 275m | 3 Hawthorn Speed 109p 23% > 2 Hut Fitter 109p 23% > 5 Donishall Diva 99p 18% | 4 Whitty Remark 9/4 > 3 Hawthorn Speed 5/2 > 5 Donishall Diva 4/1 | ❌ | ❌ |
| 11:27 Romford R2 | A7 400m | 1 Jogon Flo Joe 104p 26% > 4 Kingdom Galaxy 81p 17% > 6 Young Bert 78p 16% | 4 Kingdom Galaxy 9/2 > 1 Jogon Flo Joe 3/1 > 6 Young Bert 9/2 | ❌ | ✅ |
| 11:29 Thurles R5 | A6 480m | 2 Cabra Kostas 97p 22% > 1 Whizzing Jo Jo 90p 19% > 6 Rallying Rocket 87p 18% | 4 Bull Run Beast 9/2 > 2 Cabra Kostas 4/1 > 3 Giddyup Dash 4/1 | ❌ | ❌ |
| 11:34 Monmore R3 | A9 480m | 5 Green Road 115p 33% > 1 Blessed Star 86p 19% > 3 Tickets Bang 83p 18% | 5 Green Road 10/3 > 1 Blessed Star 11/4 > 4 Oreillys Ralph 11/10 | ✅ | ✅ |
| 11:38 Doncaster R5 | B3 450m | 1 Pulleen Princess 130p 38% > 5 Droopys Podium 105p 23% > 3 Zari Sam 96p 19% | 5 Droopys Podium 4/6 > 4 Skidrow Candace 7/1 > 1 Pulleen Princess 5/1 | ❌ | ✅ |
| 11:43 Romford R3 | A12 400m | 6 Rising Chimes 125p 44% > 3 Bedrock Pearl 88p 21% > 2 Tuna No Crust 84p 19% | 1 Nylas Dancer 9/4 > 3 Bedrock Pearl 3/1 > 6 Rising Chimes 5/4 | ❌ | ❌ |
| 11:45 Thurles R6 | A2 480m | 3 Cabra Keiser 125p 31% > 5 Cabra Chief 122p 29% > 6 Shoemakersfriend 80p 12% | 2 Cash Out Lad 12/1 > 3 Cabra Keiser 4/1 > 6 Shoemakersfriend 9/2 | ❌ | ❌ |
| 11:52 Monmore R4 | D3 264m | 4 Hollywell Sky 121p 32% > 2 Sugar Sherbut 105p 23% > 6 Aero Whisper 104p 23% | 6 Aero Whisper 11/10 > 4 Hollywell Sky 6/1 > 2 Sugar Sherbut 5/2 | ❌ | ✅ |
| 11:54 Doncaster R6 | B4 450m | 4 Flosses Fendi 100p 26% > 5 Rebel Paris 94p 23% > 6 Malbay Thor 85p 19% | 3 Times Are Bad 2/1 > 5 Rebel Paris 13/8 > 6 Malbay Thor 9/4 | ❌ | ❌ |

## 8. Quando o nosso 1º previsto não ficou no top 3 (comentário do site sobre o vencedor)
- 10:32 Doncaster: previsto 4 Busy Cailin (120p, perfil Trombador) · venceu 3 Daleroad Dasher · "middle, quick away, always led"
- 10:48 Doncaster: previsto 1 Redbrick Rose (113p, perfil Limpo) · venceu 3 Thirty Bear · "middle, bumped first, led from second, finished well"
- 11:04 Doncaster: previsto 5 Gizmo Puma (106p, perfil Limpo) · venceu 6 Hollyhill Mojo · "wide, quick away, led from half, strong finish"
- 11:13 Thurles: previsto 4 Billys Rocky (124p, perfil Irregular) · venceu 5 Bull Run Red · "baulked first, led half"
- 11:54 Doncaster: previsto 4 Flosses Fendi (100p, perfil Limpo) · venceu 3 Times Are Bad · "middle to rails, early pace, always led"
