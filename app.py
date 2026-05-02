from flask import Flask, request, send_file
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/receive', methods=['POST'])
def receive():
    data = request.form
    time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open('data.txt', 'a') as f:
        f.write(f'[{time}]\n')
        for key, value in data.items():
            f.write(f'{key}: {value}\n')
        f.write('---\n')
    return '<h2>Welcome to Currie Cars! Account created successfully.</h2>'

@app.route('/data')
def view_data():
    try:
        with open('data.txt', 'r') as f:
            content = f.read()
        return f'<pre>{content}</pre>'
    except:
        return '<h2>No signups yet!</h2>'

app.run(host='0.0.0.0', port=5000)
