i=1
while i<6:
    print(i)
    i+=1

#break
i=0
while i<5:
    print(i)
    if(i==3):
     break
    i+=1

#continue
i=6
while i<15:
    i+=1
    if(i==10):
        continue #condition first beacuse continue skips the below line
    print(i)

#else
i=5
while i<10:
      print(i)
      i+=1
else:
    print("sorry")

