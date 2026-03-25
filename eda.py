import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('../data/online_retail.csv', encoding='ISO-8859-1')

print(df.head())
print(df.describe())

# Top countries
sns.countplot(y='Country', data=df)
plt.show()

# Revenue distribution
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
sns.histplot(df['TotalPrice'])
plt.show()