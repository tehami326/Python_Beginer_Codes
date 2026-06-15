# numbers=["1","2","3","4"]
# largest = numbers[0]
# for number in numbers :
#     if number > largest:
#         largest=number

# print(largest)

# Methods

# List=[5,4,6,8]
# List.insert(0,10)
# print(List)
# List.append(19)
# print(List)
# List.remove(5)
# print(List)
# List.pop()
# print(List)

# Findingduplicates in a list

Lists=[4,4,5,6,7,8,8]
unique=[]
for List in Lists:
    if List not in unique:
        unique.append(List)
    
print(unique)