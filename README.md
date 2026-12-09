# Análise de Vendas de Café

Script em Python que analisa uma lista de pedidos de café e calcula indicadores de vendas: faturamento, ticket médio, funil de status e produtos campeões em volume e em receita.

## Funcionalidades

- **Faturamento:** soma do valor dos pedidos com status *pago*.
- **Ticket médio:** faturamento dividido pela quantidade de pedidos pagos.
- **Funil de status:** quantidade e porcentagem de pedidos por status (pago, pendente, cancelado).
- **Produto campeão em volume:** produto com mais unidades vendidas.
- **Produto campeão em receita:** produto que mais gerou faturamento.

## Como executar

Você precisa ter o [Python 3](https://www.python.org/downloads/) instalado.

```bash
git clone https://github.com/hellenmarquees779-cyber/analise-vendas-cafe.git
cd analise-vendas-cafe
python main.py
```

Não há dependências externas: o script usa apenas a biblioteca padrão (`datetime`).

## Estrutura

```
analise-vendas-cafe/
├── main.py     # Script principal com os dados e os cálculos
└── README.md   # Documentação do projeto
```

## Próximos passos

- Ler os pedidos de um arquivo CSV ou JSON, em vez de deixá-los fixos no código.
- Exportar os indicadores para um relatório.
- Criar gráficos com `matplotlib`.

## Autora

Helen
