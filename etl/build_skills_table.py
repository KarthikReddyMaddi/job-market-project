import psycopg2

DB = dict(host="localhost", port=5433, database="jobsdb", user="postgres", password="pass123")

def normalize_skill(s: str) -> str:
    s = s.strip().lower()
    s = s.replace(".", "").replace(";", "").replace("|", ",")
    return s

conn = psycopg2.connect(**DB)
cur = conn.cursor()

# Create tables
cur.execute("""
CREATE TABLE IF NOT EXISTS job_skills (
  job_id TEXT,
  skill TEXT
);
CREATE TABLE IF NOT EXISTS skill_counts (
  skill TEXT PRIMARY KEY,
  job_count BIGINT
);
""")
conn.commit()

# Reset tables so re-run is always safe
cur.execute("TRUNCATE TABLE job_skills;")
cur.execute("TRUNCATE TABLE skill_counts;")
conn.commit()

# IMPORTANT: Use a dedicated SELECT cursor and DO NOT commit while reading
read_cur = conn.cursor()
read_cur.execute("SELECT job_id, skills FROM jobs WHERE skills IS NOT NULL;")

batch = []
counts = {}

fetch_size = 5000
insert_every = 50000

while True:
    rows = read_cur.fetchmany(fetch_size)
    if not rows:
        break

    for job_id, skills_text in rows:
        if not skills_text:
            continue

        # split skills by comma
        parts = [normalize_skill(x) for x in str(skills_text).split(",") if x.strip()]
        for sk in parts:
            sk = sk.strip()
            if not sk:
                continue
            batch.append((job_id, sk))
            counts[sk] = counts.get(sk, 0) + 1

    # Insert in chunks without breaking the SELECT cursor
    if len(batch) >= insert_every:
        args_str = ",".join(cur.mogrify("(%s,%s)", x).decode("utf-8") for x in batch)
        cur.execute("INSERT INTO job_skills(job_id, skill) VALUES " + args_str)
        batch = []
        print("Inserted 50k job_skills rows...")

# Insert leftover
if batch:
    args_str = ",".join(cur.mogrify("(%s,%s)", x).decode("utf-8") for x in batch)
    cur.execute("INSERT INTO job_skills(job_id, skill) VALUES " + args_str)

# Now commit AFTER we finish reading the cursor
conn.commit()

# Insert skill_counts
print("Building skill_counts...")
for sk, c in counts.items():
    cur.execute(
        "INSERT INTO skill_counts(skill, job_count) VALUES (%s,%s) "
        "ON CONFLICT (skill) DO UPDATE SET job_count=EXCLUDED.job_count",
        (sk, c)
    )
conn.commit()

read_cur.close()
cur.close()
conn.close()

print("✅ job_skills and skill_counts created successfully!")
