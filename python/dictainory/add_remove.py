#to add similar to change
thisdict={
    "brand":"triumph",
    "year":2005,
    "food":"momo"
}
thisdict["game"]="volleyball"
print(thisdict)

thisdict.update({"author":"Aayusa"})
print(thisdict)


#remove
thisdict.pop("food")
print(thisdict)

thisdict.popitem()#delete last inserted item
print(thisdict)

del thisdict["brand"]
print(thisdict)

thisdict.clear()
print(thisdict)

del thisdict