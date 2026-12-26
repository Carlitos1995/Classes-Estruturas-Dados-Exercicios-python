class Retangulo:
    lado_a = None
    lado_b = None
    def init(self, lado_a, lado_b):
        self.lado_a = lado_a
        self.lado_b = lado_b
        print ("Criando uma nova instância retângulo.")
    def calcula_area(self):
        return self.lado_a * self.lado_b
    def calcula_perimetro(self):
        return 2 * (self.lado_a + self.lado_b)

r1=Retangulo()

r1.lado_a=input("Digite o tamanho do cateto 1")
r1.lado_b=input("Digite o tamanho do cateto 2")


print("A area e",r1.init)


