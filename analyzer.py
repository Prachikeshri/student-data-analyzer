import pandas as pd
import matplotlib.pyplot as plt

# Load data from CSV file
data = pd.read_csv("data.csv")

# Show full data
print("\nFull Data:\n")
print(data)

# Calculate average marks
avg_marks = data["Marks"].mean()
print("\nAverage Marks:", avg_marks)

# Find topper
topper = data.loc[data["Marks"].idxmax()]
print("Topper:", topper["Name"])

# Add Pass/Fail column
data["Result"] = data["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print("\nUpdated Data with Result:\n")
print(data)

# Calculate total sales
total_sales = data["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Create bar chart
plt.bar(data["Name"], data["Sales"])
plt.xlabel("Students")
plt.ylabel("Sales")
plt.title("Sales Report")
plt.show()

data = pd.read_csv("data.csv")
print(data)