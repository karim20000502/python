peole=[
    {"name":"abdo","age":26 ,"city":"casablanca"},
    {"name":"hakim","age":20,"city":'rabat'},
    {"name":"youssef","age":22,"city":'fas'}
]

for p in peole:
    if p["age"]<22:
         print ("Name:",p["name"],"Age:",p["age"],"City:",p["city"])
