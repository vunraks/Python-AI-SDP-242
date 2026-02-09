#1
# nums = [3, -1, 0, 7, -5, 0, 12, -8]
# nums.sort()
# nums = [x for x in nums if x != 0]
# print(nums)
from itertools import count

#2
#scores = [50, 70, 90, 40, 100, 65]
#scores_copy = scores.copy()
#scores_copy.remove(min(scores_copy))
#scores_copy.remove(max(scores_copy))
#scores_copy.sort()
#print("Исходник:", scores)
#print("Копия:", scores_copy)


#3
# items = ["apple", "banana", "apple", "orange", "banana", "apple"]
# most_common = max(items, key=items.count)
# print(most_common, items.count(most_common))


#4
# nums = [10, 3, 25, 7, 14, 9, 2]
# even_nums = [x for x in nums if x %2 == 0]
# odd_nums = [x for x in nums if x %2 != 0]
# even_nums.sort()
# odd_nums.sort()
# print("Четные:",even_nums)
# print("Нечетные:",odd_nums)

#5
# queue = ["Alex", "Bob", "Kate"]
# queue.append("Jim")
# queue.pop(0)
# print(queue)

#6
# nums = [4, 7, 1, 9, 7, 3]
# index = nums.index(7)
# nums[index] = 0
# print(nums)

#7
# nums = [1, 2, 3, 4, 5]
# nums.reverse()
# print('nums)






#1
# student = {
# #     "name": "Alex",
# #     "age": 18,
# #     "grade": 80
# # }
# # student["grade"] +=5
# # if student["grade"] >= 90:
# #     print("Отличник")
# # else:
# #     print("Есть куда расти")


#2
# grades = {
#     "math": 90,
#     "physics": 75,
#     "history": 88,
#     "english": 92
# }
# avarage = sum(grades.values()) / len(grades)
# best_subject = max(grades, key=grades.get)
#
# print(avarage, best_subject)



#3
# products = {
#     "apple": 120,
#     "banana": 90,
#     "orange": 150,
#     "kiwi": 200
# }
# expensive = [name for name, price in products.items() if price > 100]
# expensive.sort()
# print(expensive)


#4
# words = ["cat", "dog", "cat", "bird", "dog", "cat"]
# freq = {}
# for word in words:
#     freq[word] = freq.get(word, 0) + 1
# print(freq)


#5
# users = {
#     "Alex": 18,
#     "Bob": 16,
#     "Kate": 21,
#     "Tom": 15
# }
# for name in list(users.keys()):
#     if users[name] < 18:
#         users.pop(name)
# print(users)








#DZ 09.02.2026


#1
# nums = [3, 6, 2, 9, 8, 5]
# total = 0
# for x in nums:
#     if x % 2 == 0:
#         total += x
# print(total)



#2
# products = {
#     "apple": 120,
#     "banana": 90,
#     "orange": 150,
#     "kiwi": 200
# }
# expensive = max(products, key=products.get)
# print(expensive, products[expensive])



#3
# grades = [12, 9, 10, 8, 11, 7, 10]
# count = 0
# for g in grades:
#     if g >=10:
#         count += 1
# print(count)



#4
# student = {
#     "name" : "Alex",
#     "age" : 22,
#     "class" : "10A",
#     "grades" : [9,10,11,8]
# }
# avarage = sum(student["grades"]) / len(student["grades"])
# print("Имя", student["name"])
# print("Возраст", student["age"])
# print("Класс", student["class"])
# print("Средний балл:", avarage)



#5
# nums = []
# while True:
#     x = input("Введите число (stop — выход): ")
#     if x == "stop":
#         break
#     nums.append(int(x))
# print("Список:", nums)
# print("Сумма:", sum(nums))
# print("Максимум:", max(nums))
