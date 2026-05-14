a = 10
b = 12
c = 0

if a and b and c:
    print("All the number have boolean value as True")
else:
    print("At least one of the numbers has a boolean value as False")


a = 10
b = -10
c = 0

if a > 0 or b > 0:
    print("Either of the number is greater than 0")
else:
    print("No number is greater than 0")
if b > 0 or c > 0:
    print("Either of the number is greater than 0")
else:
    print("No number is greater than 0")


a = 10
b = 12
c = 0

print(not (a == b))

print(not(b == c))

a = "python"
b = "coding"

if not (a == b):
    print("a, 'and', b 'are different'")

a = 4 
b = 5

if not ((a == 1) == (b == 5)):
    print("Hello")

a = int(input("Enter a number: "))

if not (a % 2 == 0):
    print(a, "is an odd number")

height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))

BMI = weight /(height/100) ** 2
print("Your BMI is: ", BMI)

if BMI <= 18.4:
    print("Your are underweight")
elif BMI <= 24.9:
    print("Your are normal weight")
elif BMI <= 29.9:  
    print("Your are overweight")
elif BMI <= 34.9:
    print("Your are seriously overweight")
elif BMI <= 39.9:
    print("Your are obese")
else:
    print("Your are seriously obese")