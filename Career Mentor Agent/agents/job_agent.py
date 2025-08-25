def get_job_roles(career: str) -> str:
    jobs = {
        "data scientist": ["Data Scientist", "ML Engineer", "Data Analyst"],
        "web developer": ["Frontend Developer", "Full-Stack Developer", "UI Engineer"],
        "graphic designer": ["UI Designer", "Visual Designer", "Brand Designer"]
    }
    return f"Job roles for {career}:\n" + "\n".join(jobs.get(career.lower(), ["No jobs found."]))
