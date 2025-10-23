import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df=pd.read_csv('adult_100rows.csv')
# df.info()
# print(df.isnull())

# Fetch Random Sample From yhe Dataset(50%)
# print(df.sample(frac=0.50,random_state=100))

# print(df[['capital-gain','capital-loss']].replace(0,np.nan))
# print(df.isnull().sum()*100/len(df))
# print(df.duplicated().any())
# print(df.columns)
# df=df.drop(['education-num','capital-loss','capital-gain'],axis=1)
# print(df.columns)
# print(df.tail(20))
# print(df['age'].describe())
df['age'].hist(bins=8, color='skyblue', edgecolor='black')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.savefig('agedistrubutiom.png')
plt.show()
# df.hist()