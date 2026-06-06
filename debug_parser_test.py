from app.agents.resume_parser_agent import parse_resume
from app.agents.jd_parser_agent import parse_job_description

resume = 'John Doe\nSkills: Python\nExperience: 3 years software development'
jd = 'React Developer required skills: React'

print('RESUME PARSE OUTPUT:')
print(parse_resume(resume))
print('\nJD PARSE OUTPUT:')
print(parse_job_description(jd))
