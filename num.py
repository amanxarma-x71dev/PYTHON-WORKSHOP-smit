#Data analysis 
import numpy as np #NumPy stands for Numerical Python — it's a powerful Python library)
arr = np.array ([1,2,3,4,5])
print (arr)
print(np.__version__)

#create a 3D array containing two arrays with the 

import numpy as np 
arr = np.array ([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(arr)

import numpy as np 
a= np.array(42)
b= np.array([1,2,3,4,5])
c= np.array([[1,2,3],[4,5,6]])
d = np.array ([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

import numpy as np 
arr = np.array ([1,2,3,4],ndmin=5)
print(arr)
print('number of dimensions :',arr.ndim)

#nditer it is the iteration 

import numpy as np
arr = np.array ([[[1,2],[3,4]],[[5,6],[7,8]]])
for x in np.nditer(arr):
    print(x)

#Example : join two arrays 

import numpy as np

arr1 = np.array ([1,2,3])
arr2 = np.array ([4,5,6])
arr = np.concatenate ((arr1,arr2))
print(arr)

#FIND THE INDEXES WHERE THE VALUE IS 4 

import numpy as np 
arr = np.array([1,2,3,4,5,4,4,6])
x= np.where (arr==4)
print(x)

#sorting

import numpy as np 
arr = np.array([3,4,0,1])
print(np.sort(arr))


import numpy as np 
arr = np.array([3,4,0,1])
x= [ True ,False,True,False]
newarr= arr[x]