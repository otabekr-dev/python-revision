t = '{num1} {num2} ga bolinadi'

n = int(input())

if n % 2 == 0:
    print(t.format(num1=n, num2=2))

if n % 3 == 0:
    print(t.format(num1=n, num2=3))

if n % 5 == 0:
    print(t.format(num1=n, num2=5))