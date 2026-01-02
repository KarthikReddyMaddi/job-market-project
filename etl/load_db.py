import pandas as pd
import psycopg2

# 1) Read cleaned CSV
df = pd.read_csv("../data/cleaned_jobs.csv")

print("Rows in cleaned file:", len(df))
print("Columns:", list(df.columns))

# 2) Connect to PostgreSQL (Docker on port 5433)
conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="jobsdb",
    user="postgres",
    password="pass123"
)

cur = conn.cursor()

# 3) Insert only selected columns (safe for beginners)
# IMPORTANT: Your table columns must exist in PostgreSQL. We use a simple mapping.
for _, row in df.head(2000).iterrows():  # load only first 2000 rows first (test)
    cur.execute(
        """
        INSERT INTO jobs (job_id, job_title, company, location, country, salary_range, experience, qualifications, work_type, skills, posting_date)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            str(row.get("Job Id", "")),
            str(row.get("Job Title", "")),
            str(row.get("Company", "")),
            str(row.get("location", "")),
            str(row.get("Country", "")),
            str(row.get("Salary Range", "")),
            str(row.get("Experience", "")),
            str(row.get("Qualifications", "")),
            str(row.get("Work Type", "")),
            str(row.get("skills", "")),
            str(row.get("Job Posting Date", "")),
        )
    )

conn.commit()
cur.close()
conn.close()

print("✅ Loaded 2000 rows into PostgreSQL successfully!")
