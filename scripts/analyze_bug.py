import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("XAI_API_KEY")
# If XAI_API_KEY is not set, try reading from .env manually in case load_dotenv fails
if not API_KEY:
    with open(".env", "r") as f:
        API_KEY = f.read().strip()

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

STACK_TRACE = """
java.lang.NullPointerException: Cannot invoke "Doctor.getAvailability()" because "doctor" is null
    at com.healthcare.scheduler.ScheduleService.bookAppointment(ScheduleService.java:82)
    at com.healthcare.scheduler.ScheduleController.book(ScheduleController.java:44)
    at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
"""

CODE_SNIPPET = """
public Appointment bookAppointment(Long doctorId) {

    Doctor doctor = doctorRepository.findDoctor(doctorId);

    if(doctor.getAvailability()) {
        return appointmentRepository.create(doctorId);
    }

    return null;
}
"""

PROMPT = f"""
Analyze the following Java stack trace and source code.

Stack Trace:
{STACK_TRACE}

Source Code:
{CODE_SNIPPET}

Identify:
1. Root cause
2. Potential coding mistake
3. Recommended fix
4. Preventive engineering improvements
5. Monitoring recommendations

Provide corrected code.
"""

def analyze_bug():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are an expert Java Backend Engineer and SRE."},
            {"role": "user", "content": PROMPT}
        ],
        "temperature": 0.2
    }

    print("Sending request to Groq API (Llama 3.1 8b)...")
    response = requests.post(GROQ_API_URL, headers=headers, json=data)
    
    if response.status_code == 200:
        result = response.json()
        analysis = result['choices'][0]['message']['content']
        
        # Save to RCA Document
        report_path = "reports/RCA_Document.md"
        with open(report_path, "w") as f:
            f.write("# Root Cause Analysis: Healthcare Scheduling Failure\n\n")
            f.write(analysis)
        
        print(f"Analysis complete. Report saved to {report_path}")
    else:
        print(f"Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    analyze_bug()
