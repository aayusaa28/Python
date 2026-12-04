def sum(func):
    def inner(a,b):
        result=func(a,b)
        return a+b
    return inner

@sum
def show(m,n):
    return m,n

print(show(4,5))
 