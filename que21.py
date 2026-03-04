import time
import math

def square_root(num):
    print(math.sqrt(num))

# Delay in milliseconds
delay = 1000   # 1000 milliseconds = 1 second

print("Square root after specific miliseconds:")

# First number
time.sleep(delay / 1000)
square_root(16)

# Second number
time.sleep(delay / 1000)
square_root(100)

# Third number
time.sleep(delay / 1000)
square_root(25100)