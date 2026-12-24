import numpy as np

marks = np.array([60, 70, 80, 90, 100])
print("Marks:", marks)
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Above 75:", marks[marks > 75])