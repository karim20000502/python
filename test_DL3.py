people= [
    {"name": "hakim", "age": 20, "city": 'rabat'},
    {"name": "youssef", "age": 22, "city": 'fas'}
]

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

new_preson= {"name":name,"age":age,"city":city}
people.append(new_preson)

print("\nUpdated People list:")
for p in people:
    print(p)