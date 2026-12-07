fruits = ["Olma", "Banan", "Uzum", "Anor"]

meva = input("Meva nomini kiriting: ")

n = "Meva o'chirildi" if meva in fruits else "Bunday meva mavjud emas"

fruits.remove(meva) if meva in fruits else None

print(fruits)
print(n)