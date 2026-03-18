# Código típico de estudiante (escrito por humano)
def calc(x, y):
    return x + y

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

# Main
nums = [1, 2, 3, 4, 5]
result = calc(10, 5)
print(f"Sum: {result}")

fact_5 = factorial(5)
print(f"Factorial: {fact_5}")

# Some basic stuff
for i in nums:
    print(i * 2)