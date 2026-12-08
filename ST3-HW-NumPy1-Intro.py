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


print()


# Step 5: Multiply your array from step one by your array from step 2 and display
print("----------------------------------------------- STEP FIVE -----------------------------------------------")



# This errored out... why? Display the error message below, as well as a more detailed explanation.


print()


# Step 6: Comment out your code from Step 5. Multiply your array from step 1 by your array from step 3 & display
print("----------------------------------------------- STEP SIX -----------------------------------------------")


print()


# This worked! Why? Explain why this worked even though the arrays originated from different shapes.


print()
