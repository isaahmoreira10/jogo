import random

def jogar():
    numero_secreto = random.randint(1, 100)
    tentativas = 0

    print("🎯 Bem-vindo ao Jogo da Adivinhação!")
    print("Estou pensando em um número entre 1 e 100...")

    while True:
        try:
            palpite = int(input("Digite seu palpite: "))
        except ValueError:
            print("Por favor, digite um número válido.")
            continue

        tentativas += 1

        if palpite < numero_secreto:
            print("🔼 Muito baixo! Tente novamente.")
        elif palpite > numero_secreto:
            print("🔽 Muito alto! Tente novamente.")
        else:
            print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas!")
            break

if __name__ == "__main__":
    jogar()



