import google.generativeai as genai
import json

# Configure your API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel('gemini-pro')

def career_guidance_agent(student_profile):
    # 1. Handle missing/incomplete inputs gracefully
    required_fields = ["education", "skills", "interest"]
    for field in required_fields:
        if not student_profile.get(field):
            return {"error": f"Missing field: {field}. Please provide a complete profile."}

    # 2. Mock API Data (Simulating external Job/Course API calls)
    mock_courses = ["Python for Data Science", "Advanced SQL", "Deep Learning Specialization", "MLOps Fundamentals"]
    
    # 3. Prompt Construction for LLM Reasoning
    prompt = f"""
    Analyze the following student profile and recommend a career path.
    Profile: {json.dumps(student_profile)}
    Available Courses: {mock_courses}
    
    Return the response strictly as a JSON object with these keys:
    "careerPath", "recommendedCourses", "reason", "confidenceScore" (0-100).
    """

    try:
        # 4. LLM API Call
        response = model.generate_content(prompt)
        
        # 5. Extract and Parse JSON response
        # Note: In production, use robust parsing to handle markdown backticks
        raw_text = response.text.replace('```json', '').replace('```', '').strip()
        return json.loads(raw_text)
    
    except Exception as e:
        return {"error": f"Agent reasoning failed: {str(e)}"}

# --- Execution ---
student_input = {
    "education": "B.Sc IT",
    "skills": ["Python", "SQL"],
    "interest": "Artificial Intelligence"
}

result = career_guidance_agent(student_input)
print(json.dumps(result, indent=2))