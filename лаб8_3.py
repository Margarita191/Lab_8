with open("zhurnal.txt", "a", encoding="utf-8") as file:
    while True:
        order_id = input("Номер заявки: ")
        client_name = input("Ім'я замовника: ")
        device = input("Пристрій: ")
        issue = input("Опис несправності: ")

        file.write(
            f"Номер заявки: {order_id}; "
            f"Ім'я замовника: {client_name}; "
            f"Пристрій: {device}; "
            f"Опис несправності: {issue}\n"
        )

        answer = input("Додати ще одну заявку? (так/ні): ")
        if answer.strip().lower() != "так":
            break

with open("zhurnal.txt", "r", encoding="utf-8") as file:
    records = file.readlines()

print("\nЖУРНАЛ РЕЄСТРАЦІЇ ЗАЯВОК НА РЕМОНТ:")
for line in records:
    print(line.strip())
