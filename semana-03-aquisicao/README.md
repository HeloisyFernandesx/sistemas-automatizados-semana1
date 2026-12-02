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
| LED em D8 | Saída | Discreta | Sinaliza comando do botão, PERIGO e FALHA. |
| Percentual/temperatura escalada | Interno | Numérico derivado | Variável de 0 a 100, gerada pelo software. |

## Cálculo e estados

`percentual = bruto × 100 / 1023` e `temperatura escalada = percentual`. Assim, bruto 0, 512 e 1023 correspondem a 0%, aproximadamente 50,05% e 100%. A temperatura lida pelo DHT22 é registrada separadamente; ela não é a temperatura escalada do potenciômetro.

| Regra | Estado |
| --- | --- |
| Percentual fora de 0–100% ou DHT22 inválido | FALHA |
| DHT22 ≥ 40 °C ou percentual ≥ 85% | PERIGO |
| DHT22 > 30 °C ou percentual ≥ 70% | ATENÇÃO |
| Demais leituras válidas | NORMAL |

A falha tem prioridade sobre os estados do processo; PERIGO tem prioridade sobre ATENÇÃO. O LED responde diretamente ao botão e também acende em PERIGO ou FALHA. Os limites são requisitos didáticos do protótipo.

## Circuito e execução

O circuito usa Arduino Uno, botão em D2 com `INPUT_PULLUP`, potenciômetro SIG em A0, LED em D8 com resistor de 220 Ω e DHT22 DATA em D4. Carregue `diagram.json` no Wokwi e instale `DHT sensor library` e `Adafruit Unified Sensor` pelo Library Manager.

Abra o Monitor Serial a 9600 baud. O sketch imprime uma linha por amostra no formato `amostra,botao,bruto,pct,tempC,dht22_C,estado`. O intervalo é de 2 segundos para respeitar o tempo recomendado de leitura do DHT22. Se a leitura falhar, o campo aparece como `INVALIDA` e o estado como `FALHA`.

Na planilha, cole `amostra`, `botao` e `bruto` nas colunas A–C, e `dht22_C` na coluna F. Preserve as fórmulas das colunas D, E e G–I; elas recalculam percentual, temperatura escalada, corrente didática de 4–20 mA, tensão didática de 0–10 V e estado. O gráfico mostra temperatura escalada por amostra. Use pelo menos dez linhas coletadas no Wokwi para a evidência final.

## Evidências

- Projeto Wokwi: [abrir simulação pública](https://wokwi.com/projects/481891177501012993).
- [Sketch Arduino](sketch.ino), [circuito Wokwi](diagram.json) e [bibliotecas](libraries.txt).
- [Captura da leitura normal](evidencias/leitura-normal.jpg) e [captura da falha do DHT22](evidencias/falha-dht22.jpg). A falha aparece como `INVALIDA,FALHA`; após reconectar o fio DATA, as leituras voltam ao normal.
- [Amostras CSV](amostras.csv) — inclui leituras normais, os limites percentuais, temperaturas de 35 °C e 45 °C e a falha do DHT22.
- [Planilha Excel](planilha-aquisicao.xlsx), com fórmulas, gráfico de tendência e aba de limites/casos; [versão em Markdown](planilha-aquisicao.md) para consulta rápida.
- [Casos de teste](testes/casos-de-teste.md) — contém limites percentuais, botão, temperaturas de 35 °C/45 °C e falha do DHT22 observados.

## Limitações

A escala 0–100 °C é uma correspondência didática aplicada ao potenciômetro, não uma calibração física. Corrente e tensão são calculadas em software; não há transmissor 4–20 mA ou saída analógica real. O Wokwi e a planilha não validam tolerância, ruído, proteção elétrica nem precisão metrológica do circuito físico.
