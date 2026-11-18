import random
import math
from colorama import Fore, Style

random_number = random.randint(1, 100)
square_root = math.sqrt(64)

print("Random number:", random_number)
print("Square root of 64:", square_root)

print(Fore.GREEN + "Modules and packages are working!" + Style.RESET_ALL)