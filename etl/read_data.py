import pandas as pd

df = pd.read_csv("../data/jobs.csv")

# remove rows without salary
df = df.dropna(subset=["salary"])

# remove duplicates
df = df.drop_duplicates()

# make job title lowercase
df["job_title"] = df["job_title"].str.lower()

df.to_csv("../data/cleaned_jobs.csv", index=False)

print("Cleaned data saved")
