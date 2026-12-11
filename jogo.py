# Luiz fez jogo.py
from personagens import Guerreiro, Mago, Curandeiro
from guilda import Guilda, Inimigo

guerreiro = Guerreiro("Kalel")
mago = Mago("Rademir Estelar")
curandeiro = Curandeiro("Ayla Blackwood")

inimigo = Inimigo("Goblin Rei")

guilda = Guilda(
    [mago, curandeiro, guerreiro],
    inimigo
)

turnos = 0

print("A guilda enfrenta o Goblin Rei!")

while True:

    print("\n--- MENU DA GUILDA ---")
    print("1 - Ver a guilda")
    print("2 - Atacar o inimigo")
    print("3 - Curar um personagem")
    print("4 - Ver o inimigo")
    print("0 - Sair")

    try:
        escolha = int(input("Selecione sua escolha: "))

        if escolha == 1:
            guilda.mostrar_guilda()

        elif escolha == 2:

            if inimigo.vida <= 0:
                print("O inimigo já foi derrotado!")
            else:
                guilda.atacar_inimigo()

                if inimigo.vida > 0:
                    guilda.inimigo_atacar()

                turnos += 1

        elif escolha == 3:

            print("Escolha quem gostaria de curar:")

            for i, membro in enumerate(guilda._membros, 1):
                print(f"{i} - {membro.nome}")

            try:
                numero = int(input("Digite o número do personagem: "))

                if guilda.curar_membro(numero):
                    guilda.inimigo_atacar()
                    turnos += 1

            except ValueError:
                print("Digite um número válido!")

        elif escolha == 4:
            print("\n--- INIMIGO ---")
            inimigo.mostrar()

        elif escolha == 0:
            print("Fim de jogo! Você saiu da partida.")
            break

        else:
            print("Opção inválida! Tente novamente.")

        if inimigo.vida <= 0:
            print("\nO Goblin Rei foi derrotado!")
            print("VITÓRIA!")
            break

        if not guilda.verificar_guilda():
            print("\nA guilda foi derrotada!")
            print("FIM DE JOGO!")
            break

    except ValueError:
        print("Digite apenas números!")

print("\nTotal de turnos:", turnos)