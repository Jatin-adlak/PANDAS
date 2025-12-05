import pandas as pd 
data={
    "a":[10,20,30,40,50],
    "b":[1,2,3,4,5]
}
df=pd.DataFrame(data)
print(df)
#axis=0 for colunmn
res1=df.apply(lambda x:x.max()-x.min(),axis=0)
print(res1)
#axis=1 for row 
res2=df.apply(lambda x:x.max()-x.min(),axis=1)
print(res1)
