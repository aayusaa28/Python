#keyword
def aayusa(*,bird,animal):
    print(bird,animal)
    
aayusa(bird="sparrow" ,animal="dog")


#positional
def abhiyan(animal,bird,/):
    print(animal,bird)
    
abhiyan("dog","parrot")


#both
def abhiyan(animal,/,*,bird):
    print(animal,bird)
    
abhiyan("dog",bird="parrot")