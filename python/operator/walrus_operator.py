#without walrus
game=list()
while True:
    x=input("Your fav game:")
    if x=="Quit":
        break
    game.append(x)
   
print(game)
    
#using walrus(:=)
aayusa=list()
while(x:=input("Aayusa's features:"))!="Quit":
   aayusa.append(x)
print(aayusa)


