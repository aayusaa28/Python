thisdict={
    "brand":"triumph",
    "year":2005,
    "food":"momo"
}
print(thisdict["brand"])
print(thisdict.get("year"))
print(thisdict.values())
print(thisdict.keys())
print(thisdict.items())

#to change
thisdict["brand"]="bwm"
print(thisdict)

thisdict.update({"food":"biryani"})
print(thisdict)