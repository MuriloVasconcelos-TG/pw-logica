produtos = []
precos = []

while True:
    produto = input("\nNome do produto (ou 'sair'): ")

    if produto.lower() == "Sair":
        break

    preco = float(input(f"Preços de {produto}: RS "))
    produtos.append(produto)
    precos.append(preco)
    print(f"'{produto}' adicionado!")

print("\n==== LISTA DE COMPRAS =====")

if len(produtos) == 0:
    print("Lista vazia!")
else:
    total = 0
    for i in range(len(produtos)):
        print(f"{i + 1}.{produtos{i}} - RS {precos[i]:.2f} ")
        total += precos[i]