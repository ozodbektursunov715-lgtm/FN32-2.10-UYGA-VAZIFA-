results = [45, 78, 90, 35, 60]

ball = int(input("Imtihon balini kiriting: "))

n = "Imtihondan o'tdi" if ball >= 60 else "Imtihondan o'tmadi"

results.append(ball)
results.sort()

print(results)
print(n)