# Aquisição documentada — Semana 3

**Nome:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados

## Objetivo

Evoluir a estação da Semana 2 para adquirir e documentar sinais digitais e analógicos, converter a leitura do potenciômetro para uma escala de 0 a 100 °C, classificar o estado do processo e transferir amostras para uma planilha com gráfico de tendência.

## Classificação dos sinais

| Elemento | Direção | Natureza | Papel |
| --- | --- | --- | --- |
| Pushbutton em D2 | Entrada | Digital discreta | Comando/estado. Com `INPUT_PULLUP`, liberado = HIGH e pressionado = LOW. |
| Potenciômetro em A0 | Entrada | Analógica convertida pelo ADC | Variável bruta de 0 a 1023. |
| DHT22 em D4 | Entrada | Digital codificada | Medição de temperatura e diagnóstico de falha. |
| LED em D8 | Saída | Digital discreta | Acende enquanto o botão está pressionado. |
| Temperatura escalada | Interno | Numérica derivada | Percentual da faixa analógica convertido para 0 a 100 °C. |

## Conversão e estados

O potenciômetro representa a faixa de 0 a 100 °C. A conversão usada é `percentual = bruto × 100 / 1023`, e a temperatura escalada é igual ao percentual. A leitura independente do DHT22 também é registrada no CSV para comparar as medições.

| Condição | Estado |
| --- | --- |
| Leitura analógica fora de 0–1023 ou temperatura do DHT22 inválida | FALHA |
| Temperatura escalada ≥ 85 °C | PERIGO |
| Temperatura escalada ≥ 70 °C e < 85 °C | ATENÇÃO |
| Temperatura escalada ≥ 0 °C e < 70 °C | NORMAL |

A falha tem prioridade sobre os estados de processo. Os limites são os requisitos didáticos deste protótipo.

## Circuito e execução

O circuito mantém as conexões da Semana 2. O botão está em D2, o LED com resistor de 220 Ω em D8, o potenciômetro em A0 e o DHT22 em D4. O arquivo `diagram.json` pode ser carregado em um projeto Arduino Uno no Wokwi. Adicione as bibliotecas `DHT sensor library` e `Adafruit Unified Sensor` pelo Library Manager.

Inicie a simulação e abra o Monitor Serial em 9600 baud. O programa imprime o cabeçalho e, em seguida, uma linha CSV por segundo na ordem `tempo_ms,botao,pot_bruto,dht22_C`. Um botão pressionado é registrado como 1, liberado como 0. Se a leitura do DHT22 for inválida, o campo mostra `INVALIDA`. Copie as quatro colunas do Serial para as colunas A–D da planilha. As demais colunas são calculadas por fórmulas, incluindo corrente e tensão do modelo didático de 4–20 mA e 0–10 V.

Copie as linhas CSV do Monitor Serial para a aba **Amostras** da planilha. As colunas de conversão e estado têm fórmulas, e o gráfico acompanha a temperatura escalada ao longo do tempo.

## Testes e evidências

- [Casos de teste e resultados esperados](testes/casos-de-teste.md)
- [Amostras CSV demonstrativas](amostras.csv)
- [Planilha com fórmulas e gráfico de tendência](planilha-aquisicao.xlsx)

As linhas de `amostras.csv` são dados de exemplo calculados para demonstrar a planilha. Registre também amostras obtidas na execução do Wokwi para documentar a aquisição do seu circuito.

## Limitações

O percentual convertido para temperatura é uma escala de demonstração definida pelo exercício. Não representa uma calibração física do potenciômetro nem substitui o valor de temperatura medido pelo DHT22. A corrente e a tensão também são conversões didáticas calculadas em software, sem transmissor ou saída elétrica física.
