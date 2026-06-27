# Mensagem de boas-vindas com nome e sobrenome
print("Bem-vindo ao Plano de Saúde!")
print("Marcello Rocha Teixeira")

# Input do valor base e da idade do cliente
valorBase = float(input("\nDigite o valor base do plano (R$): "))
idade = int(input("Digite a idade do cliente: "))

# Regras de porcentagem conforme faixa etária usando if, elif e else

if idade >= 0 and idade < 19:
    # Faixa etária: 0 a 18 anos -> 100% do valor base
    porcentagem = 100 / 100

elif idade >= 19 and idade < 29:
    # Faixa: 19 a 28 anos -> 150% do valor base
    porcentagem = 150 / 100

elif idade >= 29 and idade < 39:
    # Faixa: 29 a 38 anos -> 225% do valor base
    porcentagem = 225 / 100

elif idade >= 39 and idade < 49:
    # Faixa: 39 a 48 anos -> 240% do valor base
    porcentagem = 240 / 100
elif idade >= 49 and idade < 59:
    # Faixa: 49 a 58 anos -> 350% do valor base
    porcentagem = 350 / 100

elif idade >= 59:
    # Faixa: 59 anos ou mais -> 600% do valor base
    porcentagem = 600 / 100

else:
    # Caso a idade informada seja inválida (valor negativo)
    porcentagem = None
    print("\nIdade inválida! Por favor, informe uma idade maior ou igual a 0.")

# Cálculo do valor mensal do plano
if porcentagem is not None:
    valorMensal = valorBase * porcentagem

    # Exibição do resultado final
    print(f"\n--- Resumo do Plano ---")
    print(f"Valor Base informado : R$ {valorBase:.2f}")
    print(f"Idade do cliente     : {idade} anos")
    print(f"Percentual aplicado  : {porcentagem * 100:.0f}%")
    print(f"Valor Mensal do Plano: R$ {valorMensal:.2f}")
