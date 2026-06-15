# a=[1,2,3]
# b=[1,2,3]
# print(a==b) #equality
# print(a is b) #identity
# x=10
# print(id(x))


# name = "Tehami"
# age = 22

# print(f"Hello {name}, next year you will be {age} years old.")

# a,b=map(int,input().split())
# print(a+b)

# original=float(input("Original: "))
# print(round(original))


# print(bool("")) -> False
# print(bool(" ")) -> True
# print(bool(0)) -> False
# print(bool(1)) -> True
# print(bool([]))  -> False
# print(bool([1]))  -> True


# number = int(input("Enter a number "))
# if number %2 ==0:
#     print("Even")
# else:
#     print("Odd")

# num = input("Enter a number ")
# print(f"square:{num**2}")
# print(f"cube:{num**3}")

# num=int(input("Enter a four digit number"))
# LastDigit = num % 10
# print(LastDigit)

# num=int(input("Enter a four digit number"))
# RemoveLastDigit = num //10
# print(RemoveLastDigit)

# name = "Tehami"
# print(name.upper())

# text = "hello world"
# print(text.title())

# text = "   python   "
# print(text.strip())


# original = str(input("Enter your name: "))
# print(f"Original:{original}")
# print(f"UpperCase:{original.upper()}")
# print(f"LowerCase:{original.lower()}")
# print(f"Capitalize:{original.capitalize()}")

# sentence=str(input("Enter a sentence: "))
# print(f"Length:{len(sentence)}")

# # "now problem 4"
# word = str(input("Enter a word"))
# word.strip()
# print(word[::-1])


# word = str(input("Enter a word"))
# word.strip()
# if word == word[::-1]:
#     print("pallindrome")
# else:
#     print("not a pallindrome")

# sentence=str(input("Enter a sentence: "))
# sentence.strip
# print(sentence.count("a"))

# word = str(input("Enter a word"))
# word.strip()
# print(f"first character:{word[0]}")
# print(f"last character:{word[-1]}")



# sentence = str(input("Enter sentence: "))
# sentence = sentence.split(",")
# print(sentence)

# string = "apple,banana,mango"
# print(string.split(","))

# sentence = str(input("Enter the sentence: "))
# if "Python" in sentence:
#     print("Python is found")
# else:
#     print("Python not found")

# word = str(input("Enter a word: "))
# print("-".join(word))

# nums = [10,20,30,40]
# print(nums[0])
# print(nums[-1])

# nums = [10,20,30,40]
# nums.append(40)
# print(nums)

# nums = [10,20,30,40]
# print(nums.insert(1,100))

# nums = [10,20,30,40]
# print(nums.remove(20))

# nums = [10,20,30,40]
# print(nums.pop())

# nums = [10,20,30,40]
# nums.extend([1,2,3])
# print(nums)

# nums = [10,20,30,40,50]
# print(nums[:2])
# print(nums[-1:-3:-1])

# nums = [10,20,30,40,50]
# print(nums[::2])

# nums = [10,20,30,40,50]
# print(nums[::-1])

# matrix = [
#     [10,20],
#     [30,40]
# ]
# print(matrix[0][0])
# print(matrix[1][1])

# nums = [10,20,30,40,50]
# for index,vals in enumerate(nums):
#     print(index,vals)


# nums = [10,20,30,40,50]

# for num in nums:
#     print(num)


# nums = [10,20,30,40,50]
# totalSum=0
# for num in nums:
#     totalSum+=num

# print(totalSum)

# nums = [10,20,30,40,50]
# largest=0
# for num in nums:
#     if num > largest:
#         largest = num

# print(largest)


# nums = [10,20,30,40,50]
# if 30 in nums:
#     print("Found")
# else:
#     print("Not found")

# 0 10 1 20 2 30

# square = [i*i for i in range(1,6) ]
# print(square)

# nums = [1,2,2,3,2,4]
# count=0
# for num in nums:
#     if num==2:
#         count+=1

# print(count)

# nums = [10,20,30,40]
# for num in nums:
#     if num == 50:
#         print("50 exists")
#     else:
#         print("Not exists")


# squares=[i*i for i in range(1,6)]
# print(squares)

# nums = [1,2,3,4,5,2]
# seen = set()
# for num in nums:
#     if num in seen:
#         print("Duplicate",num)
#     else:
#          seen.add(num)

# print(seen)

# student = {
#     "name":"Tehami",
#     "age":22
# }

# print(student.get("name"))
# print(student.get("age"))

# student = {
#     "name": "Tehami"
# }
# student["age"]=21

# print(student)

# student = {
#     "name": "Tehami",
#     "age": 21
# }
# student["age"]=22
# print(student)

# student = {
#     "name": "Tehami"
# }
# print(student.get("age",0))

# student = {
#     "name":"Tehami"
# }

# student.update({
#     "age":22,
#     "city":"Delhi"
# })
# print(student)

# student = {
#     "name": "Tehami",
#     "age": 22
# }

# age = student.pop("age")

# print(age)
# print(student)

# word="apple"
# freq={}

# for ch in word:
#     if ch in freq:
#         freq[ch]+=1
#     else:
#         freq[ch]=1


# print(freq)

# status = "Adult" if age>=18 else "Minor"

# for i in range(1,10):
#     if i%2!=0:
#         continue

# print(i)

# def add(*args):
#     total = 0

#     for num in args:
#         total += num

#     return total


# print(add(10,20,30))


# def create_user(**kwargs):
#     print(kwargs)


# create_user={
#    "name":"Tehami",
#    "age":22
# }

# print(create_user)

# try:
#     num = int(input("Enter a number: "))
# except ValueError:
#     print("Enter a valid number")

# even = [num for num in nums if num % 2==0 ]

# numbers = [1,2,3,4,5,6,7,8,9,10]
# even_number = [n*n for n in numbers if n%2==0]
# print(even_number)

# strings=['1','2','3','4']
# integers_list=[int(n) for n in strings ]
# print(integers_list)

# nums = [1,2,3,4]
# square= [x*x for x in nums]
# print(square)

# nums = [-2,-1,0,1,2]
# positive = [x for x in nums if x>0]
# print(positive)

# nums = [1,2,3,4,5]
# new = [num*2 for num in nums ]
# print(new)

# nums = [1,2,3,4,5,6]
# even_number = [n*n for n in nums if n%2==0]
# print(even_number)

# names = ["tehami","ali","ahmed"]
# upper_case = [name.upper() for name in names]
# print(upper_case)

# nums = [-2,-1,0,1,2]
# positive = [num for num in nums if num>0]
# print(positive)

# nums = [1,2,3,4]
# evenandodd = ["Even" if num%2==0 else "Odd" for num in nums]
# print(evenandodd)

# nums = [1,2,3,4,5]
# output = {num:num*num for num in nums}
# print(output)

# names = ["tehami","ali","ahmed"]
# output={x:len(x) for x in names}
# print(output)

# nums = [1,2,3,4,5,6]
# output = {num:num*num for num in nums if num%2==0}
# print(output)


# names = ["Tehami","Ali","Ahmed"]
# ages = [22,21,23]
# for name ,age in zip(names,ages):
#     print(name,age)

# f=lambda x,y:x+y

# f(5,6)

# numbers = [1,2,3,4,5]
# squares=map(lambda x:x**2,numbers)
# print(list(squares))

# numbers=[1,2,3,4,5,6]
# even=filter(lambda x:x%2==0,numbers)
# print(list(even))

# it = iter(nums)

# def numbers():
#     yield 1
#     yield 2
#     yield 3

# gen = numbers()
# print(next(gen))
# print(next(gen))

# from collections import Counter,defaultdict

# nums = [1,2,3,4,5,6]
# print(Counter(nums))

# students = defaultdict(list)
# groups=defaultdict(list)
# students["A"].append("Tehami")
# students["B"].append("Teha")
# groups["even"].append(2)
# groups["odd"].append(3)
# groups["even"].append(4)
# print(students)
# print(groups)

# words = [
#     "apple",
#     "ant",
#     "banana",
#     "ball"
# ]
# groups = defaultdict(list)
# for word in words:
#     groups[word[0]].append(word)

# print(groups)

# from collections import deque
# q = deque([10,20,30])
# q.appendleft(5)
# print(q)

# from collections import namedtuple
# Student = namedtuple(
#     "Student",
#     ["name","age","skills"]
# )

# s1 = Student(
#     "Tehami",
#     22,
#     "Ai"
# )
# print(s1.name)
# print(s1.age)

# from datetime import datetime,timedelta
# now = datetime.now()
# print(now)

# d1 = datetime(2026, 1, 1)
# d2 = datetime(2026, 1, 10)
# future = now + timedelta(days=7)
# print(future)
# print(d2 - d1)

# import re 
# text = "I love python"
# result = re.search("python",text)
# print(re.search(r"\d","abc123"))
# print(re.search(r"\w","@@#$abc123"))
# print(result)

# "Decorators"
# def greet():
#     print("Hello")

# def execute(func):
#     func()

# execute(greet)

# def add_starting_message(func):
#     def wrapper():
#         print("Starting")
#         func()
#     return wrapper

# new_function = add_starting_message(greet)
# new_function()

# def decorator(func):

#     def wrapper():
#         print("Start")
#         func()
#         print("Stop")
#     return wrapper

# @decorator
# def work():
#     print("working")

# work()

# def something(func):
#     def wrapper(*args,**kwargs):
#         print("Before")
#         result = func(*args,**kwargs)
#         print("After")
#         return result
#     return wrapper
    
# @something
# def multiply(a,b):
#     return a*b

# print(multiply(2,2))

# print(__name__)

# if __name__ == "__main__":
#     print("Hello")
