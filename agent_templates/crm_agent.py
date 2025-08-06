# agent_templates/crm_agent.py
def handle_lead(lead_name, interest):
    print(f"🚀 CRM Agent: New lead detected - {lead_name}, interested in {interest}")
    print("📩 Sending follow-up email...")
    print("📅 Booking demo call...")
    print("📊 Updating CRM dashboard...")

if __name__ == "__main__":
    name = input("Lead name: ")
    interest = input("Interest: ")
    handle_lead(name, interest)