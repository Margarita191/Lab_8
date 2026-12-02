route = input("Маршрут: ")
distance = float(input("Відстань, км: "))
price_per_km = float(input("Вартість одного кілометра, грн: "))

total_cost = distance * price_per_km

with open("rezultat.txt", "w", encoding="utf-8") as file:
    file.write("ІНФОРМАЦІЯ ПРО ПОЇЗДКУ\n")
    file.write(f"Маршрут: {route}\n")
    file.write(f"Відстань: {distance:.2f}\n")
    file.write(f"Вартість одного кілометра: {price_per_km:.2f}\n")
    file.write(f"Загальна вартість поїздки: {total_cost:.2f}\n")

print("Звіт успішно збережено у файл 'rezultat.txt'!")
