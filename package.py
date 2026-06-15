# from ecommerce.shipping import calc_shipping

# calc_shipping()

import random

# for i in range(3):
#     print(random.randint(100,200))

class Dice:
    def roll(self):
        first = random.randint(1,6)
        second = random.randint(1,6)

        return (first,second)
        
roll1 = Dice()
print(roll1.roll())
