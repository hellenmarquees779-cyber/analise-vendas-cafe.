from datetime import date

pedidos = [
    {
        "produto": "Café Solúvel 3 Corações Liofilizado 100% Arábica Refil 40g",
        "id": 2001,
        "data": date(2026, 3, 15),
        "quantidade": 6,
        "status": "pago",
        "valor": 19.99
    },
    
    {
        "produto": "Café Torrado e Moído Espírito Santo Gourmet 3 Corações Pacote 250g",
        "id": 2002,
        "data": date(2026, 8, 26),
        "quantidade": 8,
        "status": "pendente",
        "valor": 23.90
    },

    {
        "produto": "Café Solúvel Liofilizado Portinari Obra Peneirando Café 40g",
        "id": 2003,
        "data": date(2026, 9, 10),
        "quantidade": 3,
        "status": "pendente",
        "valor": 40.90
    },

    {
        "produto": "Café Solúvel Liofilizado Descafeinado Gourmet 3 Corações Vidro 84g",
        "id": 2004,
        "data": date(2026, 2, 8),
        "quantidade": 4,
        "status": "cancelado",
        "valor": 20.99
    },

    {
        "produto": "Café Torrado e Moído Regiões do Mundo Colômbia Pacote 250g",
        "id": 2005,
        "data": date(2026, 2, 16),
        "quantidade": 3,
        "status": "cancelado",
        "valor": 22.99
    },

    {
        "produto": "Café Solúvel Granulado 3 Corações Tradicional Vidro 160g",
        "id": 2006,
        "data": date(2026, 4, 20),
        "quantidade": 6,
        "status": "pago",
        "valor": 29.90
    },

    {
        "produto": "Café Solúvel Granulado Iguaçu Clássico Vidro 160g",
        "id": 2007,
        "data": date(2026, 6, 21),
        "quantidade": 2,
        "status": "pago",
        "valor": 45.90
    },

    {
        "produto": "Drip Coffee Tradicional 3 Corações",
        "id": 2008,
        "data": date(2026, 11, 28),
        "quantidade": 6,
        "status": "pago",
        "valor": 65.90
    },
]

pedidos_pagos = [
    pedido for pedido in pedidos
    if pedido["status"] == "pago"
]

faturamento = sum(pedido["valor"] for pedido in pedidos_pagos)

quantidade_pagos = len(pedidos_pagos)

ticket_medio = faturamento / quantidade_pagos

print("faturamento:", faturamento)

print("ticket Medio:", round(ticket_medio, 2))

contagem_status = {}

for pedido in pedidos:
    status = pedido["status"]
    contagem_status[status] = contagem_status.get(status, 0) + 1

print("\n Funil de Status:")

for status, quantidade in contagem_status.items():
    porcentagem = quantidade / len(pedidos) * 100
    print(status, "-", quantidade, "(", round(porcentagem, 1), "%)")

vendas_produtos = {}

for pedido in pedidos_pagos:
    produto = pedido["produto"]
    
    if produto not in vendas_produtos:
        vendas_produtos[produto] = {
            "quantidade": 0,
            "faturamento": 0
        }
    
    vendas_produtos[produto]["quantidade"] += pedido["quantidade"]
    vendas_produtos[produto]["faturamento"] += pedido["valor"]

campeao_quantidade = max(
    vendas_produtos,
    key=lambda produto: vendas_produtos[produto]["quantidade"]
)

campeao_faturamento = max(
    vendas_produtos,
    key=lambda produto: vendas_produtos[produto] ["faturamento"]
)

print("\n Produto Campeão em Volume: ")
print(campeao_quantidade, "-", vendas_produtos[campeao_quantidade] ["quantidade"], "unidades")

print("\n Produto Campeão em Receita: ")
print(campeao_faturamento, "- R$", vendas_produtos[campeao_faturamento] ["faturamento"])
