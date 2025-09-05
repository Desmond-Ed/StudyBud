# 9 Essential levels of writing functions in python

# Level 1
# def greet():
#     print("Hello!")

# greet()

# Level 2
# def greet(name):
#     print("hello", name)

# greet("Alice")

# Level 3
# def add(a, b):
#     print(a + b)

# add(4, 5)

# Level 4
# def power(base, exponent=2):
#     return (base ** exponent)

# print(power(4))
# print(power(3, 2))

# Level 5
# def total(*args):
#     return (sum(args))

# print(total(1, 2, 3, 4, 5))

def test(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
    
test(name="John Doe", age=30)
