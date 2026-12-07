a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

numbers = [a, b]

n = numbers[0] if numbers[0] > numbers[1] else numbers[1]

print(n)