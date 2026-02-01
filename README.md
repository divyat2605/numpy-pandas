# Introduction to Data Science and Facets of Data

A comprehensive hands-on introduction to data manipulation and analysis using NumPy and Pandas. This project demonstrates fundamental concepts through practical scenarios like hospital patient analysis and employee performance tracking.

## 📋 Overview

This project covers essential data science operations including:
- **NumPy**: Array operations, indexing, slicing, reshaping, and numerical computations
- **Pandas**: Series and DataFrame manipulation, indexing, filtering, ranking, and statistical analysis

## 🎯 Learning Objectives

By working through this notebook, you'll learn:
- Converting Python lists to NumPy arrays
- Calculating statistical measures (mean, median)
- Array manipulation (reshaping, concatenating, sorting)
- Conditional operations and searching
- Creating and manipulating Pandas Series and DataFrames
- Data filtering, indexing, and reindexing
- Ranking and sorting data
- Computing summary statistics

## 📁 Project Structure

```
.
├── notebook.ipynb          # Jupyter notebook (original)
├── notebook.py             # Python script (auto-synced)
└── README.md              # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.x
- pip package manager

### Setup

1. **Clone or download this repository**

2. **Install required packages:**
```bash
pip install numpy pandas jupytext
```

## 📦 Dependencies

- **numpy**: Numerical computing library for array operations
- **pandas**: Data manipulation and analysis library
- **jupytext**: Enables synchronization between .ipynb and .py formats

## 🚀 Usage

### Running the Jupyter Notebook

```bash
jupyter notebook notebook.ipynb
```

### Running the Python Script

```bash
python notebook.py
```

### Format Synchronization

This project uses **Jupytext** to keep `.ipynb` and `.py` files in sync. Any changes made in the Jupyter notebook automatically update the Python script, and vice versa.

To manually sync:
```bash
jupytext --sync notebook.ipynb
```

## 📚 Scenarios Covered

### 1. **Hospital Patient Analysis**
- **Problem**: Analyze patient waiting times to improve service quality
- **Data**: `[30, 45, 20, 60, 35]` minutes
- **Operations**: Array conversion, mean, median calculation

### 2. **Sales Analysis**
- **Data**: Weekly sales data `[1200, 1500, 1100, 1800, 1700, 1600, 1400]`
- **Operations**: 
  - Array properties (shape, size, dtype, dimensions)
  - Reshaping arrays
  - Indexing and slicing (weekend sales, weekday ranges)

### 3. **Temperature Analysis**
- **Data**: Two cities' temperature readings
- **Operations**:
  - Array concatenation
  - Sorting
  - Conditional operations (hot/cold classification)
  - Reshaping multi-city data

### 4. **Employee Performance Management**
- **Data**: Employee names and performance scores
- **Operations**:
  - DataFrame creation and indexing
  - Reindexing (adding new hires)
  - Dropping entries (resigned employees)
  - Filtering (high performers)
  - Ranking and sorting
  - Summary statistics

## 🔍 Key Concepts Demonstrated

### NumPy Operations
```python
# Array creation
np.array([1, 2, 3])

# Statistical functions
np.mean(), np.median()

# Array manipulation
.reshape(), np.concatenate(), np.sort()

# Conditional operations
np.where()

# Searching
np.searchsorted()
```

### Pandas Operations
```python
# Series creation
pd.Series(data, index=labels)

# DataFrame creation
pd.DataFrame(data)

# Indexing
.set_index(), .reindex()

# Filtering
df[df['column'] > value]

# Ranking and sorting
.rank(), .sort_values()

# Statistics
.mean(), .max(), .min()
```

## 📊 Sample Outputs

**Hospital Waiting Time Analysis:**
```
Mean waiting time: 38.0
Median waiting time: 35.0
```

**Employee Performance Ranking:**
```
Employee  Score  Rank
Anita      92    1.0
Rahul      88    2.0
Simran     81    3.0
Karan      75    4.0
```

## 🎓 Learning Path

1. Start with **NumPy basics** (arrays, indexing, slicing)
2. Progress to **NumPy operations** (reshaping, concatenation, conditional logic)
3. Move to **Pandas Series** (1-D labeled data)
4. Advance to **Pandas DataFrames** (2-D tabular data)
5. Master **data manipulation** (filtering, ranking, statistics)

## 💡 Tips

- Run cells sequentially to avoid dependency issues
- Experiment with different data values to understand behavior
- Use `print()` statements liberally to visualize intermediate results
- Check array/DataFrame properties frequently (`.shape`, `.dtype`, `.info()`)

## 🤝 Contributing

Feel free to fork this project and add your own scenarios or enhance existing examples!

## 📝 Notes

- The notebook uses Jupytext's percent format for Python script conversion
- All examples use realistic scenarios to reinforce practical applications
- Code includes helpful comments for self-learning

### Author:
#### Divya Tripathi
#### (divyat2605)

## 📄 License

This is an educational project. Feel free to use and modify for learning purposes.

---

**Happy Learning! 🚀📊**