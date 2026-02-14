from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    with open('ai.html', 'r') as f:
        return f.read()

@app.route('/test', methods=['GET', 'POST'])
def test():
    return jsonify({'status': 'server working'})

@app.route('/api/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'GET':
        return jsonify({'status': 'GET works'})
    
    try:
        message = request.json.get('message', '')
        reply = f"You said: {message}"
        return jsonify({'reply': reply})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
