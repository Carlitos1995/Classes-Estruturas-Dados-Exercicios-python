num=int(input("Digite um numero"))

i=0,soma=0

while i<=num:
    if i % num ==0:
        soma+=i
        i+=1
if(num == 2):
    print(num,"E primo")
    else num:
         print(num,"Nao E primo")
