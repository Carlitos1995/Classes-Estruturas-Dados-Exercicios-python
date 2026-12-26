Python 3.6.1 (v3.6.1:69c0db5, Mar 21 2017, 17:54:52) [MSC v.1900 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
 RESTART: C:/Users/hp/Documents/Nova pasta/PYTON/Estrutura de Dados Pyton/listas.py 
>>> lista
[1, 2, 8, 5, 15, 3, 6, 8]
>>> ["fff",4,"eee"]
['fff', 4, 'eee']
>>>  type ['fff', 4, 'eee']
 
SyntaxError: unexpected indent
>>>  type ['fff', 4, 'eee']
 
SyntaxError: unexpected indent
>>> type['fff', 4, 'eee']
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    type['fff', 4, 'eee']
TypeError: 'type' object is not subscriptable
>>>  type (['fff', 4, 'eee'])
 
SyntaxError: unexpected indent
>>> type(['fff',4,'ttt'])
<class 'list'>
>>> type([])
<class 'list'>
>>> lista[0]
1
>>> lista[4]
15
>>> lista[1]+lista[3]
7
>>> l=['a','d']
>>> l
['a', 'd']
>>> l[0]
'a'
>>> 
=============================== RESTART: Shell ===============================
>>> #ctr f6 reneciar o shel
>>> lista =list("Java")
>>> lista
['J', 'a', 'v', 'a']
>>> lista=list((4,5,8))
>>> lista
[4, 5, 8]
>>> lista=list(("Java",))
>>> lista
['Java']
>>> a=(5)
>>> type(a)
<class 'int'>
>>> a
5
>>> a=(5,)
>>> a
(5,)
>>> type(a)
<class 'tuple'>
>>> 
