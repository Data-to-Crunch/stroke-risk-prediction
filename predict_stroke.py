import csv
import pandas as pd
import matplotlib.pyplot as plt
filename = 'healthcares/healthcare-dataset-stroke-data.csv'
data = pd.read_csv(filename)
print(data.head)
print(data.shape)
print(data.dtypes)
print(data.skew)
data.hist()
plt.show()