students = ["Rahul", "Sneha", "Amit", "Priya", "Vikram"]

print(students)
print(students[0])
print(students[-1])
print(students[0:3])

students.append("Anjali")
print(students)

students.insert(2, "Karan")
print(students)

students.remove("Amit")
print(students)

removed = students.pop()
print(removed)
print(students)

students.sort()
print(students)

students.sort(reverse=True)
print(students)