print("--- Saraksti ---")

numbers = [1, 2, 3, 4, 5]
numbers.append(6)
numbers.pop()

total = 0
count = 0
for num in numbers:
    total += num
    count += 1
average = total / count
print(f"Summa: {total}, Vidējais: {average}")

even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print(f"Pāra skaitļi: {even_numbers}")

print(f"Pirmie 3: {numbers[:3]}")
print(f"Pēdējie 2: {numbers[-2:]}")
print(f"Katrs otrais: {numbers[::2]}")
print("\n--- Vārdnīcas ---")

studenti = {
    "Anna": 85,
    "Jānis": 72,
    "Līga": 95
}
studenti["Pēteris"] = 88
studenti["Jānis"] = 75

for name, grade in studenti.items():
    print(f"{name}: {grade}")

best_name = ""
best_grade = 0
for name, grade in studenti.items():
    if grade > best_grade:
        best_grade = grade
        best_name = name
print(f"Labākais students: {best_name} ({best_grade})")