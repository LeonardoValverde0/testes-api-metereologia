# Plataforma de Monitoramento Climático Inteligente

## Descrição

Projeto de testes de integração utilizando Python, Pytest e Requests para validar uma API meteorológica real.

API utilizada:

Open-Meteo

## Tecnologias

* Python
* Pytest
* Requests
* pytest-html

## Estrutura

projeto/

├── api/

├── tests/

├── reports/

├── requirements.txt

├── pytest.ini

└── README.md

## Testes Implementados

* Status Code
* Tempo de Resposta
* Campos Climáticos
* Latitude e Longitude
* Consistência de Temperatura
* Tratamento de Erros
* Estrutura JSON

## Instalação

pip install -r requirements.txt

## Execução

pytest

## Relatório HTML

pytest --html=reports/relatorio.html

## Resultado Esperado

Todos os testes devem ser executados com sucesso validando a integração da aplicação com a API Open-Meteo.
