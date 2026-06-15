# customer ={
#    "name":"Jane smith",
#    "age":30,
#    "is_verified":True
# }
# customer["birthdate"]="9 Jan 2026"

# print(customer["birthdate"])

# Making Phone number

phone=input("Phone: ")
digit_mapping = {
   "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four"
}
output=""
for ch in phone:
    output += digit_mapping.get(ch,'!') + " "

print(output)

   
