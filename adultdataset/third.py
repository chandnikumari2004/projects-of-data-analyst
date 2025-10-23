import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df=pd.read_csv('adult_100rows.csv')
print(df.columns)
# print(df['education'].value_counts())
print(sum((df['education']=='Bachelors') | (df['education']=='Masters')))

# or

print(sum(df['education'].isin(['Bachelors','Masters'])))
