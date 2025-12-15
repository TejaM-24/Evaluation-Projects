import numpy as np

#Creating an Array using Array, Arrange
#a = np.array([1, 2, 3, 4, 5, 6])
a = np.arange(1, 101)
b = np.arange(101, 201)  

print("Array a:", a)
print("Array b:", b)

# Reshaping the Array
a_reshaped = a.reshape(5, 20)
b_reshaped = b.reshape(5, 20)

print("\nReshaped a:\n", a_reshaped)
print("Reshaped b:\n", b_reshaped)

# Performing Arithmetic operations on Array using Numpy
sum_ab = a_reshaped + b_reshaped
diff_ab = b_reshaped - a_reshaped
prod_ab = a_reshaped * 2
div_ab = b_reshaped / 2

print("\nSum of a and b:\n", sum_ab)
print("Difference of b and a:\n", diff_ab)
print("Product of a * 2:\n", prod_ab)
print("Division of b / 2:\n", div_ab)

# performing Aggregate operations like Mean and Max
print("\nMean of a is:", a.mean())
print("Max of b:", b.max())
print("Sum of all elements in a_reshaped:", np.sum(a_reshaped))