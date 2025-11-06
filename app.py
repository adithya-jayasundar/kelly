"""Flask backend for Kelly - The Skeptical AI Poet Scientist

This backend provides REST API endpoints for the React frontend.
Endpoints:
- POST /api/chat - Send a message to Kelly and get a poetic response
- GET /api/health - Check system health and LLM status
- GET /api/greeting - Get Kelly's greeting message
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add current directory to path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from llm_handler import LLMHandler
from prompts.kelly_system_prompt import KELLY_SYSTEM_PROMPT, KELLY_GREETING

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize LLM handler
try:
    llm_handler = LLMHandler()
    print("✅ LLM Handler initialized successfully")
except Exception as e:
    print(f"❌ Failed to initialize LLM Handler: {e}")
    llm_handler = None


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint - returns LLM status"""
    if llm_handler:
        health_status = llm_handler.health_check()
        return jsonify(health_status), 200
    else:
        return jsonify({
            'status': 'unhealthy',
            'error': 'LLM Handler not initialized'
        }), 503


@app.route('/api/greeting', methods=['GET'])
def greeting():
    """Return Kelly's greeting message"""
    return jsonify({
        'greeting': KELLY_GREETING,
        'status': 'ok'
    }), 200


@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint - receives user message and returns Kelly's response"""
    if not llm_handler:
        return jsonify({
            'error': 'LLM Handler not initialized. Check your GEMINI_API_KEY in .env file.'
        }), 503

    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()

        if not user_message:
            return jsonify({'error': 'Message is required'}), 400

        # Generate response using Kelly's system prompt
        response_text = llm_handler.generate_response(
            system_prompt=KELLY_SYSTEM_PROMPT,
            user_message=user_message,
            temperature=0.7
        )

        return jsonify({
            'response': response_text,
            'provider': 'gemini',
            'model': llm_handler.model,
            'status': 'ok'
        }), 200

    except Exception as e:
        print(f"❌ Error in /api/chat: {e}")
        return jsonify({
            'error': f'Failed to generate response: {str(e)}'
        }), 500


@app.route('/api/examples', methods=['GET'])
def examples():
    """Return example questions users can ask Kelly"""
    from prompts.kelly_system_prompt import EXAMPLE_QUERIES
    return jsonify({
        'examples': list(EXAMPLE_QUERIES.values()),
        'status': 'ok'
    }), 200


if __name__ == '__main__':
    import os
    port = int(os.getenv('PORT', 5000))
    
    print("\n" + "="*50)
    print("🚀 Starting Kelly Backend Server")
    print("="*50)
    print(f"📡 API will be available at: http://localhost:{port}/api")
    print(f"🔍 Health check: http://localhost:{port}/api/health")
    print(f"💬 Chat endpoint: POST http://localhost:{port}/api/chat")
    print(f"👋 Greeting: http://localhost:{port}/api/greeting")
    print("="*50 + "\n")
    
    # Use PORT from environment (for Render/Railway) or default to 5000
    app.run(debug=False, host='0.0.0.0', port=port)

# Vercel serverless handler
handler = app
