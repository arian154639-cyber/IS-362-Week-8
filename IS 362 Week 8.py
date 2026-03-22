"""
I learned about "read_fwf" from my research and used it here. 
Although "delim_whitespace=True" was an option, "read_fwf" seemed
simpler. The data set seemed perfectly organized so this seemed
like a perfect use case. It seemingly worked as VS Code didn't 
throw an error. I chose to therefore use it because it was 
slightly simpler and shorter. 
"""

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

dataframe = pd.read_fwf("auto-mpg.data", na_values='?')
dataframe.columns = ['mpg','cylinders','displacement','horsepower','weight','acceleration','model_year','origin','car_name']
dataframe['horsepower'] = pd.to_numeric(dataframe['horsepower'], errors='coerce')
dataframe['origin'] = dataframe['origin'].replace({1: 'USA', 2: 'Asia', 3: 'Europe'})

sns.barplot(data=dataframe, x='origin', y='cylinders')
plt.title("Average Cylinder Count by Origin")
plt.ylabel("Cylinder Count")
plt.show()

sns.scatterplot(data=dataframe, x='horsepower', y='weight')
plt.title("Average Horsepower Amount by Weight")
plt.ylabel("Weight")
plt.show()

"""
My question is what the relationship for weight and origin is. Do some regions have bigger cars?
"""

sns.barplot(data=dataframe, x='origin', y='weight')
plt.title("Average Weight by Origin")
plt.ylabel("Weight")
plt.show()

"""
The answer is yes, the USA has heavier vehicles than Europe and Asia.
"""