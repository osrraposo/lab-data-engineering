def calcular_taxa(numerador, denominador):
    if denominador > 0:
        return numerador / denominador
    else:
        return 0


qtd_acionamentos = 10000
qtd_cpc = 0
qtd_acordos = 0
qtd_pagamentos = 0


taxa_de_cpc_sobre_acionamentos = calcular_taxa(qtd_cpc, qtd_acionamentos)
taxa_de_acordos_sobre_cpc = calcular_taxa(qtd_acordos, qtd_cpc)
taxa_de_pagamentos_sobre_acordos = calcular_taxa(qtd_pagamentos, qtd_acordos)
taxa_de_conversao_total = calcular_taxa(qtd_pagamentos, qtd_acionamentos)

print("===== FUNIL DE COBRANÇA =====")
print()
print("Acionamentos: ", qtd_acionamentos)
print("CPC: ", qtd_cpc)
print("Acordos: ", qtd_acordos)
print("Pagamentos: ", qtd_pagamentos)
print()
print(f"Taxa de CPC sobre Acionamentos: {taxa_de_cpc_sobre_acionamentos:.2%}")
print(f"Taxa de Acordos sobre CPC: {taxa_de_acordos_sobre_cpc:.2%}")
print(f"Taxa de Pagamentos sobre Acordos: {taxa_de_pagamentos_sobre_acordos:.2%}")
print(f"Taxa de Conversão Total: {taxa_de_conversao_total:.2%}")