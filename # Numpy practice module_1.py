# Numpy practice module_1
# # Q1. Create a NumPy array
# # Create a NumPy array containing the following numbers:
# import numpy as np
# a = np.array([10,20,30,40,50])
# print(f"array:{a}")

# # Q2. Create an array of zeros
# # Create a NumPy array containing 10 zeros.
# import numpy as np

# a = np.zeros(10)
# print(a)

# # Q4. Generate even numbers
# # Using np.arange(), generate all even numbers between 2 and 50.

# import numpy as np
# a = np.arange(2,50,2)
# print(a)

# # Q5. Generate equally spaced numbers
# # Using np.linspace(), 
# # generate 10 equally spaced numbers between 0 and 100.
# import numpy as np
# a = np.linspace(0,100,10)
# print(a)


# # Q6. Create a 1D array
# # Create a 1D array containing 15 elements,
# # starting from 5 and ending at 75.

# import numpy as np
# a = np.array(np.linspace(5,75,15))
# print(a)

# #Q7. Create a 2D array

# import numpy as np
# a = np.array([np.linspace(1,5,5),
#              np.linspace(6,10,5),
#              np.linspace(11,15,5),
#              np.linspace(16,20,5)])
# print(a)
# print(f"Dimension:{a.ndim}")
# print(f"Dimension:{a.shape}")
# print(f"Dimension:{a.size}")
# print(f"Dimension:{a.dtype}")

# # Q8. Create a 3D array
# # with these shape (2, 3, 4)


# import numpy as np
# a = np.zeros([2,3,4])
# print(a)
# print(a.ndim)

# #Q9. Create a student marks array

# # Create a 2D array representing marks of 5 students across 3 subjects.

# import numpy as np
# a = np.array([
#     [80, 75, 90],
#     [70, 85, 80],
#     [90, 95, 85],
#     [65, 70, 75],
#     [88, 82, 91]
# ])

# print(f"shape:{a.shape}")
# print(f"size:{a.size}")
# print(f"dimension:{a.ndim}")

# # Q10. Create an image array
# # Create an image-like array with:
# # - Height = 128
# # - Width = 128
# # - Channels = 3
# # Use np.zeros() and uint8.


# import numpy as np

# # Create a 3D image array
# image = np.zeros(
#     (128, 128, 3),
#     dtype=np.uint8
# )

# # Print array properties
# print("Shape:", image.shape)
# print("Dimensions:", image.ndim)
# print("Size:", image.size)
# print("Data type:", image.dtype)
# print("Memory:", image.nbytes, "bytes")
# print(image)

# # Q11. Integer to float conversion
# # Create an integer array:
# # Convert it into float32 using astype().

# import numpy as np
# a = np.array([10, 20, 30, 40, 50])
# b = a.astype(np.float32)
# print(b)
# print(b.dtype)

# # Q20. Complete NumPy array analysis challenge
# # Create the following array:
# # Answer the following using Python:
# # 1. What is the number of dimensions?
# # 2. What is the shape?
# # 3. What is the total number of elements?
# # 4. What is the data type?
# # 5. How many 2D tables are present?
# # 6. How many rows are in each table?
# # 7. How many columns are in each row?
# # 8. Calculate the sum of all elements using NumPy.
# import numpy as np

# data = np.array([
#     [
#         [10, 20, 30],
#         [40, 50, 60]
#     ],
#     [
#         [70, 80, 90],
#         [100, 110, 120]
#     ],
#     [
#         [130, 140, 150],
#         [160, 170, 180]
#     ]
# ])

# # Q1. Number of dimensions
# print("Dimensions:", data.ndim)

# # Q2. Shape
# print("Shape:", data.shape)

# # Q3. Total number of elements
# print("Total elements:", data.size)

# # Q4. Data type
# print("Data type:", data.dtype)

# # Q5. Number of 2D tables
# print("Number of tables:", data.shape[0])

# # Q6. Number of rows in each table
# print("Rows per table:", data.shape[1])

# # Q7. Number of columns in each row
# print("Columns per row:", data.shape[2])

# # Q8. Sum of all elements
# print("Sum of all elements:", np.sum(data))
import numpy as np

# 2ND PRACTICE
# Level 1 – Foundation (Questions 1–3)
# # Q1. Complete Array Creation Challenge

# # Create five different NumPy arrays:
# # 1. An array containing numbers from 1 to 20.
# # 2. An array containing 10 zeros with int32 dtype.
# # 3. An array containing 10 ones with float32 dtype.
# # 4. An array containing even numbers from 2 to 100.
# # 5. An array containing 15 equally spaced values between 0 and 100.
# # Print each array and its data type.
# # Concepts: array(), zeros(), ones(), arange(), linspace().



# a = np.array(np.arange(1,21,1),dtype = np.int32)
# print(a)
# a = np.zeros(10,dtype = np.int32)
# print(a)

# b = np.ones(10,dtype = np.float32 )
# print(b)

# c = np.array(np.arange(2,102,2))

# print(c)

# d = np.array(np.linspace(0,100,15))
# print(d)

# print(a.dtype)
# print(b.dtype)
# print(c.dtype)
# print(d.dtype)

# Q2. Array Dimension and Shape Analysis
# Create the following three arrays:

import numpy as np

# a = np.array([10, 20, 30, 40, 50, 60])

# b = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# c = np.zeros((2, 3, 4))

# print("="*6,"REPORT","="*6)
# print(f"Dimension of array:{a.ndim}")
# print(f"Dimension of array:{b.ndim}")
# print(f"Dimension of array:{c.ndim}")
# print("="*20)
# print(f"Shape of the array:{a.shape}")
# print(f"Shape of the array:{b.shape}")
# print(f"Shape of the array:{c.shape}")
# print("="*20)
# print(f"Size of the:{a.size}")
# print(f"Size of the:{b.size}")
# print(f"Size of the:{c.size}")
# print("="*20)
# print(f"Data type pf array:{a.dtype}")
# print(f"Data type pf array:{b.dtype}")
# print(f"Data type pf array:{c.dtype}")
# print("="*20)


# # Q3. Data Type Investigation
# # Create the following arrays:
# # Perform the following:
# # 1. Print the dtype of all four arrays.
# # 2. Explain why their data types differ.
# # 3. Convert array a into float32 using astype().
# # 4. Convert array b into int32.
# # 5. Print the original and converted arrays.
# # Concepts: dtype, automatic type conversion, astype().

# a = np.array([10, 20, 30, 40])
# b = np.array([10.5, 20.5, 30.5])
# c = np.array([10, 20.5, 30, 40.5])
# d = np.array([10, 20, 30], dtype=np.float32)

# print(f"Data type:{a.dtype}")
# print(f"Data type:{b.dtype}")
# print(f"Data type:{c.dtype}")
# print(f"Data type:{d.dtype}")
# a = dtype = np.float32
# b = b.astype(np.float64)
# print(f"data type:{a}")
# print(f"data type:{b}")

# # Q4. Student Performance Analysis
# # You have marks of five students across four subjects.
# # Perform the following:
# # 1. Print the array.
# # 2. Find its dimensions, shape and size.
# # 3. Find the total number of students.
# # 4. Find the number of subjects.
# # 5. Calculate the total marks of all students using np.sum().
# # 6. Calculate the average of all marks using np.mean().
# # 7. Identify the highest and lowest marks.


# marks = np.array([
#     [80, 75, 90, 85],
#     [70, 85, 80, 75],
#     [90, 95, 85, 90],
#     [65, 70, 75, 80],
#     [88, 82, 91, 95]
# ])

# print(f"array:{marks}")
# print(f"dimension of the array:{marks.ndim}")
# print(f"shape of the array:{marks.shape}")
# print(f"size of the array:{marks.size}")
# print(f"Total number of student:{marks.size}")
# print(f"Total number of subjects:{marks.shape[0]}")
# print(f"Total marks:{np.sum(marks)}")
# print(f"Mean of marks:{np.mean(marks)}")
# print(f"Minimum marks:{np.min(marks)}")
# print(f"Maximum marks:{np.max(marks)}")


# # Q5. Company Sales Dataset
# # A company has three products and records sales over six months.

# # Create a NumPy array using np.arange() and reshape it into a 2D array of shape (3, 6).

# # Your requirements:
# # 1. Generate numbers from 100 to 600 with an interval of 20.
# # 2. Reshape the resulting array into 3 rows and 6 columns.
# # 3. Print the array.
# # 4. Print all four attributes.
# # 5. Calculate total sales.
# # 6. Calculate average sales.
# # Concepts: Array creation, arange(), reshape(), ndim, shape, size, dtype.

# a = np.arange(1,19,1)
# a = a.reshape(3,6)
# print(a)
# print(f"Attribute one:{a[:,0]}")
# print(f"Attribute two:{a[:,1]}")
# print(f"Attribute three:{a[:,2]}")
# print(f"Attribute four:{a[:,3]}")
# print(f"Total sum:{np.sum(a)}")
# print(f"Average sales:{np.average(a)}")

import numpy as np

# Create an array
data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Array information
print("Array:")
print(data)

print("Dimensions:", data.ndim)
print("Shape:", data.shape)
print("Size:", data.size)
print("Data type:", data.dtype)

# Numerical operations
print("Sum:", np.sum(data))
print("Mean:", np.mean(data))
print("Maximum:", np.max(data))
print("Minimum:", np.min(data))

# Convert dtype
new_data = data.astype(np.float32)

print("New dtype:", new_data.dtype)
print("Memory:", new_data.nbytes)