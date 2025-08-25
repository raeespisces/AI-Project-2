import os
from dotenv import load_dotenv
import google.generativeai as genai

from agents.career_agent import suggest_careers
from agents.skills_agent import show_skill_plan
from agents.job_agent import get_job_roles

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-pro")

def ask_gemini(prompt: str) -> str:
    response = model.generate_content(prompt)
    return response.text

def main():
    print("🎓 Career Mentor Agent (Gemini Edition)")
    print("Type something like: 'I like coding and design'\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        if "roadmap" in user_input.lower():
            career = user_input.split("for")[-1].strip()
            print(show_skill_plan(career))
        elif "job" in user_input.lower():
            career = user_input.split("for")[-1].strip()
            print(get_job_roles(career))
        else:
            suggestion = suggest_careers(user_input)
            print(suggestion)
            followup = ask_gemini(f"What is the best skill roadmap for {suggestion}?")
            print(f"\nGemini Suggests:\n{followup}")

# ✅ MAKE SURE THIS IS EXACTLY AS WRITTEN — no typos!
if __name__ == "__main__":
    main()
