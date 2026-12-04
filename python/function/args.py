def sum(*args):
    total=0
    for x in args:
        total+=x
        
    return(total)
        
add=sum(1,4,5,2)
print(add)

#normal argument and args

def func(School,*teacher):
    for x in teacher:
        print(School,x)
        
func("National","Aayusa","rita","pooja")


#min

def min(*args):
    mini=args[0]
    for x in range(len(args)):
        if args[x]<mini:
           mini=args[x]
    
    print(mini)        
  
min(4,5,7,2,3)                      
                        
                        