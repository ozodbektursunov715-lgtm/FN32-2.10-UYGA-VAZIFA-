students = ["Ali", "Vali", "Sardor", "Jasur"]

ism = input("Yangi o'quvchi ismini kiriting: ")

n = "O'quvchi qo'shildi" if ism not in students else "Bu o'quvchi ro'yxatda bor"

students.append(ism) if ism not in students else None

print(students)
print(n)