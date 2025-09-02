import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
CORS(app)

# Configure Google AI
genai.configure(api_key="AIzaSyBVgw7ooUWZA1tLDiqv8IPBXQ2MZAULdmM")
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/ask', methods=['POST'])
def ask_vayara():
    try:
        data = request.json
        user_input = data.get('question', '').strip()
        
        if not user_input:
            return jsonify({'error': 'No question provided'}), 400
        
        if "vayara" in user_input.lower():
            return jsonify({'response': 'Hello! I\'m Vayara, your AI assistant. How can I help you today?'})
        
        response = model.generate_content(user_input)
        clean_response = response.text.replace('*', '')
        return jsonify({'response': clean_response})
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'response': 'I apologize, but I\'m having trouble processing your request right now. Please try again.'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
