import numpy as np 
import pandas as pd 
url="titanic.csv"
df=pd.read_csv(url)
df=df[df['Age']<18]
df=df[df['Parch']==0]
print(df.describe)