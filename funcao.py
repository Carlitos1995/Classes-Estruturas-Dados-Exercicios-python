def fat(n):
    if n<0:
        return "Erro nao existe fatorial de um nume negativo"
    elif n == 0:
        return 1;
    else:
        fat = n;
        for i in range(1,n):
            fat=fat*i
            return i
