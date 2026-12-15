# Data Engineering Lab

## Objetivo

Laboratório prático de Engenharia de Dados, voltado ao desenvolvimento
de pipelines, integração de sistemas, transformação de dados,
modelagem dimensional e análise de dados.

## Tecnologias

- Python 3.12
- SQL Server 2025 Enterprise Developer
- SQL Server Integration Services (SSIS)
- Power BI
- Git e GitHub
- Visual Studio Code

## Arquitetura

Arquitetura Medallion adaptada ao SQL Server:

- BRONZE: ingestão de dados brutos.
- SILVER: limpeza, tratamento e padronização.
- GOLD: modelagem dimensional e indicadores.
- CONTROL: auditoria, monitoramento e controle de pipelines.

## Estrutura do projeto

- data/: datasets de estudo.
- src/: scripts Python e pipelines.
- sql/: scripts SQL e modelagem.
- notebooks/: análises exploratórias.
- tests/: testes automatizados.
- docs/: documentação técnica.

## Status

Em desenvolvimento.

## Privacidade

O projeto utiliza exclusivamente dados públicos ou sintéticos,
sem exposição de informações corporativas confidenciais.
