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
