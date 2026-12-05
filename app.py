from flask import Flask, render_template, request, jsonify
from analyzer import analyze_request

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/api/analyze')
def analyze():
    data = request.get_json(silent=True) or {}
    message = (data.get('request') or '').strip()
    if len(message) < 12:
        return jsonify({'error': 'Please paste a project request with at least 12 characters.'}), 400
    if len(message) > 12000:
        return jsonify({'error': 'Please keep the request under 12,000 characters.'}), 400
    return jsonify(analyze_request(message))

@app.get('/health')
def health():
    return jsonify({'status': 'ok', 'app': 'BriefReady'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
