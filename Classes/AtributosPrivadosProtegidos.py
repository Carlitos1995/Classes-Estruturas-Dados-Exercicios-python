
''''
class atributos:
    atr="Angola"
    _at="PPPPP"


a=atributos
a.atr
''''


class Mamifero(object):
"""lição de casa: implementar"""
class Cao():
    qt_patas = 4
    carnivoro = True
    nervoso = False
    def __init__(self, nome):
        self.nome = nome
    def latir(self, vezes=1):
        # quando nervoso, late o dobro
        vezes = vezes + (self.nervoso * vezes)
        print self.nome + ':' + ' Au!' * vezes
    def __str__(self):
        return self.nome
    def __repr__(self):
        return 'Cao({0!r})'.format(self.nome)

