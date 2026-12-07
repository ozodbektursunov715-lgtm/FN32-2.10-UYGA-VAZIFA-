contacts = ["Ali", "Vali", "Sardor", "Jasur"]

nom = input("Kontakt nomini kiriting: ")

n = "Kontakt topildi" if nom in contacts else "Kontakt topilmadi"

print(n)

javob = input("Ro'yxatdan o'chirishni xohlaysizmi? (ha/yo'q): ") if nom in contacts else "yo'q"

n = contacts.remove(nom) if javob == "ha" else None
n = contacts

print(n)