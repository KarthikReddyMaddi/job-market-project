CREATE TABLE IF NOT EXISTS jobs (
  id BIGSERIAL PRIMARY KEY,
  job_id TEXT,
  job_title TEXT,
  company TEXT,
  location TEXT,
  country TEXT,
  salary_range TEXT,
  experience TEXT,
  qualifications TEXT,
  work_type TEXT,
  skills TEXT,
  posting_date TEXT
);
