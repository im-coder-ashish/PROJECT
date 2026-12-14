
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_excel("Activity annotation data_paah.313.xlsx")


activities = [
    col.replace(": start", "")
    for col in df.columns
    if col.endswith(": start")
]


for activity in activities:

    start_col = activity + ": start"
    end_col = activity + ": end"

    start = df[start_col].apply(
        lambda t: t.hour*3600 + t.minute*60 + t.second
    )

    end = df[end_col].apply(
        lambda t: t.hour*3600 + t.minute*60 + t.second
    )

 
    df[activity] = (end - start) / 60


avg_duration = df[activities].mean()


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
