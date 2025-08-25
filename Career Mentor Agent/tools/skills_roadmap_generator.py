def get_career_roadmap(career: str) -> str:
    roadmaps = {
        "data scientist": "Python, Pandas, Machine Learning, SQL, Communication",
        "web developer": "HTML, CSS, JavaScript, React, Git, Deployment",
        "graphic designer": "Photoshop, Illustrator, UI/UX, Typography"
    }
    return roadmaps.get(career.lower(), "No roadmap available for this field.")
