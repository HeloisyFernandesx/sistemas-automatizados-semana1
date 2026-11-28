# Casos de teste — aquisição documentada

Configuração: Arduino Uno, Monitor Serial a 9600 baud, botão em D2, potenciômetro em A0, DHT22 em D4 e LED em D8. O botão aparece como 1 quando pressionado. O LED sinaliza PERIGO ou FALHA, não o estado do botão.

| Caso | Botão | Potenciômetro | DHT22 | Resultado esperado | Resultado obtido |
| --- | --- | ---: | ---: | --- | --- |
| A1 | Liberado | Mínimo, próximo de 0 | 25 °C | 0%, NORMAL, LED apagado | Pendente de execução no Wokwi |
| A2 | Pressionado | Mínimo, próximo de 0 | 25 °C | BTN=1, NORMAL, LED apagado | Pendente de execução no Wokwi |
| A3 | Liberado | Meio, próximo de 512 | 25 °C | 50,05%, NORMAL, LED apagado | Pendente de execução no Wokwi |
| A4 | Liberado | Máximo, próximo de 1023 | 25 °C | 100%, PERIGO, LED aceso | Pendente de execução no Wokwi |
| A5 | Liberado | 716 | 25 °C | 69,99%, NORMAL | Pendente de execução no Wokwi |
| A6 | Liberado | 717 | 25 °C | 70,09%, ATENÇÃO | Pendente de execução no Wokwi |
| A7 | Liberado | 869 | 25 °C | 84,95%, ATENÇÃO | Pendente de execução no Wokwi |
| A8 | Liberado | 870 | 25 °C | 85,04%, PERIGO, LED aceso | Observado no Monitor Serial: 85,04%, PERIGO. LED não conferido visualmente. |
| A9 | Liberado | 800 | DHT22 inválido | FALHA, prioridade sobre ATENÇÃO, LED aceso | Pendente de execução no Wokwi |
| A10 | Liberado | 200 | 25 °C | 19,55%, NORMAL, LED apagado | Observado no Monitor Serial: 19,55%, NORMAL. LED não conferido visualmente. |
| A11 | Pressionado | 200 | 25 °C | BTN=1, 19,55%, NORMAL | Observado no Monitor Serial: BTN=1, NORMAL. LED não conferido visualmente. |

Os valores 716/717 e 869/870 são os códigos inteiros mais próximos abaixo e acima dos limites de 70% e 85%. O teste de percentual fora de 0–100% é feito na aba **Limites e testes** da planilha, pois o ADC real do Uno sempre retorna um código válido de 0 a 1023.

Execução observada no projeto Wokwi vinculado no README: a compilação funcionou; foram observadas as leituras de bruto 200 (19,55%, NORMAL), bruto 870 (85,04%, PERIGO) e botão pressionado (BTN=1). O estado do LED não foi conferido visualmente. Os demais casos seguem pendentes até serem executados e registrados.
