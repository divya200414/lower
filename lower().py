Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#upper
#upper()
a="helo
SyntaxError: unterminated string literal (detected at line 1)
a="hello"
a.upper()
'HELLO'
b="python"
b.upper()
'PYTHON'
>>> #lower()
>>> a="python"
>>> a.lower()
'python'
>>> #capitalize
>>> a.capitalize()
'Python'
>>> a.title()
'Python'
>>> e="i am in class"
>>> e.capitalize()
'I am in class'
>>> #startswith
>>> a="code"
>>> a.isupper()
False
>>> a.islower()
True
>>> a.startswith()
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.startswith()
TypeError: startswith expected at least 1 argument, got 0
>>> a.startswith("c")
True
>>> a.endswith("e")
True
>>> a.isalpha()
True
>>> a="python course"
>>> a.isalpha()
False
>>> a.isdigit()
False
>>> a=1234
>>> a.isdigit()
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
>>> a="1234"
>>> a.isdigit()
True
>>> d="divya@1234"
>>> d.isalnum()
False
>>> e="divya1234"
>>> e.isalnum()
True
>>> a.isalnum()
True
