def calcular_orcamento():
    print("=== Orçamento de Marcenaria ===")

    itens = []

    # Loop para adicionar itens
    while True:
        produto = input("Nome do item: ").strip().title()
        valor = float(input("Preço do item (R$): "))
        itens.append((produto, valor))

        continuar = input("Adicionar outro item? (s/n): ").lower().strip()
        if continuar != "s":
            break  # encerra o loop

    # Calcular total dos itens
    total_itens = 0
    print("\n--- Itens adicionados ---")
    for nome, preco in itens:
        print(f"- {nome}: R$ {preco:.2f}")
        total_itens += preco

    # Horas de trabalho
    horas = float(input("\nHoras de trabalho: "))
    valor_hora = float(input("Valor por hora (R$): "))
    total_mao_de_obra = horas * valor_hora

    # Lucro
    lucro_percent = float(input("\nPorcentagem de lucro (%): "))
    valor_lucro = (total_itens + total_mao_de_obra) * (lucro_percent / 100)

    # Desconto
    desconto_percent = float(input("Desconto (%): "))
    valor_desconto = (total_itens + total_mao_de_obra + valor_lucro) * (desconto_percent / 100)

    # Total final
    total_final = total_itens + total_mao_de_obra + valor_lucro - valor_desconto

    print("\n=== ORÇAMENTO FINAL ===")
    print(f"Total dos materiais: R$ {total_itens:.2f}")
    print(f"Mão de obra: R$ {total_mao_de_obra:.2f}")
    print(f"Lucro: R$ {valor_lucro:.2f}")
    print(f"Desconto: -R$ {valor_desconto:.2f}")
    print(f"TOTAL FINAL: R$ {total_final:.2f}")


calcular_orcamento()

