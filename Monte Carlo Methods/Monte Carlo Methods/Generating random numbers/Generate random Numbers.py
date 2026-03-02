import numpy as np
import scipy.stats as st

# set seed to input
num = int(input())
np.random.seed(num)

x = np.linspace(0, 100, 500) #randomly generate 500 numbers between 0 and 100 using the linspace function
noise = np.random.normal(0, 1, 500) # randomly generate 500 numbers from the normal distribution with mean = 0 and sd = 1

y = x + noise # sum of x and noise

model = st.linregress(x, y) # create a linear regression model using scipy.stats

print(model)