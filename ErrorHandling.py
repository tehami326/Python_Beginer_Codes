# In the errors we use try except

try:
    age = int(input("Age: "))
    income=10000
    risk = income/age
    print(age)
except ZeroDivisionError:
    print("You cannot divide by 0")
except ValueError:
    print("Invalid value")