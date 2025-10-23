import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
df=pd.read_csv('adult_100rows.csv')
print(df.columns)

# print(df['income'].value_counts())
# plt.bar('income',data=df)
# df['income'].value_counts().plot(kind='bar')

# plt.show()

df.replace(to_replace=['<=50K','>50K'],value=[0,1],inplace=True)
# grop_data=df.groupby('workclass')['income'].mean().sort_values(ascending=False)
# print(grop_data)
print(df.groupby('sex')['income'].mean().sort_values(ascending=False))
print("Changing datatype :")
df['workclass']=df['workclass'].astype('category')
print(df.info())