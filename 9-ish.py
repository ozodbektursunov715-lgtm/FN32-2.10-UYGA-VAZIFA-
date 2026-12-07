books = ["Python", "Java", "C++", "JavaScript"]

kitob = input("Kitob nomini kiriting: ")

n = "Kitob mavjud" if kitob in books else "Kitob listga qo'shildi"

books.append(kitob) if kitob not in books else None

books.sort()

print("Kitoblar soni:", len(books))
print(books)
print(n)