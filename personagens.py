# Lucas Quechini fez personagens.py
class Personagem:
    def __init__ (self, nome, vida, forca):
        self.nome = nome
        self.vida_ = vida
        self.forca = forca 

    def get_vida(self):
        return self._vida
    
    def esta_vivo(self):
        return self._vida > 0

    def receber_dano(self, dano):
        self._vida-= dano

        if self._vida < 0:
         self._vida = 0

    def curar(self, pontos):
        self._vida += pontos

    def atacar(self,alvo):
        alvo.receber_dano(self.forca)

    def _str_(self):
        return f"{self.nome} - Vida: {self._vida}"

class Mago(Personagem):
    def __init__(self, nome):
        super().__init__(nome, 100, 20)
        self.mana = 50

    def atacar(self, alvo):
        if self.mana >= 10:
            alvo.receber_dano(30)
            self.mana -= 10

class Guerreiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, 150,25)
        self.escudo = True

    def atacar(self, alvo):
        alvo.receber_dano(25)

class Curandeiro(Personagem):
    def  __init__(self,nome):
        super().__init__(nome,100, 10)

    def atacar(self, alvo):
        alvo.receber_dano(5)

    def curar_outro(self, alvo, pontos):
        alvo.curar(pontos)

     

