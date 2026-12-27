import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("data/student-mat.csv", sep=";")

# Display the first 5 rows
print(df.head())
print("Dataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isna().sum())
# Handle missing values
# No missing values were found, so dropna() does not remove any rows.
df = df.dropna()

print("\nShape after handling missing values:")
print(df.shape)
# Select data using loc
print("\nUsing loc:")
print(df.loc[0:4, ["age", "sex", "G3"]])

# Select data using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:3])
# Filter students with final grade >= 15
high_grade = df[df["G3"] >= 15]

print("\nStudents with G3 >= 15:")
print(high_grade.head())

print("Number of students:", len(high_grade))
# Create a calculated column
df["Average_Grade"] = df[["G1", "G2", "G3"]].mean(axis=1)

print("\nAverage Grade:")
print(df[["G1", "G2", "G3", "Average_Grade"]].head())
# Sort students by average grade
top_students = df.sort_values(
    by="Average_Grade",
    ascending=False
)

print("\nTop 5 Students:")
print(top_students[["G1", "G2", "G3", "Average_Grade"]].head())
# Group students by school
school_analysis = df.groupby("school").agg(
    Average_Grade=("Average_Grade", "mean"),
    Number_of_Students=("school", "count")
)

print("\nSchool Analysis:")
print(school_analysis)

# Summary Analysis
summary = df.groupby("sex")["G3"].agg(
    Mean_Grade="mean",
    Maximum_Grade="max"
)

print("\nSummary by Sex:")
print(summary)

# Save summary
import os
os.makedirs("results", exist_ok=True)
summary.to_csv("results/summary.csv")

print("\nSummary saved successfully!")
# NumPy Analysis
grades = df["G3"].to_numpy()

print("\nNumPy Array:")
print(grades[:10])
# NumPy statistical analysis
print("\nNumPy Statistics:")

print("Mean:", np.mean(grades))
print("Standard Deviation:", np.std(grades))
print("Maximum Grade:", np.max(grades))
print("Index of Maximum Grade:", np.argmax(grades))
# Normalize grades using Z-score
x = df["G3"].to_numpy()
df["G3_Zscore"] = (x - x.mean()) / x.std()



print("\nFirst 5 Z-scores:")
print(df["G3_Zscore"].head())
normalized_grades = (grades - np.mean(grades)) / np.std(grades)

print("\nNormalized Grades:")
print(normalized_grades[:10])
# Classify students using np.where
results = np.where(grades >= 10, "Pass", "Fail")

print("\nPass/Fail Results:")
print(results[:10])

print("\nNumber of Passed Students:")
print(np.sum(results == "Pass"))

print("\nNumber of Failed Students:")
print(np.sum(results == "Fail"))
# Compare Pandas and NumPy standard deviation
print("\nStandard Deviation Comparison:")
print("Pandas std:", df["G3"].std())
print("NumPy std:", np.std(grades))
# Project analysis completed successfully
# NumPy analysis branch work