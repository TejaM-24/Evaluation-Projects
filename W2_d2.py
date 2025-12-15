import pandas as pd

a = pd.Series([10,20,30,40], index = ['A','B','C','D'], dtype = None)
print("serries:\n",a)
print("Mean value is:",a.mean())
print("Max value is:",a.max())
print("Min value is:",a.min())

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

df = pd.DataFrame(data)
#print(' Full DataFrame:\n', df)
print(df.columns.tolist())