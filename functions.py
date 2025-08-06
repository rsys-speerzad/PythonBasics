# The def keyword begins a function definition.
# Each function can have zero or more formal parameters in () parenthesis, followed by a : colon.
# Statements for the body of the function begin on the line following def and must be indented in a block.
def add_two_numbers(num1, num2):
    # use isinstance function to check type of parameter
    if not isinstance(num1, int) and not isinstance(num2, int):
        return 0
    else:
        return num1 + num2

result = add_two_numbers(10, 20)
print(result)

print(add_two_numbers("10", "20"))

# def foo(p1,p2,p3....pn)

# arbitrary arguments
def foo(*args):
    print(type(args))
    print(args)

foo()
foo(1)
foo(1, 2, 3)
foo("a", "b", "c")
foo(1.1, 2.2)

# keyword arguments
# you can also send arguments with the key = value syntax
# this way the order of the arguments does not matter
def myfunc(child1, child2, child3):
    print(child1, child2, child3)

myfunc(child1=1, child3=2, child2=3)

# arbitrary keyword arguments
def myfunc2(**kwargs):
    print(type(kwargs))
    print("His last name is " + kwargs["lastname"])

myfunc2(lastname="Joe")

# default parameter value
def myfunc3(param="default"):
    print(param)

myfunc3()
myfunc3(1)

# position only argument
def myfunc4(x, y, /):
    print(x, y)

# myfunc4(y=1, x=4)
# Traceback (most recent call last):
#   File "C:\Users\Shahid\PycharmProjects\PythonBasics\functions.py", line 55, in <module>
#     myfunc4(y=1, x=4)
# TypeError: myfunc4() got some positional-only arguments passed as keyword arguments: 'x, y'
myfunc4(4,6)

# keyword only arguments
def myfunc5(*, x, y):
    print(x, y)

# this is incorrect
# myfunc5(1,2)

myfunc5(x=1, y=2)

# combine both

def myfunc6(a, b, /, *, c, d):
    print(a, b, c, d)

myfunc6(1,2,c=3,d=4)