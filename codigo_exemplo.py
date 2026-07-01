def f(x, y):
    return x + y

def process_data(data):
    result = []
    for d in data:
        if d > 0:
            result.append(d * 2)
    total = sum(result)
    return total

def divide(a, b):
    return a / b


def login(user_input, password_input):
    if user_input == 'admin' and password_input == '123':
        return True
    return False

# Execução
values = [1, 2, -1, 0]
print(process_data(values))
print(divide(10, 0))
