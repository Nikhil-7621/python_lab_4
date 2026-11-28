import pandas as pd

# Input
n = int(input())

data = []

for _ in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

# DataFrame
df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

# Filter eligible students
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by marks descending, then name ascending
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Output
if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    print(eligible.to_string(index=False))
    print("Total Eligible Count:", len(eligible))