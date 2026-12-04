def convert(func):
    def inner():
        return func().upper()
    return inner

@convert
def show():
    a="hii aayusa"
    return a
    
print(show())