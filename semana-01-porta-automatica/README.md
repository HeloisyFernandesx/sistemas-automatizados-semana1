# Porta Automática — Semana 1

**Nome:** Heloisy Aparecida Fernandes Pereira  
**RA:** 82320268  
**Disciplina:** Sistemas Automatizados

## Objetivo

Modelar o funcionamento de uma porta automática simples usando controle em malha fechada. O sistema detecta a aproximação de uma pessoa, comanda a abertura e acompanha a posição da porta para determinar quando parar ou fechar.

## Como funciona

- **Entrada:** sensor de presença detecta a pessoa.
- **Processamento:** a lógica decide o movimento da porta.
- **Saída:** o motor abre ou fecha a porta.
- **Realimentação:** a posição da porta retorna à lógica de controle.

## Diagrama

O diagrama mostra o fluxo entre sensores, lógica da porta e motor, incluindo o retorno do estado da porta, a detecção de obstáculos e o tratamento de falha do sensor.

![Diagrama da porta automática](porta-automatica.drawio.png)

O arquivo editável do diagrama está em [porta-automatica.drawio](porta-automatica.drawio).

## Segurança e falhas

Se o sensor apresentar uma falha ou enviar um sinal inválido, o sistema entra em modo seguro, para o motor e mantém a porta aberta para evitar que alguém fique preso. Se um obstáculo for detectado durante o movimento, a porta para ou reverte.

## Testes básicos

1. **Aproximação normal:** uma pessoa chega, a porta abre e o sistema acompanha sua posição.
2. **Obstáculo:** algo bloqueia o percurso, o motor para ou reverte o movimento.
3. **Falha do sensor:** o sinal é perdido, a porta para e permanece aberta.

## Limitações

Este exercício representa a lógica do sistema. A simulação do diagrama não valida a instalação física, o dimensionamento do motor, os sensores reais nem os requisitos de segurança de uma porta em uso.
