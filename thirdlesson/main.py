# counts = {}
#
# # Читаем файл
# with open("shop.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         site = line.strip()
#
#         if site == "":
#             continue
#
#         if site not in counts:
#             counts[site] = 0
#
#         counts[site] += 1
#
# # Общее количество посещений
# total_visits = sum(counts.values())
#
# # Поиск самого посещаемого
# best_site = None
# best_count = 0
#
# for site, count in counts.items():
#     if count > best_count:
#         best_count = count
#         best_site = site
#
# # Вывод в консоль
# print("Статистика посещений:")
# for site, count in counts.items():
#     percent = (count / total_visits) * 100
#     print(f"{site}: {count} ({percent:.2f}%)")
#
# print("\nСамый посещаемый сайт:")
# print(f"{best_site} — {best_count} ({(best_count / total_visits) * 100:.2f}%)")
#
# # Сохранение отчета
# with open("visit_report.txt", "w", encoding="utf-8") as f:
#     f.write("======= VISIT REPORT =======\n")
#     f.write(f"Общее количество посещений: {total_visits}\n\n")
#
#     for site, count in counts.items():
#         percent = (count / total_visits) * 100
#         f.write(f"{site}: {count} ({percent:.2f}%)\n")
#
#     f.write("\nСамый посещаемый сайт:\n")
#     f.write(f"{best_site} — {best_count} ({(best_count / total_visits) * 100:.2f}%)\n")









import csv

# students = []
# with open('students.csv', "r", encoding='utf-8') as f:
#     reader = csv.DictReader(f)
#     # for row in reader:
#     #     students.append(row)
#     for row in reader:
#         row["age"] = int(row["age"])
#         row["grade"] = int(row["grade"])
#         students.append(row)
#
# print(students)



# students = [
#     {"name": "Ali", "age": 19, "grade": 90},
#     {"name": "Diana", "age": 19, "grade": 78}
# ]
#
# with open('out_students.csv', 'w', encoding="utf-8") as f:
#     fieldnames = ['name', 'age', 'grade']
#     writer = csv.DictWriter(f, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(students)


import json

# with open ('profile.json', 'r', encoding='utf-8') as f:
#     data = json.load(f)
#
# print(data)
# print(type(data))

data = {
    "course":"AI python",
    "lesson": 3,
    "topics":["files","csv","json"],
    "students": 13
}
with open('meta.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
