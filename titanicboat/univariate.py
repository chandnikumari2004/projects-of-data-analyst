import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('titanic.csv')
print(df.columns)
# print(df['Survived'].value_counts())
pclass_count=df['Pclass'].value_counts().sort_index()
# plt.bar(pclass_count.index ,pclass_count.values)
# plt.show()

print(df['Sex'].value_counts())
# plt.hist(df['Age'])
print(df['Survived'].value_counts())
print(df['Survived'].groupby (df['Sex']).sum())
print(df['Survived'].groupby (df['Sex']).sum())
survival_rate = df.groupby('Sex')['Survived'].mean()
# plt.bar(survival_rate.index, survival_rate.values)
# plt.ylabel('Survival Rate')
# plt.xlabel(' Sex')

passenger_rate = df.groupby('Pclass')['Survived'].mean()
plt.bar(passenger_rate.index,passenger_rate.values)
plt.xlabel(' Pclass')
plt.ylabel(' Survived')
plt.show()
