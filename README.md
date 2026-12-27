# Student Performance Dataset Analysis

## Project Description
This project analyzes the Student Performance dataset using Python, Pandas, and NumPy.

## Dataset
The dataset contains student information and academic grades.
- Number of rows: 395
- Number of columns: 33
- Dataset file: student-mat.csv

## Pandas Analysis
- Displayed the first five rows.
- Checked dataset shape and data types.
- Checked missing values and used dropna().
- Selected data using loc and iloc.
- Filtered students with final grades greater than or equal to 15.
- Created a calculated column called Average_Grade.
- Sorted students by average grade.
- Grouped students by school and calculated average grades and student counts.

## NumPy Analysis
- Converted the G3 column into a NumPy array.
- Calculated mean, standard deviation, maximum, and argmax.
- Normalized grades using Z-score.
- Classified students as Pass or Fail using np.where().

## Findings
1. The dataset contains 395 students and 33 columns.
2. No missing values were found.
3. 73 students achieved a final grade of 15 or higher.
4. The average final grade is approximately 10.42.
5. 265 students passed and 130 students failed using 10 as the passing threshold.

## Standard Deviation Comparison
Pandas and NumPy produced slightly different standard deviation values because Pandas uses ddof=1 by default, while NumPy uses ddof=0.

## Tools Used
- Python
- Pandas
- NumPy
- Git and GitHub
## Project Status
Data analysis completed successfully.

## Dataset Information
- Dataset: Student Performance (Math)
- Source: UCI Machine Learning Repository
- Total Records: 395 students
- Total Features: 33
- Missing Values: 0
- Updated directly on GitHub.
## Analysis Summary
Updated directly on GitHub.
The analysis explored student grades, school performance, and grade distributions using Pandas and NumPy.
## Results

The summary table in `results/summary.csv` shows the mean and maximum final grades grouped by students' gender.

A new column called `G3_Zscore` was added using NumPy to normalize the final grades. The first five Z-score values are printed to verify the calculation.
## How to Run

1. Make sure Python and the required libraries (Pandas and NumPy) are installed.
2. Clone or download this repository.
3. Run the analysis using:

```bash
python analysis.py
```

The results will be saved in `results/summary.csv`.

## Limitations

- The analysis uses only the provided student dataset.
- The results describe the available data and may not represent all students.
- The analysis shows statistical relationships and does not establish causation.
- The dataset represents student performance in mathematics only.
Final project documentation update.