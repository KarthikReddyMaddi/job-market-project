-- Total jobs
SELECT COUNT(*) AS total_jobs FROM jobs;

-- Top job titles
SELECT job_title, COUNT(*) AS total
FROM jobs
GROUP BY job_title
ORDER BY total DESC
LIMIT 15;

-- Top locations
SELECT location, COUNT(*) AS total
FROM jobs
GROUP BY location
ORDER BY total DESC
LIMIT 15;

-- Work type distribution
SELECT work_type, COUNT(*) AS total
FROM jobs
GROUP BY work_type
ORDER BY total DESC;

-- Top skills overall
SELECT skill, job_count
FROM skill_counts
ORDER BY job_count DESC
LIMIT 20;

-- Top skills for data analyst roles
SELECT js.skill, COUNT(*) AS total
FROM jobs j
JOIN job_skills js ON j.job_id = js.job_id
WHERE j.job_title LIKE '%data analyst%'
GROUP BY js.skill
ORDER BY total DESC
LIMIT 20;
