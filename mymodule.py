def greeting(name):
    print('hello, '+name)

def sum(a,b):
    result=a+b
    print('result',result)
    return result

def diff(a,b):
    result=a-b
    print('result',result)
    return result

def mul(a,b):
    result=a*b
    print('result',result)

# name='abc'
# print('name',name)

print('name',__name__) #'mymodule'
if __name__=='__main__':
    print('this is from mymodule')
    print('hello my module')