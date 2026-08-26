# Porta Automática - Semana 1
Nome: Heloisy Aparecida Fernandes Pereria
RA:82320268

Trabalho: Sistemas Automatizados. A ideia aqui foi modelar o funcionamento de uma porta automática simples usando malha fechada.

## Como funciona
 O sensor identifica a pessoa chegando e manda o sinal pra lógica da porta. A lógica aciona o motor pra abrir e fica checando o estado da porta (realimentação) pra saber se ela já abriu tudo ou se precisa fechar.

* Entrada: Sensor de presença
* Processamento: Lógica do sistema
* Saída: Motor da porta
* Feedback: Estado da porta

## Diagrama
Fiz o diagrama no draw.io mostrando todo o fluxo:

![Diagrama da Porta](./porta-automatica.drawio.png)

## Segurança e Falhas
Se o sensor der algum erro de sinal ou pifar, o sistema entra em modo de segurança: o motor para e a porta fica aberta pra ninguém se machucar. Se tiver algum obstáculo no meio do caminho, a porta também trava/reverte.

## Testes básicos
1. Aproximação normal: Pessoa chega -> Porta abre.
2. Obstáculo: Algo no meio da porta -> Motor para/volta.
3. Erro no sensor: Perda de sinal -> Porta trava aberta.
