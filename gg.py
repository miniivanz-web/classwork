import numpy as np 
import pandas as pd 
url="titanic.csv"
df=pd.read_csv(url)
pd.set_option('display.max_columns', None)




3
print()
4.1
print(df.groupby('Pclass')['Fare'].mean())
4.2
print(df.groupby('Pclass')['Survived'].mean())
5
print(df.groupby('Age').median())
6
df[['FamilySize']=df['Parch']+df['SibSp']+1]
print(df.loc[14])
7
print(df.groupby('Survived')['Age'].mean())
8.1
df=df[df['Sex']=='female']
df=df[df['Pclass']==1]
df=df[df['Survived']==1]
print(df.describe())
8.2
df=df[df['Age']<18]
df=df[df['Parch']==0]
print(df.describe)