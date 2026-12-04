#add()
thisset={"apple","banana","orange"}
thisset.add("kiwi")
print(thisset)

#update-used to add list and set or tuple and set also
a={"happy","me"}
b={"sad","not"}
a.update(b)
print(a)

#remove()-used to remove but shows error
#discard()-doesnot show error
#clear()-useed to remove item from set
#del-to delete the set

thisset.remove("apple")
print(thisset)

thisset.clear()
print(thisset)
 
del thisset