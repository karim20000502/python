#VARIBLES

full_name="abdel"
birth_year = 2001
current_year = 2006
height = 1.70
is_enrolled = False
skills = ["python","html","css"]
age = current_year - birth_year

#Add a new skill
skills.append("git,javascript")

#delete skill
skills.remove("python")

#Profile dictionary
profile={
    "name":full_name,
    "age":age,
    "registered":is_enrolled,

}
#Add a new Profile
profile["city"]= "agadir"
profile["job"]= "developer"
profile["level"]="beginner"


#Output
print("full name:", full_name,"| Type:", type(full_name))
print("age:", age,"| Type:", type(age))
print("registered:", is_enrolled,"| Type:", type(is_enrolled))
print("skills:",skills,"| Type:", type(skills))
print("profile:",profile,"| Type:", type(profile))
print("height:",height,"| Type:", type(height))
