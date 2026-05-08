import random

def jogo_adivinhar():
    print("Bem-vindo ao Jogo de Adivinhação!")
    print("Estou pensando em um número entre 1 e 50. Tente adivinhar!")

    numero_secreto = random.randint(1, 50)
    tentativas = 0
    acertou = False

    while not acertou:
        palpite = int(input("Digite seu palpite: "))
        tentativas += 1

        if palpite < numero_secreto:
            print("Muito baixo! Tente um número maior.")
        elif palpite > numero_secreto:
            print("Muito alto! Tente um número menor.")
        else:
            acertou = True
            print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")


jogo_adivinhar()