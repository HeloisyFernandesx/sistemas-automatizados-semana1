# Estação de Monitoramento — Semana 2

**Nome:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados  
**Atividade:** Processos, sensores e transdutores

Protótipo de uma estação de monitoramento feita no Wokwi com Arduino Uno. O sistema lê uma entrada digital, uma entrada analógica e a temperatura. O botão controla diretamente o LED, enquanto o potenciômetro e o DHT22 definem o estado do processo no Monitor Serial.

## Como funciona

O Arduino executa um ciclo contínuo de leitura, decisão, sinalização e diagnóstico.

- **Entrada digital:** o pushbutton representa uma condição discreta. Quando pressionado, acende o LED.
- **Entrada analógica:** o potenciômetro representa uma variável contínua entre 0 e 1023.
- **Temperatura:** o DHT22 fornece a temperatura simulada em °C.
- **Processamento:** o Arduino classifica o processo como `NORMAL`, `ATENCAO`, `ALARME` ou `FALHA DE SENSOR`.
- **Saída:** o LED indica o acionamento do botão e o Monitor Serial mostra as variáveis e o estado.

## Diagrama

```mermaid
flowchart LR
    B[Botão<br/>D2] -->|LOW quando pressionado| A[Arduino Uno]
    P[Potenciômetro<br/>A0] -->|0 a 1023| A
    D[DHT22<br/>D4] -->|Temperatura| A
    A -->|D8| L[LED + resistor 220 Ω]
    A -->|Diagnóstico| S[Monitor Serial]
```

![Circuito executando no Wokwi](evidencias/circuito.jpg)

## Ligações do circuito

| Componente | Ligação no Arduino | Função |
| --- | --- | --- |
| Pushbutton | D2 e GND | Entrada digital com `INPUT_PULLUP` |
| LED + resistor de 220 Ω | D8 → resistor → ânodo do LED. Cátodo → GND | Sinalização do botão |
| Potenciômetro | SIG → A0, VCC → 5 V, GND → GND | Variável analógica |
| DHT22 | SDA → D4, VCC → 5 V, GND → GND | Temperatura simulada |

Com `INPUT_PULLUP`, o pino D2 permanece em `HIGH` quando o botão está liberado. Ao pressionar, o botão conecta o pino ao GND e a leitura passa a ser `LOW`.

## Regras de decisão

| Variável | Normal | Atenção | Alarme |
| --- | --- | --- | --- |
| Potenciômetro | 0 a 399 | 400 a 749 | 750 a 1023 |
| Temperatura | Abaixo de 30 °C | 30 °C até abaixo de 40 °C | A partir de 40 °C |

```mermaid
flowchart TD
    I[Leituras do potenciômetro e DHT22] --> F{DHT22 inválido?}
    F -->|Sim| FS[FALHA DE SENSOR]
    F -->|Não| AL{Temperatura ≥ 40 °C<br/>ou potenciômetro ≥ 750?}
    AL -->|Sim| A[ALARME]
    AL -->|Não| AT{Temperatura ≥ 30 °C<br/>ou potenciômetro ≥ 400?}
    AT -->|Sim| T[ATENCAO]
    AT -->|Não| N[NORMAL]
```

Prioridade aplicada: **falha de sensor → alarme → atenção → normal**.

## Segurança e falhas

Se a leitura do DHT22 for inválida, o sistema registra `FALHA DE SENSOR`, mesmo que o potenciômetro esteja na faixa de alarme. Assim, uma medição sem validade não é interpretada como condição normal.

O Wokwi valida a lógica do programa e as conexões do circuito. Ele não substitui testes físicos de calibração, ruído elétrico, compatibilidade eletromagnética, montagem, proteção ou segurança funcional.

![Falha de sensor no Monitor Serial](evidencias/falha-sensor.jpg)

## Testes básicos

| Caso | Configuração | Resultado esperado | Situação |
| --- | --- | --- | --- |
| T1 | Pot. 200, 25 °C, botão liberado | `NORMAL`, LED apagado | Aprovado |
| T2 | Pot. 500, 25 °C, botão liberado | `ATENCAO`, LED apagado | Aprovado |
| T3 | Pot. 800, 25 °C, botão liberado | `ALARME`, LED apagado | Aprovado |
| T4 | Pot. 200, 35 °C, botão liberado | `ATENCAO`, LED apagado | Aprovado |
| T5 | Pot. 200, 45 °C, botão liberado | `ALARME`, LED apagado | Aprovado |
| T6 | Pot. 200, 25 °C, botão pressionado | `NORMAL`, LED aceso | Aprovado |
| T7 | Pot. 800, DHT22 inválido, botão liberado | `FALHA DE SENSOR`, LED apagado | Aprovado |

![Testes integrados no Wokwi](evidencias/testes-integrados.jpg)

O detalhamento de entradas, resultados observados e testes de fronteira está em [testes/casos-de-teste.md](testes/casos-de-teste.md).

## Como executar no Wokwi

1. Crie um projeto novo de Arduino Uno no [Wokwi](https://wokwi.com/projects/new/arduino-uno).
2. Copie `sketch.ino`, `diagram.json` e `libraries.txt` deste repositório.
3. Em **Library Manager**, instale `DHT sensor library` e `Adafruit Unified Sensor`.
4. Inicie a simulação e abra o Monitor Serial em 9600 baud.
5. Altere o potenciômetro, a temperatura do DHT22 e o botão para repetir os testes.

## Arquivos do projeto

```text
semana-02-sensores/
├── README.md
├── sketch.ino
├── diagram.json
├── libraries.txt
├── evidencias/
│   ├── circuito.jpg
│   ├── testes-integrados.jpg
│   └── falha-sensor.jpg
└── testes/
    └── casos-de-teste.md
```
