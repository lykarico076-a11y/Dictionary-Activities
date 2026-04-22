# Activity 1
student = {
    "name": "Ana",
    "age": 20,
    "course": "IT"
}
print(student["name"])

# Activity 2
student = {"name": "Ana", "age": 20}
student["grade"] = 95
student["age"] = 21
print(student)

# Activity 3
car = {"brand": "Toyota", "model": "Corolla", "year": 2020}
for key, value in car.items():
    print(key, ":", value)

# Activity 4
phonebook = {
    "Ana": "09123456789",
    "Ben": "09234567890",
    "Cara": "09345678901"
}

name = "Ana"  # change this if needed

if name in phonebook:
    print("Phone number:", phonebook[name])
else:
    print("Name not found")
