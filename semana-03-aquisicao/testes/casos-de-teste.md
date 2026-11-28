# Casos de teste — aquisição documentada

Configuração: Arduino Uno, Monitor Serial a 9600 baud, botão em D2, potenciômetro em A0, DHT22 em D4 e LED em D8 com resistor. O botão aparece como 1 quando pressionado. O LED acende pelo comando do botão e também nos estados PERIGO e FALHA.

| Caso | Botão | Potenciômetro | DHT22 | Resultado esperado | Resultado obtido |
| --- | --- | ---: | ---: | --- | --- |
| A1 | Liberado | 0 | 25 °C | 0%, NORMAL, LED apagado | Observado: bruto 0, 0,00%, 25,0 °C, NORMAL. LED apagado no estado normal. |
| A2 | Pressionado | 0 | 25 °C | BTN=1, 0%, NORMAL, LED aceso | Serial confirmou BTN=1 com bruto 0 e NORMAL (amostra 1665 da execução anterior; amostra 23 após reiniciar). O botão acionou o LED durante o pressionamento. |
| A3 | Liberado | 512 | 25 °C | 50,05%, NORMAL, LED apagado | Observado no Wokwi: bruto 512, 50,05%, NORMAL. |
| A4 | Liberado | 1023 | 25 °C | 100%, PERIGO, LED aceso | Observado: 100,00%, PERIGO; LED aceso na simulação. |
| A5 | Liberado | 716 | 25 °C | 69,99%, NORMAL | Observado: 69,99%, NORMAL. |
| A6 | Liberado | 717 | 25 °C | 70,09%, ATENÇÃO | Observado: 70,09%, ATENÇÃO. |
| A7 | Liberado | 869 | 25 °C | 84,95%, ATENÇÃO | Observado: 84,95%, ATENÇÃO. |
| A8 | Liberado | 870 | 25 °C | 85,04%, PERIGO, LED aceso | Observado: 85,04%, PERIGO; LED aceso na simulação. |
| A9 | Liberado | 200 | DHT22 inválido | FALHA, prioridade sobre os demais estados, LED aceso | Observado no Wokwi ao desconectar temporariamente o fio DATA do DHT22: campo INVALIDA, estado FALHA e LED aceso. A amostra 0 mostrou 0,0,200,19.55,19.55,INVALIDA,FALHA. O fio foi reconectado e a leitura voltou a NORMAL. |
| T4 | Liberado | 200 | 35 °C | ATENÇÃO | Observado após reiniciar o sketch atualizado: 35,0 °C, ATENCAO. |
| T5 | Liberado | 200 | 45 °C | PERIGO, LED aceso | Observado após reiniciar o sketch atualizado: 45,0 °C, PERIGO; LED aceso na simulação. |

O código classifica primeiro a validade. Depois, PERIGO tem prioridade sobre ATENÇÃO: DHT22 ≥ 40 °C ou percentual ≥ 85%; ATENÇÃO quando DHT22 > 30 °C ou percentual ≥ 70%; NORMAL nos demais casos válidos. Os valores 716/717 e 869/870 testam imediatamente abaixo e acima dos limites percentuais.

As amostras recentes de 35 °C, 45 °C e a falha do DHT22 foram observadas no Monitor Serial e adicionadas ao CSV. O contador volta a zero após reiniciar a simulação, por isso há números repetidos entre execuções. O circuito foi restaurado ao final, com o fio DATA conectado.
