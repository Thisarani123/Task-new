# agent_templates/hr_agent.py
import os
from dotenv import load_dotenv

def hr_onboarding_workflow(employee_name):
    print(f"🤖 HR Agent: Starting onboarding for {employee_name}")
    print("📧 Sending welcome email...")
    print("📂 Creating employee folder...")
    print("📘 Scheduling training session...")
    print("✅ Onboarding complete!")

if __name__ == "__main__":
    load_dotenv()
    name = input("Enter new employee name: ")
    hr_onboarding_workflow(name)