import pandas as pd
df  = pd.read_csv(r'C:\Users\tejar\OneDrive\Desktop\matches.csv')
#print(df)
#print(df.columns)

#filtered_df = df[df['Season'] == 'IPL-2017']
#print(filtered_df)

#sorted_df = df.sort_values(by='Season',ascending=False)
#print(sorted_df)

grouped_df = df.groupby('city').size()
grouped_df.to_csv('group by venue count.csv',index='False')
print(grouped_df)