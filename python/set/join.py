#The union() and update() methods joins all items from both sets.
#The intersection() method keeps ONLY the duplicates.&
#The difference() method keeps the items from the first set that are not in the other set(s).
#The symmetric_difference() method keeps all items EXCEPT the duplicates.

fruits={"apple","orange","kiwi"}
games={"badminton","cricket","ball"}
both=fruits.union(games)
print(both)

a={1,2,3,4}
b={3,4,5,6,7}
a.update(b) #only with update we can use same set without creating another
print(a)

c=a.intersection(b)
print(c)

d=a.difference(b)
print(c)

e=a.symmetric_difference(b)
print(e)

fruits.intersection_update(games)
print(fruits)   #similar with symmetric_difference_update and difference_update