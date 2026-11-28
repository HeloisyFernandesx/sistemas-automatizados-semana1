# Planilha de aquisição — Semana 3

**Estudante:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados

## Fórmulas

Os cálculos usam o valor bruto do ADC de 10 bits do Arduino Uno (0 a 1023):

| Campo | Fórmula |
| --- | --- |
| Percentual (%) | `100 × bruto / 1023` |
| Temperatura escalada (°C) | `percentual` |
| Corrente equivalente (mA) | `4 + 16 × percentual / 100` |
| Tensão equivalente (V) | `10 × percentual / 100` |
| Estado | FALHA se DHT22 inválido ou percentual < 0%/>100%; senão PERIGO se DHT22 ≥ 40 °C ou percentual ≥ 85%; ATENÇÃO se DHT22 > 30 °C ou percentual ≥ 70%; NORMAL nos demais casos |

A leitura do DHT22 é independente da temperatura escalada pelo potenciômetro. Se o DHT22 estiver inválido, o estado passa a FALHA, que tem prioridade.

## Amostras de demonstração

Valores calculados para exemplificar a planilha; não são dez medições reais do Wokwi. A amostra `9` representa uma leitura inválida do DHT22 para demonstrar FALHA.

| Amostra | Botão (0/1) | Bruto ADC | DHT22 (°C) | Percentual (%) | Temp. escalada (°C) | Corrente (mA) | Tensão (V) | Estado |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 0 | 0 | 0 | 25.0 | 0.00 | 0.00 | 4.000 | 0.000 | NORMAL |
| 1 | 1 | 256 | 25.0 | 25.02 | 25.02 | 8.004 | 2.502 | NORMAL |
| 2 | 0 | 512 | 25.0 | 50.05 | 50.05 | 12.008 | 5.005 | NORMAL |
| 3 | 0 | 700 | 26.0 | 68.43 | 68.43 | 14.948 | 6.843 | NORMAL |
| 4 | 0 | 716 | 26.0 | 69.99 | 69.99 | 15.198 | 6.999 | NORMAL |
| 5 | 0 | 717 | 27.0 | 70.09 | 70.09 | 15.214 | 7.009 | ATENÇÃO |
| 6 | 0 | 869 | 28.0 | 84.95 | 84.95 | 17.591 | 8.495 | ATENÇÃO |
| 7 | 0 | 870 | 29.0 | 85.04 | 85.04 | 17.607 | 8.504 | PERIGO |
| 8 | 1 | 1023 | 30.0 | 100.00 | 100.00 | 20.000 | 10.000 | PERIGO |
| 9 | 0 | 800 | INVÁLIDA | 78.20 | 78.20 | — | 7.820 | FALHA |

## Casos de fronteira

| Percentual de teste | Estado esperado | Motivo |
| ---: | --- | --- |
| -1% | FALHA | Abaixo da faixa válida |
| 0% | NORMAL | Limite inferior válido |
| 69.99% | NORMAL | Abaixo de 70% |
| 70% | ATENÇÃO | Limite de atenção |
| 84.99% | ATENÇÃO | Abaixo de 85% |
| 85% | PERIGO | Limite de perigo |
| 100% | PERIGO | Limite superior válido |
| 100.01% | FALHA | Acima da faixa válida |

No ADC real, a leitura do potenciômetro fica entre 0 e 1023. Percentuais fora da faixa são casos de teste de software, não leituras físicas possíveis desse circuito. A falha tem prioridade sobre os estados de processo; PERIGO tem prioridade sobre ATENÇÃO.

## Reproduzir

O arquivo `amostras.csv` contém dez linhas observadas no Monitor Serial do Wokwi. O arquivo `planilha-aquisicao.xlsx` importa essas amostras, aplica fórmulas para percentual, temperatura escalada, corrente, tensão e estado, e apresenta um gráfico temporal. A aba **Limites e testes** registra os resultados pendentes da reexecução da versão atualizada do sketch.
