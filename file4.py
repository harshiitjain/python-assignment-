student_info = {"name": "Rahul", "age": 20, "course": "BTech", "city": "Pune"}

print(student_info)
print(student_info["name"])
print(student_info.get("course"))

student_info["age"] = 21
student_info["email"] = "rahul@example.com"
print(student_info)

student_info.pop("city")
del student_info["course"]
print(student_info)

print(student_info.keys())
print(student_info.values())