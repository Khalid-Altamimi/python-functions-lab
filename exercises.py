def calculate_area_triangle(base, height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(10, 5))

#------------------------
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


print('Exercise 2:', simple_interest(1000, 5, 2))

#----------------------------
def apply_discount(price, discount_percent):
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount

print('Exercise 3:', apply_discount(100, 25))

#---------------------------------------
def convert_temperature(value, unit):
    if unit == 'C':
        return (value * 9/5) +32
    elif unit == 'F':
        return (value - 32) * 5/9


print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))

#----------------------------------------------

def sum_to(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total

print('Exercise 5:', sum_to(6))

#-----------------------------------------------
def largest(a,b,c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


print('Exercise 6:', largest(1, 2, 3))

#--------------------------------------------
def calculate_tip(bill_amount, tip_percent):
    return bill_amount * (tip_percent / 100)


print('Exercise 7:', calculate_tip(50, 20))

#-----------------------------------------------
def product(*numbers):
    result =1
    for num in numbers:
        result *=num
    return result


print('Exercise 8:', product(2, 5, 5))

#---------------------------------------------
def basic_calculator(a, b, operation):
    if operation == 'add':
        return a+b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        return a / b


print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))