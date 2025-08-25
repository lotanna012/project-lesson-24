class ferrari:
    species= "car"
    def __init__(self,name,age):
        self.name=name
        self.age=age
ferrari1=ferrari("fer1",100)
ferrari2=ferrari("fer2",70)

print("fer1 is a {}".format(ferrari1.species))
print("fer2is a {}".format(ferrari2.species))


print("{}is{} years old".format(ferrari1.name,ferrari1.age))
print("{}is{} years old".format(ferrari2.name,ferrari2.age))
