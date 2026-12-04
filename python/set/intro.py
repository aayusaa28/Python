fruits={"apple","banana","orange"}
print(fruits)
#sets are unchangeable but we can add and remove
#sets are unordered so it doesnot have anyy index number its random
#duplicate are not allowed
aset={"apple","banana","apple"}
print(aset)

#true and 1 are same and false and 0 are same


#set constructor
thisset= set(("aayu","abhi","adhikari"))
print(thisset)
print(type(thisset))

#to access we will use loop
game={"ball","badminton","cricket"}
for x in game:
    print(x)
    
print("ball" in game)