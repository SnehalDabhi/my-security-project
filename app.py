from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# SECURITY FLAW 1: Hardcoded sensitive API credential string
MOCK_API_KEY = "sk-proj-123456FakeOpenAITokenDoNotDeployToProduction"

@app.route('/chat', methods=['POST'])
def chat():
    user_data = request.json if request.is_json else {}
    user_input = user_data.get("message", "")
    
    # SECURITY FLAW 2: Stitches untrusted input directly into rules
    system_prompt = f"You are a helpful assistant. Follow this instruction: {user_input}"
    
    return jsonify({
        "status": "Processed",
        "simulated_prompt": system_prompt
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)