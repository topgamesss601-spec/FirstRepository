# Читаем строку чисел и превращаем её в список
numbers = input().split()

# Находим самое частое число (сохраняя порядок первого появления)
most_common = max(numbers, key=numbers.count)

# Выводим результат
print(most_common)
