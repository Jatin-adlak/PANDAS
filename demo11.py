#map with numeric data
import pandas as pd 
s=pd.Series([11,12,13,14,15])
res=s.map(lambda x:x**2)
print(res)