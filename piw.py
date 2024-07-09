import pandas as pd
import seaborn as sns
data = pd.read_csv('train.csv')
import matplotlib.pyplot as plt

#print(data.head(10))
#data.info()
# print(sns.countplot(data.Pclass))
# sns.countplot(data.Survived)
sns.barplot(x=data.Pclass,y=data.Survived)
plt.show()
