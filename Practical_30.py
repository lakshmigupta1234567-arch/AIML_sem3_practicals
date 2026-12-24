import math

# Training dataset
data = [
    ([2, 50], "Fail"),
    ([3, 55], "Fail"),
    ([6, 75], "Pass"),
    ([7, 80], "Pass"),
    ([8, 90], "Pass")
]

# New student data
new_student = [5, 65]

# Euclidean Distance
def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )

# Find nearest data point
nearest = min(data, key=lambda item: distance(
    item[0], new_student
))

print("Distance-Based Prediction:", nearest[1])

# Rule-Based Classification
attendance = new_student[0]
marks = new_student[1]

if attendance >= 5 and marks >= 60:
    print("Rule-Based Prediction: Pass")
else:
    print("Rule-Based Prediction: Fail")