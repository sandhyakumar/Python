import json
students=[
    {
        "name":"sam",
        "id":0.07,
        "course":"AI"
    },
    {
      "name":"Tharun" ,
      "id":21,
      "course":"AI"
    },
    {
        "name":"Harish",
        "id":21,
        "course":"DA"
    },
    {
        "name":"Aaron",
        "id":0.08,
        "course":"CS"
    }
]
with open("students.json","w") as file:
    json.dump(students,file,indent=2)
    print("Successfully uploaded in a json file")
#read 
with open("students.json","r") as file:
    data=json.load(file)
    print(data)
    for student in data:
        print(f"Name:{student['name']},ID:{student['id']},Course:{student['course']}")

#append
new_data=[
    {
     "name":"ashley",
     "id":23,
     "course":"DA"
    }
]
data.append(new_data)

#update
with open("students.json","r") as file:
    data=json.load(file)
    for student in data:
        if student['name']=="Tharun":
            student['id']=29
    with open("students.json","w")as file:
        json.dump(data,file,indent=2)

    