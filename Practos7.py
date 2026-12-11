def say_hello():
    print("Привет, мир!")

say_hello()
say_hello()




def greet(name):
    print(f"Привет, {name}!")

greet("Анна")
greet("Олег")




def add(a, b):
    return a + b

result = add(3, 5)
print(result)




def greet(name="Гость"):
    print(f"Привет, {name}!")

greet("Анна")
greet()




def subtract(a, b):
    return a - b

print(subtract(10, 4))
print(subtract(a=10, b=4))
print(subtract(b=4, a=10))




def introduce(name, city="Москва"):
    return f"Меня зовут {name}, я из {city}"

print(introduce("Анна", "Санкт-Петербург"))
print(introduce("Анна"))




def multiply(*args):
    if not args:
        return 1
    result = 1
    for num in args:
        result *= num
    return result

print(multiply())
print(multiply(2, 3, 4))




def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_info(имя="Анна", возраст=25, город="Москва")




def order(product, quantity=1, *extras):
    if extras:
        return f"{product}, количество: {quantity}, дополнения: {', '.join(extras)}"
    return f"{product}, количество: {quantity}"

print(order("Пицца"))
print(order("Пицца", 2, "сыр", "грибы", "оливки"))




def profile(name, age=18, **extra):
    result = [name, str(age)]
    for key, value in extra.items():
        result.append(f"{key} — {value}")
    return result

print(profile("Анна"))
print(profile("Олег", 30, город="Москва", профессия="инженер"))