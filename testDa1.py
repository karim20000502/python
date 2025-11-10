#VARIBLES

full_name = " karim aityousef "
birth_year = 2000
current_year = 2027
height = 1.75
is_employed = True
skills = ["python","html","css"]
age = current_year - birth_year
profile={
    "name":full_name,
    "age":age,
    "height":height,
}

#Output

print("Full name:", full_name,"| Type:", type(full_name))
print("age:", age,"| Type:", type(age))
print("height:", height,"| Type:", type(height))
print("Is Employed:", is_employed,"| Type:", type(is_employed))
print("skills:",skills,"| Type:", type(skills))
print("Profile:",profile,"| Type:", type(profile))