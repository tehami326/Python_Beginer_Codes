# i=1
# while i<=5:
#     print('*'*i)
#     i+=1

# building a guessing game

# winning_number = 9

# i = 0

# while i < 3:
#     guess = int(input("Guess the number: "))
#     i += 1

#     if guess == winning_number:
#         print("You won")
#         break
    
# else :
#     print("You lost")



# building a car game
# command = ""
# while command.lower() != "quit":
#      command = input("> ")
#      if command.lower()=="start":
#           print("car started...")
#      elif command.lower()=="stop":
#           print("car stopped")
#      elif command.lower()=="help":
#           print("""
#          start-to start
#          stop- to stop
#          quit- to quit
# """)
#      else:
#           print("sorry i dont understand")

# forloops

# for items in "Python":
#     print(items)

prices = [10, 20, 30]

total = 0

for price in prices:
    total += price

print(f"Total : {total}")
    