import pandas as pd

# Read CSV file
df = pd.read_csv("students.csv")

# -----------------------------
# Display Data Information
# -----------------------------

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== LAST 5 ROWS =====")
print(df.tail())

print("\n===== DATA TYPES =====")
print(df.dtypes)

# -----------------------------
# Summary Statistics
# -----------------------------

print("\n===== SUMMARY STATISTICS =====")

print("Mean Marks   :", df["Marks"].mean())
print("Median Marks :", df["Marks"].median())
print("Minimum Marks:", df["Marks"].min())
print("Maximum Marks:", df["Marks"].max())
print("Count        :", df["Marks"].count())

# -----------------------------
# Filter Rows
# -----------------------------

high_scorers = df[df["Marks"] > 85]

print("\n===== STUDENTS WITH MARKS > 85 =====")
print(high_scorers)

# -----------------------------
# Select Columns
# -----------------------------

print("\n===== NAME AND MARKS =====")
print(df[["Name", "Marks"]])

# -----------------------------
# Slice Subsets
# -----------------------------

print("\n===== FIRST 10 STUDENTS =====")
print(df.iloc[:10])

print("\n===== STUDENTS FROM ROW 10 TO 20 =====")
print(df.iloc[10:21])

# -----------------------------
# Save Filtered Results
# -----------------------------

high_scorers.to_csv("high_scorers.csv", index=False)

high_scorers.to_excel(
    "high_scorers.xlsx",
    index=False
)

print("\nFiltered data saved successfully!")
print("Files Created:")
print("1. high_scorers.csv")
print("2. high_scorers.xlsx")
