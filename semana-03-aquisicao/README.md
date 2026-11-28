# Aquisição documentada — Semana 3

**Nome:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados

## Objetivo

Continuar a estação da Semana 2 para ler os sinais digital e analógico, converter a leitura do potenciômetro para uma escala de 0 a 100 °C, classificar o processo e registrar as amostras em CSV e planilha.

## Classificação dos sinais

| Elemento | Direção | Natureza | Papel |
| --- | --- | --- | --- |
| Pushbutton em D2 | Entrada | Discreta | Comando/estado; pressionado = LOW elétrico e 1 no registro. |
| Potenciômetro em A0 | Entrada | Analógica convertida pelo ADC | Variável bruta de 0 a 1023. |
| DHT22 em D4 | Entrada | Digital codificada | Temperatura/umidade; leitura inválida gera FALHA. |
| LED em D8 | Saída | Discreta | Sinaliza PERIGO e FALHA. |
| Percentual/temperatura escalada | Interno | Numérico derivado | Variável de 0 a 100, gerada pelo software. |

## Cálculo e estados

`percentual = bruto × 100 / 1023` e `temperatura escalada = percentual`. Assim, bruto 0, 512 e 1023 correspondem a 0%, aproximadamente 50,05% e 100%. A temperatura lida pelo DHT22 é registrada separadamente; ela não é a temperatura escalada do potenciômetro.

| Regra | Estado |
| --- | --- |
| Percentual fora de 0–100% ou DHT22 inválido | FALHA |
| Percentual ≥ 85% | PERIGO |
| Percentual ≥ 70% e < 85% | ATENÇÃO |
| Percentual ≥ 0% e < 70% | NORMAL |

A falha tem prioridade sobre os estados do processo. O LED acende em PERIGO ou FALHA; o botão é registrado independentemente do LED, conforme o exemplo integrado do gabarito. Os limites são requisitos didáticos do protótipo.

## Circuito e execução

O circuito usa Arduino Uno, botão em D2 com `INPUT_PULLUP`, potenciômetro SIG em A0, LED em D8 com resistor de 220 Ω e DHT22 DATA em D4. Carregue `diagram.json` no Wokwi e instale `DHT sensor library` e `Adafruit Unified Sensor` pelo Library Manager.

Abra o Monitor Serial a 9600 baud. O sketch imprime uma linha por amostra no formato `amostra,botao,bruto,pct,tempC,dht22_C,estado`. O intervalo é de 2 segundos para respeitar o tempo recomendado de leitura do DHT22. Se a leitura falhar, o campo aparece como `INVALIDA` e o estado como `FALHA`.

Na planilha, cole `amostra`, `botao` e `bruto` nas colunas A–C, e `dht22_C` na coluna F. Preserve as fórmulas das colunas D, E e G–I; elas recalculam percentual, temperatura escalada, corrente didática de 4–20 mA, tensão didática de 0–10 V e estado. O gráfico mostra temperatura escalada por amostra. Use pelo menos dez linhas coletadas no Wokwi para a evidência final.

## Evidências

- Projeto Wokwi: [abrir simulação pública](https://wokwi.com/projects/481891177501012993).
- [Sketch Arduino](sketch.ino), [circuito Wokwi](diagram.json) e [bibliotecas](libraries.txt).
- [Amostras de demonstração](amostras.csv) — dez exemplos calculados para ilustrar os estados; não são medições observadas no Wokwi.
- [Planilha de aquisição em Markdown](planilha-aquisicao.md), [arquivo Excel com fórmulas e gráfico](planilha-aquisicao.xlsx) e [amostras CSV](amostras.csv).
- [Casos de teste](testes/casos-de-teste.md) — compilação e leituras de bruto 200 e 870, além do botão pressionado, observadas no Wokwi; demais casos pendentes.

## Limitações

A escala 0–100 °C é uma correspondência didática aplicada ao potenciômetro, não uma calibração física. Corrente e tensão são calculadas em software; não há transmissor 4–20 mA ou saída analógica real. O Wokwi e a planilha não validam tolerância, ruído, proteção elétrica nem precisão metrológica do circuito físico.
