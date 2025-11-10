students=[]
for i in range(3):
    name=input("Enter your name: ")
    age=int(input("Enter your age: "))
    city=input("Enter your city: ")
    student={"name":name,"age":age,"city":city}
    students.append({"name":name,"age":age,"city":city})

print("ghir l3mrhom fo9 15ans")
for s in students:
    if s["age"]>15:
        print(f"{s['name']} is {s['age']} years old" is {s['city']} )