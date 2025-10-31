students = ["Alex", "Jordan", "Skylar"]

print(students)

students.append("James")

print(students)

if "Skylar" in students:
    students.remove("Skylar")
else:
    print("person not found")


print(students)