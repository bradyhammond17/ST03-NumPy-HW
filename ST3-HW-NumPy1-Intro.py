#import module
import numpy as np

# Step 1: Create & display a 5x4 array of all 3s
print("----------------------------------------------- STEP ONE -----------------------------------------------")
arr1 = np.full((5,4), 3)

print(arr1)


# Step 2: Create & display a 1D array with a range from 0 to 95 (inclusive) where each number increases by 5
print("----------------------------------------------- STEP TWO -----------------------------------------------")
arr2 = np.arange(0, 96, 5)

print(arr2)


# Step 3: Change the layout of the above array to be 5x4, store it in a new array & display
print("----------------------------------------------- STEP THREE -----------------------------------------------")
arr3 = np.reshape(arr2,(5,4))

print(arr3)


# Step 4: Multiply every element of the above array by 4 and store the new values in a different array & display
print("----------------------------------------------- STEP FOUR -----------------------------------------------")
arr4 = arr3 * 4
print(arr4)


# Step 5: Multiply your array from step one by your array from step 2 and display
print("----------------------------------------------- STEP FIVE -----------------------------------------------")

# arr5 = np.multiply(arr1, arr2)

# This errored out... why? Display the error message below, as well as a more detailed explanation.
# print(arr5)

# Traceback (most recent call last):
#   File "c:\Users\bpham\Documents\AdvPython\ST03-NumPy-HW\ST3-HW-NumPy1-Intro.py", line 34, in <module>
#     arr5 = np.multiply(arr1, arr2)
# ValueError: operands could not be broadcast together with shapes (5,4) (20,) 

# Step 6: Comment out your code from Step 5. Multiply your array from step 1 by your array from step 3 & display
print("----------------------------------------------- STEP SIX -----------------------------------------------")
arr5 = arr1 * arr3

print(arr5)


# This worked! Why? Explain why this worked even though the arrays originated from different shapes.
#I think this worked because array 1 and 3 were the same shape (same number of rows/cols)
#While arrays 1 and 2 were different shapes.

print()
