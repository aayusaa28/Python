day=3
match day:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("tuesday")
        
#default
rank=2
match rank:
    case 1:
        print("Aayusa")
    case 2:
        print("Abhiyan")
    case _:
        print("noone")
          
#combine using | as or operator
day=1
match day:
    case 1|2|3|4:
        print("exam timee")
    case 5|6|7:
        print("I lovee holiday")
        
        
#use if statement
day=4
month=2
match day:
    case 1|2|3|4 if month==1:
        print("hahahahah")
    case 4|5|6|7 if month==2:
        print("yeahh finally")
        