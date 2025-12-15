import pandas as pd 
df  = pd.read_csv(r'C:\Users\tejar\OneDrive\Desktop\matches.csv')

print(df.head())

#to drop missing values

df_dropna = df.dropna()
print(df_dropna.head())

df_fillna = df.fillna(1)
print(df_fillna.head())

df_renamed = df.rename(columns = {
    'city' :'venue'
})
print(df_renamed.head())

