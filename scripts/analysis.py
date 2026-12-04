import pandas as pd

# Sample job data
data = {
    "Job Role": [
        "Data Entry Operator",
        "Customer Support",
        "Software Developer",
        "Graphic Designer",
        "Teacher"
    ],
    "AI Exposure": [90, 75, 50, 60, 25]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Display job information
print("AI IMPACT ON JOBS")
print(df)

# Calculate average exposure
average = df["AI Exposure"].mean()

print("Average AI Exposure:", average, "%")

import matplotlib.pyplot as plt

plt.bar(df["Job Role"], df["AI Exposure"])

plt.title("AI Impact on Different Jobs")
plt.xlabel("Job Roles")
plt.ylabel("AI Exposure (%)")

plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("screenshots/ai_impact.png")

plt.show()
