lista0=['<soma>','=>',['<id>','=','<n>','+','<n>']]
listaId=['A','B']
listaN=['0','1','2','3','4','5','6','7','8','9']

print("         ",lista0[0],lista0[1],lista0[2][0],lista0[2][1],lista0[2][2],lista0[2][3],lista0[2][4])


var=str(input("Digite a espressao ou senteça:"))
i=0
while listaId[i] == ' ':
    i=i+1
if(var==listaId[i]):
        lista0[2][0]=var
        print("                ",lista0[1],var,lista0[2][1],lista0[2][2],lista0[2][3],lista0[2][4])
else:
	print("A senteça nao pode ser gerada pela gramatica")


'''
##dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddr	
var1=str(input("Digite a espressao ou senteça:"))
j=0
while lista0[j]== ' ':
  j=j+1   
if(var1==lista0[j]):
        lista0[2][1]=var1
        print("                    ",lista0[1],lista0[2][0],var1)
else:
        print("A senteça nao pode ser gerada pela gramatica")
        
 '''                    

	

