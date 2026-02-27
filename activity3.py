class parrot:
    species= "bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age

blue = parrot("blue",7)
something = parrot("coolparrot",3)

print(f"blue is {blue.species}. and coolparrot is also a {something.species}") 
print(f"the parrots name is {blue.name}, and it is {blue.age} Y.O")
print(f"the parrots name is {something.name}. and it is {something.age}Y.O")