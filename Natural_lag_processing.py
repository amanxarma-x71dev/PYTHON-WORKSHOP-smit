#natural language processing 

# UNI CODE -> ENCODING 

import pandas as pd 
import numpy as np 

dict= {'first score':[100,90,np.nan,95],'second score': [np.nan, 45,56,np.nan],'third score ': [np.nan,40,80,98]}
print(dict)

#creating a dataframe from the list 
df = pd.DataFrame(dict)
print (df.to_string())

#using isnull() function 
print(df.isnull())

# filling a missing value with previous one 
print(df.fillna(method ='pad'))

#replace  nan with a particular value 
print(df.replace(to_replace = np.nan, value =40))

#replace nan with column's mean 

df_mean = df.mean()
print(df_mean)
data_new = df.fillna(df.mean())
print(data_new)

#dropping rows if all values in that row are missing , using dropna()function
df.dropna(how='all')

import matplotlib.pyplot as plt 
import numpy as np 

xpoints = np.array([1,8])
ypoints = np.array([3,10])
plt.plot(xpoints,ypoints)
plt.show