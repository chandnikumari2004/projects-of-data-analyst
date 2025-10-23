import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df=pd.read_csv('adult_100rows.csv')
print(df.columns)

# print("Find total number of person between 17 to 48:")
# print(((df['age']>=17) &(df['age']<=48)).sum())
# print(sum(df['age'].between(17,48)))

print(df['workclass'].describe())
df['workclass'].hist()
plt.title('showing workclass')
plt.savefig('workclass.png')
plt.show()
