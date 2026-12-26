num=int(input("Digite o valor:"))
i=2
n_divisores=0
n_comparacoes=0

while i<=num/2:
    n_comparacoes = n_comparacoes + 1
    if num % i == 0:
        n_divisores = n_divisores+1
        i=i+1

        if n_divisores == 0:
            print("O numero e primo")
            else:
               print("O numero fornecido possui",n_divisores)
               print("Numero de comparacoes realizadas",n_comparacoes)
