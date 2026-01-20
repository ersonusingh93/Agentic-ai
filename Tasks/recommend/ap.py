import os
import json
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Please check your .env file.")

genai.configure(api_key=api_key)


model = genai.GenerativeModel('gemini-2.0-flash')

def career_guidance_agent(student_profile):
    #
    required_fields = ["education", "skills", "interest"]
    for field in required_fields:
        if not student_profile.get(field):
            return {"error": f"Missing field: {field}"}

 
    mock_courses = ["Python for Data Science", "Advanced SQL", "Deep Learning Specialization", "MLOps Fundamentals"]


    prompt = f"""
    Analyze this student profile and recommend a career path.
    Profile: {json.dumps(student_profile)}
    Available Courses: {mock_courses}
    
    Return the response ONLY as a JSON object with these keys:
    "careerPath", "recommendedCourses", "reason", "confidenceScore".
    """

    try:
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        
        return json.loads(response.text)
    
    except Exception as e:
        return {"error": f"Agent reasoning failed: {str(e)}"}


if __name__ == "__main__":
    student_input = {
        "education": "B.Sc IT",
        "skills": ["Python", "SQL"],
        "interest": "Artificial Intelligence"
    }

    print("Agent is thinking...")
    result = career_guidance_agent(student_input)
    print(json.dumps(result, indent=2))