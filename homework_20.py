#T-1
student = {
   "name": "Ali",
   "age": 17,
   "city": "Tashkent"
}
print(student["name"])
#T-2
car = {
  "brand": "BMW",
  "year": 2022
  }
car["color"] = "blue"
print(car) 
#T-3
person = {
    "name": "Vali",
    "age": 18,
    "city": "Samarkand"
}
person["age"] =20
print(person)
#T-4
user = {
  "username": "admin",
  "password": "12345",
  "email": "admin@gmail.com"
}
del user["password"]  
print(user)
#T-5
fruit = {
   "a": "apple",
   "b": "banana",
   "c": "cherry"
}
for value in fruit.values():
    print(value)    
#T-6
grades = {
     "Ali": 80,
     "Vali": 90,
     "Hasan": 70,
     "Husan": 100
 }

total = sum(grades.values())
print(total)
#T-7
students = {
    "Ali": 75,
    "Vali": 90,
    "Hasan": 65,
    "Husan": 85,
    "Sardor": 95
}
yangi_students = {}

for ism, ball in students.items():
    if ball >= 80:
       yangi_students[ism] = ball
print(yangi_students)
                                    
