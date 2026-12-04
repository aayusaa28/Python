fruits=["apple","banana","orange"]
#to add the element
fruits.insert(1,"mango")
print(fruits)

#to replacee or change
fruits=["apple","banana","orange"]
fruits[1]="kiwi"
print(fruits)
fruits[1:3]=["papaya","watermelon"]
print(fruits)

#append- adding items in last place
fruits.append("papaya")
print(fruits)

#extend-to add the items of 2 lists or tuples
a=["game","time","fun"]
b=["study","book","pencil"]
a.extend(b)
print(a)

c=["game","time","fun"]
d=(("study","book","pencil"))
c.extend(d)
print(c)