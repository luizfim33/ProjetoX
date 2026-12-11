# Anny fez guilda.py 
import random
from personagens import Personagem


class Guilda:
    def __init__(self, membros, inimigo):
        self._membros = membros
        self._inimigo = inimigo

    def mostrar_guilda(self):
        print("\n--- GUILDA ---")
        for membro in self._membros:
            print(membro)

    def atacar_inimigo(self):
        for membro in self._membros:
            if membro.esta_vivo():
                membro.atacar(self._inimigo)

    def inimigo_atacar(self):
        vivos = [m for m in self._membros if m.esta_vivo()]

        if vivos:
            alvo = random.choice(vivos)
            self._inimigo.atacar(alvo)
        else:
            print("Todos os membros foram derrotados!")

    def curar_membro(self, numero):
        if numero < 1 or numero > len(self._membros):
            print("Personagem inválido!")
            return False

        membro = self._membros[numero - 1]

        if not membro.esta_vivo():
            print("Esse personagem está derrotado!")
            return False

        membro.curar(20)
        print(membro.nome, "foi curado em 20 pontos de vida!")
        return True

    def verificar_guilda(self):
        for membro in self._membros:
            if membro.esta_vivo():
                return True

        return False


class Inimigo(Personagem):
    def __init__(self, nome):
        super().__init__(nome, 100, 20)

    def atacar(self, alvo):
        print(self.nome, "contra-atacou", alvo.nome)
        alvo.receber_dano(self.forca)

    def mostrar(self):
        print(self.nome, "- Vida:", self.get_vida())

