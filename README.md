# Redis Live Monitor

Projeto simples de aprendizado para praticar Redis em um fluxo parecido com monitoramento de eventos em tempo real.

A aplicação simula cliques de usuários em produtos, processa esses eventos e armazena métricas no Redis usando estruturas diferentes para cada tipo de consulta.

## Objetivo

Explorar conceitos básicos de engenharia de dados e uso de Redis como banco em memória para agregações rápidas:

- contadores globais;
- métricas por produto;
- métricas por usuário;
- ranking de produtos mais visualizados;
- conjunto de usuários ativos.

## Tecnologias

- Python 3.12+
- Redis
- redis-py
- uv

## Como rodar

Suba um Redis local na porta padrão `6379`.

```bash
docker run --name redis-live-monitor -p 6379:6379 redis:latest
```

Instale as dependências e execute o exemplo:

```bash
uv sync
uv run python main.py
```

O script gera cliques aleatórios, processa os eventos e imprime algumas consultas agregadas no terminal.

## Modelo de dados no Redis

O projeto usa diferentes estruturas do Redis conforme a necessidade da consulta:

| Chave | Tipo | Uso |
| --- | --- | --- |
| `products:{id}` | Hash | Total de visualizações por produto |
| `users:{id}` | Hash | Total de cliques por usuário |
| `products:rank:views` | Sorted Set | Ranking de produtos por visualizações |
| `users:status` | Set | Usuários que apareceram no processamento |
| `global:views` | String/Counter | Total global de visualizações |

## Fluxo

1. `generate_clicks` cria eventos de clique com `user_id` e `product_id`.
2. `ClickProcessor` percorre os eventos e atualiza as métricas no Redis.
3. As funções em `src/analytics.py` consultam os dados agregados.

## Estrutura

```text
main.py              Exemplo de execução do fluxo
src/click_service.py Geração e processamento dos cliques
src/db.py            Operações de escrita no Redis
src/analytics.py     Consultas agregadas
src/config.py        Constantes e nomes das chaves
src/models.py        Modelo do evento de clique
```

## Observação

Este projeto não pretende ser uma aplicação completa de analytics. Ele foi criado para praticar estruturas do Redis e entender como eventos podem ser agregados para consultas rápidas.
