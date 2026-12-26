Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>>  lista=[1,2,3,4,5]
 
SyntaxError: unexpected indent
>>> lista=[1,2,3,4,5]
>>> lista
[1, 2, 3, 4, 5]
>>> lista =lista+[6]
>>> lista
[1, 2, 3, 4, 5, 6]
>>> lista=[0]+lista
>>> lista
[0, 1, 2, 3, 4, 5, 6]
>>> lista=lista+[7,8,9,10]
>>> lista
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
>>> lista.append(11)
>>> lista
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
>>> lista.append(11)
>>> lista.append([11])
>>> lista
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, [11]]
>>> del(lista[-1])
>>> lista
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11]
>>> 10*[0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
>>> lista+=10*[0]
>>> lista
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
>>> 50*"-"
'--------------------------------------------------'
>>> 
