import json

with open("users.json", encoding="utf-8") as f: #чтение исходного файла
    users=json.load(f)

cities={}   #результат

for user in users:  #перебор пользователей
    city=user["address"]["city"]
    cities.setdefault(city, []).append(user["name"])

with open("cities.json", "w", encoding="utf-8") as f:   #запись в новый файл
    json.dump(cities, f, ensure_ascii=False, indent=2)