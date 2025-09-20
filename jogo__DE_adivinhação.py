import random

numero_secreto = random.randint(1, 10)
tentativas = 0

print("Adivinhe o número entre 1 e 10.")

while True:
    palpite = input("Seu palpite: ")

    if not palpite.isdigit():
        print("Digite um número válido.")
        continue

    palpite = int(palpite)
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativa(s).")
        break
    elif palpite < numero_secreto:
        print("O número é maior.")
    else:
        print("O número é menor.")
