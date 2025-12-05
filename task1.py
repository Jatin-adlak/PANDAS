#apply function with dataframe 
import pandas as pd 
data={
    "a":[10,20,30,40,50],
    "b":[1,2,3,4,5]
}
df=pd.DataFrame(data)
maxdata=df.apply(lambda x:x.max())
print(maxdata)
mindata=df.apply(lambda x:x.min())
print(mindata)
total=df.apply(lambda x:x.sum())
print(total)