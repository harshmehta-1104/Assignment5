import re
students = {'Harsh': 95,
            'Alice': 90,
            'Bob': 85,
            'Kate': 80}

nametofind = input("Enter the student's name: ")
nametofind = nametofind.strip().title()

if nametofind in students:
    print(f"{nametofind}'s marks are: {students[nametofind]}")
else:
    print(f"Student not found.")
