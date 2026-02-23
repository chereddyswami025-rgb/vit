import pandas as pd
import numpy as np
data=pd.read_csv('titanic.txt')
# print(data)
df=data
df['new_col']=np.random.randint(1,1000,891)
# print(df['new_col'])

df.drop(890,axis=0,inplace=True)
print(df['new_col'])




 