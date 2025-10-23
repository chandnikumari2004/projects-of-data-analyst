import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('titanic.csv')
print(df.info())
# print(df.isnull().sum()*100/len(df))
# df.dropna(how='any',inplace=True)
# print(df.isnull().sum()*100/len(df))
# print(df.columns)
# how many male traveller and details ->data filtering is used:
# pd.set_option('display.max_columns', None)

# print(df[df['Sex']=='male'])
# print(df.isnull().sum())
# print(df['Embarked'].mode())
# print(df['Embarked'].fillna('S',inplace=True))
df['Age'].fillna(29,inplace=True)
# print(df.isnull().sum())
# df['Sex']=df['Sex'].map({'male':1,'female':0})
# print(df['Sex'])
print(df['Embarked'].unique())
print(pd.get_dummies(df,columns=['Embarked'],drop_first=True))




