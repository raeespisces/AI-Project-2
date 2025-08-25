from tools.skills_roadmap_generator import get_career_roadmap

def show_skill_plan(career: str) -> str:
    return f"Skill roadmap for {career}:\n{get_career_roadmap(career)}"
