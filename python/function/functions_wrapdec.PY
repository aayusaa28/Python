import functools

def changecase(func):
    @functools.wraps(func)
    def inner():
      return func.upper()
    return inner

@changecase
def myfunctions():
    return "have a good day"

print(myfunctions.__name__)
    
    
    
    
      
    
    
    
    
    
    
    
    
