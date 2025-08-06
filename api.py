# api.py - Main API for BMAD AI Agents

from flask import Flask, request, jsonify
from agent_templates.hr_agent import hr_onboarding_workflow
from agent_templates.crm_agent import handle_lead

app = Flask(__name__)

# Endpoint: Start a specific agent
@app.route('/agent/start', methods=['POST'])
def start_agent():
    data = request.json
    agent = data.get('agent')
    params = data.get('params', {})

    if agent == 'hr':
        hr_onboarding_workflow(params.get('name', 'Unknown'))
        return jsonify({"status": "HR onboarding started"})
    elif agent == 'crm':
        handle_lead(params.get('name'), params.get('interest'))
        return jsonify({"status": "CRM lead handled"})
    else:
        return jsonify({"error": "Unknown agent"}), 400

# Endpoint: Run full workflow (e.g., HR + CRM sync)
@app.route('/agent/workflow/onboard', methods=['POST'])
def onboard_workflow():
    data = request.json
    name = data.get('name')
    department = data.get('department', '').lower()

    # Step 1: HR Onboarding
    hr_onboarding_workflow(name)

    # Step 2: If in Sales/Marketing, trigger CRM follow-up
    if 'sales' in department or 'marketing' in department:
        handle_lead(name, "Internal Product Champion")

    return jsonify({"status": "Full onboarding workflow executed"})

# ✅ Endpoint: Answer natural language queries
@app.route('/agent/query', methods=['POST'])
def query_agent():
    data = request.json
    question = data.get('question', '').lower()

    if 'onboarding' in question:
        return jsonify({"reply": "The HR agent handles onboarding new employees."})
    elif 'crm' in question:
        return jsonify({"reply": "CRM agent tracks leads and syncs with sales teams."})
    else:
        return jsonify({"reply": "I'm learning! Ask about onboarding or CRM."})

# Run the server
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)