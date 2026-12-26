Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>> lista
[1, 2, 8, 5, 15, 3, 6, 8]
>>> lista=['a',3]
>>> lista
['a', 3]
>>> lista=[['a','e','r'],[4,6,8],[]]
>>> lista
[['a', 'e', 'r'], [4, 6, 8], []]
>>> lista[0]
['a', 'e', 'r']
>>> lista[2]
[]
>>> lista[0]
['a', 'e', 'r']
>>> lista[0][1]
'e'
>>> lista[1][1]
6
>>> lista[4][1]
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    lista[4][1]
IndexError: list index out of range
>>> #list esta interpetado na linguagem do pyton
>>> #len e abriviacao de lengh
>>> len(lista)
3
>>> lista
[['a', 'e', 'r'], [4, 6, 8], []]
>>> len("Carlitos")
8
>>> lista
[['a', 'e', 'r'], [4, 6, 8], []]
>>> lista[len(lista)]
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    lista[len(lista)]
IndexError: list index out of range
>>> lista[len(lista)-1]
[]
>>> lista[0]
['a', 'e', 'r']
>>> lista[-1]
[]
>>> lista[0][-1]
'r'
>>> 
