# 1 task

summa = 0
while True:
    number = int(input('Введите любое число: '))
    if number != 0:
        summa += number
    else:
        print(summa)
        break

# 2 task

def gcd(x, y):
    while y:
        x, y = y, x % y
    return x

info = int(input('Введите кол-во участников в команде по информатике: '))
bio = int(input('Введите кол-во участников в команде по биологии: '))

g = gcd(info, bio)
lcm = (a * b) // g

# 3 task

while True:
    number = int(input('Введите число: '))
    if number < 10:
        continue
    elif number >= 100:
        break
    else:
        print(number)

# task 4

a = int(input())
b = int(input())
c = int(input())
d = int(input())

print('\t', end='')
for j in range(c, d + 1):
    print(j, end='\t')
print()

for i in range(a, b + 1):
    print(i, end='\t')
    for j in range(c, d + 1):
        print(i * j, end='\t')
    print()

# task 5

start_range = int(input("Введите начало диапозона: "))
end_range = int(input("Введите конец диапозона: "))
summa = 0
quantity = 0
if start_range > end_range:
    print("начало диапозона больше конца!")
else:
    for i in range(start_range, end_range):
        if i % 3 == 0:
            summa += i
            quantity + 1
        else:
            continue

print(summa/quantity)



# -------------------------- задания из файла "Задачи2.docx" -------------------------------==

# 1 task

sleep_min = int(input("Введите минимальное время сна (недосып): "))
sleep_max = int(input("Введите максимальное время сна (пересып): "))
sleep = int(input("ведите количество времени проведенного во сне: "))
if sleep < sleep_min:
    print('недосып')
elif sleep > sleep_max:
    print('пересып')
else:
    print('Все нормально!')


#task 2

year = int(input())

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Високосный")
else:
    print("Обычный")

#task 3

x = int(input())

result = ((-15 < x <= 12) or (14 < x < 17) or (x >= 19))
print(result)

# task 4

num1 = float(input())
num2 = float(input())
op = input()

if (op in ['/', 'mod', 'div']) and num2 == 0:
    print("Деление на 0!")
else:
    if op == '+':
        print(num1 + num2)
    elif op == '-':
        print(num1 - num2)
    elif op == '*':
        print(num1 * num2)
    elif op == '/':
        print(num1 / num2)
    elif op == 'mod':
        print(num1 % num2)
    elif op == 'pow':
        print(num1 ** num2)
    elif op == 'div':
        print(num1 // num2)

#task 5

figure = input().strip().lower()

PI = 3.14

if figure == "треугольник":
    a = float(input())
    b = float(input())
    c = float(input())
    # Формула Герона
    p = (a + b + c) / 2
    area = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    print(area)
elif figure == "прямоугольник":
    a = float(input())
    b = float(input())
    area = a * b
    print(area)
elif figure == "круг":
    r = float(input())
    area = PI * r ** 2
    print(area)
else:
    print("Неизвестная фигура")

# task 6

a = int(input())
b = int(input())
c = int(input())

nums = [a, b, c]

max_num = max(nums)
min_num = min(nums)

nums.remove(max_num)
nums.remove(min_num)
middle_num = nums[0]

print(max_num)
print(min_num)
print(middle_num)

#task 7

ticket = input()

sum_first = sum(int(digit) for digit in ticket[:3])
sum_last = sum(int(digit) for digit in ticket[3:])

if sum_first == sum_last:
    print("Счастливый")
else:
    print("Обычный")