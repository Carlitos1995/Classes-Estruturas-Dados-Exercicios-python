Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>> lista_num=[100,200,300,400]
>>> indice=[0,1,2,3]
>>> for i in indice:
	lista_num[i]+=1000
	print(lista_num)

	
[1100, 200, 300, 400]
[1100, 1200, 300, 400]
[1100, 1200, 1300, 400]
[1100, 1200, 1300, 1400]
>>> range(0.4)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    range(0.4)
TypeError: 'float' object cannot be interpreted as an integer
>>> range(0,4)
range(0, 4)
>>> list(range(0,4))
[0, 1, 2, 3]
>>> >>> lista_num=[100,200,300,400]
>>> indice=[0,1,2,3]
>>> for i in range(4):
	lista_num[i]+=1000
	print(lista_num)
	
SyntaxError: invalid syntax
>>> lista_num=[100,200,300,400]
>>> indice=[0,1,2,3]
>>> for i in range:
	lista_num[i]+=1000
	print(lista_num)
	
SyntaxError: multiple statements found while compiling a single statement
>>> l=['rr','rre','ee','tt']
>>> enumerate(l)
<enumerate object at 0x037AB9B8>
>>> list(enumerate(l))
[(0, 'rr'), (1, 'rre'), (2, 'ee'), (3, 'tt')]
>>> #Dividindo as listas
>>> lista= "Bem-Vindo ao Curso de Pyton"
>>> lista[10]
'a'
>>> lista[20]
'e'
>>> lista[:20]
'Bem-Vindo ao Curso d'
>>> lista[10:20]
'ao Curso d'
>>> lista[::2]
'BmVnoa us ePtn'
>>> lista[::3]
'B-n  r  t'
>>> lista[::-1]
'notyP ed osruC oa odniV-meB'
>>> 
