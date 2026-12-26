Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>> #No Pyton temos um operador que verifia se um elemento esta contido ou nao na lista e e o IN
>>> 2 in (1,2,3,4,5)
True
>>> 6 in (1,2,3,4,5)
False
>>> 6 not in(1,2,3,4,5)
True
>>> 1 in range(1,6,)
True
>>> list(range(1,6,))
[1, 2, 3, 4, 5]
>>> x = range(1,6)
>>> if 3 in x:
	print("Contido")
	else:
		
SyntaxError: invalid syntax
>>> else:
	
SyntaxError: invalid syntax
>>> if 3 in x:
	print("Contido")
	  else:
		  
SyntaxError: unexpected indent
>>> if 3 in x:
	print("Contido")
else:
	print("Nao contido")

	
Contido
>>> if 0 in x:
	print("Contido")
else:
	print("Nao contido")

	
Nao contido
>>> 
