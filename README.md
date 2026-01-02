Job Market Data Engineering & Analytics Platform

------------------------------------------------------------------

Project Overview
This project is an end-to-end Data Engineering and Analytics platform designed to analyze global job market trends using large-scale job posting data (1.6M+ records).

The platform ingests raw job data, cleans and transforms it using Python, stores it in PostgreSQL, performs analytical SQL queries, and presents insights through interactive dashboards.

This project demonstrates real-world data engineering workflows, SQL analytics, and business intelligence visualization skills.

----------------------------------------------------------------

Architecture
Raw CSV Data
↓
Python ETL (Pandas)
↓
PostgreSQL (Dockerized)
↓
SQL Aggregations
↓
CSV Exports
↓
Dashboard (Looker Studio )

----------------------------------------------------------------------------------------------------------

 Tech Stack
- Programming Language: Python 3.9
- Data Processing: Pandas
- Database: PostgreSQL (Docker)
- Containerization: Docker
- Query Language: SQL
- Visualization: Looker Studio 
- Version Control: Git & GitHub

----------------------------------------------------------------------------------------------------------

 Data Pipeline (ETL)

 1. Data Ingestion
- Raw job data loaded from `jobs.csv`
- Dataset contains job titles, locations, skills, work types, and company details

2. Data Cleaning
- Removed unused columns
- Standardized column names
- Handled missing values
- Generated cleaned dataset:  
  `data/cleaned_jobs.csv`

3. Data Loading
- PostgreSQL database created using Docker
- Cleaned data loaded into `jobs` table using `COPY`
- Total records loaded: 1,615,940

4. Skill Extraction
- Parsed comma-separated skills
- Created normalized table `job_skills`
- Aggregated skill frequencies into `skill_counts`

----------------------------------------------------------------------------------------------------------

Database Schema

jobs

| Column | Type |
|------|------|
| job_id | TEXT |
| job_title | TEXT |
| company | TEXT |
| location | TEXT |
| country | TEXT |
| salary_range | TEXT |
| experience | TEXT |
| qualifications | TEXT |
| work_type | TEXT |
| skills | TEXT |
| posting_date | DATE |

job_skills

| Column | Type |
|------|------|
| job_id | TEXT |
| skill | TEXT |

skill_counts

| Column | Type |
|------|------|
| skill | TEXT (PK) |
| job_count | BIGINT |

----------------------------------------------------------------------------------------------------------

Analytics & SQL Queries

Key analytical queries include:

- Total job postings
- Top job titles by demand
- Job distribution by location
- Work type distribution
- Most in-demand skills

All SQL queries are stored in:
sql/analysis.sql
 
----------------------------------------------------------------------------------------------------------
 
 Data Analytics Dashboard

To visualize insights from the Job Market Data Engineering & Analytics Platform, an interactive analytics dashboard was created using aggregated datasets exported from PostgreSQL.

Dashboard Features
The dashboard provides high-level insights into the global job market, including:

- Jobs by Title  
  Displays the most in-demand job roles based on job posting counts.

- Jobs by Location  
  Highlights cities with the highest number of job opportunities.

- Work Type Distribution  
  Shows the distribution of Full-Time, Part-Time, Contract, Intern, and Temporary roles.

- Top 20 Skills  
  Identifies the most frequently requested skills across job postings.

Data Sources
The dashboard is powered by CSV files generated from PostgreSQL queries:
- `jobs_by_title.csv`
- `jobs_by_location.csv`
- `work_type_distribution.csv`
- `top_skills.csv`

These files are stored in the `dashboard/` directory and were used to build visualizations in Looker Studio / Power BI.

Dashboard Screenshots
Screenshots of the dashboard visuals are included below:

Jobs by Title
![Jobs by Title](dashboard/jobs_by_title.png)

Jobs by Location
![Jobs by Location](dashboard/jobs_by_location.png)

Work Type Distribution
![Work Type Distribution](dashboard/work_type_distribution.png)

Top Skills
![Top Skills](dashboard/top_skills.png)


 How to Run Locally

1. Clone Repository
git clone https://github.com/your-username/job-market-project.git
cd job-market-project

2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate
pip install pandas psycopg2-binary

3. Start PostgreSQL (Docker)
docker run --name jobdb \
  -e POSTGRES_PASSWORD=pass123 \
  -e POSTGRES_DB=jobsdb \
  -p 5433:5432 \
  -d postgres:16

4. Run ETL
python etl/read_data.py
python etl/load_db.py
python etl/build_skills_table.py

5. Generate Dashboard CSVs
psql "postgresql://postgres:pass123@localhost:5433/jobsdb" -f sql/analysis.sql