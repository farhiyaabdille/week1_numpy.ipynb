# Week 1 NumPy Assignment
# Analyse study hours and scores for 10 students.

import numpy as np

hours = np.array([1, 3, 2, 5, 7, 4, 8, 6, 9, 2])
scores = np.array([40, 55, 48, 66, 80, 60, 88, 72, 93, 45])

print("Study hours:", hours)
print("Scores:", scores)

# 1. Mean, median, standard deviation, minimum and maximum
print("\n1. Descriptive statistics")
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard deviation:", np.std(scores))
print("Minimum:", np.min(scores))
print("Maximum:", np.max(scores))

# 2. Print scores of students who passed (50 and above)
passed_scores = scores[scores >= 50]
print("\n2. Scores of students who passed:", passed_scores)

# 3. Count how many students passed
passed_count = np.sum(scores >= 50)
print("\n3. Number of students who passed:", passed_count)

# 4. Add 5 bonus marks to every score
new_scores = scores + 5
print("\n4. Scores after adding 5 bonus marks:", new_scores)

# 5. Correlation between study hours and scores
correlation = np.corrcoef(hours, scores)[0, 1]
print("\n5. Correlation:", correlation)
print(
    "Explanation: There is a strong positive relationship in this dataset; "
    "students who studied more hours generally had higher scores. "
    "Correlation does not prove that study time caused the higher scores."
)
