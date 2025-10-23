import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
df=pd.read_csv('adult_100rows.csv')
print(df.columns)
sns.boxplot(x='income',y='age',data=df)
plt.show()
