'''
f=open ("a.txt","w")
f.write("linha um\n linha dois \n linha tres\n")
f.close()

O método readline lê todos os caracteres até,
e incluindo, o próximo caractere de nova linha:
'''
'''
readlines retorna todas as linhas restantes
como uma lista de strings:
'''
'''
print (f.readlines())

print (f.readline())

print (f.readlines())
'''

f=open("a.txt","r")
f2 = open("b.txt", "w")

def filtraArquivo(f1, f2):
    while 1:
        texto = f1.read()
        f2.write(texto)
       
         
    f1.close()
    f2.close()

ler = input("ler caracter")
j=filtraArquivo(f, ler)
print(j)
