def dept():
    print('CSE')
dept()

def dept_name(name):
    print(f'My dept. name is {name}')
    return dept()
dept_name('Computer Science and Engineering')

def add():
    a=10
    b=40
    result=a+b
    print(result)
    return result
add()

def add1(a,b):
    result=a+b
    print(result)
    return result
add1(45,30)

def mulp():
    x=int(input('x= '))
    y=int(input('y= '))
    result=x*y
    print(result)
    return result
mulp()

def add_mulp():
    sum=add() + mulp()
    print(sum)
    return sum
add_mulp()

def user_input():
    x=int(input('x= '))
    y=int(input('y= '))
    x1=int(input('x1= '))
    x2=int(input('x2= '))
    y1=int(input('y1= '))
    y2=int(input('y2= '))
    return x1,x2,y

