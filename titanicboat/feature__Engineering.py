import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('titanic.csv')
print(df.columns)
# print(df[df['Parch']])
df['Family']=df['Parch'] + df['SibSp']
# print(df['Family'])
# print(df.head())
df['Fare_per_person']=df['Fare']/df['Family']+1
print(df.head())