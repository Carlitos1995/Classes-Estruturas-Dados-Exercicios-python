'''
class Ponto:

    pass#nao tem nenhum efeito ,so esta aqui porque preccissa
f= Ponto()
   
f.x=4
f.y=90
print(f.x,f.y)

print(f)
'''

class Pessoa:
    def __init__(self, nome, idade, genero): # O construtor recebe 3
# parâmetros
        self.nome = nome # o atributo nome da instancia que está
# sendo criada recebe o valor do
# parâmetro nome, e assim por diante...
        self.idade = idade
        self.genero = genero

        x = Pessoa("Augusta", 23, "F")
        y = Pessoa("Fábio", 30, "M")
        print(x)
        

        

