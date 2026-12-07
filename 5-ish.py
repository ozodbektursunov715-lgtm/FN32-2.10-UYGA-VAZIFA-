products = ["Telefon", "Noutbuk", "Planshet", "Televizor"]

mahsulot = input("Mahsulot nomini kiriting: ")

n = "Mahsulot mavjud" if mahsulot in products else "Mahsulot topilmadi"

print(n)