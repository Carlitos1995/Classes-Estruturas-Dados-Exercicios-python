Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>> l=['bbbb','ccc','eee']
>>> l
['bbbb', 'ccc', 'eee']
>>> l[0]
'bbbb'
>>> l[1]
'ccc'
>>> l.app
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    l.app
AttributeError: 'list' object has no attribute 'app'
>>> l.append('aaa')
>>> l
['bbbb', 'ccc', 'eee', 'aaa']
>>> l.insert(0,'car')
>>> l
['car', 'bbbb', 'ccc', 'eee', 'aaa']
>>> #Alterar o valor da nossa lista
>>> l[1]
'bbbb'
>>> l[1]='Ang'
>>> l[1]
'Ang'
>>> l
['car', 'Ang', 'ccc', 'eee', 'aaa']
>>> #Apagar elementos
>>> l.clear()
>>> l
[]
>>> l=['bbbb','ccc','eee']
>>> l
['bbbb', 'ccc', 'eee']
>>> l.pop()
'eee'
>>> l
['bbbb', 'ccc']
>>> l.pop(0)
'bbbb'
>>> l
['ccc']
>>> 
