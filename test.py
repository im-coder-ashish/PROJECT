
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read Excel file
df = pd.read_excel("Activity annotation data_paah.313.xlsx")

# Step 2: Identify activity names
activities = [
    col.replace(": start", "")
    for col in df.columns
    if col.endswith(": start")
]

# Step 3: Calculate duration for each activity
for activity in activities:

    start_col = activity + ": start"
    end_col = activity + ": end"

    start = df[start_col].apply(
        lambda t: t.hour*3600 + t.minute*60 + t.second
    )

    end = df[end_col].apply(
        lambda t: t.hour*3600 + t.minute*60 + t.second
    )

    # Convert seconds into minutes
    df[activity] = (end - start) / 60

# Step 4: Calculate average duration
avg_duration = df[activities].mean()

# Step 5: Plot using Matplotlib
plt.figure(figsize=(12, 6))

plt.bar(
    avg_duration.index,
    avg_duration.values
)

plt.xlabel("Activities")
plt.ylabel("Average Duration (Minutes)")
plt.title("Average Duration of Each Activity")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()
