#single element

tu=("aayusa",)
print(type(tu))

#changing method in tuple by converting into list

tu=("apple","banana","orange")
x=list(tu)
x.insert(2,"papaya")
tu=tuple(x)
print(tu)

#by adding tuple 
tu1=("kiwi",)
tu+=tu1
print(tu)