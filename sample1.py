import pandas as pd 
df = pd.read_csv(r'C:\Users\tejar\OneDrive\Desktop\matches.csv')
print (df.head)

df = df.drop_duplicates()
df1 = df.dropna()
df2 = df.fillna(1)
print(df2.head)
print(df.columns.to_list)
filtered_df = df[df['Season'] == 'IPL-2019']

grouped_df = df.groupby(by= 'city')