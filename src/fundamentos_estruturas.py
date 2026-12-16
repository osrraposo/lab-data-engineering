def calcular_taxa(numerador, denominador):
    if denominador > 0:
        return numerador / denominador
    else:
        return 0

carteiras = [
    {
        "nome": "ITAU",
        "acionamentos": 10000,
        "cpc": 2500,
        "acordos": 500,
        "pagamentos": 350,
    },
    {
        "nome": "SICREDI",
        "acionamentos": 8000,
        "cpc": 2400,
        "acordos": 600,
        "pagamentos": 420,
    },
    {
        "nome": "YAMAHA",
        "acionamentos": 12000,
        "cpc": 3000,
        "acordos": 750,
        "pagamentos": 450,
    },
    {
        "nome": "SICOOB",
        "acionamentos": 5000,
        "cpc": 1000,
        "acordos": 200,
        "pagamentos": 100,
    },
    {
        "nome": "ANIMA",
        "acionamentos": 15000,
        "cpc": 4500,
        "acordos": 900,
        "pagamentos": 630,
    },
    {
        "nome": "TESTE",
        "acionamentos": 0,
        "cpc": 0,
        "acordos": 0,
        "pagamentos": 0,
    }
]

for carteira in carteiras:
    carteira["taxa_de_cpc_sobre_acionamentos"] = calcular_taxa(carteira["cpc"], carteira["acionamentos"])
    carteira["taxa_de_acordos_sobre_cpc"] = calcular_taxa(carteira["acordos"], carteira["cpc"])
    carteira["taxa_de_pagamentos_sobre_acordos"] = calcular_taxa(carteira["pagamentos"], carteira["acordos"])
    carteira["taxa_de_conversao_total"] = calcular_taxa(carteira["pagamentos"], carteira["acionamentos"])


print(f"Carteira   Acionamentos   CPC   Acordos   Pagamentos   Taxa de CPC sobre Acionamentos   Taxa de Acordos sobre CPC   Taxa de Pagamentos sobre Acordos   Taxa de Conversão Total")
for carteira in carteiras:
    print(f"{carteira['nome']}   {carteira['acionamentos']}   {carteira['cpc']}   {carteira['acordos']}   {carteira['pagamentos']}   {carteira['taxa_de_cpc_sobre_acionamentos']:.2%}   {carteira['taxa_de_acordos_sobre_cpc']:.2%}   {carteira['taxa_de_pagamentos_sobre_acordos']:.2%}   {carteira['taxa_de_conversao_total']:.2%}")