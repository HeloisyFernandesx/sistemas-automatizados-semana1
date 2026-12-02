# Sistemas discretos e lógica combinacional — Semana 4

**Nome:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados

## Objetivo

Implementar e comparar portas lógicas no CircuitVerse e a lógica equivalente em Ladder no PLC Simulator Online. A partida condicionada é:

`M = S AND G AND NOT E`

- **S:** comando de partida (1 = pressionado)
- **G:** proteção fechada (1 = permissivo presente)
- **E:** emergência acionada (lógica positiva: 1 = emergência presente)
- **M:** autorização combinacional do motor

A saída M só vale 1 para S=1, G=1 e E=0.

## Portas básicas

Validar AND, OR e NOT isoladamente antes de montar a expressão completa. Os valores esperados para cada combinação estão em [testes/portas-basicas.csv](testes/portas-basicas.csv).

## Circuito de partida

No CircuitVerse, usar entradas S, G e E, uma porta NOT para E e uma AND de três entradas (ou duas AND em cascata). Ligar a saída a um LED/output identificado como M.

No PLC Simulator Online, montar um rung equivalente:

```text
|----[ S ]----[ G ]----[/ E ]----------------( M )----|
```

Os contatos S e G são normalmente abertos; o contato `[/ E ]` conduz quando E=0. A tabela completa está em [testes/partida-condicionada.csv](testes/partida-condicionada.csv). As colunas de resultado observado devem ser preenchidas durante a execução em cada simulador.

## Incrementos do exercício

- **Alarme permissivo:** `A = (T OR P) AND NOT MNT`. T ou P solicita o alarme; MNT=1 inibe esse alarme didático. Ver [testes/permissivo-alarme.csv](testes/permissivo-alarme.csv).
- **Intertravamento:** `MA = CA AND NOT MB`; `MB = CB AND NOT MA`. O caso CA=CB=1 precisa de política de conflito explícita e de registro do estado anterior e da ordem de avaliação. Consulte [testes/intertravamento-emergencia.md](testes/intertravamento-emergencia.md).
- **Emergência prioritária:** aplicar `NOT E` a toda autorização de movimento e usar `AL_E = E` para o alarme de emergência. A lógica é combinacional e não implementa memória nem rearme.

## Links e evidências

- CircuitVerse — portas básicas: **adicionar link compartilhável após salvar**.
- CircuitVerse — partida condicionada: **adicionar link compartilhável após salvar**.
- PLC Simulator Online — rung Ladder: **adicionar link compartilhável após salvar**.
- Capturas das simulações: adicionar em `evidencias/` após executar e salvar os projetos.

## Critério de validação

Comparar todas as oito combinações S/G/E nas duas ferramentas. O resultado esperado de ambas deve coincidir com a tabela. Até que os campos “obtido” e os links acima sejam preenchidos a partir da execução, esta pasta contém a preparação e os resultados teóricos, não evidência de simulação realizada.

## Limitações

A lógica demonstra permissivos combinacionais em simuladores didáticos. Não representa circuito de segurança certificado, relé de emergência, retenção de partida, rearme manual nem validação de hardware industrial.
