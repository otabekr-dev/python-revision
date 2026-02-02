p = 100000
age = int(input('enter your age: '))

if age <= 7:
    discount = 10

elif 7 < age <= 14:
    discount = 15

elif age > 14:
    discount = 20

print(f'Age: {age} | total:{p - (p * discount)/100}')    