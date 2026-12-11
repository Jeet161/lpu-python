import pandas as pd
list=["a","b", "hello","3.0", "4.5"]
d1=pd.DataFrame(list)
print(d1)


list1=[['Ram',10],['Shyam',15],['Mohan',20]]
df=pd.DataFrame(list1)
df1=pd.DataFrame(list1, columns=['Name','Age'])
print(df)
df1=pd.DataFrame(list1, index=['1','2','3'], columns=['Name','Age'])
print(df1)