# Numpy crash course 

import numpy as np

a = np.array([1,2,3] , dtype = 'int16')

b = np.array([[9.0,8.0,7.0],[6.0,5.0,4.0]])

print (a,', \n',b)

#get dimensions
print(a.ndim)

#get shape
print(b.shape)

#get type
print(a.dtype)

#get size
print(a.itemsize, 'bytes')
print (b.itemsize , 'bytes')

#get total size
print(a.nbytes, 'bytes')    
print(b.nbytes, 'bytes')

#accessing/ changing specific elements, rows, columns, etc
a = np.array ([[1,2,3,4,5],[6,7,8,9,10]])
print (a[0,4])
print(a[1,-2])


#getting a specific row
print(a[0,:])
print (a[1,:])

#getting a specific column
print(a[:,0])

#getting a little more fancy [start:stop:step]
print(a[0,0:5:2])
print(a[1,0:5:2])

#change an element or a whole row/ column
a[1,2] = 20
a [0,:] = 10

#3d example; getting and replacing specific elements 
c = np.array([[[1,2,3],[4,5,6],[7,8,9]],[[10,11,12],[13,14,15],[16,17,18]]])
print(c)
print(c[0,1,2])
c[:,1,:] = [[20,21,22],[23,24,25]]
print(c)

# an all zeros array
d = np.zeros((3,3))
print(d) 

# an all ones array
e = np.ones((3,3))
print(e)

# an array filled with any value
f = np.full((3,3), 7)
print(f)

# an array filled with random values
g = np.random.rand(3,3)
print(g)

# reusing arrays (full_like)
h = np.full_like(f, 9)
print(h)

i= np.random.random_sample(a.shape)
print(i)

# random integers
j = np.random.randint(7, size=(3,3))
print(j)

# identity matrix
k = np.identity(5)
print(k)

# take sine and cosine of an array
l = np.array([0,30,60,90])
m = np.sin(l)
n = np.cos(l)   
print(m)
print(n)    

 #vertical stacking
v1 = np.array([1,2,3])
v2 = np.array([4,5,6]) 
print(np.vstack([v1,v2]))


# for more info visit https://numpy.org/doc/stable/user/quickstart.html