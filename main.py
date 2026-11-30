
import random

senha = random.randint(1, 20)
tentativas = 0

print("Pensei num número de 1 a 20. Tente adivinhar!")

while True:
    palpite = int(input("\nSeu palpite"))
    tentativas += 1

    if palpite == senha:
        print(f"Acertou e, {tentativas} tentativas!")
        break
elif palpite < senha:
    print("Muito baixo! Tente um número maior!")
else:
    print("Muito alto! Tente outro número menor!")

if tentativas <= 3:
    print("Excelente, você é muito bom")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi difícil hein!")