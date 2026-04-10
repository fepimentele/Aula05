valor = float(input('Informe o valor:'))
print("""
Escolha a Forma de Pagamento
1 - Pix (12% de desconto)
2 - Débito (8% de desconto)
3 - Crédito (5% de desconto)
4 - Dinheiro (15% de desconto)
""")

opcao = int(input('Escolha uma das opções:'))
desconto = 0 

match opcao:
    case 1:
        desconto = valor * 0.12
        print('\n---Pagamento no Pix---')
    case 2:
        desconto = valor * 0.08
        print('\n---Pagamento no Débito---')

    case 3:
        desconto = valor * 0.05
        print('\n---Pagmento no Crédito---')
    
    case 4:
        desconto = valor * 0.15
        print('\n---Pagmento no Dinheiro---')

    case _:
        print('Opção invália')
    
if desconto != 0:
    valor_final = valor - desconto
    print(f'Valor sem Desconto: {valor}')
    print(f'Valor do Desconto: {desconto}')
    print(f'Valor com Desconto:{valor_final}')
else:
    print('Escolha uma das opções')

