#importing necessary libraries
import pandas as pd
import numpy as np
#import matplotlib.pyplot as plt
#import seaborn as sns
#%matplotlib inline
#import plotly.express as px        # will be used for plotting

#reading file
df = pd.read_csv("hotel_bookings.csv",encoding='latin1')

#checking the shape(row and column numbers)
print(f' We have total {df.shape[0]} rows and {df.shape[1]} columns.')

# Checking first 5 rows
df.head()
print(df.head)
print(df.head(5))

#checking last 5 rows
print(df.tail(5))

#dataset info looking for the data types non null entries
df.info()

print(df.describe(include='all'))

#count of duplicate values
print(df.duplicated().value_counts())

#remove duplicates
df.drop_duplicates(inplace=True)

#dataset reduced
print(df.shape)

# Check missing values
df.isnull().sum()
print(df.head)

df.isna().sum().sort_values(ascending=False)[:6].reset_index().rename(columns={'index':'Columns',0:'Null values'})
print(df.head)



print(df.info())

#fill missing values
df['children'] = df['children'].fillna(0)
df['country'] = df['country'].fillna('Unknown')
df['agent'] = df['agent'].fillna(0)

df.drop_duplicates(inplace=True)
print(df.head)

# adding some new columns to make our data analysis ready
df['total_stay'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']   
print(df.head)
print(df.shape)

# checking the unique values which is to be analysed
pd.Series({col:df[col].unique() for col in df})

df.to_csv("cleaned_data.csv",index=False)