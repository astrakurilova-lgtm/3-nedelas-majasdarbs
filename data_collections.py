print("--- Saraksti ---")

# Izveido sarakstu
numbers = [1, 2, 3, 4, 5]

# Pievieno elementu
numbers.append(6)

# Dzēš pēdējo elementu
numbers.pop()

# Aprēķina summu un vidējo ar for ciklu
total = 0
count = 0

for num in numbers:
    total += num
    count += 1

average = total / count

print(f"Summa: {total}, Vidējais: {average}")

# Filtrē pāra skaitļus
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(f"Pāra skaitļi: {even_numbers}")

# Slice piemēri
print(f"Pirmie 3: {numbers[:3]}")
print(f"Pēdējie 2: {numbers[-2:]}")
print(f"Katrs otrais: {numbers[::2]}")


print("\n--- Vārdnīcas ---")

# Izveido vārdnīcu
studenti = {
    "Anna": 85,
    "Jānis": 72,
    "Līga": 95
}

# Pievieno un maina vērtību
studenti["Pēteris"] = 88
studenti["Jānis"] = 75

# Iterē cauri vārdnīcai
for name, grade in studenti.items():
    print(f"{name}: {grade}")

# Atrod labāko studentu
best_name = ""
best_grade = 0

for name, grade in studenti.items():
    if grade > best_grade:
        best_grade = grade
        best_name = name

print(f"Labākais students: {best_name} ({best_grade})")


print("\n--- Studenti ar atzīmi >= 80 ---")

# Saraksts ar vārdnīcām
students_list = [
    {"name": "Anna", "grade": 85},
    {"name": "Jānis", "grade": 75},
    {"name": "Līga", "grade": 95},
    {"name": "Pēteris", "grade": 88}
]

# Filtrē >= 80
filtered_students = []

for student in students_list:
    if student["grade"] >= 80:
        filtered_students.append(student)

# enumerate + f-string
for index, student in enumerate(filtered_students, start=1):
    print(f"{index}. {student['name']} — {student['grade']}")