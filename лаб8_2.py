with open("rezultat.txt", "r", encoding="utf-8") as file:
    data = file.readlines()

route = data[1].split(":", 1)[1].strip()
distance = float(data[2].split(":", 1)[1].strip())
price_per_km = float(data[3].split(":", 1)[1].strip())

total_cost = distance * price_per_km

print("Зчитані початкові дані:")
print(f"Маршрут: {route}")
print(f"Відстань: {distance:.2f} км")
print(f"Вартість одного кілометра: {price_per_km:.2f} грн")
print(f"Повторно обчислена вартість поїздки: {total_cost:.2f} грн")
