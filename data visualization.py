import os 
import pandas as pd 
import matplotlib.pyplot as plt
print(os.listdir('archive (1)'))
df=pd.read_csv('archive (1)/iris.csv')
print(df.head())
print(df.isnull().sum())
# bar chart
df["species"].value_counts().plot(kind='bar')
plt.title("Count of Iris Species")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()
#histogram
df[["sepal_length","sepal_width"]].hist()  
plt.show()
df[["petal_length","petal_width"]].hist()
plt.show()
#scatter plot
plt.scatter(df["sepal_length"],df["sepal_width"])
plt.xlabel("sepal_length")
plt.ylabel("sepal_width")
plt.show()
#scatter plot
plt.scatter(df["petal_length"],df["petal_width"])
plt.xlabel("petal_length")
plt.ylabel("petal_width")
plt.show()