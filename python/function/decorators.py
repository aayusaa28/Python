def my_upper(func):
    def inner():
        return func().upper()
    return inner
 
@my_upper
def show():
    return "my name"

print(show())
    
    
     
    

    