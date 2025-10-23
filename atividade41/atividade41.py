# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.

produtos = []
soma_total = 0.0
for i in range(5):
    print(f"\n--- Cadastro do Produto {i+1} de 5 ---")
    nome = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço do produto: "))

    produtos.append({'nome': nome, 'preco': preco})
    soma_total += preco
print("\n" + "="*30)
print("             RESUMO DO CADASTRO")
print("="*30)
for produto in produtos:
    print(f"Produto: {produto['nome']} | Preço: R${produto['preco']:.2f}")

print("-" * 30)
print(f"Soma total dos preços: R${soma_total:.2f}")
print("=" * 30)