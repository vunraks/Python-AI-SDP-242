import numpy as np



# 1) 20 случайных чисел 0..100

arr = np.random.randint(0, 101, 20)

print("Задание 1")
print("Массив:", arr)
print("Mean:", np.mean(arr))
print("Min:", np.min(arr))
print("Max:", np.max(arr))
print("Std:", np.std(arr))
print()



# 2) Массив [1..30], оставить числа делящиеся на 3
arr = np.arange(1, 31)
div3 = arr[arr % 3 == 0]

print("Задание 2")
print("Исходный массив:", arr)
print("Числа делящиеся на 3:", div3)
print()



# 3) Заменить элементы <6 на 0
arr = np.array([3, 10, 5, 8, 2, 7])
result = np.where(arr < 6, 0, arr)

print("Задание 3")
print("Исходный массив:", arr)
print("После замены:", result)
print()



# 4) Матрица 5x5 случайных чисел 1..9
matrix = np.random.randint(1, 10, (5, 5))

row_sum = np.sum(matrix, axis=1)
col_sum = np.sum(matrix, axis=0)
diag_sum = np.trace(matrix)

print("Задание 4")
print("Матрица:\n", matrix)
print("Сумма по строкам:", row_sum)
print("Сумма по столбцам:", col_sum)
print("Сумма главной диагонали:", diag_sum)
print()



# 5) Матрица оценок 4x3
grades = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [90, 95, 100],
    [60, 65, 70]
])

student_avg = np.mean(grades, axis=1)
test_avg = np.mean(grades, axis=0)

print("Задание 5")
print("Матрица оценок:\n", grades)
print("Средний балл каждого студента:", student_avg)
print("Средний балл каждого теста:", test_avg)
print()



# 6) Температуры за 7 дней
temps = np.array([15, 18, 22, 20, 17, 25, 19])

avg_temp = np.mean(temps)
indices = np.where(temps > avg_temp)

print("Задание 6")
print("Температуры:", temps)
print("Средняя температура:", avg_temp)
print("Индексы дней выше среднего:", indices)
print()



# 7) Нормализация температур 0..1
normalized = (temps - np.min(temps)) / (np.max(temps) - np.min(temps))

print("Задание 7")
print("Нормализованные температуры:", normalized)
print()



# 8) Ограничение температур 0..40
clipped = np.clip(temps, 0, 40)

print("Задание 8")
print("Ограниченные температуры:", clipped)