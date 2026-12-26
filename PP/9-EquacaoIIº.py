import math
#Entrada de dados
a=int(input("digite o valor de a"))
b=int(input("digite o valor de b"))
c=int(input("digite o valor de c"))

delta=b*b-4*a*c
if delta <0:
    print ("A equacao nao possui raizes reais")
    elif delta ==0:
      raiz=(-1*b + math.sqrt(delta)) / (2*a)
      print("As equacao possui uma so raiz que e ",raiz)
      elif delta>0:
          raiz1 =(-1*b + math.sqrt(delta)) / (2*a)
          raiz2 =(-1*b - math.sqrt(delta)) / (2*a)
          print("As raizes da equacao sao ",raiz1,raiz2)
