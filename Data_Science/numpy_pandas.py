# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# **Introduction to Data Science and Facets of Data**

# %% [markdown]
# Scenario
#
# A hospital wants to analyze patient visit data to reduce waiting time and improve service quality.
#
# waiting_time = [30,45,20,60,35]
#
# -> Convert this into NumPy array
#
# -> Fing avg waiting time 

# %%
import numpy as np
waiting_time = [30,45,20,60,35]
#step 1:Convert list to numpy array
x = np.array(waiting_time) 
print(x)
print(type(x)) #checking type of  x
# Step 2: Calculate average waiting time
print(f"Mean waiting time: {np.mean(x)}") #mean
print(f"Median waiting time: {np.median(x)}")  #mean




# %%
sales = [1200, 1500,1100,1800, 1700, 1600, 1400]
#Step 1: Convert list to numpy array
y = np.array(sales)
print(y)
#Step 2 : printing the shape of array
print(f"Shape of the array: {y.shape}") # 7 elements in 1D array
#Step 3: Printing the size fo array
print(f"Size of array: {y.size}") # Total number of elements in array
#Step 4: Printing the datatype of array 
print(f"Datatype of array:{y.dtype}")  #int-32 or int-64 based on system
#Step 5: Returning the number of dimensions
print(f"Number of dimension:{y.ndim}") #one-dimensional array
#Resizing the array
y_reshaped = y.reshape(7,1)

print(f"Reshaped array: {y_reshaped}") #7 arrays with each having 1 element

# %% [markdown]
# Indexing and Slicing Weekend Sales:
#
# Assuming:
#
# Monday -> index 0
#
# Sunday -> index 6
#
# Weekend = Saturday & Sunday
#

# %%
#Using Indexing
saturday_sales = y[5]
for i in range(y.size):
    print(f"Sales on day {i+1} : {y[i]}")

#Using Slicing
#Sales from Monday to Wednesday
mon_wed_sales= y [0:3]
print(f"Sales from Monday to Wednesday : {mon_wed_sales}")
#Sales from Sunday to Thursday
sun_thu_sales = y[-1:-5:-1]
print(f"Sales from Sunday to Thursday : {sun_thu_sales}")

# %%
city1 = np.array([30,32,31])
city2 = np.array([28,29,27])

#Joining the two arrays
all_cities = np.concatenate((city1,city2))
print(f"All cities data: {all_cities}")
#Sorting the combined array
print(f"Sorted numpy array:{np.sort(all_cities)}")
#reshaping the combined array
reshaped_cities = all_cities.reshape(2,3)
print(f"Reshaped array: {reshaped_cities}")

# %%
np.where(reshaped_cities >30, 'Hot', 'Cold') #if temp >30 then 'Hot' else 'Cold'

# %%
#np.searchsorted() finds the index postiton where a value should be inserted 
# in a sorted Numpy array so that order remains intact.
array = np.array([10,20,30,40,50])
index = np.searchsorted(array,35)
print(f"Index position to insert 35 is : {index}")


# %%
arr = np.array([10,20,40,60,80]) #works only with sorted arrays, uses binary search
np.searchsorted(arr,20, side = 'left')


# %%
np.searchsorted(arr,20, side = 'right')

# %%
np.eye(3,3)

# %%
import pandas as pd
completion = [70,85,90,60]
labels = ['Student_A', 'Student_B', 'Student_C', 'Student_D']
completion_series = pd.Series(completion, index = labels)
print(completion_series)

# %%
#Series 1-D example
completion = [70,85,90,60]
students = ['Alice', 'Bob', 'Charlie', 'David']
series = pd.Series(completion, index= students)
print(series)

# %%
#DataFrame 2-D example
data = {
    'Name' : ['Alice', 'Bob', 'Charlie', 'David'],
    'Completion' : [70,85,90,60],
    'Score' : [80,90,95,70]
}
df = pd.DataFrame(data)
print(df)
print(type(df))

# %%
data = {
    'Student': ['Rahul', 'Anita', 'Karan'],
    'Score': [88,92,75]
}
df = pd.DataFrame(data, index = data['Student'])
print(df)

# %%
df[df['Score'] > 80]

# %%
#Step 1: Create employee performance DataFrame
data = {
    "Employee" : ["Rahul", "Anita", "Karan", "Simran"],
    "Score": [88,92,75,81]
}
df = pd.DataFrame(data)
df.set_index("Employee", inplace=True)
print("Original Employee DataFrame: \n", df)

# %%
#Step 2: Reindex  the DataFrame (for alignment with another dataset for adding new hires)
new_index  = ["Rahul", "Anita", "Karan", "Simran", "Riya"]
df_reindexed = df.reindex(new_index)
print("After Reindexing (new hire 'Riya'): \n", df_reindexed)

# %%
#Step 3: Drop employees who resigned ('Karan')
df_dropped= df.drop("Karan")
print("After Dropping resigned employee \n", df_dropped,"\n")

# %%
#Step 4: Select employees with Score above 80
high_performers = df[df['Score']> 80]
print(f"High performing employees are: {high_performers}")

# %%
#Step 5: Rank employees by performance
df['Rank'] = df['Score'].rank(ascending=False)
print("Employees with Rank:\n", df)

# %%
#Step 6: Sort employees by score
df = df.sort_values(by='Score', ascending=True)
print(df['Score'])

# %%
#Step 7: Summary Satistics 
mean_score = df['Score'].mean()
print(f"Mean Score of Employees: {mean_score}")
max_score = df['Score'].max()
min_score = df['Score'].min()
print(f"The maximum score is {max_score} and minimum score is {min_score}")

