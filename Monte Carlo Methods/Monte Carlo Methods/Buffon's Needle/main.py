# import the math and random modules
import math
import random

# sets seed to input
num = int(input())
random.seed(num)

hits = 0

for i in range(10000):
    theta = random.uniform(0, 0.5) # randomly generate an angle from 0 to 180 degrees
    D = random.uniform(0, 0.5) # randomly generate a number from 0 to 0.5
    if 0.5 *  math.sin(theta) >= D: # write condition for the needle hitting the line before the :
        hits += 1

if hits > 0: 
    approximation = (2 * 10000.0) / hits # write formula for the approximation of pi
else:
    approximation = 0.0

print(f'{approximation:.6f}')