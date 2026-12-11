def say_hi():
    print("Привет!")

other = say_hi
other()




def cube(x):
    return x ** 3

f1 = cube
f2 = cube
print(f1(2), f2(3))




def get_five():
    return 5

print(type(get_five))
print(type(get_five()))




def greet():
    print("Здравствуйте!")

def run(action):
    action()

run(greet)




def double(x):
    return x * 2

def apply(action, number):
    return action(number)

print(apply(double, 6))




def add_ten(x):
    return x + 10

def transform(values, action):
    return [action(v) for v in values]

print(transform([1, 2, 3], add_ten))




def factory():
    def inner():
        print("Работает")
    return inner

factory()()




def make_adder(value):
    def adder(x):
        return x + value
    return adder

print(make_adder(5)(10))
print(make_adder(7)(10))




def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c = make_counter()
print(c(), c(), c())