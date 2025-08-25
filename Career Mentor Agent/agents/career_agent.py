def suggest_careers(interests: str) -> str:
    if "data" in interests.lower():
        return "You might enjoy a career as a Data Scientist or Data Analyst."
    elif "design" in interests.lower():
        return "Consider becoming a Graphic Designer or UI/UX Designer."
    elif "teaching" in interests.lower():
        return "You could look into becoming a Teacher or Instructional Designer."
    else:
        return "Please provide more details so I can help further."
