class dog:
    species= "mammal"
    def __init__(self,name,age):
        self.name = name
        self.age = age

blue = dog("blue",7)
something = dog("bob",3)

print(f"blue is {blue.species}. and bob is also a {something.species}") 
print(f"the dogs name is {blue.name}, and it is {blue.age} Y.O")
print(f"the dogs name is {something.name}. and it is {something.age}Y.O")