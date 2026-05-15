Python 3.12.0 (tags/v3.12.0:0fb18b0, Oct  2 2023, 13:03:39) [MSC v.1935 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #striding
>>> a = "Data Science"
>>> a[::2]
'Dt cec'
>>> a[::]
'Data Science'
>>> a[0::1]
'Data Science'
>>> a[5::1]
'Science'
>>> [5::2]
SyntaxError: invalid syntax
>>> a[5::2]
'Sine'
>>> b = "Data Structures"
>>> b[::3]
'Datcr'
>>> b[::6]
'Dtr'
>>> b[::7]
'Drs'
>>> b[9:]
'ctures'
>>> #Negative Sliding
>>> c = "the art of code"
>>> cc[1:10:3]
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    cc[1:10:3]
NameError: name 'cc' is not defined. Did you mean: 'c'?
>>> c[1:10:3]
'ha '
>>> c[1:8:5]
'ht'
>>> c[:8:2]
'teat'
>>> c[::]
'the art of code'
c[::-1]
'edoc fo tra eht'
c[5:4:1]
''
c[4:5:1]
'a'
c[-8:-3:-1]
''
c[-3:-8:-1]
'oc fo'
c[-2:-11:-1]
'doc fo tr'
c
'the art of code'
c[::-1]
'edoc fo tra eht'
