def f(var):
    maior=0
 
    igua=0
    aux=""
    ope1="+"
    ope=0

    for i in var:
        if i== ">":
            maior=maior+1
        if i== "=":
            igua=igua+1
        if i== ope1:
           ope =ope+1
        if maior==1 or maior==2 or maior==3 or maior==4:
            aux=aux+" "
            maior=maior+1
        if igua==1:
            aux=aux+" "
            igua=igua+1
        if ope==1:
            aux=aux+" "
            ope=ope+1
            

        aux=aux+i
    return aux 

l=open("leitura.txt","r")
g= open("gerado.txt","w")

tt=l.read()


        
        

g.write(f(tt))
l.close()
g.close()

'''
------Leitura
l=open("leitura.txt","r")
t=l.read()

print(t)
------escrita
ab= open("escrita.txt","w")
ab.write("Gilberto")
ab.write("Carlos")

ab.close()
print(p)
'''
