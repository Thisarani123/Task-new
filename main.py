# main.py
from agent_templates.hr_agent import hr_onboarding_workflow
from agent_templates.crm_agent import handle_lead

def run_onboarding_with_marketing_sync():
    print("🌟 Starting Integrated Onboarding + CRM Sync")
    name = input("Enter new hire name: ")
    department = input("Department: ")

    # Step 1: HR Agent Onboards
    hr_onboarding_workflow(name)

    # Step 2: If they're in Sales/Marketing, trigger CRM follow-up
    if "sales" in department.lower() or "marketing" in department.lower():
        print("\n🔁 Syncing with CRM Agent...")
        handle_lead(name, "Internal Product Champion")

if __name__ == "__main__":
    run_onboarding_with_marketing_sync()