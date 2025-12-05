#sort index() in Series 
import pandas as pd 
data=pd.Series([30,20,10],index=[3,2,1])
#res=data.sort_index()
res=data.sort_values()
print(res)