# NUMPY PRACTICALS: ALL 40 QUESTIONS + 10 STUDENT DATASET EXERCISES
# Install NumPy first: pip install numpy

import numpy as np

print("=" * 65)
print("PART A: BASIC NUMPY PROGRAMS (QUESTIONS 1-20)")
print("=" * 65)

# 1. Create a NumPy array from a list
arr = np.array([1, 2, 3, 4, 5])
print("\n1. Create array:", arr)

# 2. Access the element at index 2
arr = np.array([10, 20, 30, 40])
print("\n2. Element at index 2:", arr[2])

# 3. Integers from 1 to 10
arr = np.arange(1, 11)
print("\n3. Integers from 1 to 10:", arr)

# 4. Array containing five zeros
arr = np.zeros(5, dtype=int)
print("\n4. Five zeros:", arr)

# 5. 3 x 3 array containing ones
arr = np.ones((3, 3), dtype=int)
print("\n5. 3 x 3 ones:\n", arr)

# 6. Shape of an array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("\n6. Shape:", arr.shape)

# 7. Number of dimensions
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("\n7. Number of dimensions:", arr.ndim)

# 8. Extract elements from index 1 to index 3 (inclusive)
arr = np.array([10, 20, 30, 40, 50])
print("\n8. Elements from index 1 to 3:", arr[1:4])

# 9. Multiply every element by 10
arr = np.array([1, 2, 3, 4, 5])
print("\n9. Multiply by 10:", arr * 10)

# 10. Sum, mean, maximum and minimum
arr = np.array([12, 5, 8, 20, 15])
print("\n10. Sum:", np.sum(arr))
print("    Mean:", np.mean(arr))
print("    Maximum:", np.max(arr))
print("    Minimum:", np.min(arr))

# 11. Extract even numbers
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("\n11. Even numbers:", arr[arr % 2 == 0])

# 12. Sort in ascending order
arr = np.array([5, 2, 8, 1, 9, 3])
print("\n12. Sorted array:", np.sort(arr))

# 13. Indices of elements greater than 50
arr = np.array([10, 60, 30, 80, 45, 90])
print("\n13. Indices greater than 50:", np.where(arr > 50)[0])

# 14. Reshape into a 2 x 3 array
arr = np.array([1, 2, 3, 4, 5, 6])
print("\n14. Reshaped array:\n", arr.reshape(2, 3))

# 15. Element-wise arithmetic operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("\n15. Addition:", a + b)
print("    Subtraction:", a - b)
print("    Multiplication:", a * b)
print("    Division:", a / b)

# 16. Matrix multiplication
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print("\n16. Matrix multiplication:\n", np.matmul(a, b))

# 17. Transpose of a matrix
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("\n17. Transpose:\n", arr.T)

# 18. Replace values greater than 3 with 100
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print("\n18. Replace values greater than 3:", arr)

# 19. Create 5 x 5 array and extract second row and third column
arr = np.arange(1, 26).reshape(5, 5)
print("\n19. 5 x 5 array:\n", arr)
print("    Second row:", arr[1, :])
print("    Third column:", arr[:, 2])

# 20. Row sums, column sums, overall mean and values greater than 45
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("\n20. Row sums:", np.sum(arr, axis=1))
print("    Column sums:", np.sum(arr, axis=0))
print("    Overall mean:", np.mean(arr))
print("    Values greater than 45:", arr[arr > 45])


print("\n" + "=" * 65)
print("PART B: INTERMEDIATE NUMPY PROGRAMS (QUESTIONS 21-40)")
print("=" * 65)

# 21. Even numbers from 2 to 20
arr = np.arange(2, 21, 2)
print("\n21. Even numbers:", arr)

# 22. Ten equally spaced values between 0 and 1
arr = np.linspace(0, 1, 10)
print("\n22. Equally spaced values:", arr)

# 23. Index of maximum value
arr = np.array([3, 7, 2, 9, 4, 8])
print("\n23. Index of maximum value:", np.argmax(arr))

# 24. Reverse an array
arr = np.array([10, 20, 30, 40, 50])
print("\n24. Reversed array:", arr[::-1])

# 25. Unique values
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print("\n25. Unique values:", np.unique(arr))

# 26. Count elements greater than 25
arr = np.array([10, 30, 15, 40, 25, 50])
print("\n26. Count greater than 25:", np.sum(arr > 25))

# 27. Convert 1D array into 3 x 3
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("\n27. 3 x 3 array:\n", arr.reshape(3, 3))

# 28. Flatten a 2D array into 1D
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("\n28. Flattened array:", arr.flatten())

# 29. Concatenate two arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("\n29. Concatenated array:", np.concatenate((a, b)))

# 30. Split array into three equal parts
arr = np.array([1, 2, 3, 4, 5, 6])
parts = np.split(arr, 3)
print("\n30. Three parts:", parts)

# 31. Standard deviation
arr = np.array([10, 20, 30, 40, 50])
print("\n31. Standard deviation:", np.std(arr))

# 32. Variance
arr = np.array([2, 4, 6, 8, 10])
print("\n32. Variance:", np.var(arr))

# 33. Cumulative sum
arr = np.array([1, 2, 3, 4, 5])
print("\n33. Cumulative sum:", np.cumsum(arr))

# 34. Cumulative product
arr = np.array([1, 2, 3, 4, 5])
print("\n34. Cumulative product:", np.cumprod(arr))

# 35. Replace odd numbers with -1
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print("\n35. Odd numbers replaced:", arr)

# 36. Maximum value in each row
arr = np.array([[1, 5, 3], [8, 2, 6], [4, 9, 7]])
print("\n36. Maximum in each row:", np.max(arr, axis=1))

# 37. Minimum value in each column
arr = np.array([[5, 2, 8], [1, 7, 3], [6, 4, 9]])
print("\n37. Minimum in each column:", np.min(arr, axis=0))

# 38. 4 x 4 identity matrix
arr = np.eye(4, dtype=int)
print("\n38. Identity matrix:\n", arr)

# 39. 3 x 3 random integers between 1 and 20 (inclusive)
arr = np.random.randint(1, 21, size=(3, 3))
print("\n39. Random 3 x 3 matrix:\n", arr)

# 40. Common elements in two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])
print("\n40. Common elements:", np.intersect1d(a, b))


print("\n" + "=" * 65)
print("PART C: STUDENT DATASET EXERCISES (QUESTIONS 1-10)")
print("=" * 65)

# Sample dataset columns: Age, Math Marks, Science Marks
# Replace this sample data with your practical's actual student data if provided.
students = np.array([
    [18, 95, 88],
    [19, 82, 91],
    [17, 76, 72],
    [20, 91, 85],
    [18, 65, 78]
])

print("\nSample student dataset:\n", students)
print("Column order: Age, Math Marks, Science Marks")

# 1. Get the shape of the matrix
print("\nStudent 1. Shape:", students.shape)

# 2. Find the average age of students
print("\nStudent 2. Average age:", np.mean(students[:, 0]))

# 3. Extract Math marks of all students
print("\nStudent 3. Math marks:", students[:, 1])

# 4. Find the highest Science mark
print("\nStudent 4. Highest Science mark:", np.max(students[:, 2]))

# 5. Details of students scoring more than 90 in Math
print("\nStudent 5. Students scoring more than 90 in Math:\n",
      students[students[:, 1] > 90])

# 6. Increase Math marks of all students by 5
students_updated = students.copy()
students_updated[:, 1] += 5
print("\nStudent 6. Math marks increased by 5:\n", students_updated)

# 7. Count students younger than 19
print("\nStudent 7. Students younger than 19:",
      np.sum(students[:, 0] < 19))

# 8. Average marks in each subject (Math and Science)
print("\nStudent 8. Average Math and Science marks:",
      np.mean(students[:, 1:3], axis=0))

# 9. Students scoring at least 80 in both Math and Science
condition = (students[:, 1] >= 80) & (students[:, 2] >= 80)
print("\nStudent 9. Students scoring at least 80 in both subjects:\n",
      students[condition])

# 10. Replace Science marks below 75 with 0
students_science_updated = students.copy()
students_science_updated[students_science_updated[:, 2] < 75, 2] = 0
print("\nStudent 10. Science marks below 75 replaced with 0:\n",
      students_science_updated)

print("\n" + "=" * 65)
print("ALL NUMPY PROGRAMS EXECUTED SUCCESSFULLY")
print("=" * 65)
