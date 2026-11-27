# Casos de teste

Execução no Wokwi em 26/11/2026, com Arduino Uno, LED em D8 e Monitor Serial a 9600 baud. O campo `ESTADO` aparece sem acentos no Serial.

## Botão e LED no Wokwi

| Caso | Entrada aplicada | Resultado esperado | Resultado observado | Situação |
| --- | --- | --- | --- | --- |
| D1 | Botão liberado | D2 em `HIGH`, LED apagado | Serial mostrou `BTN=LIBERADO` e o LED ficou apagado. | Aprovado |
| D2 | Botão pressionado | D2 em `LOW`, LED aceso | O LED acendeu com o acionamento. | Aprovado |
| D3 | Cinco ciclos de pressionar e soltar | Cinco vezes aceso ao pressionar e apagado ao soltar | Os cinco ciclos acenderam e apagaram o LED. | Aprovado |
| D4 | Botão mantido pressionado | LED fica aceso até soltar | O LED permaneceu aceso durante a pressão e apagou ao soltar. | Aprovado |

## Casos integrados no Wokwi

| Caso | Potenciômetro | Temperatura | Botão | Resultado esperado | Resultado observado | Situação |
| --- | ---: | --- | --- | --- | --- | --- |
| T1 | 200 | 25 °C | Liberado | NORMAL e LED apagado | `NORMAL`, LED apagado. | Aprovado |
| T2 | 500 | 25 °C | Liberado | ATENÇÃO e LED apagado | `ATENCAO`, LED apagado. | Aprovado |
| T3 | 800 | 25 °C | Liberado | ALARME e LED apagado | `ALARME`, LED apagado. | Aprovado |
| T4 | 200 | 35 °C | Liberado | ATENÇÃO e LED apagado | `ATENCAO`, LED apagado. | Aprovado |
| T5 | 200 | 45 °C | Liberado | ALARME e LED apagado | `ALARME`, LED apagado. | Aprovado |
| T6 | 200 | 25 °C | Pressionado | NORMAL e LED aceso | `NORMAL`, LED aceso. | Aprovado |
| T7 | 800 | Inválida, fio de dados desconectado | Liberado | FALHA DE SENSOR e LED apagado | `TEMP=INVALIDA` e `ESTADO=FALHA DE SENSOR`, LED apagado. | Aprovado |

Em T7, o valor 800 ativaria ALARME com uma temperatura válida. A leitura inválida tem prioridade.

- [Captura de T1 a T6 com o LED aceso em T6](../evidencias/testes-integrados.jpg)
- [Captura da falha de sensor em T7](../evidencias/falha-sensor.jpg)

## Verificação das faixas no código

O mesmo sketch foi executado em C++ com valores de entrada controlados e saída serial verificada. Para testar o potenciômetro, o DHT22 foi mantido em 25 °C. Para testar a temperatura, o potenciômetro foi mantido em 200.

| Entrada | Valores aplicados, em ordem | Estados esperados, em ordem | Estados obtidos, em ordem | Situação |
| --- | --- | --- | --- | --- |
| Escala do potenciômetro | 0, 512, 1023 | NORMAL, ATENÇÃO, ALARME | NORMAL, ATENÇÃO, ALARME | Aprovado |
| Potenciômetro em torno de 400 | 399, 400, 401 | NORMAL, ATENÇÃO, ATENÇÃO | NORMAL, ATENÇÃO, ATENÇÃO | Aprovado |
| Potenciômetro em torno de 750 | 749, 750, 751 | ATENÇÃO, ALARME, ALARME | ATENÇÃO, ALARME, ALARME | Aprovado |
| Temperatura em torno de 30 °C | 29,9 / 30,0 / 30,1 °C | NORMAL, ATENÇÃO, ATENÇÃO | NORMAL, ATENÇÃO, ATENÇÃO | Aprovado |
| Temperatura em torno de 40 °C | 39,9 / 40,0 / 40,1 °C | ATENÇÃO, ALARME, ALARME | ATENÇÃO, ALARME, ALARME | Aprovado |
