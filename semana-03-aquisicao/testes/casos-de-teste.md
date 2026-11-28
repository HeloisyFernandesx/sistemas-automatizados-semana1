# Casos de teste — aquisição documentada

Configuração: Arduino Uno, Monitor Serial a 9600 baud, botão em D2, potenciômetro em A0, DHT22 em D4 e LED em D8 com resistor. O botão aparece como 1 quando pressionado. O LED acende pelo comando do botão e também nos estados PERIGO e FALHA.

| Caso | Botão | Potenciômetro | DHT22 | Resultado esperado | Resultado obtido |
| --- | --- | ---: | ---: | --- | --- |
| A1 | Liberado | 0 | 25 °C | 0%, NORMAL, LED apagado | Observado no Wokwi: amostra 1658, bruto 0, 0,00%, 25,0 °C, NORMAL. LED não conferido visualmente. |
| A2 | Pressionado | 0 | 25 °C | BTN=1, 0%, NORMAL, LED aceso | Observado no Monitor Serial: amostra 1665, BTN=1, bruto 0, NORMAL. LED não conferido visualmente. |
| A3 | Liberado | 512 | 25 °C | 50,05%, NORMAL, LED apagado | Observado no Wokwi: amostra 1653, bruto 512, 50,05%, NORMAL. |
| A4 | Liberado | 1023 | 25 °C | 100%, PERIGO, LED aceso | Observado no Wokwi: amostra 1668, bruto 1023, 100,00%, PERIGO. LED não conferido visualmente. |
| A5 | Liberado | 716 | 25 °C | 69,99%, NORMAL | Observado no Wokwi: amostra 1672, bruto 716, 69,99%, NORMAL. |
| A6 | Liberado | 717 | 25 °C | 70,09%, ATENÇÃO | Observado no Wokwi: amostra 1674, bruto 717, 70,09%, ATENÇÃO. |
| A7 | Liberado | 869 | 25 °C | 84,95%, ATENÇÃO | Observado no Wokwi: amostra 1676, bruto 869, 84,95%, ATENÇÃO. |
| A8 | Liberado | 870 | 25 °C | 85,04%, PERIGO, LED aceso | Observado no Wokwi: amostra 1678, bruto 870, 85,04%, PERIGO. LED não conferido visualmente. |
| A9 | Liberado | 800 | DHT22 inválido | FALHA, prioridade sobre os demais estados, LED aceso | Pendente: falta executar a condição inválida do DHT22 no Wokwi. |
| T4 | Liberado | 200 | 35 °C | ATENÇÃO, LED apagado | Pendente de execução com a versão integrada atualizada. |
| T5 | Liberado | 200 | 45 °C | PERIGO, LED aceso | Pendente de execução com a versão integrada atualizada. |

O código classifica primeiro a validade. Depois, PERIGO tem prioridade sobre ATENÇÃO: DHT22 ≥ 40 °C ou percentual ≥ 85%; ATENÇÃO quando DHT22 > 30 °C ou percentual ≥ 70%; NORMAL nos demais casos válidos. Os valores 716/717 e 869/870 testam imediatamente abaixo e acima dos limites percentuais.

As dez amostras do arquivo `../amostras.csv` foram copiadas de leituras vistas no Monitor Serial da simulação vinculada ao README. As amostras foram coletadas antes da última correção do sketch que restaura o LED comandado pelo botão e inclui os limites de temperatura DHT22; os casos T4 e T5 e a confirmação visual do LED continuam pendentes de uma nova execução dessa versão. A falha do DHT22 também permanece pendente.
