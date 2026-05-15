Python 3.12.0 (tags/v3.12.0:0fb18b0, Oct  2 2023, 13:03:39) [MSC v.1935 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #String Methods
>>> a = "Data Science"
>>> len(a)
12
>>> b =""
>>> len(b)
0
>>> c = " "
>>> len(c)
1
>>> a.count("a")
2
>>> a.count("c")
2
>>> b = "jonny jonny yes pappa eating suger no pappa"
>>> b.count("jonny")
2
>>> b.count("n")
6
>>> b.find("a")
17
>>> b.find("j")
0
>>> b.find("jonny")
0
>>> c = "jonny jonny yes pappa\neating suger no pappa\t telling lies no pappa\n open your mouth hahaha"
>>> c
'jonny jonny yes pappa\neating suger no pappa\t telling lies no pappa\n open your mouth hahaha'
>>> c = "jonnyjonnyyespappa\neatingsugernopappa\ttellingliesnopappa\nopenyourmouthhahaha"
>>> c
'jonnyjonnyyespappa\neatingsugernopappa\ttellingliesnopappa\nopenyourmouthhahaha'
>>> a = "name\ncollege\tbrench"
>>> print(a)
name
college	brench
print(c)
jonnyjonnyyespappa
eatingsugernopappa	tellingliesnopappa
openyourmouthhahaha
 c
 
SyntaxError: unexpected indent
c
'jonnyjonnyyespappa\neatingsugernopappa\ttellingliesnopappa\nopenyourmouthhahaha'
print(c)
jonnyjonnyyespappa
eatingsugernopappa	tellingliesnopappa
openyourmouthhahaha
c = "jonnyjonnyyespappa\neatingsugernopappa\ntellingliesnopappa\nopenyourmouthhahaha"
print(c)
jonnyjonnyyespappa
eatingsugernopappa
tellingliesnopappa
openyourmouthhahaha
c = "jonny jonny yes pappa\n eating suger no pappa\n telling lies no pappa\nopenyour mouth hahaha"
print(c)
jonny jonny yes pappa
 eating suger no pappa
 telling lies no pappa
openyour mouth hahaha
a = "work work until you get success"
a.replace("work","Hard")
'Hard Hard until you get success'
a.replace("work,"Hard",1)
          
SyntaxError: unterminated string literal (detected at line 1)
a.replace("work","Hard",1)
          
'Hard work until you get success'
a.replace("Hard work","Work hard")
          
'work work until you get success'
print(a.replace("Hard work", "Work hard"))
          
work work until you get success
a
          
'work work until you get success'
a.replace("work work", "hard work")
          
'hard work until you get success'
a = "Naga Keerthi"
          
a.strip()
          
'Naga Keerthi'
a.rstrip()
          
'Naga Keerthi'
a.lstrip()
          
'Naga Keerthi'
print(a.lstrip())
          
Naga Keerthi
print(a.strip())
          
Naga Keerthi
print(a.rstrip())
          
Naga Keerthi
