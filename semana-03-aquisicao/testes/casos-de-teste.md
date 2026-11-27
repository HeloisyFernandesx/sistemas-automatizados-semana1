# Casos de teste — aquisição documentada

Configuração: Arduino Uno, Monitor Serial a 9600 baud, botão em D2, potenciômetro em A0, DHT22 em D4 e LED em D8. O ADC do Uno deve retornar uma leitura entre 0 e 1023.

| Caso | Botão | Potenciômetro | DHT22 | Resultado esperado | Resultado obtido |
| --- | --- | ---: | ---: | --- | --- |
| A1 | Liberado | Mínimo, próximo de 0 | 25 °C | BTN=0, bruto próximo de 0, percentual próximo de 0%, NORMAL, LED apagado | Pendente de execução no Wokwi |
| A2 | Pressionado | Mínimo, próximo de 0 | 25 °C | BTN=1, bruto próximo de 0, NORMAL, LED aceso | Pendente de execução no Wokwi |
| A3 | Liberado | Meio, próximo de 512 | 25 °C | BTN=0, bruto próximo de 512, percentual próximo de 50,05%, NORMAL | Pendente de execução no Wokwi |
| A4 | Liberado | Máximo, próximo de 1023 | 25 °C | BTN=0, percentual próximo de 100%, PERIGO | Pendente de execução no Wokwi |
| A5 | Liberado | 717 | 25 °C | Temperatura escalada próxima de 70%, ATENÇÃO | Pendente de execução no Wokwi |
| A6 | Liberado | 870 | 25 °C | Temperatura escalada próxima de 85%, PERIGO | Pendente de execução no Wokwi |
| A7 | Liberado | 800 | DHT22 inválido, com DATA desconectado | FALHA, com prioridade sobre PERIGO | Pendente de execução no Wokwi |

Em cada caso, compare o esperado com o Monitor Serial e marque aprovado ou reprovado após executar no Wokwi. Como o ADC tem passos inteiros, os pontos mais próximos de 70% são bruto 716 (69,99%) e 717 (70,09%). Para 85%, são bruto 869 (84,95%) e 870 (85,04%).
