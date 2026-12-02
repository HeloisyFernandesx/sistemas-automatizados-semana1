# Testes — intertravamento e emergência

## Intertravamento didático

Equações do gabarito:

`MA = CA AND NOT MB`  
`MB = CB AND NOT MA`

| CA | CB | MA anterior | MB anterior | Resultado esperado |
|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | MA=0; MB=0 |
| 1 | 0 | 0 | 0 | MA=1; MB=0 |
| 0 | 1 | 0 | 0 | MA=0; MB=1 |
| 0 | 1 | 1 | 0 | MA permanece prioritário; MB=0 |
| 1 | 0 | 0 | 1 | MB permanece prioritário; MA=0 |
| 1 | 1 | 0 | 0 | Aplicar política de conflito definida e registrar ordem de avaliação |

A regra combinacional com realimentação não define sozinha o comportamento de comandos simultâneos. Na implementação, documentar a política escolhida e o estado anterior. Não declarar o teste de conflito aprovado sem reproduzir a mesma política em ambas as ferramentas.

## Prioridade de emergência

Aplicar a emergência depois dos permissivos:

`MA_seguro = MA_logico AND NOT E`  
`MB_seguro = MB_logico AND NOT E`  
`AL_E = E`

| Caso | Estado/ação | Resultado esperado |
|---|---|---|
| E01 | Motor desligado; E=1 | Motor=0; AL_E=1 |
| E02 | Motor A ligado; E=1 | MA=0; AL_E=1 |
| E03 | Motor B ligado; E=1 | MB=0; AL_E=1 |
| E04 | E=1; CA=1 e CB=1 | MA=0; MB=0; AL_E=1 |
| E05 | E retorna a 0, sem novo comando | Não religar automaticamente |

A lógica combinacional não implementa memória nem rearme. Registrar os resultados observados e anexar capturas em `../evidencias/`.
